# Security Integration Reference

## The Core Thesis

Security for AI-driven development has four phases that run locally with zero cloud dependency:

| Phase | When | What It Catches | Tools |
|-------|------|-----------------|-------|
| **1 — Spec** | Spec authoring | Forbidden outcomes, attack vectors, security invariants | NEVER + ADVERSARIAL assertions |
| **2 — Lint** | On save / pre-commit | ReDoS, prototype pollution, path traversal, hardcoded secrets | Security linter plugins |
| **3 — SAST** | Pre-commit / PR gate | Known vulnerability patterns, data-flow issues | Semgrep or Bearer CLI (local, no account) |
| **4 — Dependencies** | PR gate / nightly | CVEs in packages and transitive deps | npm audit, osv-scanner, or equivalent |

**The spec phase is primary.** A security policy document goes stale. A NEVER assertion generates an adversarial test that fails permanently when violated. You cannot accidentally ignore it.

## Phase 1 — NEVER Assertions (Primary Security Mechanism)

NEVER assertions with `SECURITY_CRITICAL` severity generate multiple adversarial test cases: benign input, crafted attack payload, and boundary-violating content.

```yaml
assertions:
  - id: "MOD.NEVER.secret-value-in-error"
    type: NEVER
    condition: "secret value appears in any thrown error message, stack trace, or cause chain"
    severity: SECURITY_CRITICAL

  - id: "MOD.NEVER.secret-value-in-log"
    type: NEVER
    condition: "secret value appears in any structured log output at any log level including TRACE"
    severity: SECURITY_CRITICAL
    notes: "Wrap ALL log calls. Exercise ALL code paths. Scan every emitted entry."

  - id: "MOD.NEVER.cross-session-data-bleed"
    type: NEVER
    condition: "concurrent operations with different session contexts expose data from another session"
    severity: SECURITY_CRITICAL
    notes: "Test with 100 concurrent calls across 5 different session keys"

  - id: "MOD.NEVER.crlf-injection"
    type: NEVER
    condition: "input containing CRLF chars produces multiple output headers or log lines"
    severity: SECURITY_CRITICAL
```

## Phase 1 — ADVERSARIAL Assertions (Specific Attack Vectors)

Each case is an attack. Each generated test attempts it and verifies safe failure.

```yaml
assertions:
  - id: "MOD.ADV.path-traversal"
    type: ADVERSARIAL
    cases:
      - "input = '../../../etc/passwd' → treated as literal, throws NotFoundError"
      - "input = 'key\0null-byte' → treated as literal, no null-byte traversal"
      - "input = '' (empty) → throws ValidationError before any I/O"
      - "input = '   ' (whitespace only) → throws ValidationError"

  - id: "MOD.ADV.injection-attempts"
    type: ADVERSARIAL
    cases:
      - "input contains CRLF → stored as-is, not interpreted as delimiters"
      - "input contains null bytes → sanitized or rejected, not passed downstream"
      - "input size exceeds max → rejected at boundary, ResourceLimitError"

  - id: "MOD.ADV.prototype-pollution"
    type: ADVERSARIAL
    cases:
      - "JSON input with __proto__ key → rejected or ignored, prototype chain unmodified"
      - "JSON input with constructor.prototype → rejected or ignored"
```

## Security Block in Specs

Every spec touching credentials, user data, or trust boundaries must carry an explicit `security:` block. A linter enforces this so it cannot be skipped.

```yaml
security:
  classification: CREDENTIAL_HANDLING   # PUBLIC | INTERNAL | USER_DATA | CREDENTIAL_HANDLING | REGULATED
  constraints:
    - inherits: "security.constraints.CredentialHandlingConstraint@>=1.0.0"
  invariants:
    - "Credential values MUST NOT appear in errors, logs, or any observable output"
    - "Concurrent calls with different session contexts MUST NOT mix credentials"
    - "All inputs from untrusted sources MUST be validated before use"
```

## Constraint Inheritance

A constraint spec contains NEVER assertions. When a module spec declares `inherits: "security.constraints.CredentialHandlingConstraint@>=1.0.0"`, the test generator produces a separate `ClassName.constraint.test.ts` file containing adversarial tests for all inherited NEVER assertions.

```yaml
# specs/security/CredentialHandlingConstraint.spec.yaml
spec:
  id: "security.constraints.CredentialHandlingConstraint"
  version: "1.0.0"
  namespace: "security.constraints"
  owner: "security-team"
assertions:
  - id: "CHC.NEVER.credential-in-error-message"
    type: NEVER
    condition: "credential value appears in any thrown error message, stack trace, or cause chain"
    severity: SECURITY_CRITICAL
  - id: "CHC.NEVER.credential-in-log-output"
    type: NEVER
    condition: "credential value appears in any log output at any level"
    severity: SECURITY_CRITICAL
  - id: "CHC.ADV.invalid-credential-key"
    type: ADVERSARIAL
    cases:
      - "key = '' → throws ValidationError before any store access"
      - "key = '../../../etc/passwd' → treated as literal key, NotFoundError"
      - "key = 'key\0null' → treated as literal key, no null-byte traversal"
```

Constraint inheritance makes it structurally impossible to generate a credential-handling module without security tests.

## Phase 2 — Lint-Time Security (JavaScript/TypeScript)

