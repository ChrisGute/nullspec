# Logging Architecture Reference

## Core Thesis

Logging is a first-class product feature. The log viewer is a product surface. The audit trail is a compliance artifact. These are defined as architectural requirements before any implementation begins.

**Never log text. Always log structured objects.** Human-readable output is a rendering concern — a view over structured data. Raw text is a console fallback only.

## The Six Operational Levels + AUDIT

| Level | Semantics | Default | Drop Policy |
|-------|-----------|---------|-------------|
| `TRACE` | Raw frames, sub-ms timing, internal state snapshots | **OFF — diagnostic sessions only** | Dropped if queue full |
| `DEBUG` | Internal state transitions, lifecycle events | Per-component config | Dropped if queue full |
| `INFO` | User-visible operations: connections, completions, session events | **Always on** | Never dropped |
| `WARN` | Recoverable failures: restart, token refresh, unexpected state | **Always on** | Never dropped |
| `ERROR` | Operation failures: service down, auth invalid, execution failure | **Always on** | Never dropped |
| `AUDIT` | Every actor-initiated action: writes, accesses, denials | **Always on — immutable** | Synchronous write; blocks caller |

**Why AUDIT is separate from ERROR:** An AUDIT entry records that something *happened* — regardless of success or failure. A *denied* action is one of the most important compliance records. Mixing it into ERROR applies the wrong retention policy and buries it in noise.

## Canonical Log Entry Schema

```
LogEntry {
  timestamp    time.Time / Date       // wall clock (UTC)
  mono_ns      int64                  // monotonic nanoseconds since process start
  level        Level                  // TRACE | DEBUG | INFO | WARN | ERROR
  component    string                 // dot-separated namespace (e.g., "app.proxy.session")
  session_id   string?                // optional: correlates entries across a request lifetime
  trace_id     string?                // optional: OpenTelemetry trace correlation
  msg          string                 // human-readable summary
  fields       map<string, any>       // typed structured fields
  source       enum                   // backend | ui | worker | subprocess
  scrubbed     bool                   // true if any field was redacted before write
}

AuditEntry {
  timestamp    time.Time / Date
  actor        string                 // "user" | "service:name" | "system"
  action       string                 // "resource.write" | "secret.access" | "permission.denied"
  resource     string
  outcome      enum                   // success | failure | denied
  session_id   string
  prev_hash    string                 // SHA-256 of previous audit entry (hash chain)
  entry_hash   string                 // SHA-256 of this entry including prev_hash
  fields       map<string, any>
}
```

## Component Namespace — Primary Organization Primitive

Every log entry declares its origin as a hierarchical dot-separated name. This enables prefix filtering, per-component level configuration, and meaningful UI grouping.

```
app
├── app.server           server lifecycle
│   └── app.server.<name>
├── app.proxy            network proxy layer
│   └── app.proxy.<session>
├── app.auth             authentication and credential handling
├── app.config           config parsing and hot-reload
├── app.api              REST API and HTTP handlers
├── app.ui               UI-originated log events
└── app.audit            audit trail writer (internal)
```

- The namespace is a stable contract — renaming is a breaking change for stored queries
- Prefix filtering: selecting `app.proxy` automatically includes all sub-components
- Per-component level config: `app.proxy=DEBUG` enables DEBUG for all proxy sub-components

## Two Write Pipelines

### Operational Pipeline (Async, Drop Allowed for TRACE/DEBUG)

```
Log call
  → Component Level Filter (discard if level < configured minimum)
  → Field Scrubber (MANDATORY, non-bypassable)
  → In-memory ring buffer (serves live-tail without storage reads)
  → Async write queue (non-blocking for TRACE/DEBUG; BLOCKING for WARN/ERROR)
  → Background batch writer → storage (every 100ms or 100 entries)
```

### Audit Pipeline (Synchronous, Never Dropped)

```
Audit event at actor boundary
  → Field Scrubber (same mandatory gate)
  → Hash chain computation (SHA-256 of canonical JSON including prev_hash)
  → Synchronous storage write with fsync — caller blocks until durable
```

## Sensitive Data Scrubbing — Non-Bypassable

The scrubbing pipeline is a mandatory pre-write stage. It is not configurable. It cannot be disabled. Three passes:

**Pass 1 — Key-Name Redaction**
Any field whose name matches patterns (`password`, `token`, `secret`, `key`, `auth`, `credential`, `private_key`, `_password`, `_secret`, `_token`, `auth_`, `secret_`) → replace value with `[REDACTED]`.

**Pass 2 — Pattern Scan**
Scan all string values for: high-entropy strings, known API key prefixes (`sk-`, `pk-`, `ghp_`), JWT patterns, connection string patterns → replace with `[REDACTED:pattern-name]`.

**Pass 3 — Live Registry Match**
Scan all string values against the set of currently-known secret values in memory → replace matching substrings with `[REDACTED:live-match]`.

When any field is redacted: set `scrubbed: true` and record `scrubbed_fields: ["field1", "field2"]`.

## I/O Budget

| Level | Active Rate | Bytes/Day | Default |
|-------|------------|-----------|---------|
| TRACE | 500–5,000/sec | 500MB–5GB | **OFF — on-demand only** |
| DEBUG | 50–500/sec | 5–50MB | Per-component config |
| INFO | 1–10/sec | 1–10MB | ON |
| WARN + ERROR | near-zero | <1MB | ON — never dropped |
| AUDIT | 1 per action | <5MB | ON — immutable |

**TRACE belongs in diagnostic sessions, not production config.**

## Diagnostic Sessions (On-Demand TRACE)

A diagnostic session enables trace quality without constant I/O cost:

