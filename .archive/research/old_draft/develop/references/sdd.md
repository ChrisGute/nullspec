# Spec-Driven Development Reference

## The Core Model

Code is cattle. Specs are the source of truth.

**The Terraform Analogy:**

| Terraform | SDD Equivalent |
|-----------|---------------|
| HCL config files | `.spec.yaml` files — authoritative, human-authored, never generated |
| `terraform plan` | Spec compliance check — shows drift between spec and implementation |
| `terraform apply` | Code regeneration — destroys and recreates drifted modules |
| `terraform destroy` | Scheduled module deletion — clean slate, regenerate next cycle |
| Never manually edit managed resources | Never manually patch generated code |

Concrete test: delete `src/`, run one command, get fully-tested code. If you cannot, you have pet code.

## The Canonical .spec.yaml Format

```yaml
spec:
  id: "domain.module.ClassName"       # stable — never changes after creation
  version: "2.1.0"                    # semver — every change triggers regeneration
  namespace: "domain.module"          # hierarchical — drives ownership and scope
  owner: "team-name"
  description: |
    What this module does and its invariants in plain language.
    Must NEVER do X. Must ALWAYS guarantee Y.

interface:
  inputs:
    - name: paramName
      type: InterfaceName             # injectable interface — NEVER a concrete class
      required: true
  outputs:
    - name: resultName
      type: OutputType

dependencies:
  - spec: "domain.types.TypeName"     version: ">=1.0.0"
  - spec: "domain.contracts.IFace"    version: ">=2.0.0"

assertions:                           # THIS BLOCK DRIVES ALL TEST GENERATION
  - id: "MOD.GWT.happy-path-name"
    type: GIVEN_WHEN_THEN
    given: "precondition description"
    when: "action or method invoked"
    then: "observable outcome with exact criteria"

  - id: "MOD.NEVER.forbidden-condition"
    type: NEVER
    condition: "what must never happen under any input"
    severity: SECURITY_CRITICAL

  - id: "MOD.BND.edge-case-group"
    type: BOUNDARY
    cases:
      - "empty input → throws ValidationError with message X"
      - "null input → throws ValidationError before any I/O"
      - "max-length input → processes without truncation"

  - id: "MOD.ADV.attack-category"
    type: ADVERSARIAL
    cases:
      - "path traversal attempt → treated as literal, NotFoundError"
      - "null bytes in input → sanitized or rejected, no traversal"

security:
  - "Constraint that must hold for all inputs involving sensitive data"

performance:
  - "P99 latency for primaryMethod() < 5ms"

regeneration:
  trigger: "spec version change OR any dependency spec version change"
  policy: "DELETE implementation, regenerate from scratch"
  test_first: true
```

## The 7 Assertion Types

| Type | ID Marker | What It Tests | Generated Test Strategy |
|------|-----------|---------------|------------------------|
| `GIVEN_WHEN_THEN` | `.GWT.` | Normal behavior, error cases, state transitions | One test per triplet |
| `INVARIANT` | `.INV.` | Properties that must hold across ALL inputs | Property-based test with randomized inputs |
| `NEVER` | `.NEVER.` | Security constraints, forbidden outcomes | Adversarial tests actively attempt to trigger the condition |
| `BOUNDARY` | `.BND.` | Edge cases, empty, max, type coercion | Parameterized test covering every listed case |
| `ADVERSARIAL` | `.ADV.` | Injection, overflow, path traversal, auth bypass | One test per attack; verifies safe failure |
| `PERFORMANCE` | `.PERF.` | P50/P99 latency, throughput under load | Microbenchmark in a separate perf suite |
| `EVAL` | `.EVAL.` | Non-deterministic AI output quality | Run N times, assert on mean score — **nightly only** |

**NEVER assertions are the highest-value assertions.** Five NEVER assertions = five adversarial security test cases generated automatically before any code exists.

## Assertion ID Convention

Format: `[MODULE_ABBR].[TYPE].[semantic-slug]`

- `INJ.GWT.inject-header-when-secret-exists`
- `INJ.NEVER.secret-value-in-error-message`
- `AUTH.ADV.path-traversal-in-keyname`
- `DB.PERF.bulk-insert-under-50ms`

Rules:
- Type is always the second segment — queryable across the registry by type
- Semantic slug is kebab-case and self-documenting
- **Sequential integers (`INJ-001`) are PROHIBITED** — insertion-hostile
- New assertions always get new slugs; never renumber existing ones

## Spec Versioning — Computed, Not Assigned

| Change Type | Version Bump |
|-------------|-------------|
| Interface change, removed assertion, breaking dependency | **MAJOR** |
| New assertion, new output, new optional input | **MINOR** |
| Description update, clarification, no behavior change | **PATCH** |

Version numbers are derived from change type. There is no team decision or meeting where "this feels like a 2.0."

## Interface Specs vs. Implementation Specs

| | Interface Spec | Implementation Spec |
|-|---------------|---------------------|
| **Defines** | Contract between modules | Internal behavior of one module |
| **Breaking change** | Blast radius across all dependents | Only that module regenerates |
| **Change control** | Cross-team review required | Single team decides |
| **Location** | `product.core.*` or contracts namespace | Implementation namespace |