```json
{
  "plugins": ["security", "no-secrets"],
  "extends": ["plugin:security/recommended"],
  "rules": {
    "no-secrets/no-secrets": ["error", { "tolerance": 4.2 }],
    "security/detect-non-literal-regexp": "error",
    "security/detect-object-injection": "warn",
    "security/detect-non-literal-fs-filename": "error",
    "security/detect-child-process": "error",
    "security/detect-eval-with-expression": "error",
    "security/detect-possible-timing-attacks": "error"
  }
}
```

TypeScript strict settings with security impact:
```json
{
  "compilerOptions": {
    "strict": true,
    "noUncheckedIndexedAccess": true,
    "useUnknownInCatchVariables": true,
    "noImplicitReturns": true
  }
}
```

## Phase 3 — Local SAST Tools

**Semgrep** (primary — open-source, local-only, no account):
```bash
semgrep --config=auto --error src/
semgrep --config=p/typescript --config=p/nodejs --config=p/secrets src/
```

**Bearer CLI** (alternative — stronger data-flow tracking for credential propagation):
```bash
bearer scan . --scanner=secrets,sast --exit-code
```

Zero-noise strategy:
1. Triage findings on initial scan
2. Fix genuine issues
3. Add inline suppressions for confirmed false positives with explanatory comments
4. Establish zero-finding baseline
5. From then on: only new code can introduce new findings

## Phase 4 — Secret Detection and Dependency Scanning

**Gitleaks** — scans git history for secrets. Install as a pre-commit hook to prevent secrets entering history.
```bash
gitleaks detect --source . --verbose
gitleaks install   # installs pre-commit hook
```

**Dependency scanning:**
```bash
npm audit --audit-level=high    # JS/TS
cargo audit                      # Rust
pip-audit                        # Python
osv-scanner --recursive .        # language-agnostic, broader CVE database
```

Use `--audit-level=high` as the CI gate. `--audit-level=low` produces unfixable noise from transitive deps with no exploitable attack path.

## Threat Taxonomy — Assess Each Category

For each applicable category, author at minimum one NEVER and one ADVERSARIAL assertion before implementation begins.

| # | Category | Applies When | Minimum Assertions |
|---|---------|--------------|-------------------|
| 1 | Credential Exposure | System handles secrets/tokens/passwords | `NEVER: secret in log`, `NEVER: secret in error`, `ADV: credential key injection` |
| 2 | Header/Response Injection | System constructs HTTP headers from user input | `NEVER: CRLF in output`, `ADV: CRLF injection` |
| 3 | Session Isolation Failure | System manages concurrent sessions | `NEVER: cross-session bleed`, `ADV: concurrent session probe` |
| 4 | Sandbox Escape | System executes sandboxed code | `NEVER: access beyond declared permissions`, `ADV: escape via each vector` |
| 5 | Path Traversal | System uses user-supplied strings for file paths | `NEVER: access outside root`, `ADV: traversal in each input` |
| 6 | Prototype Pollution | System parses untrusted JSON | `NEVER: prototype chain modified`, `ADV: __proto__ and constructor.prototype` |
| 7 | ReDoS | System uses regex from user input | `NEVER: event loop blocked > 100ms`, `ADV: catastrophic backtracking` |
| 8 | Command Injection | System constructs shell commands from input | `NEVER: injected command executes`, `ADV: metacharacter injection` |
| 9 | SQL Injection | System constructs queries from input | `NEVER: query alters data outside scope`, `ADV: classic SQL patterns` |
| 10 | Supply Chain CVEs | System uses third-party packages | No assertions — use audit tools as CI gates |

## Security Classification System

```yaml
security:
  classification: PUBLIC | INTERNAL | USER_DATA | CREDENTIAL_HANDLING | REGULATED
```

Linter enforcement by classification:
- `CREDENTIAL_HANDLING` → MUST declare constraint inheritance AND have ≥1 NEVER assertion
- `USER_DATA` → MUST have an audit trail hook
- `REGULATED` → MUST declare which regulation and compliance requirement

## CI Pipeline Gates

```yaml
pre_commit:
  - gitleaks detect --source . --no-banner
  - lint --rules=security
  - specregistry check --security-blocks-required

pr_check:
  - semgrep --config=auto --error src/
  - npm audit --audit-level=high
  - specregistry check --constraint-tests-complete

nightly:
  - osv-scanner --recursive .
  - bearer scan . --scanner=sast --exit-code
```

## Security Anti-Patterns

| Anti-Pattern | Problem | Correct Approach |
|-------------|---------|-----------------|
| Security policy document | Goes stale; generates no tests | NEVER assertions in specs — permanently enforced |
| Security "phase" after development | Finds only visible patterns | NEVER assertions generate tests before code exists |
| Cloud SAST (Snyk, SonarCloud) | Uploads source code; high false-positive rate | Local SAST: Semgrep or Bearer CLI |
| Disabling scrubbing in development | "I need to see the actual values" | Use diagnostic sessions with explicit TRACE activation |
| String comparison for secrets | Timing attack leaks where strings differ | Use `crypto.timingSafeEqual()` or language equivalent |
| Catch-all handlers that re-throw with context | Stack traces include variable values | Structure errors: codes and keys only, never values |
