# Project Management Reference

## The Method in One Sentence

Every unit of work is a Spec Change Proposal (SCP) Markdown file moving through a directory-based Kanban; versions are spec-graph-derived semver tags; requirements are distilled through a structured funnel into assertion-complete spec files before any code is ever generated — the entire system runs locally with no external tools.

## Why Traditional Methods Fail Here

- **Agile sprints** assume code is the output. In SDD, code is a build artifact — instantaneous. The bottleneck is behavioral definition, not implementation.
- **Story points** measure implementation effort. Implementation costs nothing in SDD.
- **Waterfall phases** assume sequential completion. SDD is cadenced by spec change cycles.

The replacement is **Spec-Cadenced Delivery (SCD)**: every release is cadenced by completing a full spec change cycle, not a calendar sprint.

## The 12 Mandates

1. **No code exists without a spec.** Not a prototype. Not "let me just try something." A PATCH spec takes two minutes.
2. **Tests are generated from assertion blocks — never written from implementations.**
3. **100% of tests must fail on a stub. No exceptions.** A passing test on a stub is a lie.
4. **Implementation is regenerated, never patched.** A direct code fix is destroyed on the next regeneration cycle.
5. **The architect conversation is scoped to one version and produces one locked output.** Domain membership changes require a formal ARCH SCP.
6. **Security constraints are authored before any module that depends on them.**
7. **Version numbers are derived from spec graph state — never assigned by decision.**
8. **The `scps/` directory is the complete project management system.** External PM tools create a second source of truth.
9. **The spec registry is a queryable database from day one.** A document collection goes stale; a database can be queried.
10. **Every work item enters through the SCP process. No exceptions.** PATCH SCPs take two minutes.
11. **Feature waves close on compliance, not on calendar.** Non-compliant modules shipped under time pressure inject permanent spec graph debt.
12. **The spec is always ahead of the code. Always.** If implementation deviates, implementation is wrong.

## The Spec Change Proposal (SCP) — Unit of Work

Every tracked item is an SCP Markdown file. Moving it between directories is a Kanban move.

```
scps/
├── 00-backlog/        # Proposed but not yet committed
├── 01-spec-review/    # Spec change being authored and reviewed
├── 02-test-gen/       # Tests being generated from assertions
├── 03-stub-verify/    # Tests running against stub (must all fail)
├── 04-code-gen/       # Implementation being generated
├── 05-sec-gate/       # Security gates running
├── 06-done/           # Closed — spec and implementation compliant
└── _templates/        # SCP template files
```

### SCP File Format

```markdown
---
scp_id: SCP-0042
type: MINOR          # PATCH | MINOR | MAJOR | ARCH
spec_id: domain.module.ModuleName
current_version: 1.2.0
target_version: 1.3.0
status: 00-backlog
created: 2026-03-15
author: team-name
---

# SCP-0042: [Short Title]

## Summary
[One paragraph describing the change]

## Motivation
[Why this change is needed]

## Spec Changes

### Assertions Added
- `MOD.GWT.new-behavior`: description

### Assertions Changed
- `MOD.GWT.existing-behavior`: what changed in the then-clause

### Assertions Removed
- None

## Blast Radius
Direct dependents: [list]
Transitive dependents: [list]
Required regenerations: N modules

## Security Impact
LOW | HIGH | CRITICAL — with justification

## Dependencies
None | [list blocking SCPs]
```

### ARCH SCP — For Domain Boundary Changes

Any change to the domain map requires an ARCH SCP:
```markdown
---
scp_id: SCP-ARCH-003
type: ARCH
---
## What Changes in the Domain Map
[Exact description: "Module X moves from domain.A to domain.B"]
## Full Blast Radius
[Every spec, test, config, and CI rule that references the old location]
## Migration Plan
[Step-by-step: create new → update dependents → deprecate old → remove old]
```

## Requirements Funnel — Raw Input to Spec Assertions

```
Stage 1: Raw Input
  "Users want to do X"
  → Eliminate: duplicates, contradictions, solutions masquerading as requirements

Stage 2: Outcome Statement
  "The system must enable [user type] to [achieve outcome] when [context]"
  → Eliminate: implementation assumptions, UI specifics

Stage 3: Testable Requirement (maps to GWT assertion)
  "When [precondition], if [user action], then [observable outcome with exact criteria]"

Stage 4: Boundary Identification (maps to BND, NEVER, ADV assertions)
  "What are the edge cases, error cases, and forbidden outcomes?"

Stage 5: Spec Assignment
  Which module owns this? Which spec does it belong to?
  → If no spec exists yet, create an SCP to author one
```