Interface specs are authored first. Implementation specs depend on them. Never reverse this.

## EVAL Assertion Format

```yaml
- id: "MODULE.EVAL.output-quality-metric"
  type: EVAL
  operation: "description of what operation produces the AI output"
  metrics:
    - metric: faithfulness
      threshold: 0.85
    - metric: hallucination
      threshold: 0.0
  runs: 3
  acceptable_variance: 0.05
  cadence: nightly   # EVAL assertions NEVER run pre-commit or on PR
```

## Repository Layout

```
repo/
├── specs/              # PRIMARY ARTIFACT — human-authored, version controlled
│   ├── core/           # shared types, error contracts (most conservative)
│   ├── [domain]/       # one directory per namespace domain
│   └── security/       # cross-cutting constraint specs
├── tests/              # GENERATED from specs — committed, never manually edited
├── src/                # GENERATED from specs — tagged @generated, replaceable
└── .specregistry/      # spec graph DB, version lock, compliance reports
```

Every generated file carries:
```
// @generated from spec: domain.module.ClassName@2.1.0
// DO NOT EDIT — changes will be destroyed on next regeneration
```

Any PR modifying a `@generated` file without a corresponding spec change is blocked at lint time.

## Code Deletion Intervals

| Interval | Trigger | Scope |
|----------|---------|-------|
| **Per-spec-change** | Any spec version bump | Affected module + transitive dependents |
| **Per-release** | Release tag | All modules |
| **Scheduled** | Weekly/monthly cron | All modules — proves regeneration still works |
| **On test failure** | Compliance test fails | Failing module |
| **On-demand** | Developer trigger | Any module or namespace |

## SDDSPEC Compliance Levels

| Level | Requirements |
|-------|-------------|
| **Level 1** | Valid frontmatter; assertion IDs follow naming convention; spec linter passes |
| **Level 2** | Level 1 + tests embed assertion IDs; 100% test failure on stubs; `@generated` headers on all generated files |
| **Level 3** | Level 2 + PR blocks on `@generated` edits without spec change; version lock as first CI gate; blast radius computed before MAJOR merge |

Target Level 2 from day one.

## Spec Registry Schema (SQLite)

```sql
CREATE TABLE specs (
  id                              TEXT PRIMARY KEY,
  version                         TEXT NOT NULL,
  namespace                       TEXT NOT NULL,
  owner                           TEXT NOT NULL,
  security_classification         TEXT,
  impl_generated_at_spec_version  TEXT,
  assertion_pass_rate             REAL,
  updated_at                      INTEGER NOT NULL
) STRICT;

CREATE TABLE spec_dependencies (
  spec_id              TEXT NOT NULL REFERENCES specs(id),
  dependency_id        TEXT NOT NULL REFERENCES specs(id),
  version_constraint   TEXT NOT NULL,
  depth                INTEGER
) STRICT;

CREATE TABLE assertions (
  spec_id         TEXT NOT NULL REFERENCES specs(id),
  assertion_id    TEXT NOT NULL UNIQUE,
  type            TEXT NOT NULL,
  severity        TEXT,
  cadence         TEXT DEFAULT 'commit'
) STRICT;
```

## Key Registry Queries

```sql
-- Blast radius: what regenerates if SpecX has a MAJOR change?
SELECT s.id, s.version, sd.depth
FROM spec_dependencies sd
JOIN specs s ON s.id = sd.dependent_spec_id
WHERE sd.transitive_dependency_id = 'domain.module.SpecX'
ORDER BY sd.depth ASC;

-- Stale implementations
SELECT id, spec_version, impl_generated_at_spec_version
FROM specs WHERE spec_version != impl_generated_at_spec_version;

-- All SECURITY_CRITICAL assertions
SELECT s.id, a.assertion_id FROM specs s
JOIN assertions a ON a.spec_id = s.id
WHERE a.severity = 'SECURITY_CRITICAL';

-- Specs with no NEVER assertions on sensitive data
SELECT s.id FROM specs s
WHERE s.security_classification IN ('CREDENTIAL_HANDLING', 'USER_DATA')
  AND NOT EXISTS (
    SELECT 1 FROM assertions a WHERE a.spec_id = s.id AND a.type = 'NEVER'
  );
```

## Anti-Patterns in Spec Writing

| Anti-Pattern | Problem | Fix |
|-------------|---------|-----|
| Writing specs after implementation | Tests prove code does what it does | Spec first, always |
| Vague `then` clauses ("returns a result") | Not testable | Exact criteria: type, value, error type |
| NEVER without SECURITY_CRITICAL on credential paths | Generates fewer adversarial tests | Always set `severity: SECURITY_CRITICAL` |
| Missing BOUNDARY for external inputs | Edge cases untested | Every external input has a BND assertion |
| Spec ID changed after creation | Breaks all downstream references | IDs are immutable; create a new spec |
| Specs in external docs (Confluence, Notion) | Not machine-parseable, no test generation | Specs live in the repo as `.spec.yaml` files |
