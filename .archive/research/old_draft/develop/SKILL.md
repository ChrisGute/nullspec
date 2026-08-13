---
name: develop
description: Activate for any software development work — starting a project, writing specs, building features, designing architecture, setting up tests, implementing security, or establishing logging. Enforces Spec-Driven Development (SDD): specs are the source of truth, tests derive from spec assertions, code is generated disposable output. Covers the full pipeline from product vision to continuous deployment including security, testing, logging, project management, and large-scale architecture.
metadata:
  version: "1.0"
---

# Software Development — Spec-Driven Framework

**Spec → Tests → Code. This order is non-negotiable.**

The spec is the source of truth. Code is a generated, disposable artifact — delete it and regenerate; never patch it. If you cannot delete `src/` and regenerate from specs and tests alone, there is still pet code in the project.

## Module Development Workflow

Use this checklist for every module, without exception:

- [ ] **① Spec** — Write `.spec.yaml` with typed assertion blocks. Read [references/sdd.md](references/sdd.md) for format.
- [ ] **② Lint** — Run spec linter. Zero errors. All dependency specs resolve.
- [ ] **③ Test Generation** — Generate tests from assertion IDs. Never read the implementation first.
- [ ] **④ Stub Verification** — Run tests against a stub. **Every test MUST fail.** A passing test on a stub is a false test — delete it and rewrite.
- [ ] **⑤ Implementation** — Generate code until all tests pass.
- [ ] **⑥ Coverage Audit** — Every assertion ID maps to at least one test. No orphaned tests.
- [ ] **⑦ Compliance** — 100% pass rate. Security gates clean. Version lock updated.

**Stage ④ is the trust anchor.** There is no time-pressure exception to it.

## Starting a New Project

Follow these steps in order. Do not begin implementation at any step before its prerequisites are complete.

1. **Write the product vision** — one sentence: *"A [product type] that [core capability] for [user type]."*
2. **Enumerate capabilities** — 3–7 behavioral domains. Label them C1, C2, C3…
3. **Scope versions** — which capabilities ship in v1.0? Cut capabilities between versions, never quality within one. Read [references/large-project.md](references/large-project.md) for the version scoping rules.
4. **Run the architect conversation** — produces the domain map, module list, interface contracts, and build order. Read [references/large-project.md](references/large-project.md) for the full conversation template.
5. **Author security constraint specs** — before any module that touches credentials or user data. Read [references/security.md](references/security.md).
6. **Author core type and interface specs** — the most conservative specs; everything depends on them.
7. **Author module specs** — in build order (dependencies before consumers). Read [references/sdd.md](references/sdd.md).
8. **Set up test infrastructure** — before generating any implementation. Read [references/testing.md](references/testing.md).
9. **Define logging architecture** — before writing the first log call. Read [references/logging.md](references/logging.md).
10. **Create the `scps/` Kanban structure** — all work tracked as SCPs from this point. Read [references/project-management.md](references/project-management.md).

## Non-Negotiable Rules

1. **No code without a spec.** Not a prototype. Not "just scaffolding." A PATCH spec takes two minutes.
2. **Tests come from spec assertions, not from reading the implementation.** Reading the implementation first compromises the test.
3. **Bugs are fixed in the spec, not the code.** Add an assertion, regenerate. Direct edits to generated code are destroyed on the next regeneration cycle.
4. **NEVER assertions are authored before any module that handles credentials or user data** — not added later.
5. **The spec is always ahead of the code.** If implementation deviates from spec, implementation is wrong.
6. **All work enters through Spec Change Proposals (SCPs).** No exceptions. PATCH SCPs take two minutes.
7. **Versions close on compliance, not on calendar.** A sprint that ships non-compliant modules injects permanent spec graph debt.

## Gotchas

- **Tests written after code are not real tests.** They prove the code does what it does — not what it should. Regenerate the tests from the spec assertions before checking their validity.
- **A NEVER assertion without `SECURITY_CRITICAL` severity generates fewer adversarial tests.** Always set `severity: SECURITY_CRITICAL` on credential-related NEVER assertions.
- **Sequential assertion IDs (`MOD-001`) are insertion-hostile.** Use semantic slugs (`MOD.GWT.happy-path-name`). New assertions get new slugs; never renumber.
- **The `core.*` namespace is the most dangerous blast radius.** A MAJOR change to a shared type regenerates every dependent module. Be extremely conservative with core specs.
- **EVAL assertions run nightly only.** Never pre-commit, never on PR. They are slow and non-deterministic by design.
- **`terraform destroy` is the mental model.** If you would not manually edit a Terraform-managed resource, do not manually edit a `@generated` file.
- **Version scoping always cuts scope between versions, never quality within a capability.** A half-implemented capability is worse than a missing one.

## Reference Guides — Load When Needed

| Topic | When to read |
|-------|-------------|
| [Spec-Driven Design](references/sdd.md) | Writing specs, assertion types, spec format, versioning, spec graph |
| [Testing Architecture](references/testing.md) | Test pyramid, seam pattern, mock tiers, CI/CD pipeline, stub verification |
| [Security Integration](references/security.md) | NEVER/ADV assertions, four-phase model, SAST tools, constraint inheritance |
| [Logging Architecture](references/logging.md) | Structured logging, 6+AUDIT levels, write pipeline, scrubbing, OTLP |
| [Project Management](references/project-management.md) | 12 Mandates, SCP workflow, filesystem Kanban, version scoping |
| [Large Project Architecture](references/large-project.md) | Architect conversation, domain maps, blast radius, regeneration ordering |
