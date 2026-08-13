# Large Project Architecture Reference

## The Five-Layer Vertical Stack

There are five layers between "I have an idea" and "tests passing in CI." Skipping layers — jumping from idea to architecture, or from goal to specs — produces work that must be redone. Each layer has a different output and answers a different question.

**You are always working at exactly one layer.** When a vision discussion slides into class structure, two layers are colliding.

| Layer | Output | Question Answered |
|-------|--------|------------------|
| **1 — Product Vision** | One sentence | What does this do and for whom? |
| **2 — Product Capabilities** | 3–7 labeled behavioral domains | What must the system be able to do? |
| **3 — Version Roadmap** | Version ↔ capability assignments | What ships in v1.0? What stays out? |
| **4 — Architect Conversation** | Domain map + interface contracts + build order | What are the modules and their seams? |
| **5 — Spec Pipeline** | `.spec.yaml` files with assertion blocks | What are the behavioral contracts? |

## Layer 1 — Product Vision

One sentence. Directional, not testable. The compass every subsequent decision is evaluated against.

Format: *"A [product type] that [core capability] for [user type]."*

If a feature does not serve this sentence, it does not ship.

## Layer 2 — Product Capabilities

3–7 high-level behavioral areas. Not features — domains of behavior. Each becomes one or more spec namespaces.

Label each: C1, C2, C3 … These labels persist through all planning layers.

Format: *"The system must be able to [capability]."*

## Layer 3 — Version Roadmap

Which capabilities ship in which version?

Rules:
- Each version delivers **standalone value** — users can use v1.0 without v1.1 existing
- **Cut capabilities between versions, never quality within a capability** — if it cannot be done right, it moves to the next version
- Never schedule a known half-implementation for release
- A new user type (new persona) always requires a new version and its own architect conversation

## Layer 4 — Architect Conversation

### What You Bring (Inputs)

- **Target version scope** — "We are scoping this conversation to v1.0 capabilities only"
- **Capability list** — the C1–Cn items in scope
- **Known constraints** — tech stack, performance targets, integration points, deployment model
- **Explicit non-goals** — what the architect must NOT design for in this version
- **Security surface** — what sensitive data does this system handle? What are the trust boundaries?
- **Scale targets** — approximate load, data volume, latency requirements

### What the Architect Returns (Outputs)

- **Domain namespace map** — `[product].[domain].*` — one directory per domain
- **Module list per domain** — each module with a one-line responsibility description
- **Interface spec stubs** — typed inputs/outputs at every seam between domains
- **Build order** — topological sort; dependencies spec-complete before consumers begin
- **Security domain assignments** — which modules inherit from cross-cutting security constraint specs

### What Does NOT Come From the Architect Conversation

- Implementation approaches (architect defines what, not how)
- Internal module structure (implementation specs are written later)
- v1.1 or v2.0 architecture decisions (out of scope by definition)

## Architect Conversation — Full Input Template

```markdown
# Architect Session: [ProductName] v[N.0]

## Scope Declaration
This session is scoped to v[N.0] capabilities ONLY.
OUT OF SCOPE (must not influence any architectural decision):
- [List v1.1 and v2.0 capabilities explicitly]

## Product Vision
[One sentence from Layer 1]

## Capabilities In Scope (v[N.0] only)
- C1: [capability]
- C2: [capability]

## Known Constraints
- Tech stack: [language, runtime, framework]
- Performance targets: [P99 < Xms, Y RPS, <ZMB memory]
- Integration points: [external APIs, protocols, databases]
- Deployment model: [single binary, microservices, serverless]

## Security Surface
- Sensitive data: [credentials, PII, regulated data]
- Trust boundaries: [what is trusted vs. untrusted]

## Scale Targets
- Concurrent users / sessions
- Data volume (storage, throughput)

## Explicit Non-Goals (this version)
- [Thing that will be in v1.1]
```

## Domain Map Design Principles

```
product.core.*          # shared types, error contracts — MOST conservative
product.[domain1].*     # one namespace per major behavioral area
product.[domain2].*
product.security.*      # cross-cutting constraint specs (applied to all credential-touching modules)
product.logging.*       # logging contracts and audit trail interfaces
```

Rules:
- A domain is a **regeneration scope** — regenerate `product.execution.*` without touching `product.api.*`
- A domain is an **ownership boundary** — one team per domain; cross-domain interface changes require cross-team review
- `core.*` is the most conservative — MAJOR change to a core type has the largest blast radius
- Security constraint specs live in `security.*` but are inherited by ALL modules that handle sensitive data

## Interface Spec vs. Implementation Spec

| | Interface Spec | Implementation Spec |
|-|---------------|---------------------|
| **Defines** | Contract between modules | Internal behavior of one module |
| **Consumers** | All dependent modules | AI generator for that module only |
| **Breaking change** | Blast radius across all dependents | Only that module regenerates |
| **Change control** | Cross-team review required | Single team decides |
| **Versioning** | Extremely conservative | Can iterate freely |
| **Location** | `product.core.*` or contracts namespace | Implementation namespace |

