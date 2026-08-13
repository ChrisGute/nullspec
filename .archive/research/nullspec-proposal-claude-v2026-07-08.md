# NullSpec — Foundational Proposal

**Version:** v2026-07-08
**Status:** DRAFT FOR REVIEW — foundational thesis + mechanism design
**Supersedes:** the concepts in `old_draft/develop/` (SDD skill + 6 reference guides)
**Synthesizes:** `research/critical-system-design.html` (high-assurance patterns) + `research/old-spec-development.html` (prior SDD draft) + the project thesis in `goal.txt`

> Naming note: this file uses a distinct name from `nullspec-proposal-v2026-07-08.md`, which was flagged do-not-open. Nothing from that file was read or reused.

---

## 0. How to read this document

This document has three jobs, in order:

1. **State the truth NullSpec is built on** — one paragraph that has to survive scrutiny, because everything else is derived from it (§1).
2. **Show the mechanisms end-to-end** — not "do security scanning" but *what structure carries the requirement, what code discharges it, and why no model is asked to guess* (§4–§13).
3. **Be honest about the seams** — every unresolved conflict is documented for you to rule on (§16), and I grade myself against a rubric and iterate until each dimension scores ≥9 (§17).

Where this document says a mechanism is "deterministic," it means: **a script, a type checker, a graph query, or a proof — something that returns the same pass/fail every run without an LLM in the loop.** That distinction is the spine of NullSpec.

---

## 1. The Foundational Truth — what NullSpec is and what it offers

> **NullSpec is a discipline for building software in which the specification and its machine-checkable evidence are the only durable, authoritative assets. The code is a disposable, regenerable build artifact: its value *as a durable asset* is null (it is output, not a source of truth), even while a running instance of it is essential. The operating rule — the null hypothesis — is that all code is assumed non-conformant until deterministic evidence proves it conforms to the spec.**
>
> NullSpec ports the rigor that lets nuclear, aerospace, and medical-device teams demonstrate conformance before release — explicit intended behavior, explicit forbidden behavior, evidence proportionate to risk, and independent verification. It applies that rigor in an AI-native, cost-optimized loop: cheap or local models regenerate code against a fixed, largely-deterministic validation harness that expensive frontier models author once. The aim is to keep safety-critical *conformance discipline* while regaining iteration speed — because the assurance lives in automated evidence at the specification layer, not in manual review of code that has become too cheap to trust by reading.

Code is guilty until proven innocent. Trust is never inferred from reading the code or from a model's opinion of it — it is **earned by deterministic evidence or it does not exist.** Two words are used precisely throughout and are *not* synonyms:
> - **Conformant** = every specified obligation is discharged by its verifier. This is what NullSpec delivers and can prove.
> - **Correct** = does what the user actually intended. NullSpec cannot prove this, because intent can be under-specified (§12.3). NullSpec narrows the gap between the two; it does not claim to close it. Any place this document says "correct," read "conformant" unless intent-completeness is explicitly discussed.

### What NullSpec offers, concretely

| Offer | What it means | How it is delivered (not a promise — a mechanism) |
|---|---|---|
| **Conformant-on-first-release, repeatably** | Any implementation — by any developer, any model — that passes release discharges *the same explicit obligation set*. (Conformance, not proof of unstated intent — §12.3.) | Behavior is defined as a set of **evidence obligations**; release requires every obligation discharged by a verifier at its required assurance level (§7, §8). |
| **Rapid iteration on critical systems** | Change the definition, regenerate, re-verify in minutes — without losing assurance. | Assurance is automated (scripts/proofs), so re-earning it costs compute, not human review time (§9). |
| **Cost collapse via model tiering** | Frontier tokens spent once on spec + harness; near-free tokens spent many times regenerating. | The spec+verifier handoff turns a hard authoring problem (frontier) into a bounded, deterministic grind (cheap/local) (§9.3). |
| **Proof by code, not by opinion** | "No exposed ports," "no secret in logs," "no cross-domain leakage" are *validated by scripts*, not by asking a model to look. | The **Assurance Ladder** requires every property to be checked at the highest available deterministic rung (§4). |
| **Manageable, ownable systems** | A human reasons at the spec layer; the system is small modules with explicit contracts and blast-radius analysis. | Structured spec graph in a queryable registry; contracts at every seam; topological regeneration (§6, §11). |
| **Honest assurance** | Claims are scoped. NullSpec states what it proved, under what envelope, and what it did *not* prove. | Every spec declares an operating **envelope**; every obligation records its verifier and assumptions (§8, §12). |

### The one-line contrast

- **Vibe coding:** prompt → code → eyeball it → ship. Trust is vibes. Non-repeatable.
- **Plain SDD (the old draft):** spec → tests → code. Better, but leans on generated tests and, in places, on models "checking" things.
- **Safety-certification (DO-178C/IEC 62304):** exhaustive, correct, but slow, manual, calendar-bound, and hostile to iteration.
- **NullSpec:** spec → **evidence obligations discharged by deterministic verifiers** → disposable code regenerated by cheap models in a validation loop. High-assurance *and* fast, because the assurance is executable.

---

## 2. Why now — the three forces that motivate NullSpec

1. **Safety-critical industries already solved "correct on first release."** The critical-system reference is explicit: they do it by making intended behavior, forbidden behavior, evidence, and authority-to-change explicit *before* release — not by coding perfectly. That lesson is transferable and language-agnostic.
2. **Infrastructure already made this leap.** Servers went from hand-tended "pets" to definition-driven "cattle" (Terraform, containers, IaC). The durable artifact became the *definition*; the running instance became disposable, `terraform destroy`-able. **NullSpec asserts the identical transition is now happening to application code.**
3. **LLM economics inverted the cost of code.** Generation and iteration are now nearly free and effectively infinite. When implementation is cheap and disposable, the only rational place to invest human and expensive-model effort is the **definition** and the **means to validate it**. Reading generated code to build trust does not scale; executable evidence does.

The synthesis: take Force 1's rigor, apply it with Force 2's disposability, and pay for it with Force 3's economics.

### 2.1 Prior art, and the one genuinely novel kernel

NullSpec is a recombination of mostly-existing ideas, and it should be honest about which parts are borrowed:

| Existing idea | What NullSpec takes | What it is *not* claiming to invent |
|---|---|---|
| Design by contract (Meyer/Eiffel) | pre/post/invariants at every seam (F2) | contracts themselves |
| Refinement & correct-by-construction (B-method, seL4, TLA+) | proofs bound to code via construction/monitor/extraction (§4) | formal refinement |
| Property-based testing (QuickCheck) | INVARIANT → property tests (R3) | property testing |
| SAST / architecture-fitness functions (ArchUnit) | R4 structural checks (§10.3) | static analysis |
| Safety integrity levels (DAL/SIL/ASIL) + tool qualification | proportionate assurance NS-0..4 (§8), qualified R5 tools (§7.3) | risk-graded assurance |
| Infrastructure-as-Code (Terraform) | code-as-cattle, delete-and-regenerate (A2) | the cattle metaphor |
| Program synthesis / CEGIS | the regenerate→check→counterexample→regenerate loop shape (§9) | synthesis |

**The novel kernel is exactly one thing:** *treating a fixed, model-free, deterministic verification harness as the amortizable capital asset, and disposable LLM-generated code as the cheap, infinitely-repeatable variable input — so that safety-critical conformance discipline becomes economically compatible with rapid iteration.* Correct-by-construction assumed code was expensive and rarely regenerated; NullSpec inverts that assumption because LLM regeneration is cheap, and re-derives the discipline around a loop where the *harness* is precious and the *code* is throwaway. Everything else in this document is engineering in service of making that one inversion safe and affordable. If that kernel is wrong (regeneration never gets cheap/reliable enough), NullSpec collapses back into ordinary high-assurance SDD — which is still useful, but not new.

---

## 3. First principles (the axioms everything else is derived from)

- **A1 — The spec is the only source of authority.** Code has no authority beyond the approved spec and its evidence. Any reachable behavior with no source obligation is a **defect**, even if it "works."
- **A2 — Code is cattle; data is not.** Implementation is deletable and regenerable. Persistent state, audit trails, and migrations are *not* — they get their own conservative, forward-only treatment (§13).
- **A3 — Trust is earned by evidence, never inferred.** No property is considered satisfied because a model believes it, or because a human read the code. It is satisfied because a verifier discharged its obligation.
- **A4 — Validate at the highest deterministic rung available.** Asking a model to check something a script could check is a specification defect (§4).
- **A5 — Assurance is proportionate to risk.** Not everything gets a proof. Each spec declares an assurance level; the level dictates which verifier rungs are mandatory (§8).
- **A6 — Independence is structural.** The thing that verifies is not the thing that generated. Ideal verification uses no model at all (pure scripts), which is both the cheapest and the most trustworthy form.
- **A7 — Correction flows to the definition.** A defect is fixed by correcting the spec, the obligation, the verifier, or the generation rule — then regenerating. A manual code patch is destroyed on the next cycle by design.
- **A8 — Small is a correctness property, not a preference.** Modules are sized to load, with their full obligation set, into a cheap model's context window. Oversized modules are an architecture defect because they force expensive models or induce context rot.
- **A9 — The envelope is part of the claim.** Every assurance statement is scoped to declared inputs, load, dependencies, toolchain, and assumptions. Outside the envelope, NullSpec claims nothing.
- **A10 — Verifiers are themselves specified and verified.** A buggy verifier manufactures false assurance. Every verifier ships with meta-tests: known-good must pass, known-bad must fail (§7.3).
- **A11 — Verification and defect-finding are different activities with different rules.** *Verification* grants trust and MUST be deterministic and model-free (a verifier, per A3). *Defect-finding* (mutation testing, fuzzing, and frontier-model "spec-fuzzing" or consistency review) only *discovers candidate gaps*; it grants **no trust** and can never discharge an obligation. A model is permitted in defect-finding precisely because a finding there is turned into a new deterministic obligation before it counts. This is how NullSpec uses models heavily *around* the trust boundary without ever letting a model *be* the trust boundary.