1. Activate: lower level gate for a target component prefix to TRACE
2. Write TRACE entries to separate `diagnostic_entries` table — no main log pollution
3. Run for configurable duration (default 5 min, max 30 min)
4. Auto-expire: TRACE collection stops automatically at `expires_at`
5. Export: ZIP bundle containing SQLite subset + sanitized config + README

```sql
CREATE TABLE diagnostic_sessions (
  id          TEXT PRIMARY KEY,
  created_at  INTEGER NOT NULL,
  expires_at  INTEGER NOT NULL,
  component   TEXT,             -- namespace prefix to trace (null = all)
  level       TEXT NOT NULL DEFAULT 'trace',
  status      TEXT NOT NULL DEFAULT 'active'  -- active | expired | exported
) STRICT;
```

## SQLite Storage Design

```sql
PRAGMA journal_mode = WAL;
PRAGMA synchronous = NORMAL;   -- safe with WAL
-- Audit write connection: PRAGMA synchronous = FULL

CREATE TABLE log_entries (
  id           INTEGER PRIMARY KEY AUTOINCREMENT,
  ts_wall_ns   INTEGER NOT NULL,
  ts_mono_ns   INTEGER NOT NULL,
  level        TEXT    NOT NULL,
  component    TEXT    NOT NULL,
  session_id   TEXT,
  msg          TEXT    NOT NULL,
  fields_json  TEXT,
  source       TEXT    NOT NULL DEFAULT 'backend',
  scrubbed     INTEGER NOT NULL DEFAULT 0
) STRICT;

CREATE INDEX idx_log_ts    ON log_entries(ts_wall_ns DESC);
CREATE INDEX idx_log_comp  ON log_entries(component);
CREATE INDEX idx_log_sess  ON log_entries(session_id) WHERE session_id IS NOT NULL;

CREATE VIRTUAL TABLE log_fts USING fts5(
  msg, fields_json, content='log_entries', content_rowid='id');

CREATE TABLE audit_log (
  id          INTEGER PRIMARY KEY AUTOINCREMENT,
  ts_wall_ns  INTEGER NOT NULL,
  actor       TEXT NOT NULL,
  action      TEXT NOT NULL,
  resource    TEXT,
  outcome     TEXT NOT NULL,
  session_id  TEXT,
  prev_hash   TEXT NOT NULL,
  entry_hash  TEXT NOT NULL,
  fields_json TEXT
) STRICT;
```

## Retention Policies

| Table | Default | Range | Deletion |
|-------|---------|-------|----------|
| `log_entries` | 7 days | 1–90 days | Background DELETE + WAL checkpoint |
| `audit_log` | 365 days | 90–2555 days | Manual export required before deletion |
| `diagnostic_entries` | Session max 24h | Per-session | Cascade delete when session expires |

Never VACUUM during active operations — it acquires an exclusive lock. Use `PRAGMA wal_checkpoint(TRUNCATE)` instead.

## Audit Chain Verification

```sql
WITH chain_check AS (
  SELECT id, entry_hash, prev_hash,
         LAG(entry_hash) OVER (ORDER BY id) as expected_prev_hash
  FROM audit_log
)
SELECT id, 'CHAIN_BROKEN' as status
FROM chain_check WHERE id > 1 AND prev_hash != expected_prev_hash;
```

Run on: any audit log export, any compliance report, when the viewer displays audit entries.

## Log Viewer Architecture

| Persona | Primary Need | View Design |
|---------|-------------|-------------|
| Developer debugging | What happened in component X at time T? | Timeline + component filter + field expansion |
| End user reporting issue | "Why did it stop working?" | Plain-language error summary per session |
| Security reviewer | What did actor X do in session Y? | Audit trail filtered by actor + session |
| Compliance officer | What actions occurred between D1 and D2? | Audit export with hash chain verification |

Filter state maps directly to SQL:
```sql
-- Component prefix filter (hierarchical)
WHERE component = 'app.proxy' OR component LIKE 'app.proxy.%'

-- Combined query pattern
SELECT l.* FROM log_entries l
JOIN log_fts f ON f.rowid = l.id
WHERE (l.component = 'app.proxy' OR l.component LIKE 'app.proxy.%')
  AND l.level IN ('warn', 'error')
  AND l.ts_wall_ns BETWEEN :start AND :end
  AND log_fts MATCH :search_term
ORDER BY l.ts_wall_ns DESC LIMIT 500;
```

## OTLP Export Interface

```typescript
interface LogExporter {
  export(entries: LogEntry[]): Promise<ExportResult>;
  exportAudit(entries: AuditEntry[]): Promise<ExportResult>;
  flush(): Promise<void>;
  shutdown(): Promise<void>;
}
// Implementations: OTLPGrpcExporter, OTLPHttpExporter, ConsoleExporter, NoopExporter
// Application code references only LogExporter — never a concrete implementation
```

OTLP mapping:
- `LogEntry.level` → `LogRecord.SeverityNumber` (TRACE=1, DEBUG=5, INFO=9, WARN=13, ERROR=17)
- `LogEntry.component` → `LogRecord.Attributes["component"]`
- `LogEntry.fields` → `LogRecord.Attributes` (key-value map)
- `AuditEntry` → OTLP Span with `audit.*` attributes

## Anti-Patterns

- **Text-only log messages** — unparseable, unsearchable, not filterable by component
- **Embedding structured data in message string** — put it in `fields`, not `msg: "user=alice action=login"`
- **Always-on TRACE** — destroys I/O budget; use diagnostic sessions
- **Secret values in log fields** — scrubber is non-bypassable; direct secret logging is a bug, not a config
- **Different retention for audit and operational** — they have fundamentally different legal requirements; store separately