A requirement that cannot be expressed as a GWT triplet is a wish, not a requirement.

## The Spec Registry

SQLite with WAL mode from the first spec. Key queries:

```sql
-- Blast radius: what regenerates if SpecX changes?
SELECT s.id, s.version, sd.depth
FROM spec_dependencies sd
JOIN specs s ON s.id = sd.dependent_spec_id
WHERE sd.transitive_dependency_id = 'domain.module.SpecX'
ORDER BY sd.depth ASC;

-- Stale implementations
SELECT id, spec_version, impl_generated_at_spec_version
FROM specs WHERE spec_version != impl_generated_at_spec_version;

-- Namespace health dashboard
SELECT namespace, AVG(assertion_pass_rate) as health, COUNT(*) as spec_count
FROM specs GROUP BY namespace ORDER BY health ASC;

-- Specs with no NEVER assertions on sensitive data
SELECT s.id FROM specs s
WHERE s.security_classification IN ('CREDENTIAL_HANDLING', 'USER_DATA')
  AND NOT EXISTS (
    SELECT 1 FROM assertions a WHERE a.spec_id = s.id AND a.type = 'NEVER'
  );
```

## Development Lifecycle

```
Phase 1: Initialization (once per project or major version)
  → Product vision defined
  → Capabilities enumerated (C1–Cn)
  → Version roadmap created
  → Architect conversation completed → domain map locked
  → Spec registry initialized (SQLite WAL)
  → Security constraint specs authored
  → Core type and interface specs authored
  → scps/ Kanban structure created

Phase 2: Spec Authoring (per module, in build order)
  → SCP created in 00-backlog/
  → SCP moved to 01-spec-review/ when authoring begins
  → .spec.yaml written with all assertion types
  → Spec linter passes
  → SCP moved to 02-test-gen/

Phase 3: Test Generation
  → Tests generated from all assertion blocks
  → All tests compile
  → SCP moved to 03-stub-verify/

Phase 4: Stub Verification
  → Tests run against stub → 100% FAIL (any pass = false test, return to Phase 3)
  → SCP moved to 04-code-gen/

Phase 5: Implementation
  → Implementation generated until all tests pass
  → SCP moved to 05-sec-gate/

Phase 6: Security Gate
  → SAST scan passes
  → Dependency scan passes
  → Secret scan passes
  → SCP moved to 06-done/
  → Version lock updated in spec registry
```

## Version Scoping Decision Tree

```
Did any interface spec change in a breaking way?
  YES → MAJOR bump
  NO ↓

Did any spec add a new user-visible capability or new assertion?
  YES → MINOR bump
  NO ↓

Was any spec clarified or corrected without behavior change?
  YES → PATCH bump
  NO → No version change (linter rejects empty SCPs)
```

Version numbers are computed, not negotiated.

## SCD vs. Agile vs. Waterfall

| Dimension | Agile Sprints | Spec-Cadenced Delivery |
|-----------|---------------|----------------------|
| Unit of work | Story / ticket | Spec Change Proposal (SCP) |
| Delivery trigger | Sprint end (calendar) | Spec compliance (tests pass, security clean) |
| Change process | New story → next sprint | New SCP → pipeline cycle |
| Version determination | Team decision | Computed from spec graph change type |
| Documentation | Comments + wiki | Spec IS the documentation |

## Cadence Model

```
Pre-commit:  Spec version lock check, Layer 1 tests, lint, secret scan
Per-PR:      Layer 2–3 tests, SAST, dependency audit, version lock check
Weekly:      Layer 4 E2E, performance benchmarks, EVAL suite
Per-release: Full spec compliance audit, full regeneration smoke test
```

## Anti-Patterns to Reject

- **External PM tools** (Jira, Linear, GitHub Issues) — creates a second source of truth outside the repo
- **Version numbers by committee** — "this feels like a 2.0"
- **Sprints that close with non-compliant modules** — shipping spec debt
- **"Document later"** — the spec is the documentation; there is no later
- **TODO comments in generated code** — destroyed on next regeneration; belongs in an SCP