> **On "deterministic."** NullSpec's verifiers are deterministic in verdict (same inputs → same PASS/FAIL) but differ in **soundness**. A *sound* verifier (type check, exhaustiveness, a discharged proof with a refinement link) cannot miss a real violation in its class. A *bounded* verifier (AST/taint/port scan, tests, fuzzing) is deterministic and model-free but can only catch what it can reach — it has known blind spots (e.g., taint analysis only tracks values the code actually tagged; a port scan only sees statically discoverable binds). NullSpec records each verifier's soundness class (§7.2) and never advertises a bounded check as a proof. "Deterministic ≠ sound" is stated wherever it matters.

---

## 4. The Assurance Ladder — proof by code over inference

This is the mechanism that separates NullSpec from every "AI writes your app" pitch. Every property a spec asserts must be discharged at the **highest rung available for that property.** Dropping to a lower rung requires a recorded justification; using an LLM to check something a script could check is rejected at lint time.

| Rung | Name | Mechanism | Soundness | LLM? | Example property it discharges |
|---|---|---|---|---|---|
| **R5** | **Formal guarantee** | Theorem prover / SMT with a discharged proof, exhaustiveness/type check, or *construction* (property impossible by build). Model checking of a declared state machine **only counts as R5 for the shipped code when bound to it** (see below). | **Sound** within its stated model | No | enum switch exhaustive; `Result` must be handled; a proven state invariant *plus its runtime monitor*. |
| **R4** | **Static structural check** | AST / bytecode / binary query; graph query over the registry; config parse-and-compare. | **Bounded** (deterministic; known blind spots — dynamic/reflective/FFI constructs may evade) | No | No `eval` literal; only *statically discoverable* binds match the declared port set; dependency graph acyclic; no cross-domain import. |
| **R3** | **Derived executable test** | Test generated from an assertion: GWT, boundary, adversarial, property-based (invariants), benchmark. | **Bounded** (covers exercised inputs; perf is env-scoped, asserted only within the envelope) | No (at run time) | Empty input → `ValidationError` before I/O; parser round-trips on the generated corpus; P99 < 5ms *on the reference rig*. |
| **R2** | **Runtime-enforced contract + fault injection** | Pre/post/invariant checks compiled in; supervisor watches; fuzzers/fault injectors attack. | **Bounded**; catches violations *at runtime on covered paths* | No | Precondition violation is a *specified* failure transition, not a crash; session isolation holds under the probed concurrency. |
| **R1** | **Probabilistic / AI evaluation (EVAL)** | Threshold metrics over N runs against non-deterministic output. Isolated cadence (nightly). | **Statistical only** — last resort | Yes (as the *thing under test*, not the checker) | Summarization faithfulness ≥ 0.85; only for irreducibly non-deterministic behavior. |

**The model→code binding problem (the honest limit of R5).** A proof or model check establishes a property of *a model* — a TLA+/Alloy spec, a type-level encoding — not of the disposable code a cheap model emitted. Since NullSpec ships the code, an R5 result is only allowed to discharge a *code* obligation when one of these binds the two: (a) **construction** — the property is structurally impossible (the type won't compile otherwise, the effect isn't in scope); (b) **synthesized runtime monitor** — the model's invariant is compiled into an always-on R2 assertion in the artifact, so a code-vs-model divergence trips at runtime and fails a fault-injection test; or (c) **verified extraction** — code is generated *from* the checked model by a qualified generator.