Interface specs are authored first. Never reverse this.

## Module Naming Convention

```
[product].[domain].[ModuleName]          # implementation specs
[product].[domain].[InterfaceName]       # interface specs
[product].security.[Name]Constraint      # security constraint specs
[product].core.[TypeName]               # shared types and error contracts
external.[ProtocolName]                  # external protocol proxies
```

Stable IDs never change after creation. Module renames require a MAJOR SCP.

## External Protocol Registration

External dependencies must have a proxy spec in the registry so blast radius analysis sees them:

```yaml
external_protocol:
  id: "external.ProtocolName"
  version: "2024-11-05"
  upstream_url: "https://spec.example.com/protocol/2024-11-05"
  owner: "platform-team"
  bump_policy: manual-only     # CI must reject automated version bumps
  change_risk: HIGH
```

Internal specs declare dependency on external protocols identically to internal specs. A protocol version change produces the correct blast radius because the proxy spec is in the graph.

## Build Order — Universal Template

The first modules to spec and implement are always:

1. **Core types** — shared data models, error types
2. **Interface specs** — the contracts at domain seams (everything depends on these)
3. **Security constraint specs** — NEVER assertions for all credential-handling patterns
4. **Logging interface** — structured log entry contract (all other modules emit logs)
5. **Domain modules** — in dependency order (bottom up through the domain graph)
6. **Cross-domain integration** — modules that orchestrate across domains
7. **UI / API surface** — the final layer

## Blast Radius Analysis — Pre-MAJOR-Change Checklist

Before committing to any MAJOR spec change:

- [ ] Query `spec_dependencies` for all transitive dependents
- [ ] For each dependent: will its interface change? (yes → MAJOR required for it too)
- [ ] For each dependent: does a different team own it? (yes → cross-team review required)
- [ ] Compute total regeneration cost: N modules × estimated regeneration time
- [ ] Identify any circular dependencies the change might introduce
- [ ] Confirm backward compatibility OR plan the deprecation migration
- [ ] If blast radius is large: can this be MINOR with an adapter layer instead?

## Regeneration Ordering (Large-Scale)

Process in topological tiers — all modules in a tier regenerate in parallel:

```
Tier 0: [product].core.*, [product].security.*     (no dependencies)
Tier 1: [product].logging.*, [product].config.*    (depend only on Tier 0)
Tier 2: [product].[domain1].*                      (depend on Tier 1 or below)
...
Final:  Integration modules, UI, API surface        (depend on everything else)
```

After each tier, run that tier's test suite before proceeding. A failing tier halts regeneration.

## Version Scoping — What Stays Out

The hardest question is not "what goes in v1.0?" — it is "what stays out?"

Decision framework:
1. List all capabilities (C1–Cn)
2. For each: "Can this be omitted from v1.0 and added in v1.1 without breaking v1.0 users?" → if yes, cut it
3. For remaining: "Can this be done completely right in v1.0?" → if no, move the entire capability to v1.1

A new user type (operator, admin, API consumer) is always a new version — new personas introduce fundamentally different behavioral requirements.

## Domain Map Patterns by Project Type

### Single-Process Application
```
app.core.*     types, errors, interfaces
app.config.*   configuration management
app.storage.*  persistence layer
app.domain.*   core business logic
app.api.*      HTTP/RPC handlers
app.ui.*       UI components (if applicable)
app.security.* cross-cutting security constraints
app.logging.*  logging contracts
```

### CLI Tool
```
tool.core.*      types, errors, shared utilities
tool.commands.*  command implementations (one module per command)
tool.config.*    configuration and environment
tool.output.*    output formatting (plain, JSON, table)
tool.security.*  security constraints
```

### Library / SDK
```
lib.core.*     public types and interfaces (this IS the interface spec)
lib.impl.*     implementation (depends on core interfaces)
lib.testing.*  test utilities for consumers
```

## Common Architectural Anti-Patterns

| Anti-Pattern | Symptom | Fix |
|-------------|---------|-----|
| God module | One module handles multiple unrelated responsibilities | Split at natural seam; each has one responsibility sentence |
| Circular dependency | Module A depends on B, B depends on A | Extract the shared concern into `core.*` interface spec |
| Premature cross-domain coupling | Domain A's implementation depends on Domain B's implementation | Create interface spec at the seam |
| Core namespace bloat | Everything in `core.*` "for convenience" | Core contains only types, error contracts, and interfaces — no logic |
| Architecture for future versions | "We'll need this for v2.0" influences v1.0 design | Architect session is scoped to one version; v2.0 gets its own session |
| Implementation-named interface | `PostgresUserRepository` as the interface spec | `UserRepository` is the interface; `PostgresUserRepository` is implementation |