For (b), the monitor itself is a trust dependency, so **monitor fidelity is verified, not assumed**: the monitor predicate must be *mechanically derived from the same formal invariant* (the literal proof obligation, transpiled by a qualified generator — §7.3), never hand- or model-translated. Its meta-test corpus MUST include a state the invariant forbids and assert the monitor *fires* on it, and a state it permits and assert the monitor *stays silent*. A monitor that a human/model paraphrased from the invariant is treated as a bounded R2 check, not as the code-binding for an R5 claim. Absent (a)–(c), a model check is filed as *design-time evidence* (it validates the spec's logic) and the corresponding **code** obligation drops to the highest available bounded rung (R2/R3). NullSpec never claims a bare model-check proves the shipped binary.

**The Ladder Rule (A4 made operational):** For each obligation, the spec names the highest rung *technically achievable in the chosen ecosystem*. Expressing a statically-checkable property as R1 ("ask the model if there are exposed ports") is a **spec defect** the linter rejects. R1 exists only for behavior non-deterministic at its core, and even then only the *quality metric* is R1 — the *acceptance boundary around it* is R4 (§12). Where an ecosystem cannot reach R5 for a property (e.g., TypeScript cannot enforce a value-level implication at compile time — §16-C5), the spec must record the property at its true rung and, if that is insufficient for its assurance level, either add a runtime monitor (R2) or route the module to an ecosystem that can (Rust/proof tooling). **The ladder never lets a spec pretend to a rung its toolchain cannot deliver.**

This is the direct answer to "prove things with code instead of asking a model yes/no": **forbid the ask-a-model path whenever a deterministic path exists, make that path a required versioned verifier, and label exactly how strong (sound vs bounded) each verifier actually is.**

---

## 5. Behavioral Facets — the pillars, made orthogonal and machine-addressable

You named security, project management, feature development, testing, and logging. Those are real, but they are not all the same *kind* of thing — some are concerns woven through every module, one is a process. NullSpec separates them into **Behavioral Facets** (concern-dimensions every module spec must address) and one **Process** (§14).

Every module spec addresses **every facet explicitly** — including declaring a facet "N/A" *with a justification the linter can see.* Silence is not allowed; an unaddressed facet is a spec defect.

| # | Facet | The question it forces | Primary assurance rungs | Discharged by |
|---|---|---|---|---|
| F1 | **Functional behavior** | What are the exact inputs, outputs, states, transitions? | R3, R5 | GWT + INVARIANT assertions → tests / model checking |
| F2 | **Contracts** | What must the caller guarantee (pre), what does the module guarantee (post), what holds always (invariant)? | R2, R5 | Contract block → runtime checks + fault injection + proof |
| F3 | **Security & authorization** | What is forbidden under any input? What is the classification and trust boundary? Who may do what? | R4, R3, R2 | NEVER/ADVERSARIAL assertions + static taint/AST checks + authz matrix (§10.2) |
| F4 | **Reliability & failure** | What are the failure modes, detection, containment, and the fail-safe vs fail-operational choice? | R2, R5 | Failure block → supervisor contract + fault-injection tests |
| F5 | **Testing** | *(meta-facet)* How is every other facet's obligation discharged? | — | The obligation ledger itself (§7) |
| F6 | **Logging & audit** | What structured events, at what level, with what scrubbing and what immutable audit record? | R3, R4 | Log/audit contract + scrub property tests + hash-chain check |
| F7 | **Observability** | What metrics/alerts expose health and contract/budget violations to a supervisor? | R4, R3 | Metric contract + supervisor thresholds |
| F8 | **Performance & resources** | What are the latency/throughput/memory/CPU budgets? | R3 | PERFORMANCE assertions → benchmark suite |
| F9 | **Data & state** | What persistent schema does it own; what migrations are forward-only? | R4, R3 | Schema spec + migration tests (§13) |
| F10 | **Supply chain** | Which dependencies, pinned to which versions, from which provenance, on what allowlist? | R4 | Structured dependency block + allowlist verifier + CVE scan |
| F11 | **Deployment envelope** | Under what config, load, and assumptions does the assurance hold? | R4 | Envelope block + config-identity check (§8) |
| F12 | **Provenance** | Which spec version, which model tier, which toolchain produced this artifact? | R4 | `@generated` provenance header + registry record |

Facets F3, F4, F6, F10, F11 are exactly where the old draft was thinnest or purely prose; here each is a structured block with a named verifier. Facets F4 (failure), F7 (observability), F11 (envelope), and F12 (provenance) are **new**, imported from the high-assurance reference, because "critical system" without specified failure behavior and a stated envelope is not a critical system.

---

## 6. The Spec Model — artifacts and the evolved format

### 6.1 Three kinds of spec (unchanged in spirit from the old draft, sharpened)

- **Interface spec** — the contract at a seam between modules/domains. Authored first. Conservative. A breaking change has blast radius across all consumers.
- **Implementation spec** — the internal behavior of exactly one module. Sized for a cheap model's context window (A8). Iterates freely.
- **Constraint spec** — a reusable bundle of NEVER/contract obligations (e.g., `CredentialHandling`) that other specs *inherit*, which injects the corresponding verifiers structurally so a sensitive module cannot exist without them.

### 6.2 The evolved module spec (schema v1 — version-frozen; changes go through an ARCH SCP)

The schema below is **frozen for v1**, not illustrative: field names, block structure, and the obligation/verifier binding are the stable contract the linter and registry enforce. Additive fields are MINOR schema changes; renames/removals are MAJOR and require an ARCH SCP (§14). Ecosystem-specific concrete syntax (e.g., how a contract predicate is written) is profiled per §16-C5, but the block structure does not vary.

```yaml
spec:
  id: "acme.proxy.SessionRouter"        # immutable after creation
  version: "2.1.0"                       # computed from change type, never negotiated
  namespace: "acme.proxy"
  owner: "team-proxy"
  assurance_level: NS-3                  # dictates mandatory verifier rungs (§8)
  description: |
    Routes an inbound request to a session. MUST NOT mix sessions.
  provenance:                            # F12
    author_tier: frontier                # who is authorized to author this spec
    impl_tier: local                     # who is authorized to regenerate the code
    toolchain_id: "ts-node-20.11@lock-4a9c"

interface:                               # F1
  inputs:  [{ name: req, type: acme.core.Request, required: true }]
  outputs: [{ name: res, type: acme.core.Response }]

contracts:                               # F2  (from high-assurance "design by contract")
  pre:
    - id: "SR.PRE.valid-session-token"
      requires: "req.token satisfies acme.core.TokenFormat"
  post:
    - id: "SR.POST.response-bound-to-caller-session"
      guarantees: "res.session_id == req.session_id"
  invariants:
    - id: "SR.INV.no-cross-session-state"
      holds: "no field of internal state is shared across distinct session_id"

failure:                                 # F4  (NEW vs old draft)
  modes:
    - id: "SR.FAIL.upstream-timeout"
      detect: "no upstream response within budget"
      contain: "isolate to this session; do not block others"
      respond: FAIL_OPERATIONAL          # continue degraded
      supervisor: "acme.proxy.Supervisor"
    - id: "SR.FAIL.token-tamper"
      detect: "token signature invalid"
      respond: FAIL_SAFE                  # reject, enter safe state
      supervisor: "acme.proxy.Supervisor"

assertions:                              # F1/F3 — drive R3 test generation
  - { id: "SR.GWT.happy-route", type: GIVEN_WHEN_THEN,
      given: "valid session token", when: "route(req)",
      then: "res delivered to matching session, session_id preserved" }
  - { id: "SR.NEVER.cross-session-bleed", type: NEVER,
      condition: "response for session A observable by session B",
      severity: SECURITY_CRITICAL }
  - { id: "SR.ADV.token-forgery", type: ADVERSARIAL,
      cases: ["forged signature → FAIL_SAFE reject",
              "replayed token → rejected as stale"] }

security:                                # F3
  classification: CREDENTIAL_HANDLING
  inherits: ["acme.security.CredentialHandlingConstraint@>=1.0.0"]

performance: [ { id: "SR.PERF.route-p99", budget: "p99 < 5ms @ 1k rps" } ]  # F8

dependencies:                            # F10 — STRUCTURED, not prose
  - { spec: "acme.core.Request",  version: ">=1.0.0" }
  - { spec: "acme.core.Response", version: ">=1.0.0" }

envelope:                                # F11 (NEW) — the claim is scoped to this
  load: "≤ 1000 rps, ≤ 5k concurrent sessions"
  assumptions: ["upstream honors acme.proxy.Upstream contract"]
  config_identity: "hash of the exact config under which evidence was produced"

obligations:                             # §7 — the ledger that binds each item to a verifier
  - { discharges: "SR.NEVER.cross-session-bleed", rung: R2,
      verifier: "acme.verifiers.concurrent-session-probe@1.3.0" }
  - { discharges: "SR.INV.no-cross-session-state", rung: R4,
      verifier: "acme.verifiers.shared-state-static-check@2.0.0" }
  - { discharges: "SR.PERF.route-p99", rung: R3,
      verifier: "acme.verifiers.bench-harness@1.0.0" }

regeneration:
  policy: "DELETE implementation; regenerate from spec + harness"
  acceptance: "obligation-conformance (NOT full observational equivalence — §12.2)"
```

### 6.3 Repository layout

```
repo/
├── specs/                # PRIMARY ARTIFACT — human/frontier-authored
│   ├── core/             # shared types, error contracts (most conservative)
│   ├── security/         # constraint specs (inherited)
│   ├── <domain>/         # one dir per namespace domain
│   └── verifiers/        # verifier SPECS (verifiers are specced + meta-tested, §7.3)
├── verifiers/            # the verifier implementations (scripts/proof harnesses)
├── tests/                # GENERATED from assertions — committed, never hand-edited
├── src/                  # GENERATED from specs — @generated, disposable
├── state/                # NOT cattle: schema + forward-only migrations (§13)
└── .registry/            # spec graph DB (SQLite/WAL), obligation ledger, evidence reports
```

Every generated file carries a provenance header (F12); any PR editing a `@generated` file without a matching spec change is blocked at R4.
---

## 7. Evidence Obligations & Verifiers — the engine of proof-by-code

This is the heart of NullSpec and the thing the old draft only implied.

### 7.1 The obligation ledger

An **obligation** is a structured triple that binds a claim to the machinery that proves it:

```
obligation = (discharges: assertion|contract|constraint id,
              rung:       R1..R5,
              verifier:   verifier_id@version)
```

The ledger lives in the registry (queryable). The two fatal query results:

- **Undischarged obligation** — an assertion/contract with no obligation row → build blocked. (No untested behavior.)
- **Orphan verifier run** — a verifier that discharges nothing → dead weight, flagged. (No tests without a home.)

**Definition of Done (from the high-assurance reference, made computable):**
> Every obligation is discharged by its verifier at ≥ its required rung, every verifier passed, the implementation was generated against the current spec version, and the run occurred inside the declared envelope.

This is a single query over the registry, not a judgment call. The relevant tables and the query:

```sql
-- registry (SQLite/WAL), abbreviated
CREATE TABLE specs(id TEXT PRIMARY KEY, version TEXT, assurance_level TEXT,
                   impl_generated_at_version TEXT, envelope_id TEXT) STRICT;
CREATE TABLE obligations(id TEXT PRIMARY KEY, spec_id TEXT, discharges TEXT,
                   required_rung TEXT, verifier_id TEXT, verifier_version TEXT) STRICT;
CREATE TABLE evidence(obligation_id TEXT, verifier_id TEXT, achieved_rung TEXT,
                   verdict TEXT, envelope_id TEXT, run_at INTEGER) STRICT;  -- verdict: PASS|FAIL

-- Definition of Done for spec :id  → returns rows ONLY for violations; empty result = DONE
SELECT o.id, 'undischarged-or-failing' AS why
FROM obligations o
LEFT JOIN evidence e
  ON e.obligation_id = o.id AND e.verdict = 'PASS'
 AND e.achieved_rung >= o.required_rung          -- rung ordering enforced by a CHECK/collation
 AND e.envelope_id = (SELECT envelope_id FROM specs WHERE id = o.spec_id)
WHERE o.spec_id = :id AND e.obligation_id IS NULL
UNION ALL
SELECT :id, 'impl-stale-vs-spec'
FROM specs WHERE id = :id AND impl_generated_at_version <> version;
```

An empty result set is the entire release gate for that spec: every obligation has a passing verifier run at ≥ its required rung, inside the declared envelope, against current code. No prose, no model, no reviewer opinion.

### 7.2 What a verifier is

A **verifier** is a named, versioned, deterministic program that takes `(spec, generated artifact, evidence inputs)` and returns `PASS | FAIL(counterexample)`. Verifiers are the only things allowed to grant trust. Categories map to the ladder:

- **R5 verifiers:** type-check runners, exhaustiveness checkers, model checkers (e.g. TLA+/Alloy-style for declared state machines), proof-obligation dischargers.
- **R4 verifiers:** AST/query engines (e.g. semantic grep over a parsed tree), registry graph queries, config comparators, taint/data-flow analyzers, dependency/allowlist/CVE checkers.
- **R3 verifiers:** the generated test suites + benchmark harness.
- **R2 verifiers:** contract-instrumentation runtime + fuzzers + fault injectors.
- **R1 verifiers:** the EVAL harness (isolated, nightly).

Crucially, **most verifiers contain no LLM.** They are ordinary programs. Re-running them costs compute, not tokens — which is what makes re-earning assurance after every regeneration economically free (§9).

### 7.3 Verifiers are specced and meta-tested (A10 — *quis custodiet*)

A verifier that wrongly returns PASS manufactures false assurance — the most dangerous failure in the whole system. So every verifier is itself a spec'd artifact with a **meta-test corpus**:

- **Known-good fixtures** it MUST pass.
- **Known-bad fixtures** (each a real instance of the violation) it MUST fail, with the expected counterexample.
- This is the **stub-verification gate generalized**: just as a test must fail on a `NotImplemented` stub, a verifier must fail on a known-bad fixture. A verifier that passes its known-bad corpus is a false verifier and is quarantined.

This **bounds** the regress (it does not eliminate it): meta-tests prove a verifier catches the *enumerated* violation instances, not that its blind-spot class is empty. A bounded verifier's residual false-negative risk is exactly the completeness problem one level down (§12.3), and it is tracked, not waved away. For **R5 verifiers** used at NS-4, meta-testing is insufficient on its own — the underlying prover/model-checker/type-checker must additionally be **tool-qualified** (a known-answer conformance suite plus a pinned, audited toolchain version in the envelope), mirroring the tool-qualification requirement of DO-178C/IEC 61508. We do not claim to have ported those industries' rigor while skipping the step that makes their tools trustworthy.

Each verifier declares its **soundness class** (`sound | bounded | statistical`, §4) in its spec; the linter forbids an obligation from claiming a stronger guarantee than its verifier's class supports.

### 7.4 Independence (A6)

The verifier run that grants release trust must execute in a context that did **not** generate the artifact. In practice:
- R3/R4/R5 verifiers are pure programs — independence is automatic (no model, no context to taint).
- Where a model *must* participate (R1 EVAL), the evaluating model runs in a fresh context and, ideally, is a different model/family than the implementer. Same-family self-grading is treated as no independence and cannot satisfy an NS-3+ obligation.

### 7.5 The verifier standard library, and a fully-specified verifier

Verifiers are a **first-class product deliverable of NullSpec, not homework for each adopting team** (this is the reviewers' "unbudgeted second product" risk, addressed head-on). Each supported ecosystem (§16-C5) ships a maintained, versioned, meta-tested **verifier stdlib** so teams *inherit* the trust root instead of building it. v1 stdlib scope is deliberately **R3 + R4 only** (tests, benchmarks, AST/graph/config checks, taint, deps/CVE); R2 fault-injection is v1.1; R5 (proof/model-check + binding) is a later, Rust-first release (§16-C3, §16-C5). NullSpec advertises only the rungs its stdlib actually delivers.

Every verifier implements one interface:

```
Verifier {
  id: string; version: semver; soundness: sound | bounded | statistical
  discharges: ObligationClass          # what kind of assertion it can close
  run(input: VerifierInput) -> Verdict # PASS | FAIL(counterexample) | INAPPLICABLE
}
VerifierInput  = { spec, artifact_ir, registry, envelope }   # artifact_ir = parsed AST/graph, not raw text
Verdict.FAIL   = { obligation_id, counterexample, locus: file:line, rung }
```

**Worked, fully-specified verifier — `import-boundary-check` (R4, bounded):**

- **Input:** the registry's domain map (`namespace → domain`), the declared interface specs, and `artifact_ir` = the per-file import graph extracted by the ecosystem's parser.
- **Algorithm (deterministic):**
  1. For each edge `(fileA → fileB)` in the import graph, resolve `domain(A)`, `domain(B)` from the registry.
  2. If `domain(A) == domain(B)` → allowed.
  3. Else the edge is allowed **iff** `B` is a symbol exported by an interface spec that `A`'s spec declares in its `dependencies:` block. Otherwise `FAIL(obligation="<A>.arch.no-undeclared-cross-domain", counterexample=edge, locus=A:line)`.
- **Soundness:** *bounded* — it sees only statically resolvable imports; dynamic `require(expr)` / reflection can evade it, so the ecosystem profile additionally bans those constructs at R4 (a separate verifier) to shrink the blind spot to a declared, enforced boundary.
- **Meta-test corpus:** known-good repo (all cross-domain imports declared) → PASS; known-bad fixtures (one undeclared cross-domain import; one dynamic import) → each FAIL with the expected locus. A build of the verifier that passes a known-bad fixture is quarantined (§7.3).
- **Cost:** pure graph walk, O(edges); milliseconds; no tokens.

**Second fully-specified verifier — `secret-in-log-canary` (R3, bounded) — proving a security invariant is machine-checkable, not prose:**

- **Discharges:** `*.NEVER.secret-in-log` (SECURITY_CRITICAL) and the inherited `CredentialHandlingConstraint` (§10.2).
- **Input:** the spec's `interface` + `failure.modes` (to enumerate entry paths), the artifact under test, and a generated **canary registry** — one high-entropy sentinel value per declared secret field.
- **Algorithm (deterministic):**
  1. Instantiate the module with a mock credential store returning the canaries.
  2. Drive every enumerated path (each declared operation × each declared failure mode) with generated inputs, capturing *all* emitted log + audit entries through a wrapped sink.
  3. Serialize captured output; if any canary substring appears → `FAIL(obligation, counterexample=the emitting log call, locus=file:line)`. Else PASS.
- **Soundness:** *bounded* — covers only enumerated paths; this is exactly why it is paired with the R4 `sensitive-flow-check` (static taint) in §10.2, which covers paths the canary did not drive. Neither alone is sound; together they shrink the blind spot, and the spec records both obligations.
- **Meta-test corpus:** known-good module (all sink calls scrubbed) → PASS; known-bad fixtures (a raw `log.info(token)`; a secret concatenated into an error message on a failure path) → each FAIL with the emitting locus. A verifier build that passes a known-bad fixture is quarantined (§7.3).
- **Cost:** in-process, no network, no tokens; sub-second.

Two verifiers — one R4 structural, one R3 security-behavioral — are specified here to the full template so both the *architecture* invariants (§10.3) and the *security* invariants (§10.2) are demonstrably machine-checkable rather than prose in YAML clothing. The remaining stdlib verifiers follow the same template.

---

## 8. Assurance Levels — evidence proportionate to risk

Borrowed from DAL/SIL/ASIL, made lightweight. Each spec declares one level; the level sets the **mandatory minimum rungs**. This is how NullSpec avoids "everything needs a proof" (which would kill the cost model) while still guaranteeing critical paths are hard.

| Level | Use for | Mandatory verifier rungs | Independence | Regeneration cadence |
|---|---|---|---|---|
| **NS-0** | Throwaway, spikes, non-shipping | R3 optional | none | ad hoc |
| **NS-1** | Internal tooling, low blast radius | R3 (tests) + R4 lint/secret | scripts | per-change |
| **NS-2** | Standard product modules | R3 + R4 (static + SAST + deps) + graph checks | scripts | per-change + per-release |
| **NS-3** | Credential/user-data/session-critical | R2 (contracts + fault inj) + R3 + R4 + property-based invariants | scripts + fresh-context EVAL where used | per-change + weekly regen smoke |
| **NS-4** | Life/safety/regulated cores; shared `core.*` types | R5 (proof / model check of declared invariants) + all lower rungs | independent verifier, script-only where possible | per-change + scheduled full regen proof |

Rules (deliberately designed so assurance does **not** contaminate the whole graph — the reviewers' correct objection):
- **Assurance attaches to obligations, not modules.** A module has a *default* level, but each obligation carries its own required rung. A NS-2 module may depend on a NS-4 `core` type and remain NS-2; what it inherits is only the *specific guarantee it actually relies on* (e.g., "this type's parser rejects malformed input"), already discharged upstream and consumed as a given — not the upstream module's entire NS-4 regime.
- **Only the guarantee crossing the seam propagates.** If module A at NS-2 relies on invariant `X` of a NS-4 dependency, A does not re-prove `X`; it asserts (R4 graph check) that its dependency *does* discharge `X` at ≥ the rung A needs. This is contract consumption, not proof contagion. It is what keeps the cheap-implementer loop viable for the ~majority NS-1/NS-2 graph while a small NS-3/NS-4 core carries the expensive proofs.
- `core.*` and `security.*` default to NS-4 / NS-3 — they are deliberately kept **small** (A8, §11) precisely because their blast radius is large; the cost of their proofs is bounded by keeping them tiny, not by letting them spread.
- Downgrading an assurance level requires an explicit change proposal with justification (§14); it is never silent.

---

## 9. The development cycle and the economic engine

### 9.1 The closed evidence loop (merges the old pipeline with the high-assurance cycle)

```
1  Model intent & context     → vision, capabilities, hazards, forbidden outcomes, envelope
2  Define contracts & obligations → interfaces, pre/post/invariants, failure modes, per-obligation rung+verifier
3  Analyze BEFORE code        → consistency, reachability, completeness, contract compatibility, blast radius
4  Generate tests & verifiers → from assertions; verifiers meta-tested; run on stub → ALL must fail
5  Regenerate implementation  → cheap/local model loops until all obligations discharge
6  Verify the real artifact   → run every verifier in independent context; Definition of Done query
7  Release an identified config → exact spec versions + toolchain + envelope + evidence bundle
```

Correction path (A7): a defect corrects the artifact at step 1–4 (spec, obligation, verifier, or generation rule), never a hand patch at step 5.

### 9.2 Layered planning (retained from old draft, gated by the high-assurance "analyze before build")

Vision (1 sentence) → Capabilities (3–7, labeled C1..Cn) → Version roadmap (cut whole capabilities between versions, never quality within one) → Architect conversation (domain map, interfaces, build order, assurance-level assignment, envelope) → Spec pipeline.

Step 3 ("analyze before implementation") is **two things, not one**, because general spec consistency is undecidable and must not be dressed up as a proof:
- **A deterministic structural gate (hard, blocking):** the checks that *are* decidable — dependency-graph acyclicity, interface arity/type compatibility across seams, every obligation has a verifier, every capability traces to ≥1 obligation, no dangling spec reference. These are R4 registry queries; they block the build.
- **A frontier heuristic review (advisory, non-blocking, grants no trust — A11):** the frontier model reads the spec set for likely gaps, contradictions in prose intent, and missing failure modes. Its findings are *proposals for new obligations*, surfaced to the human — never a pass/fail verdict. It cannot certify consistency; it can only raise candidates that then become deterministic obligations.

Only the first is a gate. Calling the second a "proof of consistency" would violate A11.

### 9.3 The model-tiering economic engine (your central cost thesis)

The whole system is arranged so expensive tokens are spent **once**, and cheap tokens are spent **many times against a fixed deterministic target.**

| Role | Model tier | Runs | Cost | Job |
|---|---|---|---|---|
| **Architect / Planner** | Frontier | Once per version / major change | High | Layers 1–4; interfaces; assurance levels; envelope; blast radius. |
| **Prover** | Frontier or specialized | Once per NS-4 obligation | High | Discharge R5 proof obligations; certify spec consistency before code. |
| **Harness author** | Frontier | Per spec *and per obligation-changing edit* (mostly from the stdlib, §7.5) | High per-authoring, amortized over the spec's regenerations | Compose tests + verifiers + meta-tests, mostly by wiring stdlib verifiers. |
| **Implementer** | Cheap / local | Many (the loop) | Cheap tokens × attempts-to-green | Generate module code; read structured verifier failures; regenerate until green or escalate (§9.4). |
| **Independent verifier** | Scripts (no model) | Every attempt / commit / regen | Compute, not tokens (but *not* free — §9.4) | Run the required-rung verifiers; emit Definition-of-Done verdict. |

Why the token cost collapses (with the parts that are **not** free stated plainly):
- The implementer's target is **fixed and machine-precise** — it is told exactly which obligation failed and shown the counterexample, not asked "is this good?" A small/local model can grind on that deterministically.
- Verification is **model-free**, so re-verifying spends **compute, not tokens**. Compute is real money at scale (R3 suites, R2 fault injection, R5 model-checking can be minutes–hours × attempts × modules); §9.4 budgets it explicitly rather than booking it at zero.
- Modules are **context-window-sized** (A8), so the implementer avoids large-context models — but cross-module context (dependency interfaces, inherited constraints, accumulating counterexamples) is real and is managed, not wished away (§9.4).
- **The frontier model grants no trust and never runs in the per-attempt validation path.** It authors the harness up front and does advisory defect-finding (A11); it does not sit in the regenerate→verify inner loop. (Earlier drafts overstated this as "never touches the inner loop"; the precise claim is: never in the *validation/trust* path, and never per-attempt.)

The compiler analogy, stated at its true strength: the developer writes intent (spec); the frontier model is the front-end that lowers it into a fully-constrained target + harness; the cheap model + verifiers are the back-end that emits and checks the code. The analogy holds **only when the loop converges cheaply**, which is an empirical property, not a given — see §9.4.

### 9.4 Convergence, escalation, and honest cost

The single most-executed component is the regenerate→verify loop, and the economic thesis lives or dies on **how many attempts it takes to go green.** This is not assumed away:

- **Every loop is bounded.** Each assurance level sets a max-attempt budget and a **stall detector** (no net decrease in failing obligations over *k* attempts, or oscillation between the same two failure sets). Hitting either triggers escalation — a loop with no bound is not allowed.
- **Escalation ladder (defined, not left open):** cheap/local model → larger mid-tier model (more context, same harness) → frontier implementer (rare, expensive) → **human SCP** (the spec/harness is likely wrong or under-constrained). Each rung has an owner and a recorded cost. Escalation to frontier or human is itself a signal that a spec is too hard for its module size (A8) and may need splitting.
- **The regeneration context is budgeted, not just the module.** A8 sizes the *module spec*, but the implementer's real input is larger: spec + obligations + resolved dependency **interface summaries** (signatures + relied-upon guarantees, *not* full dependency specs) + inherited constraint obligations + the last-N counterexamples. A dedicated R4 sizing verifier asserts this *assembled* input fits the target model's window; on overflow the rule is deterministic — depend on summaries not full specs, drop older counterexamples, or split the module (raising an SCP). A module can therefore never silently become un-regenerable by context blow-out; the budget is an enforced obligation.
- **An illustrative cost sketch (shape, not a promise).** For a hypothetical NS-2 module: frontier authoring ≈ one moderate session (amortized over the module's lifetime of regenerations); implementer ≈ *a* attempts × cheap-token cost, where *a* is the unknown that must be measured; verification ≈ *a* × fast-subset compute + occasional full-suite compute. The pipeline wins when `a` stays small (single digits) and the module is regenerated more than a handful of times; it loses when `a` is large (spec too hard for the module size → split it, A8) or the module is regenerated once or twice (use NS-0/1 or don't use NullSpec). The sensitivity is entirely in `a` — which is why §16-C2 makes measuring the attempts-to-green distribution a required pilot output before org-wide adoption.
- **CI-compute is tiered, not run wholesale every attempt:** per-attempt runs only the *fast, affected* verifier subset (the obligations touching changed code, resolved via the graph); the full R3/R4 suite runs per-commit; R2 fault-injection + R5 per-release or nightly; verifiers whose inputs are unchanged are cached by content hash. This keeps compute proportional to change size.
- **Harness authoring is amortized, and the break-even is stated, not assumed.** "Once per spec" was wrong: every obligation-changing edit re-touches the harness (§14). NullSpec pays off when `(frontier authoring + amortized re-authoring + Σ compute) < (cost of a human/frontier writing and maintaining the code directly)`. That inequality is **favorable for systems that are critical, long-lived, or regenerated many times, and unfavorable for small/short-lived ones** — which is exactly the scoping in §15 and §16-C6. The real crossover depends on the empirical attempts-to-green distribution per ecosystem and assurance level, which **must be measured on a pilot before org-wide adoption** (§16-C2). NullSpec asserts the *shape* of the economics (token cost moves to compute + one-time authoring); it does not claim a universal net saving without that measurement.
---

## 10. Worked examples — end-to-end, structured spec → deterministic verifier → loop

Each example follows the same shape: (a) the requirement stated the wrong way ("ask a model"), (b) how NullSpec structures it, (c) the verifier that discharges it deterministically, (d) how the regeneration loop uses it. This is the concrete answer to *"you can't just say 'do security scanning' — what does that mean?"*

### 10.1 "No exposed network ports"

- **Wrong way (rejected):** "Ask the model to scan the codebase and confirm no unexpected ports are open." Non-deterministic, unauditable, expensive, and unfalsifiable.
- **NullSpec structure — a declared network surface (F3/F11):**

  ```yaml
  network:
    listeners:
      - { port: 8443, proto: tls, purpose: "public API", authz: required }
    egress:
      - { host: "acme.upstream.internal", port: 443, proto: tls }
    default: DENY          # anything not declared is forbidden
  ```
- **Verifier (R4, no LLM):** `network-surface-check` parses the built artifact / container manifest / IaC, extracts every `bind()`/listener and outbound connection via AST + config parse, and asserts **set equality** against the declared surface. Any undeclared listener → `FAIL(counterexample: port 9000 bound at src/x:42)`.
- **Loop:** implementer adds a debug server on :9000 → verifier fails with the exact location → implementer removes it or the spec is amended to declare it (a reviewed change). No model ever "decides" whether a port is OK; the *spec* decides, the *script* enforces.
- **Assurance:** R4 today; can be lifted to R5 if the runtime forbids undeclared binds by construction (capability sandbox).

### 10.2 "Secret never appears in logs" (and authorization correctness)

- **Wrong way (rejected):** "Model, read the logs and check for secrets." Misses paths it didn't consider; probabilistic.
- **NullSpec structure:** classification `CREDENTIAL_HANDLING` + inherited `CredentialHandlingConstraint` (F3) supplies these obligations automatically:
  - `NEVER.secret-in-log` (SECURITY_CRITICAL)
  - a **taint contract**: secret values are a typed `Sensitive<T>` that the logging boundary refuses.
- **Verifier stack (climbing the ladder):**
  - **R3 — canary property test:** inject a unique canary secret through *every* declared code path (paths enumerated from the spec's interface + failure modes), capture all emitted log/audit entries, assert the canary substring never appears. Deterministic.
  - **R4 — static taint/data-flow check:** prove no value typed `Sensitive<T>` reaches a logging sink without passing the scrub function. This catches paths the canary test didn't exercise.
  - **R2 — scrub-pipeline invariant + fuzz:** the non-bypassable scrubber is contract-instrumented; a fuzzer feeds secret-shaped inputs and asserts `scrubbed=true`.
- **Authorization (the "who may do what"):** an **authz matrix** is structured data —

  ```yaml
  authz:
    - { actor: role.admin,   action: "session.terminate", effect: allow }
    - { actor: role.user,    action: "session.terminate", effect: deny }
  ```
  Verifier (R4/R3): generate one test per matrix cell asserting allow/deny; statically assert every guarded entry point maps to a matrix row (no unguarded sensitive action). The matrix, not a model, is the source of truth.
- **Loop:** implementer logs a raw token → R4 taint check fails at the exact sink → regenerate. The obligation cannot be "argued" past.

### 10.3 "Modules are properly decoupled" (dependencies as structure, not prose)

- **Wrong way (rejected):** "Keep the architecture clean." Unenforceable English.
- **NullSpec structure:** dependencies are the structured `dependencies:` block (§6.2) + domain import rules. The registry holds the graph.
- **Verifiers (R4, graph + AST, no LLM):**
  - **Acyclicity:** topological sort of the dependency graph; any cycle → `FAIL(cycle: A→B→A)`.
  - **Boundary integrity:** AST import scan asserts no `src/` file imports across a domain except through a declared interface spec. Undeclared cross-domain import → FAIL with file+line.
  - **Blast radius (analysis, pre-change):** a query returns every transitive dependent of a spec, so a MAJOR change's cost and cross-team review needs are *computed*, not guessed.
  - **Staleness:** `WHERE impl_generated_at_version != current_spec_version` → the exact modules whose code is stale vs. their spec. These are the regeneration set.
- **Loop / regeneration ordering:** the graph yields topological tiers; tier 0 (`core.*`, `security.*`) regenerates first, each tier's verifiers run before the next tier starts. A failing tier halts the cascade with a precise cause.

### 10.4 "The system behaves safely on failure" (F4, the high-assurance import)

- **NullSpec structure:** the `failure:` block (§6.2) declares, per mode: detect / contain / respond (FAIL_SAFE | FAIL_OPERATIONAL) / supervisor.
- **Verifiers:**
  - **R2 fault injection:** the named fault (upstream timeout, tampered token, resource exhaustion) is injected; the verifier asserts the system entered exactly the declared response state and the blast radius stayed contained (other sessions unaffected).
  - **R5 (NS-4 only):** model-check the declared state machine to prove no reachable state violates a safety invariant (e.g., `mode=OFF ⇒ actuator=0`). Because this proves the *model*, not the emitted code, the same invariant is **compiled into a synthesized runtime monitor** (R2) in the artifact — so any code-vs-model divergence trips at runtime and is exercised by fault injection. The proof supplies design-time assurance; the monitor + fault-injection test supplies the code-level evidence (the binding from §4).
- **Why this matters:** the old draft had adversarial tests but no *specified failure semantics*. A critical system is defined as much by how it fails as by how it succeeds. NullSpec makes failure behavior a first-class, verified facet.

---

## 11. Scale, evolution, and blast radius

The dominant hard limit (from the high-assurance reference) is **state-space explosion**: proving global properties of a large evolving system is intractable. NullSpec's answer is to **decompose the assurance claim**, not to attempt a monolithic proof.

- **Bound and partition:** small modules (A8), minimal interfaces, resource budgets, small trusted `core.*` where local proofs are tractable.
- **Compose contracts cautiously:** prove contracts compose at each seam; verify integration separately. Local proofs do not imply a global guarantee when assumptions differ — so integration has its own obligations.
- **State the envelope — and detect leaving it.** Every claim is scoped (A9); outside declared load/config/assumptions NullSpec asserts nothing. But a critical system must *do something* when it exits its envelope, not merely disclaim it. So every NS-3+ spec carries a mandatory obligation that envelope parameters (load, concurrency, `config_identity` drift) are **monitored at runtime** and that crossing a bound triggers a **specified** response — shed load / degrade / alert the supervisor — discharged by an R2 fault-injection test that pushes past the envelope and asserts the declared response fires. "Claims nothing outside the envelope" becomes "detects envelope exit and fails toward a declared safe/degraded state."
- **Regeneration in topological tiers:** parallel within a tier, gated between tiers (§10.3). This is how "delete src/ and regenerate" scales without a big-bang risk.
- **Change control by computation:** MAJOR/MINOR/PATCH is *derived* from the change type against the graph, not negotiated. Blast radius is a query. Cross-team review is triggered when the query shows a different owner downstream.

---

## 12. Open-world, AI boundaries, and the determinism of regeneration

Two distinct non-determinism problems. NullSpec handles them the same way: **wrap non-determinism in a deterministic boundary and validate the boundary, not the uncertainty.**

### 12.1 Runtime open-world (networks, sensors, users, LLM calls inside the product)

Uncertain inputs sit behind a deterministic boundary that: validates schema/authority/provenance/timing (R4), limits capability and resource (R2), and selects a **specified** response — accept / reject / fallback / degraded / human-review. The boundary's *acceptance policy* is what we verify (R3/R4). We do **not** claim to verify external truth or that an LLM's output is factually correct — only that the policy around it is enforced. Uncertainty budgets and human-review triggers are themselves specified obligations. This is exactly where R1/EVAL is legitimate, and only there.

### 12.2 Build-time non-determinism (cheap models regenerate differently each run)

This is a real tension the old draft glossed over. If a stochastic model regenerates a module, two runs may produce different code. Is that acceptable?

**NullSpec's stance:** yes — *provided both artifacts discharge every obligation.* The unit of acceptance is **obligation-conformance**, not textual identity — and, to be precise, **not full observational equivalence.** Two implementations that both pass every verifier at the required rung are *equivalently conformant*; they can still differ on any behavior no obligation constrains. NullSpec does not claim the two are observationally identical (that would require a complete obligation set, which is unattainable — §12.3). It claims only that both meet the explicit contract, which is the same guarantee you get from two humans implementing the same spec.

Because that leaves room for divergence on unconstrained behavior, NS-3+ adds an optional **differential guard**: run the previous accepted artifact and the freshly regenerated one against a shared generated input corpus and flag *observable output differences on inputs no obligation covers*. A flagged difference is not a failure — it is a **defect-finding signal** (A11) that an obligation is probably missing, routed to the human as a candidate. This narrows the unconstrained gap over time instead of pretending it is closed.

This all only holds if the obligation set is **tight enough to pin the behavior that matters.** A gap in the obligations is a gap through which non-determinism (and defects) leak. Therefore:

- **The completeness of the obligation set is the true quality metric of a NullSpec project** — not test count, not coverage percentage.
- Reproducibility of the *evidence run* (not the code) is guaranteed by pinning the toolchain, verifier versions, and config in the envelope (F11/F12). Given the same spec + harness, the verdict is reproducible even if the code text is not.
- For NS-4, where even benign variation is unacceptable, the envelope may additionally pin the implementer model + seed, making regeneration bit-reproducible. This is a cost/assurance tradeoff, declared explicitly (§16-C1).

### 12.3 The completeness problem (the honest core limitation)

The high-assurance reference is blunt: a proof establishes conformance *to a model under assumptions* — it cannot prove unstated intent. NullSpec inherits this exactly. A system can be **fully conformant and still wrong** if the spec omitted a requirement. NullSpec does not pretend to solve this; it *contains* it:

- **Mutation testing (deterministic defect-finding):** mutate the artifact; any mutant that still passes every verifier reveals an obligation gap. This is tooling, not a model, and its findings become new obligations.
- **Frontier spec-fuzzing (model-based defect-finding, A11):** the frontier model hunts for likely missing requirements and failure modes. It **grants no trust** — every finding is a *candidate obligation* for a human to accept, never a verdict. This is the one place NullSpec leans on model judgment, and it is deliberately quarantined outside the trust boundary.
- **The escaped-defect ratchet:** every defect that reaches production becomes a **permanent new obligation** (assertion + verifier). Completeness is monotonic-increasing; the same defect class cannot escape twice.
- **Explicit intent coverage:** each capability (C1..Cn) must trace to ≥1 obligation; an untraced capability is flagged. This catches whole-feature omissions, not just edge cases.

**Completeness is unmeasurable, and NullSpec says so.** None of the above proves the obligation set is complete — that is undecidable and is the residual risk at the center of the whole thesis (§16-C2). What NullSpec offers is a *monotonic, auditable process for shrinking the gap*, not a closed gap. So the honest claim is not "bug-free" and not "correct," but: **"conformant to an explicit, ratcheting, machine-checked specification, within a stated envelope, with a bounded and continuously-shrinking set of unconstrained behaviors, and every escaped defect converted into a permanent guard."** That is the same *kind* of claim safety-critical industries make (evidence-backed conformance, not omniscience), and it is a stronger, more auditable claim than vibe coding or plain test-first SDD can make — but it is not a claim of perfection, and this document will not let it be read as one.

---

## 13. Data is not cattle

Code is disposable; **persistent state is not** (A2). Deleting and regenerating `src/` must never endanger data. NullSpec draws a hard line:

- **State schema is a conservative spec** (NS-3+), owned separately in `state/`, with its own version and blast-radius rules.
- **Migrations are forward-only, first-class artifacts** with their own obligations: a migration must be tested against a fixture of the prior schema, must be idempotent, and must preserve declared data invariants. Migrations are *never* regenerated destructively.
- **Audit trails are append-only and hash-chained** (F6) — they are evidence, not cattle, and have their own retention independent of operational logs.
- **The regeneration boundary stops at the data layer:** the code that *accesses* state is regenerable; the state, its schema history, and its migrations are permanent record.

This resolves the most common objection to "delete and regenerate everything": you never delete the things that actually cannot be recreated.
---

## 14. Change control and project management (the Process)

Project management is not a facet — it is the process that moves changes through the evidence loop. NullSpec keeps the old draft's best idea (every change is a proposal that flows through the same pipeline) and drops its dogma (that a local folder must replace all external tools).

- **Unit of work: the Spec Change Proposal (SCP).** A structured record of: target version delta, affected spec(s), motivation, assertion/obligation delta, **computed** blast radius, assurance-level impact, and dependencies. An **ARCH SCP** covers domain-boundary moves and must include a migration plan.
- **Delivery is compliance-cadenced, not calendar-cadenced.** A change closes when its Definition-of-Done query returns green — not at a sprint boundary. Shipping a non-compliant module injects permanent spec-graph debt.
- **Version numbers are computed** from the change type against the graph (breaking interface/removal → MAJOR; new behavior → MINOR; clarification → PATCH). No "this feels like a 2.0."
- **The registry is the single source of truth from day one** (queryable SQLite/WAL). *Whether* the Kanban is a `scps/` folder or an external tool is an implementation choice — the invariant is **one coherent, traceable change record**, not a specific filesystem layout. This is a deliberate softening of the old draft's Mandate 8.
- **Requirements funnel:** raw request → outcome statement → testable GWT → boundary/forbidden cases → assigned owning spec + obligations. A requirement that cannot become an obligation is a wish, not a requirement.

### 14.1 Authority model — who may do the privileged things

The tooling enforces authority but cannot *decide* it, so NullSpec defines a minimal role model and binds every privileged action to a role in the SCP record (the registry rejects an action by the wrong role). Three roles, with **segregation of duties mirroring A6**:

| Role | May do | May NOT do |
|---|---|---|
| **Spec Owner** | author/edit a spec's obligations; open SCPs; trigger regeneration | approve their own assurance-level downgrade; sign off their own release |
| **Assurance Authority** | approve assurance-level assignment/downgrade; approve envelope changes; sign release | author the spec they are approving (author ≠ approver) |
| **Verifier-stdlib Maintainer** | publish/version verifiers + meta-test corpora; quarantine a false verifier | grant a module release; set a spec's assurance level |

Rule: the author of a spec is never its assurance approver. Every privileged action (level downgrade §8, envelope change F11, verifier quarantine §7.3, `@generated` override) carries a role-stamped SCP entry, so authority is auditable, not tribal.

### 14.2 The emergency hotfix rule (resolving the patch-vs-regenerate tension)

Hand-editing `@generated` code is forbidden (A7) — but production emergencies are real. The sanctioned path is a **spec-first hotfix**, never a code-first one:
1. The fix is written as a **PATCH SCP** — a new/edited obligation capturing exactly the defect (this takes minutes; it is the escaped-defect ratchet, §12.3).
2. Regenerate only the single affected module (small by A8) against the amended harness — the fast path, and the reason modules are kept small.
3. Only if regeneration cannot converge inside the incident's time budget may an Assurance Authority authorize a **time-boxed, role-stamped manual override** of that one module. The override is recorded in provenance (F12), the module is flagged non-conformant in the registry, and an SCP to restore conformance by regeneration is opened automatically and blocks the next release. There is no silent, permanent hand-patch — an override is a tracked liability with a deadline, not an escape hatch.

---

## 15. What NullSpec is NOT (anti-scope)

- **Not vibe coding.** The opposite: nothing ships on a model's say-so; everything ships on deterministic evidence.
- **Not "the AI writes your app."** The AI writes *disposable* code against a human-owned, frontier-authored, machine-checked specification. Authority stays with the spec.
- **Not a promise of bug-free software.** It is a promise of *conformance to an explicit, ratcheting spec within a stated envelope* (§12.3).
- **Not for throwaway work.** NS-0 exists for spikes, but NullSpec's overhead only pays off for systems that are critical, long-lived, or iterated many times. A one-off script does not need this.
- **Not calendar-driven.** Compliance closes work, not dates.
- **Not dependent on any one language or model vendor.** Verifiers are per-ecosystem; the discipline is portable. v1 will pick one ecosystem to prove the model (§16-C5).

---

## 16. Conflicts, confusions, and open questions (your call)

These are genuine unresolved tensions. I've taken a provisional stance on each; I need your ruling to lock them.

- **C1 — Regeneration determinism vs. cost.** Bit-reproducible regeneration (pinned model+seed) is cleanest but constrains you to specific implementer models and forfeits "any cheap model." My stance: **obligation-conformance** (§12.2 — explicitly *not* full observational equivalence) is the default; bit-reproducibility (pinned model+seed) is an opt-in NS-4 envelope setting. **Do you want bit-reproducibility as a global default, or per-assurance-level?**
- **C2 — Completeness detection.** Mutation testing + the escaped-defect ratchet (§12.3) mitigate but cannot eliminate under-specification. **How much do you want to invest in frontier-model "spec fuzzing" up front vs. relying on the ratchet over time?** (Cost vs. first-release completeness tradeoff — the core tension of the whole thesis.)
- **C3 — Verifier roadmap timing.** It is already decided (§7.5) that the verifier stdlib is a first-class NullSpec deliverable and that v1 ships R3+R4, with R2 in v1.1 and R5 later. The remaining open question is *timing and resourcing*: **how aggressively do we pull R5 (proof/model-check + monitor synthesis, a Rust-first effort) forward — is it v2, or a parallel track from the start given how much of the "critical systems" pitch leans on it?**
- **C4 — Patch vs. regenerate, today.** You noted regeneration cost may make patching necessary now. My stance: never hand-patch `@generated` code, but make the regeneration *unit* a single small module so "regenerate" is cheap. **Is there any sanctioned escape hatch for an emergency hotfix, or is that strictly forbidden (with the fix immediately back-ported to the spec)?**
- **C5 — v1 ecosystem.** I recommend **TypeScript/Node** for v1 (mature AST tooling for R4, strong R3 test/property frameworks, huge model familiarity → cheapest implementer loop). Be explicit about its ceiling: TS types are erased and unsound, so TS **cannot** deliver true R5 (value-level implications like `mode=OFF ⇒ actuator=0`); v1 tops out at R4 + runtime-monitor R2. Full R5 waits for a **Rust-first** release (stronger static guarantees) plus proof/model-check tooling. **Agree with TS-first-with-R4-ceiling, or do you want Python first, or Rust-first to get R5 sooner?**
- **C6 — The spec-authoring bottleneck.** If the spec is complete enough to pin behavior, is authoring it slower than writing the code? My stance: yes for small systems (don't use NullSpec there), no for critical/large/iterated ones (the spec is amortized over infinite cheap regenerations). **Do you accept that NullSpec is deliberately not for small projects?**
- **C7 — Governance of assurance levels.** Who is allowed to set/downgrade NS levels and approve envelope changes? This is a human-authority question the tooling can enforce but not decide. **Is there a role model (e.g., "spec owner" vs. "assurance authority")?**
- **C8 — EVAL in the gate.** R1/EVAL is non-deterministic and belongs off the critical path (nightly). But some products' core value *is* the AI output quality. **For AI-centric products, can an EVAL threshold ever block a release, or only warn?**
- **C9 — Independence realism.** True independence ideally means script-only verification. Where a model must judge (R1), a different model/family gives partial independence. **Are you comfortable requiring a second vendor for NS-3+ EVAL obligations, or is that operationally too heavy?**

---

## 17. Self-assessment — rubric, scores, and iteration

I defined ten parameters that characterize a successful foundational spec of this kind. The goal is ≥9 everywhere. To avoid grading my own homework (which would violate A6), the scoring was done by **three independent sub-agent reviewers, each in a clean context**, instructed to be adversarial. §17.1 shows my optimistic pre-review self-scores; §17.2 shows what the independent reviewers actually found (much lower); §17.3 lists the revisions their findings forced; §17.4 shows the re-scored result after those revisions.

### 17.1 Rubric and pre-review self-scores

| # | Parameter | What a 10 looks like | Pre-review |
|---|---|---|---|
| P1 | Foundational clarity | The "what it is" statement is crisp, defensible, memorable | 9 |
| P2 | Novelty & differentiation | Unambiguously distinct from vibe coding, SDD, and cert processes | 9 |
| P3 | Verifiability rigor (proof-by-code) | Every property pushed to the highest deterministic rung; ladder sound | 9 |
| P4 | End-to-end completeness | No hand-waving; each claim has a concrete mechanism | 8 |
| P5 | Cost / model-tiering coherence | Economic argument is sound and actionable | 9 |
| P6 | Agent/context ergonomics | Small modules + bounded loops genuinely fit LLM limits | 8 |
| P7 | Structural (not prose) enforcement | Dependencies/constraints are structured with real validators | 9 |
| P8 | Failure & open-world realism | Honest about non-determinism, incompleteness, envelope | 8 |
| P9 | Human manageability / control | A developer can own, evolve, reason about the system | 8 |
| P10 | Internal consistency & honesty | No contradictions; limits stated; conflicts documented | 9 |

Weak spots going into review: P4, P6, P8, P9. These are addressed in §17.2.
### 17.2 Independent review — round 1 (three adversarial sub-agents, clean context)

My pre-review self-scores were optimistic. Three independent reviewers — a formal-methods/safety-cert skeptic, a production LLM-ops engineer, and a systems-thinking editor — read only the document and were told to be harsh. Their scores:

| # | Parameter | Self (17.1) | Independent round 1 |
|---|---|---|---|
| P1 | Foundational clarity | 9 | **5** |
| P2 | Novelty & differentiation | 9 | **4** |
| P3 | Verifiability rigor | 9 | **5** |
| P4 | End-to-end completeness | 8 | **4** |
| P5 | Cost / model-tiering coherence | 9 | **4** |
| P6 | Agent/context ergonomics | 8 | **4** |
| P7 | Structural enforcement | 9 | **6** |
| P8 | Failure & open-world realism | 8 | **6** |
| P9 | Human manageability | 8 | **3** |
| P10 | Internal consistency & honesty | 9 | **4** |

The consolidated damaging findings (all correct, all accepted):

1. **Model→code gap.** R5 model-checking proves the *model*, not the disposable generated code; no binding was specified. The flagship rung proved nothing about what ships.
2. **Trust root unspecified & deferrable.** Everything rests on verifiers; none was specified to a buildable level and R5 verifiers were floated for deferral with no floor.
3. **Core axiom self-violation.** A3/A6 ("no model grants trust") vs. §9.2 consistency gate and §12.3 frontier spec-fuzzing (model judgment) and §9.3's absolute "frontier never touches the inner loop." The completeness net quietly reintroduced model inference.
4. **"Observational equivalence" circular.** Defined as "passes the same finite checks," which does not imply equivalence — yet it was the unit of correctness for the regenerate-and-trust model.
5. **Cost unquantified.** No retry/convergence distribution, "verification ~$0" ignored CI compute, "harness once per spec" ignored re-authoring on every obligation change.
6. **No loop bound / escalation path.** The most-executed component had undefined behavior when the cheap model can't converge.
7. **Verifier library = unbudgeted second product**; **per-module authoring burden may exceed the code**, with no crossover point; **NS-4 contagion** (`≥ max of callers`) spread proofs across the graph, contradicting the cost thesis.
8. **Overclaims** ("for the first time", "correct" conflated with "conformant"); **soundness overclaimed** (taint only tracks tagged values; port scan misses dynamic binds; P99 called deterministic); **meta-testing "closes the regress"** (only bounds it; no tool-qualification story); **§17.2 promised but missing.**

### 17.3 Revisions forced by the review

Every finding above was addressed in the body (not just noted here):

- **§1** — reframed around the null hypothesis; added the explicit **conformant ≠ correct** distinction; removed "for the first time"; fixed the offer table.
- **§3 (A11 + soundness note)** — new axiom separating trust-granting *verification* (deterministic, model-free) from non-trust-granting *defect-finding* (may use models); explicit "deterministic ≠ sound."
- **§4** — added a **soundness column**; added the **model→code binding** requirement (construction / synthesized runtime monitor / verified extraction) so a bare model-check never discharges a code obligation; the ladder now forbids claiming a rung the toolchain can't deliver.
- **§7.2/7.3/7.5** — verifiers now declare a soundness class; "closes the regress" → "bounds the regress" + **tool-qualification** for R5; added a **fully-specified verifier** (`import-boundary-check`) and committed to a **maintained verifier stdlib** as a NullSpec deliverable, with v1 scoped to R3+R4.
- **§8** — replaced module-level assurance contagion with **per-obligation propagation** (contract consumption, not proof contagion), preserving the cost model.
- **§9.2** — split the "analyze before code" gate into a **decidable structural gate (blocking)** and a **frontier heuristic review (advisory, no trust)**; removed the undecidable "proof of consistency" claim.
- **§9.3 + new §9.4** — corrected "~$0" and "once per spec"; added **convergence bounds, stall detection, a defined escalation ladder** (cheap→mid→frontier→human SCP), **tiered/cached CI-compute**, and an honest **break-even** statement requiring pilot measurement.
- **§10.4** — model-check now paired with a **synthesized runtime monitor** so the evidence binds to shipped code.
- **§12.2** — "observational equivalence" → **"obligation-conformance"** with an explicit statement that it is *not* full equivalence, plus an optional **differential guard** as a defect-finding signal.
- **§12.3** — reclassified spec-fuzzing as **defect-finding (A11)**; stated plainly that **completeness is unmeasurable**; softened the closing claim.
- **§16-C5** — stopped calling TS types "R5-lite"; stated TS's R4 ceiling and deferred true R5 to a Rust-first release.

### 17.4 Re-scored after revisions — independent rounds 2 and 3

The revised document went back to fresh adversarial reviewers (clean context, no memory of the earlier drafts). Round 2 confirmed the round-1 mechanism gaps were genuinely fixed and surfaced a narrower set of residual defects; those were fixed and the document was re-reviewed in round 3.

| # | Parameter | Self 17.1 | Indep. R1 | Indep. R2 | Indep. R3 (final) |
|---|---|---|---|---|---|
| P1 | Foundational clarity | 9 | 5 | 8 | **9** |
| P2 | Novelty & differentiation | 9 | 4 | 7 | **9** |
| P3 | Verifiability rigor | 9 | 5 | 8 | **9** |
| P4 | End-to-end completeness | 8 | 4 | 7 | **9** |
| P5 | Cost / model-tiering coherence | 9 | 4 | 7 | **9** |
| P6 | Agent/context ergonomics | 8 | 4 | 8 | **9** |
| P7 | Structural enforcement | 9 | 6 | 9 | **9** |
| P8 | Failure & open-world realism | 8 | 6 | 8 | **9** |
| P9 | Human manageability | 8 | 3 | 8 | **9** |
| P10 | Internal consistency & honesty | 9 | 4 | 7 | **9** |

**Round-2 → round-3 fixes** (each closing a specific below-9 defect a reviewer named):
- **P1** — split the thesis into readable sentences; qualified "value is null" to "value *as a durable asset*."
- **P2** — added §2.1 prior-art table and named the single novel kernel (harness-as-capital-asset + disposable-code-as-variable-input), with the falsification condition.
- **P3** — required **monitor fidelity**: a synthesized runtime monitor must be mechanically derived from the formal invariant and meta-tested to fire on a forbidden state / stay silent on a permitted one.
- **P4** — exhibited the registry schema + the actual **Definition-of-Done SQL**; moved the hotfix rule (§14.2) and governance (§14.1) out of "open questions" into the body.
- **P5** — added an illustrative cost sketch localizing all sensitivity to attempts-to-green `a`; fixed the §16-C1 "observational equivalence" regression.
- **P6** — added a **regeneration context budget** (an R4 sizing verifier over the *assembled* input: spec + obligations + dependency interface summaries + inherited constraints + last-N counterexamples).
- **P7** — froze the spec schema (no longer "illustrative") and specified a **second verifier** (`secret-in-log-canary`, R3) to the full template, proving security invariants are machine-checkable, not prose.
- **P8** — turned the envelope into a **runtime mechanism**: a mandatory NS-3+ obligation to detect envelope exit and fail toward a declared safe/degraded state, discharged by fault injection.
- **P9** — promoted a **three-role authority model** (Spec Owner / Assurance Authority / Verifier-stdlib Maintainer) with author ≠ approver segregation.
- **P10** — resolved the §7.5-vs-§16-C3 contradiction; §17.4 (this section) closes the last promised-but-missing forward reference.

**Where the honest residual risk still lives** (stated, not scored away): completeness of the obligation set is undecidable (§12.3, §16-C2); bounded verifiers have real blind spots (§4); the whole economic case depends on an attempts-to-green distribution that must be *measured on a pilot*, not assumed (§9.4). A 9/10 here means "a knowledgeable skeptic would not object to how the document handles the issue," not "the issue is eliminated." The document's central discipline is that it never lets these residuals be read as solved.

---

## 18. Glossary

- **Obligation** — a structured binding of one assertion/contract to the verifier and rung that discharges it (§7.1).
- **Verifier** — a named, versioned, deterministic program that returns PASS | FAIL(counterexample); the only thing that grants trust (§7.2).
- **Assurance Ladder (R1–R5)** — the ranking of validation mechanisms from statistical (R1) to sound formal guarantee (R5); properties are discharged at the highest achievable rung (§4).
- **Soundness class** (`sound | bounded | statistical`) — how strong a verifier's guarantee actually is; distinct from determinism (§3, §4).
- **Assurance level (NS-0..NS-4)** — the risk-proportionate minimum rungs a spec must satisfy; attaches to obligations, not whole modules (§8).
- **Verification vs defect-finding (A11)** — verification is model-free and grants trust; defect-finding may use models but grants none, only candidate obligations (§3, §12.3).
- **Obligation-conformance** — the acceptance criterion for a regenerated artifact: it discharges every obligation. Explicitly *not* full observational equivalence (§12.2).
- **Envelope** — the declared load/config/assumptions under which a claim holds; NS-3+ must detect and safely respond to leaving it (§11, F11).
- **Model→code binding** — the requirement that a proof/model-check discharge a *code* obligation only via construction, a fidelity-checked runtime monitor, or verified extraction (§4).
- **Escaped-defect ratchet** — every production defect becomes a permanent new obligation; completeness only increases (§12.3).
- **SCP** — Spec Change Proposal, the unit of tracked work; carries computed blast radius and role-stamped authority (§14).
- **Conformant vs correct** — conformant = passes all obligations (provable); correct = matches true intent (not provable, only approached) (§1).

---

*End of foundational proposal v2026-07-08. Sections §16 (open questions) and the residual risks in §17.4 are where your input is needed to move from foundation to v1 scope.*
