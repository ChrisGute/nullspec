# NullSpec: an assurance control plane for AI-built software

**Proposal version:** v2026-07-08  
**Status:** Initial research proposal; not yet a normative standard  
**Audience:** Software architects, assurance engineers, security teams, operators, product owners, and builders of AI-assisted development systems  
**Source basis:** [`critical-system-design.html`](critical-system-design.html), [`old-spec-development.html`](old-spec-development.html), and the historical material under [`../old_draft/develop/`](../old_draft/develop/)  

## Executive proposal

### What NullSpec does

> **NullSpec is a specification-and-evidence control plane for AI-assisted software. It turns intent, hazards, contracts, constraints, assumptions, and acceptance obligations into a versioned machine-readable graph; compiles bounded context packets for agents; routes work among models that meet explicit risk, data, and capability constraints; and deterministically recomputes whether an exact candidate conforms to a declared release-decision procedure. Code is replaceable. The system record and its assurance history are durable.**

NullSpec moves the primary software asset one level above source code. The durable product is a governed system record that says:

- what the system is for and where its boundary lies;
- which behavior is required, allowed, forbidden, or intentionally unspecified;
- which assumptions and operating conditions make each claim valid;
- how the system is partitioned and what every interface guarantees;
- which hazards, threats, failure modes, data obligations, and resource limits apply;
- what evidence must exist before a particular configuration may be released;
- which identifiable inputs, tools, dependencies, model service/profile, source, binaries, configuration, and evidence formed that release—and which external details were unavailable; and
- what operational signals would show that the deployed system has left its approved envelope.

Humans and AI systems may both propose changes to this record and may implement it. Neither prose, code, tests, nor a model's confidence can declare success alone. A release decision is computed from the applicable graph closure and then approved by the accountable authority required by the risk profile.

### What NullSpec offers

1. **A durable source of authority.** Intent, constraints, contracts, risks, and acceptance rules survive replacement of any implementation or model provider.
2. **Machine-checkable closure relative to declared scope.** Graph rules expose missing owners, orphaned claims, unmitigated hazards, stale evidence, unresolved declared dependencies, expired waivers, and unverified release obligations. Independent discovery adapters measure how much of the real system the declared graph may have missed.
3. **Evidence-backed release decisions.** Tests are one evidence type among formal analysis, static analysis, reviews, simulations, fault injection, benchmarks, supply-chain attestations, and runtime observations.
4. **A testable path to safer, faster change at the specification layer.** Typed declared dependencies permit impact analysis before work begins. The proposal must empirically demonstrate lower total change cost without reducing gate yield or increasing escaped risk.
5. **Cost-conscious AI orchestration.** Global reasoning and high-consequence ambiguity can use frontier models; bounded synthesis and repair loops can use smaller or local models when they have demonstrated fitness and executable acceptance oracles. Assurance eligibility is decided before cost optimization.
6. **Context engineered for agents.** Each agent receives a content-addressed packet closed under a versioned relation registry, supplemented by independent dependency-discovery coverage—not an indiscriminate repository dump or an unaudited chat summary.
7. **Implementation plurality.** Generated, maintained, handwritten, formally verified, third-party, and emergency-patched code can coexist under explicit policies. Authority comes from traceable conformance, not from how code was produced.
8. **An auditable staged release record.** Every admitted artifact is bound across the assurance target, evidence manifest, gate decision, approvals, and release envelope by digest and provenance, making represented drift and staleness mechanically visible while preserving unknowns.

### What NullSpec does not claim

NullSpec does **not** guarantee a bug-free first release, complete human intent, universal safety, or certification merely because its pipeline passed. Critical-system disciplines establish justified confidence and accepted residual risk; they do not make open-world software infallible. A proof applies to a stated property, model, assumptions, toolchain, and refinement link. A test demonstrates behavior for its exercised domain. A scan detects only the classes its analyzer models. A runtime monitor observes only what it can sense.

This distinction is foundational:

> **Given the same canonical catalog, candidate, policy, evidence manifest, trust snapshot, and evaluation instant, a conforming NullSpec evaluator should recompute the same decision and reasons. That establishes conformance to the declared decision procedure—not the truth, safety, or completeness of the system claims recorded within it.**

The system must therefore preserve uncertainty, counterevidence, assumptions, deviations, residual risk, and human accountability instead of converting them into an unjustified green check.

### Status, normative convention, and claim ledger

This document is a **research proposal**, not the NullSpec standard. Lower-case “must,” “should,” and “may” describe proposed design requirements; they are not yet RFC-style conformance keywords. A future normative specification will:

- use uppercase **MUST**, **MUST NOT**, **SHOULD**, and **MAY** with defined meanings;
- label every section as normative or informative;
- define conformance points for authoring tools, canonicalizers, evaluators, evidence producers, packet compilers, and release/deployment services; and
- ship executable schemas, registries, reference semantics, and positive/adversarial fixtures.

This proposal separates five kinds of statement:

| Statement class | Example | How it is evaluated |
|---|---|---|
| **Kernel property** | Same canonical inputs and evaluator versions produce the same result. | Differential conformance tests and deterministic reference semantics. |
| **Bounded structural property** | A packet is closed under the selected catalog, relation registry, applicability facts, and policy bundle. | Deterministic closure plus an explicit list of assumptions, exclusions, and unknowns. |
| **Evidence-supported claim** | The release satisfies an authorization or safety property. | Assurance argument, applicable evidence bundle, counterevidence, assumptions, and accountable decision; never graph shape alone. |
| **Governance judgment** | Residual risk is acceptable for a stated use and time. | Authenticated decision by a competent authority within delegated scope. |
| **Empirical product hypothesis** | NullSpec reduces total cost or makes regeneration practical. | Measured pilots against a baseline, including authoring, review, verification, infrastructure, delay, and incident cost. |

“Complete,” when retained below, always means **closed under an identified catalog, registry, fact snapshot, and decision procedure**. It never means complete human intent or complete knowledge of an open world.

## 1. Why this is a different development model

### 1.1 The shift: implementation is no longer the only scarce artifact

Traditional software delivery concentrates durable knowledge in source code and in the people who understand it. Requirements, tickets, diagrams, tests, and runbooks often become incomplete secondary descriptions. That model becomes fragile when probabilistic agents can create large amounts of plausible code faster than people can inspect it.

NullSpec inverts the authority relationship:

```text
governed intent + contracts + constraints + evidence obligations
                             ↓
                  untrusted synthesis process
          (human, generator, frontier model, local model)
                             ↓
                   candidate implementation
                             ↓
       deterministic checks + independent judgment where required
                             ↓
              identified and approved release envelope
```

The AI is analogous to a compiler only in the limited sense that it lowers a higher-level description into implementation. Unlike a conventional compiler, an AI synthesizer is probabilistic, may misunderstand the input, and does not transfer correctness from input to output. It is therefore an **untrusted synthesis backend**. Its output receives no authority until verified.

This is not vibe coding. Vibe coding accepts a plausible artifact and discovers its specification after the fact. NullSpec requires the applicable claims, negative behavior, evidence methods, and release policy to exist before implementation is admitted, while still allowing iterative discovery to improve the specification.

### 1.2 The useful meaning of “code is disposable”

NullSpec adopts a precise, limited meaning:

- Code is **disposable as the source of authority**: a compliant replacement may supersede it.
- Code is **not disposable as a release record**: released source and binaries must be retained, identified, and auditable.
- Persistent data, migrations, configuration, audit evidence, incident history, approvals, and regulatory records are not disposable.
- Regeneration creates a new assurance target. Old evidence is reusable only when its validity dependencies are demonstrably unchanged.
- A handwritten or patched component is acceptable when its provenance, policy, and evidence satisfy the applicable profile.

NullSpec uses a clean-reconstruction exercise to measure this property, not an absolute rule that all source must be periodically destroyed.

### 1.3 Three different kinds of repeatability

The historical draft treated regeneration as though it were one property. NullSpec separates three:

| Property | Meaning | Required control |
|---|---|---|
| **Synthesis repeatability** | Re-running a specification may produce a different implementation that still satisfies the same observable contracts. | Stable system record, bounded synthesis inputs, acceptance obligations, and behavioral equivalence checks. |
| **Build reproducibility** | Building the same retained source and build inputs produces byte-identical or explicitly equivalent artifacts. | Hermetic/pinned build environment, stable inputs and ordering, controlled timestamps/randomness, and comparison protocol. |
| **Assurance reproducibility** | An independent evaluator can recompute the same release-gate result from the same identified inputs while every policy-required payload remains retained. | Canonical graph, deterministic policy engine, immutable evidence metadata/payload-retention policy, pinned validator versions, and explicit approval rules. |

The [Reproducible Builds project](https://reproducible-builds.org/docs/plans/) emphasizes stable source, a defined build environment, and an independent comparison protocol. NullSpec applies the same discipline to the broader specification-to-release decision, while acknowledging that a hosted model may not remain available or deterministic enough to reproduce old source. Retaining the exact accepted source and binary is therefore mandatory even when synthesis is regenerable.

The proposed **Null Reconstruction Test** sets a declared generated/managed implementation zone to null in a clean environment, compiles fresh task packets from a frozen catalog, synthesizes a replacement using permitted external inputs, and requires the replacement to satisfy the same applicable obligation set. The report names the tested scope, unavailable provider/model inputs, manual interventions, different source/binaries, total cost, and evidence recreated. Passing demonstrates bounded replacement capability—not that all software or state can be recreated.

### 1.4 Why small modules help—and when they do not

Agent context limits make cohesive, independently verifiable work units valuable. Research has shown that models may use long contexts unevenly, including degraded retrieval when relevant information sits in the middle of a long prompt ([Liu et al., “Lost in the Middle”](https://arxiv.org/abs/2307.03172)). Smaller task surfaces can reduce noise and make executable feedback cheaper.

Minimum size is not the objective. Excessive fragmentation increases interface count, composition risk, latency, duplicated context, and global state space. A good NullSpec unit is:

- cohesive around one responsibility and state owner;
- connected through a narrow, explicit contract;
- independently testable or analyzable;
- small enough for its registered applicable context plus required discovery evidence to fit a qualified model;
- large enough that its invariants do not depend on hidden cross-unit coordination; and
- a meaningful regeneration and evidence-invalidation boundary.

## 2. Normative model and terminology

### 2.1 Five artifact classes

NullSpec prevents “source of truth” conflicts by assigning every artifact an authority class:

| Class | Examples | Authority rule |
|---|---|---|
| **Normative** | Needs, requirements, hazards, contracts, policies, risk decisions, release profiles | May define required behavior or governance. Changes require declared authority and review. |
| **Derived** | Resolved policy sets, context packets, generated tests, generated source, graph indexes, documentation | Reproducibly produced from identified inputs. Never silently overrides normative input. |
| **Evidence** | Test reports, proofs, scans, reviews, benchmark results, attestations | Supports a specific obligation for specific subject digests and conditions. Does not become a requirement merely by existing. |
| **Observed** | Telemetry, incidents, runtime inventory, assumption-monitor results | Describes the world as observed. May trigger change or invalidate an assurance claim. |
| **External** | Standards, third-party APIs, packages, tools, model services, regulations | Must be identified, pinned where possible, owned, monitored for change, and wrapped by local assumptions/contracts. |

Author-friendly YAML, JSON, Markdown rationale, formal models, and source code may coexist. The normative machine representation is a canonical intermediate representation (IR); a generated SQLite database or search index is only a rebuildable projection of that IR.

### 2.2 Requirements validation versus implementation verification

- **Validation** asks whether the declared system and acceptance model solve the stakeholders' real problem within the intended environment.
- **Verification** asks whether an identified artifact satisfies declared requirements and design constraints.

NullSpec requires both. Perfect implementation of an incomplete or dangerous requirement is not success. AI may help surface ambiguity and counterexamples, but accountable stakeholders validate intent and accept residual risk.

### 2.3 Claim, obligation, evidence, and assurance case

- A **claim** is a proposition about the system, process, or artifact.
- A **verification obligation** states how, where, under what assumptions, and with what rigor a claim must be evaluated.
- **Evidence** is an identified result offered in support of an obligation.
- An **assurance case** is a reasoned, auditable argument connecting claims, assumptions, defeaters, and evidence.

A **requirement** prescribes behavior or a constraint; a **claim** asserts something about satisfaction, adequacy, risk, or an artifact. A requirement can induce several claims, but a claim does not silently become a stakeholder requirement. An **acceptance criterion** is a predicate used by an obligation. A **control** changes risk or enforces policy and therefore needs both implementation allocation and effectiveness claims. A **policy/profile** selects reusable rule and obligation templates; it is not itself evidence.

This follows established assurance terminology: NIST describes assurance as justified confidence relative to claims and an assurance case as an auditable argument with evidence and assumptions ([NIST SP 800-160](https://www.nist.gov/publications/engineering-trustworthy-secure-systems)). OMG [SACM 2.3](https://www.omg.org/spec/SACM/) demonstrates that assurance arguments themselves can have a machine-readable model.

### 2.4 Fault, error, failure, hazard, and loss

NullSpec keeps these separate:

- a **fault** is a cause or defect;
- an **error** is an incorrect internal state;
- a **failure** is externally observed deviation from required service;
- a **hazard** is a system state or condition that can contribute to harm;
- a **loss** is the unacceptable outcome to people, mission, property, environment, information, or organization.

Security, safety, privacy, reliability, availability, and resilience interact but are not interchangeable. Their artifacts may share graph mechanics while retaining domain-specific semantics.

### 2.5 Kernel glossary

| Term | Proposed precise meaning |
|---|---|
| **Applicability** | Result of a total, versioned predicate evaluated for one catalog member against a frozen candidate, environment, policy bundle, and fact snapshot. The canonical enum is `APPLICABLE`, `NOT_APPLICABLE`, `UNKNOWN`, or `ERROR`; the latter two block admission. The expression engine's four truth values map `TRUE → APPLICABLE` and `FALSE → NOT_APPLICABLE`. |
| **Catalog snapshot** | Immutable mapping from every in-scope **catalog-governed source** semantic ID to an exact node/edge revision plus lifecycle and authority-policy state. Evidence/decision/runtime instances live in later witnessed stores, not this selection map. It supplies the universe over which stage eligibility and applicability are evaluated. |
| **Closure root** | Exact system, artifact, configuration, deployment, and policy references from which a particular closure is computed. Different closure roles use registered edge directions. |
| **Exact identity** | Content digest plus schema/canonicalization domain and, where bytes are unavailable, an explicitly weaker external-service identity with recorded limitations. |
| **Evidence sufficiency** | Boolean/result expression declared by an obligation: required methods, cardinality/quorum, diversity, independence, freshness, and counterevidence policy. An `EvidenceBundle` is the immutable obligation-local grouping/evaluation of records; the `EvidenceManifest` is the release-wide ordered set of all plans, records, invalidations, reuse admissions, defeaters, and bundle results at a witnessed cutoff. |
| **Admissible evidence** | Evidence whose complete validity fingerprint matches the assurance target and whose result is not stale, superseded, revoked, or contradicted under the obligation's aggregation policy. Authentication establishes origin, not truth. |
| **Counterevidence/defeater** | Applicable evidence or argument that weakens, contradicts, or makes support inconclusive. It is mandatory input to the gate until superseded or dispositioned by authorized policy. |
| **Authority** | Principal whose authenticated role, competence, delegation, separation-of-duty status, and scope permit a specified decision under the frozen authority policy. |
| **Independence** | Separation computed from actor, organization, model/provider, prompt/oracle, dataset, tool, infrastructure, funding/conflict, and controlling-principal lineage—not a self-declared label. |
| **Assurance target** | Digest of canonical `FTT`: stage-filtered catalog projection plus applicability ledger, roots, resolved artifacts/configuration, facts, profile/policy/registry and evaluator/canonicalizer versions, and target-freeze event. The full planning catalog is not hashed directly. |
| **Historical admission** | Decision that the target satisfied the declared procedure at a sealed evaluation instant and trust snapshot. It never changes retroactively. |
| **Current eligibility** | Present decision about new deployment or continued operation using current revocation, expiry, vulnerability, incident, and runtime-observation facts. It can become unknown, suspended, or revoked. |
| **Residual risk acceptance** | Accountable decision to tolerate a characterized remaining risk for a defined target, use, population, environment, and time. It does not make a failed technical claim true. |

For security vocabulary: an **asset** is something of value; a **threat** is a potential cause of an unwanted incident; a **vulnerability** is a weakness that can be exploited or triggered; an **attack path** is a sequence of conditions/actions connecting a threat to an impact; **control effectiveness** is the evidenced degree to which a control changes likelihood, exposure, consequence, or detectability. Domain overlays may refine these definitions but must namespace incompatible semantics.

## 3. The NullSpec architecture

NullSpec is composed of five planes connected by one typed system graph.

### 3.1 Intent and control plane

This is the normative system record: boundaries, needs, requirements, hazards, contracts, policies, approval authority, assurance profiles, and change decisions. It answers **what must be true and who may decide**.

### 3.2 Synthesis plane

This creates candidate artifacts. It includes context selection, task decomposition, model routing, code generators, AI agents, human implementers, and repair loops. It answers **how a candidate may be produced**, but it does not approve the result.

### 3.3 Evidence plane

This evaluates obligations through formal tools, static analyzers, tests, simulations, reviews, fault injection, benchmarks, and supply-chain checks. It stores authenticated, append-only results bound to exact subject and environment digests; the profile defines whether runner attestation, organizational signature, independent witness, or stronger custody is required. It answers **what supports or defeats each claim**.

### 3.4 Release and governance plane

This computes the assurance target and evidence manifest, evaluates exception and gate stages, captures approvals, seals the release envelope, and records the exact delivered configuration. It answers **whether this configuration may be released, by whose authority, and why**.

### 3.5 Runtime assurance plane

This monitors assumptions, resource limits, controls, failure transitions, security posture, deployment drift, and service objectives. It connects incidents and counterexamples back to the graph. It answers **whether the deployed system still appears to be inside the envelope for which assurance was claimed**.

## 4. The canonical system graph

### 4.1 The graph is the product kernel

Let the system record be a directed, typed, attributed multigraph:

```text
G = (V, E)

V = versioned artifacts and evidence records
E = typed relationships with explicit semantics
```

Files are authoring containers; node and edge revisions are the semantic units. Identity is staged to avoid mutable state and hash cycles:

```text
SemanticId       := stable namespace + local identifier
AuthoringOrdinal := branch-local review/display aid; excluded from IR identity
AuthoringRef     := SemanticId + optional AuthoringOrdinal/range
CompiledRef      := SemanticId + canonical payload digest

NodeRevision     := {semantic_id, kind, schema, payload, normative_metadata}
EdgeRevision     := {semantic_id, edge_type, from: CompiledRef,
                     to: CompiledRef, applicability, facets, normative_metadata}

CatalogSnapshot  := immutable map of SemanticId → CompiledRef
                    + lifecycle selections + parent snapshot
                    + authority-policy digest + revocations/tombstones
```

`NodeRevision` and `EdgeRevision` payloads are immutable. Authoring ordinals, source spans, comments, signatures, and mutable lifecycle labels are excluded from their canonical hashed projection; a golden fixture defines the projection field by field. Draft, approved, deprecated, and revoked are catalog/decision states applied to an exact payload digest. A signed `CatalogTransition` selects revisions and records approval. Branching uses independent snapshots; concurrent display-ordinal collisions are resolved before publication; rollback creates a new forward transition and never erases history. Aliases and tombstones are explicit records. Compiled and release references never mean “latest.”

`G` is the full linked record, but `CatalogSnapshot` selects only catalog-governed source revisions; evidence, decision, and runtime instances enter `G` through separate witnessed stage checkpoints. A unified physical database must preserve this logical boundary. An assurance target hashes a stage-specific `AssuranceCatalogProjection`, not every node in `G` or the literal planning catalog. That projection includes applicable normative, design, production, policy, fact-definition, artifact, and obligation revisions plus separately frozen candidate fact snapshots. It explicitly excludes `AttemptPlan`, `Evidence`, `EvidenceAttestationEnvelope`, `EvidenceBundle`, `EvidenceInvalidation`, `ReuseAdmission`, instantiated assurance-case arguments, candidate-instance exception/risk/defeater decisions, `TechnicalAssessment`, `ExceptionDispositionManifest`, gate/approval/seal/release objects, deployment/eligibility decisions, and later runtime/incident records. Those objects bind the frozen target in later append-only stages. The kind filter and allowed cross-stage edges are versioned registry data; an unknown stage/kind relationship blocks.

Human-readable pages, dashboards, task packets, and registries are generated views of this graph. A release evaluates every in-scope catalog member for applicability, not merely nodes reachable from deployable code, so an inconvenient recorded claim cannot disappear through omission from a root path.

The model should interoperate with existing formats rather than replace every domain vocabulary. For example, security-control mappings may reference or import [NIST OSCAL](https://pages.nist.gov/OSCAL/), build evidence may use [in-toto attestations](https://in-toto.io/docs/specs/) and [SLSA provenance](https://slsa.dev/spec/v1.2/provenance), and component inventories may use SPDX or CycloneDX. NullSpec supplies the cross-domain identity, closure, applicability, and release rules.

### 4.2 Core node types

| Family | Minimum node types | Purpose |
|---|---|---|
| **System context** | `System`, `Boundary`, `Stakeholder`, `Need`, `Persona`, `UseCase`, `OperatingEnvelope`, `Assumption` | Defines purpose, scope, environment, and accountable parties. |
| **Risk** | `Loss`, `Hazard`, `Threat`, `FailureMode`, `Risk`, `Control`, `ResidualRiskDecision` | Captures what can go wrong and how it is treated. |
| **Behavior** | `Requirement`, `Constraint`, `ForbiddenOutcome`, `QualityAttribute`, `AcceptanceCriterion` | Defines functional and nonfunctional claims. |
| **Design** | `Component`, `Partition`, `Interface`, `Contract`, `StateMachine`, `Protocol`, `DataSchema`, `ResourceBudget`, `ArchitectureDecision` | Allocates behavior to bounded structures and seams. |
| **Data and operation** | `DataClass`, `DataFlow`, `Migration`, `DeploymentProfile`, `RuntimeSignal`, `Runbook`, `RecoveryObjective` | Governs persistent state, deployment, monitoring, and recovery. |
| **Assurance** | `Claim`, `VerificationObligation`, `FormalModel`, `TestDesign`, `AttemptPlan`, `Evidence`, `EvidenceAttestationEnvelope`, `EvidenceBundle`, `EvidenceInvalidation`, `ReuseAdmission`, `AssuranceArgument`, `Defeater`, `Review`, `Decision` | Defines and records why confidence is or is not justified. |
| **Identity and policy** | `Principal`, `Organization`, `Delegation`, `Competence`, `ConflictDisclosure`, `ProfileBundle`, `AuthorityPolicy`, `TrustSnapshot`, `CatalogSnapshot`, `FactSnapshot` | Freezes who may decide, applicable rule semantics, trust roots/revocations, and evaluation facts. |
| **Production** | `ImplementationUnit`, `Dependency`, `Tool`, `ExternalService`, `ModelProfile`, `PromptTemplate`, `ContextPolicy`, `TaskPacket`, `BuildRecipe`, `Artifact`, `SBOM` | Identifies material synthesis/build inputs and bounded agent work. |
| **Change and release** | `ChangeProposal`, `ImpactSet`, `Deviation`, `Waiver`, `ResidualRiskAcceptance`, `CatalogTransition`, `ReleaseCandidate`, `AssuranceTarget`, `TechnicalAssessment`, `ExceptionDispositionManifest`, `GateDecision`, `ApprovalEnvelope`, `SealVerification`, `ReleaseEnvelope`, `DeploymentRecord`, `EligibilityDecision`, `EligibilityException`, `EmergencyDeploymentAuthorization`, `Incident`, `RetirementPlan` | Controls evolution, staged identity, exact baselines, and continued use. |

Profiles may add domain-specific types, but cannot silently change the meaning of core types. The v0alpha executable kernel should begin with roughly 8–12 kinds—`Entity`, `Claim/Requirement`, `Artifact`, `Obligation`, `Evidence`, `Decision`, `CatalogSnapshot`, `FactSnapshot`, `ProfileBundle`, `AssuranceTarget`, `GateDecision`, and `ReleaseEnvelope`—then map richer authoring types into those semantics. Unknown required kinds or semantics fail closed.

### 4.3 Core edge types

| Edge | Meaning and validation consequence |
|---|---|
| `contains` | Declares system/project/partition membership. Membership closure ensures recorded risks and claims cannot disappear merely because code does not reference them. |
| `derives_from` | Child intent or requirement is justified by a source need, loss, hazard, standard, or decision. Must not form a cycle. |
| `refines` | Child provides a more concrete statement without contradicting the parent. Refinement must preserve the parent's guarantees. |
| `allocated_to` | Requirement, control, or budget is assigned to a component, interface, human procedure, or external system. |
| `semantic_depends_on` | Source interpretation or correctness relies on a target contract/claim. Drives normative context and impact. |
| `build_depends_on` | Artifact construction consumes a target artifact/tool. Must be acyclic across the registered build relation union. |
| `runtime_depends_on` | Deployed element relies on a runtime service/resource. Cycles are allowed only inside an explicit jointly verified SCC. |
| `assurance_depends_on` | Claim/evidence validity relies on another claim, fact, tool qualification, trust root, or decision. Always part of the validity fingerprint. |
| `assumes` | Claim or contract relies on an explicit condition. High-risk feasible assumptions require a validation method or runtime monitor. |
| `mitigates` | Control reduces a named hazard, threat, or failure effect. Must name the claimed risk reduction and evidence obligation. |
| `constrained_by` | Artifact inherits a policy or bound. The release contains the fully resolved constraint set, not only a loose version range. |
| `implements` | Implementation unit realizes a design or requirement. It does not by itself establish conformance. |
| `has_obligation` | Claim/requirement requires an exact verification obligation or obligation formula. |
| `discharges` | Evidence is offered against one exact obligation revision. Its result may support, defeat, or remain inconclusive. |
| `supports` / `defeats` | Assurance argument/evidence bears positively or negatively on an exact claim revision. Both directions are evaluated. |
| `generated_from` | Derived artifact records its causal specification, context, generator/model, prompt, tool, and seed/configuration inputs. |
| `monitors` | Runtime signal/monitor evaluates an assumption, control, invariant, failure transition, or service objective. The inverse display alias is `monitored_by`; only `monitors` is canonical. |
| `invalidates` | A change explicitly makes an artifact or evidence result stale. The engine also computes implied invalidation. |
| `supersedes` | New immutable revision replaces an old revision while preserving history. |
| `conflicts_with` | Records an unresolved or intentionally adjudicated contradiction. Release-blocking conflicts cannot be hidden in prose. |
| `authorizes` | Detached approval permits an exact catalog transition, gate decision, eligibility exception, or emergency authorization under a frozen authority policy. |
| `waives` / `accepts_risk_for` | Candidate-instance decision binds an already frozen assurance target plus an exact rule/obligation/subject or characterized risk/use. It is excluded from that target and never fabricates passing evidence. |

Each executable edge-registry entry defines canonical name, allowed source/target kinds, cardinality, required attributes, inverse display alias, applicability behavior, acyclicity group, closure roles, invalidation direction/facets, context role, release relevance, and unknown-extension behavior. Acyclicity is checked over registered relation unions, not one label at a time. Structural and build unions are acyclic. Runtime cycles require an explicit reviewed SCC record that becomes one joint context, regeneration, and integration-verification unit. An unrecognized edge may be preserved for display but cannot satisfy, exclude, waive, or narrow a release obligation.

The v0alpha registry starts with enforceable entries such as:

| Canonical edge | Source → target; cardinality | Closure/invalidation role |
|---|---|---|
| `contains` | `Entity → Entity`; child exactly one in-scope parent per membership facet | Project/system membership and applicability; parent scope/policy changes propagate down. |
| `derives_from` | `Requirement/Claim → Need/Hazard/Threat/Decision/Claim`; at least one for approved derived claims | Normative/explanation closure; source semantic changes propagate to child validation. |
| `allocated_to` | `Requirement/Control/Budget → Component/Interface/Procedure`; at least one when applicable | Design/context closure; allocation changes recompute subject and obligation selectors. |
| `has_obligation` | `Claim/Requirement → Obligation`; obligation formula requires one or more | Assurance closure; either endpoint change invalidates the evidence fingerprint. |
| `discharges` | `Evidence → Obligation`; exactly one obligation per atomic evidence record | Evidence closure; all matching non-superseded records enter aggregation. |
| `supports` / `defeats` | `Evidence/Argument → Claim`; one or more exact claim revisions | Assurance argument; negative edges are mandatory counterevidence. |
| `semantic_depends_on` | `Claim/Contract/Entity → Claim/Contract/Entity`; zero or more | Normative/context and consumer impact, facet-directed. |
| `build_depends_on` | `Artifact → Artifact/Tool/ExternalService`; zero or more, build-union acyclic | Build/material closure; target identity changes invalidate artifact/evidence. |
| `assurance_depends_on` | `Claim/Evidence/Obligation → Fact/Tool/Decision/Claim`; zero or more | Always included in complete validity fingerprint. |
| `generated_from` | `Artifact/TaskPacket → exact input artifacts/policies/tools`; one or more | Provenance/build/context closure; any input identity change invalidates output identity. |
| `monitors` | `RuntimeSignal/Monitor → Assumption/Claim/Control/Invariant`; at least one | Runtime eligibility; monitor/target/coverage change invalidates monitoring claim. |
| `authorizes` | `ApprovalEnvelope/Decision → exact CatalogTransition/GateDecision/EligibilityException/EmergencyAuthorization`; exactly one primary decision | Post-target governance stage; authority/trust/time change invalidates authorization, never target identity. |
| `waives` | `Waiver → AssuranceTarget + exact Obligation/Rule/Subject`; exactly one target and one primary exception | Post-technical-assessment exception closure; never part of the assurance target or technical evidence result. |
| `accepts_risk_for` | `ResidualRiskAcceptance → AssuranceTarget + exact Risk/Use/Population/Environment`; exactly one target and characterized risk | Post-target governance closure; preserves the underlying risk and conditions. |

Closure traversal is stage- and direction-specific; “reachable” without a named role is invalid. `contains` is canonically parent → child. The initial matrix is:

| Canonical edge direction | Assurance-target stage | Evidence/exception stage | Component packet starting at component | Eligibility stage starting at claim/control |
|---|---|---|---|---|
| `contains`: parent → child | forward | none | forward and registered ancestor reverse | none |
| `derives_from`, `semantic_depends_on`, `build_depends_on`, `runtime_depends_on`, `assurance_depends_on`, `assumes`, `constrained_by`: source → dependency | forward for the applicable role | forward only for validity dependencies | forward | forward when validity-relevant |
| `allocated_to`: requirement/control → component/interface | forward for allocation validation | none | reverse to governing requirement/control | none |
| `has_obligation`: claim/requirement → obligation | forward | forward to seed obligation query | **forward** after reverse `allocated_to` reaches the governing claim/requirement | forward when a runtime claim has an obligation |
| `discharges`: evidence → obligation | **none** | reverse from obligation to all witnessed evidence | none | reverse only for current observation evidence |
| `supports` / `defeats`: evidence/argument → claim | **none** | reverse from claim, then filter by exact target/cutoff | none | reverse for current counterevidence |
| `monitors`: runtime signal → assumption/claim/control/invariant | **none** | none | reverse only for monitor implementation work | reverse from governed target |
| `authorizes` / `waives` / `accepts_risk_for` | **none for candidate-instance records** | explicit forward/reverse stage rules over the frozen target | none | explicit exception/authority role |

The executable registry publishes this matrix per edge, root kind, stage, and facet. A traversal not listed is `none`; it cannot be inferred from an English inverse label. This prevents evidence or candidate-instance decisions from entering the assurance target while still permitting reverse lookup in later manifests. A mandatory golden packet fixture starts at a component, traverses `allocated_to` in reverse to its requirement, then `has_obligation` forward, and asserts that the exact acceptance obligation appears; an engine using the opposite direction fails conformance.

### 4.4 Required metadata

Every normative node has:

```yaml
api_version: nullspec.dev/v0alpha1
kind: Requirement
metadata:
  id: req.network.no-unapproved-listener
  ordinal: 3                # authoring aid stripped from canonical IR identity
  owner: team:platform
  assurance:
    process_rigor: NS2
    domains:
      security: high
      safety: none-declared
      privacy: low
      availability: medium
  schema_version: "0.1.0"
  provenance:
    change: chg.network-boundary.004
    authors: [person:owner, model:planner-profile-a]
  labels: [security, deployment]
spec: {}
edges: []
```

This is an authoring fragment, not a trace-complete requirement. The compiler validates it, resolves every edge to a `CompiledRef`, and calculates a digest over canonical `NodeRevision` bytes. A detached catalog transition records lifecycle selection and approval; signatures and mutable lifecycle labels are not inside the payload they approve. Releases reference exact digests. IDs remain stable; display names and file locations may change. Ownership is metadata, not architecture: moving a team must not require changing a component contract.

Security and risk classification are dimensional rather than one scalar profile. At minimum they record safety/mission criticality, confidentiality, integrity, availability, privacy/data category, external exposure, regulatory overlays, and recovery criticality. `NS0`–`NS3` describes minimum process rigor; domain-specific safety, security, privacy, reliability, and mission overlays select separate linked assurance cases and may raise, but never silently lower, that rigor.

### 4.5 Authoring format and canonical IR

The initial reference design should use:

1. **YAML or JSON authoring documents** for approachable review;
2. **JSON Schema 2020-12** for structural validation ([specification](https://json-schema.org/draft/2020-12));
3. **a canonical JSON IR** for hashing, signing, graph queries, and interoperability;
4. **semantic validators** for cross-node rules that schemas cannot express;
5. **domain analyzers** for contracts, policies, models, and evidence; and
6. **generated indexes and documentation** for speed and human navigation.

CUE is a plausible implementation language for composable data constraints, and OPA/Rego is a plausible policy evaluator over structured facts; both demonstrate the relevant capability ([CUE documentation](https://cuelang.org/docs/), [OPA documentation](https://www.openpolicyagent.org/docs)). They are implementation candidates, not normative dependencies. The kernel must define semantics and conformance fixtures so a second engine can reproduce decisions.

Natural-language rationale remains valuable but cannot stand in for a machine predicate when a release rule is claimed to be deterministic. Each normative statement declares which portion is machine-enforceable, which requires expert judgment, and which remains an assumption.

The v0alpha canonicalization contract is a Phase 0 decision, not an implementation detail. The recommended baseline is strict YAML 1.2 or JSON input; duplicate keys, implicit non-JSON values, unresolved aliases, unknown unnamespaced fields, non-NFC strings, and out-of-schema numbers are rejected. Dates/times are quoted RFC 3339 strings. Schema defaults are materialized before identity. Authoring-only ordinals, comments, and source spans are stripped by the pinned projection before identity. External binary/large payloads are represented by media type, size, and digest. Canonical bytes use a pinned version of the [JSON Canonicalization Scheme (RFC 8785)](https://www.rfc-editor.org/rfc/rfc8785) after these constraints. Each identity uses a domain-separated preimage such as:

```text
sha256('nullspec:node-revision:v1\0' || canonical_bytes)
sha256('nullspec:edge-revision:v1\0' || canonical_bytes)
sha256('nullspec:catalog-snapshot:v1\0' || canonical_bytes)
```

The canonicalizer version, schema bundle, extension registry, and hash algorithm are pinned in every catalog and assurance target. Hash agility creates a new explicitly related identity; it never silently reinterprets an old digest.

The initial expression language is a small, typed, pure AST—not arbitrary Rego, CUE, shell, or model prose. It supports logical operators, equality/order, finite-set membership/subset, references, arithmetic over schema-bounded numbers, and quantification over a **completeness-attested finite `FactSnapshot`**. The standard publishes four-valued truth tables, short-circuit rules, numeric domains/overflow, quantifier behavior on empty/incomplete sets, reference errors, and error propagation. Evaluation is total: `TRUE`, `FALSE`, `UNKNOWN`, or `ERROR`; the latter two block admission. Expert concepts such as adequacy or acceptable risk become signed decision obligations whose authority can be checked deterministically without pretending the judgment itself was computed.

Overlay composition never asks an implementation to infer whether arbitrary prose or predicates are “stricter.” Every registry field declares a merge operator and partial order: examples include conjunction for independently required predicates, set intersection for allowed values, set union for prohibitions and required methods, minimum/maximum for bounds with declared polarity, and explicit joins for authority/evidence lattices. A permitted override is a separately authorized typed operation, not assignment by precedence. Incomparable values, a missing join, a non-monotone extension, or disagreement among same-level overlays returns `UNKNOWN/ERROR`. Golden fixtures cover Boolean/four-valued, numeric, collection, quantifier, override, and joinless-conflict cases.

## 5. Deterministic graph and release rules

### 5.1 Baseline invariants

The evaluator rejects a release candidate if any applicable invariant fails. The initial invariant set should include:

1. Every catalog, node, edge, schema, profile, authority policy, trust snapshot, fact snapshot, and evaluator reference is digest-resolved and hash-valid; no compiled reference means “latest.”
2. Every in-scope catalog member has an applicability result and signed inclusion/exclusion explanation. `unknown`, `error`, unknown required semantics, or conflicting overlays block.
3. Every normative node has a valid schema, stable ID, owner, provenance, lifecycle selection, and dimensional assurance assignment.
4. Every stakeholder/system requirement traces backward to a need, hazard, threat, standard, or explicit decision and forward to an allocation plus an obligation formula.
5. Risk treatment is domain-specific. A hazardous condition is eliminated, controlled, or accepted as residual risk by the proper safety authority; liability transfer does not remove it. Security/privacy risk may be avoided, mitigated, shared/transferred, or accepted only under its domain policy. An out-of-scope boundary is itself reviewed and cannot hide effects on the in-scope system.
6. Every assurance-relevant assumption has an owner and validation obligation. A high-consequence runtime assumption has an assured monitor and response, or an explicit authorized decision that monitoring is infeasible and the resulting risk is accepted.
7. Every externally effectful interface has input/data contracts, authorization, pre/postconditions, failure behavior, relevant temporal/resource bounds, and observability obligations.
8. Every implementation unit traces to a component or justified infrastructure concern. Generated support code may trace to a generator/build requirement rather than a one-to-one stakeholder requirement.
9. Every obligation binds exact claim revision, subject selector, predicate/oracle, methods, result aggregation, evidence cardinality/diversity, environment, complete validity dependencies, independence, freshness, and counterevidence policy.
10. Every evidence attempt—including `fail`, `error`, `inconclusive`, and aborted runs—is append-only and binds its obligation, claim, resolved subjects, validity fingerprint, producer lineage, execution interval, and raw-result digest. Evidence from a different assurance target enters only through an exact `ReuseAdmission` under Section 5.3.
11. All applicable non-superseded counterevidence and defeaters enter the assurance argument. A favorable result cannot be selected while an adverse result is omitted.
12. Every dependency resolves to an exact artifact or explicitly weaker external-service identity, source availability statement, license policy, supplier/provenance record, and vulnerability disposition appropriate to the profile.
13. Every candidate-instance deviation, waiver, risk acceptance, or defeater disposition is excluded from the assurance target it names and binds that frozen target, exact scope, evidence/defeater inputs, authority, use count, time/event bounds, and affected claims at its registered post-target stage. Defeater dispositions enter the assurance-case instance; known-failure deviations/waivers/risk acceptances enter the `ExceptionDispositionManifest`. Nonwaivable kernel rules and profile minima cannot be bypassed.
14. Every assurance target is closed under its frozen catalog, edge registry, applicability facts, profile/overlay bundle, and closure roles. Discovery adapters separately report coverage and unknown dependencies; structural closure never claims open-world completeness.
15. A changed validity fingerprint makes old evidence inadmissible. Reachability may explain and optimize impact, but cannot override fingerprint mismatch.
16. The selected catalog snapshot descends from the authority-designated head for the target environment through a verified transition chain. Selecting an older, removed, or revoked snapshot requires an explicit rollback/removal authorization with exact scope and current risk review; prior approval alone is insufficient.

[NASA SWE-052 in the NPR 7150.2D handbook context](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695427/SWE-052%2B-%2BBidirectional%2BTraceability) links higher requirements, hazards, design, code, verification, and nonconformances, illustrating why a graph must support more than requirement-to-test coverage. A NullSpec overlay must edition-lock the exact NASA source it adopts.

### 5.2 Assurance target, evidence algebra, and staged sealing

#### Freeze the decision universe

A `ReleaseCandidate` first supplies a planning input that is **not** itself the target preimage:

```text
RPI = (
  catalog_snapshot, authorized_environment_head_and_transition_chain,
  system_and_artifact_roots, deployment_profile,
  configuration_and_data_migration_roots, fact_snapshots,
  profile_and_overlay_bundle, edge_and_extension_registry,
  authority_and_trust_policy,
  schema_and_canonicalizer_versions, evaluator_version,
  target_freeze_event
)

FTT = (
  assurance_catalog_projection_digest, applicability_ledger_digest,
  authorized_environment_head_and_transition_chain_digest,
  system/artifact/configuration/migration roots and fact snapshot digests,
  deployment profile and resolved profile/overlay/registry digests,
  authority/trust policy, schema/canonicalizer/evaluator digests,
  target_freeze_event_digest
)
```

`target_freeze_event` records when and by which transaction the candidate bytes and fact snapshots were frozen; it is fixed **before** evidence production. It is not the later assessment or gate instant. The compiler evaluates applicability for every stage-eligible in-scope catalog member against `RPI`, producing an `ApplicabilityLedger` ordered by semantic ID and revision. Each entry contains the canonical result and inclusion/exclusion explanation; its header binds the source catalog/head, registry, facts, and universe rule, so a member cannot disappear. Only `APPLICABLE` target-stage kinds form `AssuranceCatalogProjection`. The compiler then materializes canonical `FTT`; **only `FTT`, never literal `RPI` or the full catalog snapshot, enters the target hash**. The environment-head transition chain prevents replay of an older convenient catalog. Overlays are collected in base-constitution → organization → domain → system → environment → candidate order, but values combine only through the registry-defined merge/join rules in Section 4.5. A weakening uses an explicitly permitted typed override plus separate authority. Conflict, missing join, unknown predicate/fact, or unknown required extension returns `UNKNOWN/ERROR` and blocks.

Closure roles are distinct and use the per-stage direction matrix in Section 4.3: normative closure follows only target-stage relations; build closure follows build materials; runtime closure follows deployment dependencies; context closure follows registered packet roles; explanation closure may display all stages without changing identity. Every inclusion and exclusion is retained in the applicability ledger with rule and digest. The resulting `AssuranceTargetDigest` covers canonical `FTT`, selected obligations, and selected target-stage closure—but no full catalog object, evidence-stage object, instantiated assurance argument, candidate exception/defeater/risk disposition, assessment/gate cutoff or instant, dynamic trust/revocation snapshot, approval, or outer release/runtime object. A verify plan freezes this digest first; every subsequent evidence attempt binds it.

#### Evidence is a set, not a cherry-picked pass

An evidence attempt has an immutable recorded result, while later gate-time validity is a separate state:

```text
RecordedResult     := PASS | FAIL | ERROR | INCONCLUSIVE | NOT_RUN
AdmissibilityState := CURRENT | STALE | REVOKED | SUPERSEDED | CONTRADICTED
```

`NOT_APPLICABLE` is an applicability result, not evidence. `STALE`, `REVOKED`, and `SUPERSEDED` are append-only later assessments/events; they never rewrite what a runner observed. Before execution, the evidence service durably issues an `AttemptPlan` and unique sequence-bound attempt ID. Every issued ID receives an immutable terminal record or explicit timeout/abandonment record. A witnessed append-only `AttemptLogCheckpoint` binds log root, sequence range, cutoff, and external-ingest receipts; a gap, fork, unreceipted result, or missing terminal state makes the bundle `UNKNOWN`. Each evidence payload binds:

```text
assurance_target_digest, claim_digest, obligation_digest,
resolved_subject_digests, complete_validity_fingerprint,
predicate_or_oracle_digest, method, tool_or_reviewer_identity,
configuration, environment_and_fact_snapshot_digests,
producer_and_lineage, start/end/trusted_time,
coverage, recorded_result, failure_scope, raw_result_digest
```

The unsigned canonical payload first produces `EvidencePayloadDigest`; a detached `EvidenceAttestationEnvelope` signs that digest, signature purpose, signer, algorithm, and trust context. The signature and envelope digest are not inside the payload they sign, preventing self-reference. Method-specific schemas avoid pretending an expert review has a tool digest or that a theorem proof has a test environment. Authentication proves origin and integrity, not correctness.

An obligation contains an evidence expression using `all`, policy-limited `any`, `k-of-n`, required method diversity, an independence-facet predicate, quorum, freshness, and negative-control rules. The evaluator queries the witnessed manifest for **all applicable same-target attempts, validity events, reuse admissions, and defeaters** at the cutoff. Method schemas classify a `FAIL` as either a property-level `COUNTEREXAMPLE` or a branch-level `NOT_ESTABLISHED`; tool failure is `ERROR`, not a counterexample. A property counterexample defeats the claim regardless of `any`/`k-of-n`. `all` requires every required branch; `any`/`k-of-n` may tolerate only branches explicitly optional under the expression, only after quorum/diversity are met, and never while an unresolved counterexample/defeater exists. A stale/revoked record cannot contribute; a validly invalidated/superseded record is excluded but remains visible; an unresolved contradiction is counterevidence. Missing required branches, `ERROR`, `INCONCLUSIVE`, or `NOT_RUN` make that required branch `UNKNOWN`; published truth tables determine the bundle result for every combination. Each `EvidenceBundleDigest` hashes the obligation/expression, ordered member and validity-event digests, assessment context, derived result, and ordered reasons. The evidence manifest includes every applicable bundle digest/result; `TechnicalAssessment` consumes those immutable bundle results rather than silently recomputing an unbound selection.

A same-target adverse record can be superseded only by an independently authorized `EvidenceInvalidation` establishing a measurement, subject-binding, runner, or tool defect under the method policy. A repaired subject is a new assurance target. Flaky or unexplained pass/fail conflict remains `CONTRADICTED/UNKNOWN`; a later pass never erases a genuine failure. Original plans, records, payload digests, invalidations, and reasons remain historical.

Technical obligation status is computed before any exception:

```text
SATISFIED | FAILED | UNKNOWN | NOT_APPLICABLE
```

A `Waiver` is not evidence and never changes a claim or technical status to true. It binds `AssuranceTargetDigest`, the exact failed rule/obligation/subject and evidence/defeater digests, rationale, compensating obligations, authority policy, use count, and time/event bounds. Candidate-instance `Deviation`, `ResidualRiskAcceptance`, `DefeaterDisposition`, and `EmergencyDeploymentAuthorization` are distinct decision types with distinct authorities and all live outside the target. A `DefeaterDisposition` that argues a defeater is answered or inapplicable is hashed into the assurance-case instance **before** technical status; if invalid or insufficient, the defeater remains unresolved. Known-failure deviations, waivers, and residual-risk acceptances are collected **after** technical assessment in the `ExceptionDispositionManifest`. Nonwaivable kernel/profile rules cannot be excepted. Ordinary admission does not waive `UNKNOWN`; a profile may define a separate provisional/restricted operational exception only when the unknown's scope is itself bounded. Gate output preserves underlying satisfied, failed, unknown, and not-applicable counts alongside exception outcomes.

#### Fail-closed decision algebra

Evaluation is total and staged. First compute every underlying technical status and the resolved assurance-case instance; then validate candidate-instance exceptions; then apply this precedence:

```text
gate(T) = INADMISSIBLE
  if any invariant or nonwaivable obligation is FAILED,
     any waivable FAILED obligation lacks a valid permitted exception,
     or any required exception/disposition is invalid

gate(T) = UNKNOWN
  if any applicability is UNKNOWN/ERROR, or any required technical
     status is UNKNOWN because of missing, ERROR, INCONCLUSIVE, NOT_RUN,
     STALE, REVOKED, CONTRADICTED, invalid supersession, log gap/fork,
     unknown identity/scope/authority, or unresolved defeater

gate(T) = ADMISSIBLE_WITH_EXCEPTIONS
  if every applicable technical status is SATISFIED or a known FAILED
     status covered by a valid permitted exception, and at least one
     such exception exists

gate(T) = ADMISSIBLE
  if every applicable technical status is SATISFIED and no unresolved
     counterevidence, conflict, exception, or authority defect exists
```

The order shown is exhaustive: `INADMISSIBLE` dominates `UNKNOWN`, which dominates either admissible result. Exception eligibility is a profile rule over a **known failed** status; it never changes the technical result or hides its evidence. An authority defect covers an invalid catalog transition, static policy input, exception decision, or assurance-case judgment at its proper stage. `GateDecision` is a deterministic technical/procedural result, not final authorization to release. Required release approvals are detached afterward; without a valid approval quorum, no `ReleaseEnvelope` can be sealed.

An instantiated assurance argument is hashed as an `AssuranceCaseInstanceDigest`: every asserted support path resolves to exact target/evidence/decision digests, all declared assumptions and defeaters are present, aggregation matches each obligation, and profile-required diversity is met. The kernel checks structure, identities, predicates, and authenticated expert judgments; it does not compute whether a judgment was wise.

#### Staged identities remove hash cycles

```text
AssuranceTargetDigest
  = H(canonical FTT + selected target-stage closure + obligation set)

EvidenceManifestDigest
  = H(attempt plans/records + witnessed log checkpoint
      + validity/invalidation/reuse events + defeaters at cutoff
      + ordered per-obligation EvidenceBundle digests/results)

AssuranceCaseInstanceDigest
  = H(target + evidence manifest + resolved argument/assumptions/defeaters
      + exact pre-technical defeater dispositions)

TechnicalAssessmentDigest
  = H(target + evidence manifest + assurance-case instance
      + underlying statuses/reasons + evaluator
      + assessment instant + assessment-trust snapshot)

ExceptionDispositionManifestDigest
  = H(target + technical assessment + ordered exact exception decisions)

GateDecision
  = H(target + evidence manifest + assurance-case instance
      + technical assessment + exception manifest + final result/reasons
      + gate evaluation instant + gate-trust snapshot)

ApprovalEnvelope
  = detached signature over GateDecision under AuthorityPolicy

SealVerificationDigest
  = H(gate decision + approvals + seal-time trust/quorum checkpoint
      + unchanged-input verification result)

ReleaseEnvelope
  = target + evidence manifest + assurance-case/technical/exception digests
      + gate decision + approvals + seal verification
      + deployable artifact/configuration identities
```

The `ReleaseEnvelope` is not a member of the target it identifies. `release assess` freezes the witnessed evidence cutoff, assessment instant, and assessment-trust snapshot and emits the evidence manifest, assurance-case instance, and immutable technical assessment. If that assessment contains a known exception-eligible failure, authorities may now sign decisions that name its existing digest during `EXCEPTION_REVIEW`; a fully satisfied assessment uses an empty exception manifest. `release evaluate` then freezes the ordered exception manifest, gate instant, and gate-trust snapshot, rechecks that the assessment and evidence remain current, and emits `GateDecision`. Any intervening validity/trust/freshness change returns to assessment. Approvals sign the immutable gate. `release seal` may only recompute the target and verify unchanged gate inputs, quorum, delegation, separation, key status, trusted time, and signature purpose. A later revocation or other policy-relevant event aborts sealing and requires reassessment/evaluation and affected reapproval. The seal-time checkpoint records this verification but cannot mutate the signed gate. Deployment admission verifies exact artifact/configuration digests, preventing plan/assess/exception/evaluate/approve/seal/deploy substitution.

Historical admission is substantively recomputable at the sealed evaluation instant and trust snapshot only while every policy-required payload/evaluator remains available; after authorized payload deletion, signatures/digests and the recorded outcome remain verifiable but the deleted analysis cannot be replayed. New vulnerability intelligence, signer compromise, evidence expiry, field counterevidence, or runtime drift does not rewrite history; it changes **current deployment/continued-operation eligibility**.

### 5.3 Change impact, discovery coverage, and evidence invalidation

Evidence reuse is governed first by a complete method-specific fingerprint:

```text
ValidityFingerprint = H(
  assurance_target facets, claim and obligation digests,
  resolved subject set, all declared validity dependencies,
  predicate/oracle, tool/reviewer/configuration,
  environment and fact snapshots, profile/static-trust-policy,
  execution-trust snapshot and attestation-chain inputs,
  schema/canonicalizer/evaluator versions
)

reusable(e, new_target) :=
  e.validity_fingerprint = recompute_for(e, new_target)
  and reuse_policy(e.method, new_target.profile) = true
  and no expiry, revocation, new counterevidence, or event trigger applies
```

An evidence record never changes its original `assurance_target_digest`. Cross-target reuse therefore requires a new immutable `ReuseAdmission` in the new target's manifest:

```text
ReuseAdmission = H(
  source_evidence_digest, new_assurance_target_digest,
  source_and_recomputed_fingerprints, resolved_new_subjects,
  method_reuse_policy_digest, evaluation_trust/revocation_snapshot,
  admission_evaluator, decision_instant, result_and_reasons
)
```

The admission is valid only if the method-specific fingerprints are equal, the subject mapping is exact, the source attempt and adverse/counterevidence history remain visible, and every freshness, trust, profile, independence, and event trigger passes at the new gate cutoff. `UNKNOWN` in any comparison blocks reuse. The manifest includes both the original evidence digest and the admission; reuse does not clone, relabel, or mutate evidence.

Trust has five noninterchangeable stages: the target hashes static authority/trust **policy**; each evidence record fingerprints execution-time runner/tool/signer/attestation trust inputs; the technical assessment hashes the assessment-time revocation/trust snapshot; the gate hashes a later gate-trust snapshot for exception validity; and seal verifies approval/quorum/key validity against a seal-time checkpoint. An execution-trust change invalidates that evidence fingerprint; an assessment-trust change requires reassessment; a gate-trust change requires reevaluation and may invalidate exception decisions; a signer/quorum change invalidates the affected approval; and a seal-time event may only pass unchanged inputs or abort—it cannot repair a prior stage.

Graph propagation is a conservative impact explanation and scheduling optimization:

```text
I₀ = changed/added/removed node, edge, fact, policy, schema,
     registry, tool, trust, environment, or applicability inputs

Iₙ₊₁ = Iₙ ∪ dependents whose registered edge direction/facets
        intersect the changed semantic projection
```

Missing/unknown facets mean `all facets`. Explicit `invalidates` may add impact but can never suppress implied invalidation. Adding a newly applicable claim or changing the target selector recomputes closure even if no old path points to it. A narrower “documentation-only” classification is accepted only when a deterministic projection digest proves the assurance-relevant facets unchanged or an authorized high-rigor review obligation permits it.

Because declared edges can be incomplete, independent adapters compare the graph with compiler imports/calls, build manifests, package locks, infrastructure graphs, data-flow and schema lineage, IAM/service catalogs, deployment inventory, and sampled runtime traces. Each adapter emits a signed `DiscoveryCoverage` fact with scope, supported resource kinds, errors, blind spots, and unmatched discoveries. The profile expands these into a required scope × resource-kind × observation-point matrix. Every required cell retains all collector results, source priority rules, freshness, and coverage; results are never averaged or overwritten by one successful collector. A gap, stale source, unsupported kind, failed collector, or unresolved disagreement in any required cell makes the relevant closure `UNKNOWN`. They do not prove no other dependency exists.

For high-consequence obligations, policy may require periodic re-execution, independent replication, or an independent rebuild even when the fingerprint is unchanged.

### 5.4 Historical release and current eligibility state

Release and operation are separate event-sourced state machines:

```text
ReleaseCandidate:
  DRAFT → FROZEN → ASSESSED ───────────────→ EVALUATED → APPROVED → SEALED
                       └→ EXCEPTION_REVIEW ────┘
  From applicable pre-seal states: REJECTED or UNKNOWN

DeploymentRecord for each fleet slice/environment:
  PLANNED → ADMITTED → DEPLOYING → ACTIVE → RETIRED
                         │           ├→ RESTRICTED/DEGRADED/PROVISIONAL_EXCEPTION
                         │           ├→ SUSPENDED → REAPPROVED
                         │           ├→ REVOKED
                         │           └→ ROLLED_BACK
                         ├→ FAILED
                         └→ PROVISIONAL_EMERGENCY
```

Only a sealed ordinary release can enter normal `ADMITTED`. A separately labeled emergency authorization can enter a time-bounded provisional deployment state under Section 12.5; it is never relabeled as an ordinary admissible release.

Each arrow has a versioned guard and emits a new immutable event:

| Transition | Required guard |
|---|---|
| `DRAFT → FROZEN` | Planning catalog, candidate/workspace, roots, facts, profiles/overlays, schemas, evaluator, authority/trust policy, and target-freeze event are digest-resolved; applicability materializes canonical `FTT`; the transaction prevents target mutation. Dynamic trust and evidence cutoff are fixed later. |
| `FROZEN → ASSESSED` | Target closure finishes; a witnessed evidence/log cutoff, assessment instant, and assessment-trust snapshot are frozen; the evaluator emits evidence-manifest, assurance-case, and technical-assessment digests plus underlying statuses/reasons. |
| `ASSESSED → EXCEPTION_REVIEW` | At least one known failed status is exception-eligible; the immutable technical-assessment digest exists; requested decisions name it, exact target/obligation/subject/evidence, authority, conditions, and limits. |
| `ASSESSED/EXCEPTION_REVIEW → EVALUATED` | An empty or ordered signed exception manifest is frozen; gate instant/trust are fixed; the evaluator proves the assessment/evidence remain current and emits the final gate. A changed validity input returns to `ASSESSED`. |
| `EVALUATED → APPROVED` | Gate result is `ADMISSIBLE` or `ADMISSIBLE_WITH_EXCEPTIONS`; all exception/risk decisions are valid; detached approval envelopes meet scope, competence, quorum, delegation, and separation rules. |
| `FROZEN/ASSESSED/EXCEPTION_REVIEW/EVALUATED → REJECTED` | A failed invariant/nonwaivable obligation, unexcepted known failure, invalid decision, or authority rejection ends this candidate; reasons and adverse evidence remain append-only. |
| `FROZEN/ASSESSED/EXCEPTION_REVIEW/EVALUATED → UNKNOWN` | A required input/result/authority is unknown, missing, stale, revoked, inconclusive, or errored; progression requires a new assessment/evaluation event over the corrected inputs. |
| `APPROVED → SEALED` | One transaction rechecks frozen target bytes, gate/manifest digests, approvals, key/trust/time status, and artifact/configuration identities, then emits seal verification and the outer envelope. A target-byte change creates a new candidate; an assessment/gate/trust change requires reassessment/evaluation and affected reapproval. |
| `PLANNED → ADMITTED` | Exact envelope/artifact/configuration/deployment identities match; current eligibility permits this environment/slice; migration, monitor, response, and rollback/forward-recovery prerequisites hold. |
| `DEPLOYING → ACTIVE` | Deployment and migration observations match the admitted slice; required smoke/identity/monitor checks pass. A mismatch enters `FAILED`, not `ACTIVE`. |
| `ACTIVE → RESTRICTED/DEGRADED/SUSPENDED/REVOKED` | A policy-mapped eligibility event is recorded with response, authority, and time; restoration requires a new `EligibilityDecision`/`REAPPROVED` event. |
| `ACTIVE/DEPLOYING → ROLLED_BACK` | The destination is a separately eligible exact envelope and state/external side effects satisfy its validated transition plan; otherwise use containment or forward recovery. |

Current eligibility is a separate deterministic evaluation:

```text
EligibilityEvaluationDigest = H(
  release_envelope, exact deployment/fleet slice and migration state,
  eligibility_policy and evaluator versions,
  witnessed ordered operational-event-log checkpoint,
  vulnerability/threat/supplier and other feed snapshots
    with scope, coverage, freshness, errors, and source identity,
  key/trust/revocation snapshot, monitor/configuration/fact snapshots,
  trusted_evaluation_instant
)

EligibilityResult := INELIGIBLE | UNKNOWN
                   | ELIGIBLE_WITH_RESTRICTIONS | ELIGIBLE
```

The precedence is exhaustive: known nonwaivable violation/revocation produces `INELIGIBLE`; a missing, stale, conflicting, incomplete, or unhealthy required input produces `UNKNOWN`; a valid time-bounded eligibility exception produces `ELIGIBLE_WITH_RESTRICTIONS`; only fully current satisfied inputs produce `ELIGIBLE`. Per-source signed sequence numbers and log roots establish order; the evaluator canonicalizes sources by registered source ID and sequence, not arrival time. A late event creates a new checkpoint and decision and never rewrites the prior one.

Missing or unhealthy critical monitoring is `UNKNOWN`, never evidence of no violation. A human risk decision over `UNKNOWN` must be an exact `EligibilityException` binding the evaluation digest, bounded unknown, permitted population/use, compensating controls, maximum time/use, renewal count, cumulative exception limit, and independent review. It maps only to visibly `PROVISIONAL_EXCEPTION`/`RESTRICTED`/`DEGRADED` operation—not ordinary `ELIGIBLE` or unqualified `ACTIVE`; policy may instead suspend. The monitor, time/source identity, diagnostic coverage, integrity, latency, failure detection, mitigation actuator, and response success each have obligations.

Every rollout slice records exact release/configuration identity and migration state, supporting canary, partial fleet, multi-service, rollback, and recall decisions. An irreversible migration requires a forward-recovery/containment plan; “rollback” cannot be claimed when external side effects or state make restoration unsafe.

### 5.5 What graph checks cannot establish

The graph can establish structural closure under declared relations and permit deterministic recomputation of a decision procedure. It cannot, by structure alone, establish:

- that a requirement expresses the right human intent;
- that a hazard analysis found every hazardous scenario;
- that an external datum is true merely because its schema and signature are valid;
- that a formal model faithfully represents deployed physics or human behavior;
- that two tools or models fail independently;
- that a passing test suite excludes all defects;
- that a future environment will remain within the declared envelope; or
- that compliance with a generic NullSpec profile satisfies a sector regulator.

Those limits must be visible in the assurance case and user interface, not buried in fine print.

## 6. Worked example: “no unapproved exposed ports”

This example shows the difference between a prose instruction and a NullSpec control. The statement “no exposed ports should happen” is ambiguous: exposed to whom, in which environment, through which network path, at what time, and with which exceptions?

### 6.1 Structured requirement

An authoring projection could look like this:

```yaml
api_version: nullspec.dev/v0alpha1
kind: Requirement
metadata:
  id: req.prod.network.listeners-allowlisted
  ordinal: 2
  owner: team:platform-security
  schema_version: '0.1.0'
  assurance:
    process_rigor: NS2
    domains: {security: high, availability: medium}
  provenance:
    change: chg.network-boundary.004
    authors: [person:network-owner, model:planner-profile-a]
spec:
  statement: >-
    Every declared listener and every reachable network path in the production
    deployment shall be covered by an active approved endpoint entry.
  scope:
    deployment_profile: deploy.prod.us-primary
    observation_points:
      - internet-outside-edge
      - workload-network
      - host-network-namespace
  subject_facts:
    - fact.declared-listeners
    - fact.reachability-paths
  predicate:
    forall:
      variable: path
      in: fact.reachability-paths
      satisfies:
        covered_by_any: endpoint_allowlist.prod
  failure_response:
    build_time: block-release
    deploy_time: abort-deployment
    runtime: isolate-workload-and-page-owner
edges:
  - rel: derives_from
    target: threat.network.unintended-service-exposure
  - rel: allocated_to
    target: component.deployment-controller
  - rel: assumes
    target: assumption.scanners-reach-declared-observation-points
  - rel: has_obligation
    target: obligation.net.manifest-listeners
  - rel: has_obligation
    target: obligation.net.ephemeral-scan
```

The allowlist is data, not prose:

```yaml
api_version: nullspec.dev/v0alpha1
kind: Constraint
metadata:
  id: endpoint_allowlist.prod
  ordinal: 6
  owner: team:platform-security
  schema_version: '0.1.0'
  assurance:
    process_rigor: NS2
    domains: {security: high}
  provenance:
    change: chg.network-boundary.004
    authors: [person:security-risk-owner]
spec:
  entries:
    - component: component.public-gateway
      protocol: tcp
      port: 443
      bind_scope: external
      principals: [network:internet]
      justification: need.remote-api-access
      review_on: '2026-10-08T00:00:00Z'
    - component: component.metrics-sidecar
      protocol: tcp
      port: 9464
      bind_scope: workload-local
      principals: [component:metrics-collector]
      justification: req.ops.metrics-scrape
      expires_on: '2026-12-31T00:00:00Z'
```

These are authoring projections. The compiler resolves every target to a digest-selected catalog revision; the canonical IR contains no unversioned or ordinal-only release reference. Lifecycle approval is a detached `CatalogTransition`, not a mutable `status` field.

### 6.2 Facts and deterministic checks

Adapters normalize sources into separate, signed fact snapshots:

- `DeclaredListenerSnapshot`: rendered infrastructure/orchestration, image entry points, and expected sockets;
- `ReachabilityPathSnapshot`: firewall, load balancer, route, service, security-group, identity, and trust-zone paths;
- `ObservedSocketSnapshot`: host/workload sockets from the exact candidate in an ephemeral equivalent deployment; and
- `MonitorHealthSnapshot`: runtime collector heartbeat, coverage, clock/source identity, collection errors, and drift observations.

Each snapshot binds adapter digest, source digests, supported resource kinds, observation points, collection interval, errors, unknown kinds, and a completeness claim for that bounded source universe. The profile requires a source × resource-kind × observation-point matrix; overlapping collectors remain separate and a gap, stale result, or disagreement is `UNKNOWN` until a registered reconciliation rule resolves it. Manifest intent, observed sockets, and actual reachability are not merged into one fact set; a reconciliation obligation compares them.

The policy is conceptually:

```text
unknown ⇔ any required fact snapshot is incomplete, stale, or errored

undeclared_listeners = observed_sockets − declared_listeners

unauthorized_paths = {
  p | p ∈ reachable_network_paths
      ∧ ¬∃ a ∈ active_endpoint_allowlist : covers(a, p)
}

pass ⇔ ¬unknown
       ∧ undeclared_listeners = ∅
       ∧ unauthorized_paths = ∅
```

The `covers` semantics—including wildcard addresses, IPv4/IPv6, protocol, namespace, proxy/sidecar ownership, source/destination principals, reachability, and trust-zone scope—are versioned fixtures of the policy engine. A forbidden fixture such as internet → `0.0.0.0:8080/tcp` must fail; an approved path to `gateway:443/tcp` must pass; an empty/incomplete fact snapshot must return `unknown`, preventing vacuous universal success. These controls show that the rule rejects representative violations without trivially rejecting everything.

### 6.3 Evidence obligations

The requirement produces complementary obligations:

| Obligation | Subject and method | Required result |
|---|---|---|
| Declared-listener policy | Fully rendered deployment and image facts | Every declared listener is justified/allowed; supported resource-kind coverage and policy fixtures pass. |
| Candidate reconciliation | Exact assurance-target artifact in a production-equivalent environment | `observed_sockets ⊆ declared_listeners`; collection completeness is attested. |
| Reachability authorization | Active scan/model from all declared observation points | `observed_reachable_paths ⊆ permitted_paths`; a permitted path need not be live. |
| Monitor/response installation | Monitor configuration plus fault-injected response rehearsal | Heartbeat, diagnostic coverage, integrity, latency, isolation, paging, and response-success obligations pass. |
| Assumption/discovery coverage | Scanner topology, credentials, adapter/resource-kind support | Every declared observation point/source was reached; unknowns and collection failures cause `UNKNOWN`. |

Each release-time evidence item binds the `AssuranceTargetDigest`, obligation and predicate digests, rendered configuration, scanner/policy/adapter versions, allowlist revision, fact snapshots, topology, interval, raw results, and producer lineage. Continuous runtime observations update `EligibilityDecision`; they are not finite evidence inside the historical evidence manifest. A canonical `RuntimeSignal monitors claim.prod.network.listeners-within-envelope` edge targets an exact `Claim` and connects that later observation.

An abridged evidence record is:

```yaml
kind: Evidence
spec:
  attempt_id: urn:uuid:00000000-0000-0000-0000-000000000042
  attempt_log_sequence: 42
  assurance_target: urn:sha256:TARGET
  claim: urn:sha256:NETWORK_REQUIREMENT
  obligation: urn:sha256:REACHABILITY_OBLIGATION
  resolved_subjects: [urn:sha256:DEPLOYMENT_BUNDLE]
  validity_fingerprint: urn:sha256:VALIDITY_INPUTS
  method: active-reachability-and-policy-evaluation
  predicate: urn:sha256:COVERS_PREDICATE
  producer_lineage: urn:sha256:SCANNER_AND_RUNNER_LINEAGE
  environment: urn:sha256:EPHEMERAL_TOPOLOGY
  recorded_result: PASS
  failure_scope: none
  coverage:
    observation_points: 3
    reached: 3
    unknown_resource_kinds: 0
    collection_errors: 0
  observations:
    reachable_paths: 2
    unauthorized_paths: 0
  negative_control: PASS
  raw_result: urn:sha256:RAW_SCAN_OUTPUT
  interval: {started: '2026-07-08T16:00:00Z', ended: '2026-07-08T16:04:00Z'}
```

The canonical unsigned block above produces `EvidencePayloadDigest`. A separate envelope contains `payload_digest: urn:sha256:EVIDENCE_PAYLOAD`, signature purpose, signer, algorithm, execution-trust context, and signature bytes; neither digest nor signature is embedded in the bytes it identifies or signs.

### 6.4 What this proves—and does not

This mechanism can deterministically establish that identified, completeness-attested snapshots satisfied the versioned allowlist predicate and can provide evidence that specified scanners observed no additional path at a specified time. It cannot prove that an unknown network path, unsupported resource, scanner blind spot, future runtime exploit, or incorrect reachability model does not exist. Discovery coverage, assumptions, `unknown` results, and runtime monitors keep those limits visible.

This pattern generalizes: translate a broad statement into scoped facts, a versioned predicate, complementary evidence, policy sensitivity controls, assumptions, and a failure response. The model inspects or edits the structured artifacts; it is not asked to search the whole repository and answer “looks safe.”

## 7. Contracts, modules, and semantic compatibility

### 7.1 Contract contents

Every assurance-relevant interface contract should be capable of declaring:

- typed inputs, outputs, errors, events, and side effects;
- preconditions and caller obligations;
- postconditions for success, rejection, timeout, cancellation, and partial failure;
- state invariants and legal transitions;
- authorization and data-handling rules;
- ordering, idempotency, concurrency, and retry semantics;
- timing, memory, storage, network, and energy/resource budgets where relevant;
- observability and audit events;
- fault detection, containment, recovery, and degraded behavior;
- compatibility and migration policy; and
- assumptions about external services and the operating environment.

Contracts may combine schema, executable predicates, state machines, temporal models, and rationale. No single notation is mandatory for every property.

### 7.2 Semantic replacement rule

A replacement is compatible only if consumers remain correct. In the common assume-guarantee form, a replacement should not strengthen the preconditions it demands or weaken the guarantees on which current consumers rely:

```text
accepted_inputs_old ⊆ accepted_inputs_new
guarantees_new      ⇒ guarantees_old
side_effects_new    ⊆ permitted_side_effects_old
resource_use_new    satisfies allocated_budget
failure_new         refines permitted failure behavior
```

Real compatibility may also require temporal, data-migration, security, and performance constraints. A semantic version is an identifier and communication aid; it is not proof of compatibility. NullSpec's impact analyzer recommends a version effect from changed contracts and consumer obligations, but accountable owners approve the compatibility decision and migration.

“Observationally equivalent” is always relative to an explicit observation contract: permitted input domain; output and event traces; persistent/external side effects; authorization and information-flow observations; failures, timeouts, cancellation and recovery; timing/resource envelopes; audit/telemetry obligations; and allowed nondeterminism. Two implementations may produce different internal states or different allowed traces. Equivalence means each observed trace satisfies the declared refinement relation—not byte equality or identical execution order.

### 7.3 Composition and system claims

Local conformance does not automatically imply global conformance. System-level obligations separately check:

- whether component assumptions are established by their environment;
- whether guarantees compose without contradiction;
- whether resource budgets sum within system limits;
- whether concurrency and retry policies create emergent states;
- whether partition boundaries actually contain faults and privileges;
- whether redundant components share common causes; and
- whether end-to-end hazards and user outcomes are addressed.

For tractable concurrent or distributed cores, a temporal model and model checker such as TLA+/TLC can explore reachable states and return counterexample traces; TLA+ is explicitly designed for modeling concurrent and distributed systems ([TLA+ project](https://lamport.org/tla/tla.html)). Formal methods are selected where their model and property justify the cost, not applied as a ceremonial checkbox.

## 8. Assurance profiles and independence

NullSpec tailors **minimum process rigor** to consequence. `NS0`–`NS3` is not a one-dimensional risk score: each claim also carries separate safety, security, privacy, reliability/availability, mission, human-factors, and regulatory classifications with linked domain assurance cases. The following internal profiles are not regulatory certifications:

| Profile | Intended use | Minimum release posture |
|---|---|---|
| **NS0 — Experimental** | Prototypes and disposable experiments; not production | Valid structured record, declared boundary/non-goals, basic provenance, sandbox controls, and explicit “not production” release policy. |
| **NS1 — Managed production** | Ordinary production with bounded impact | Bidirectional requirement/design/evidence trace, threat and privacy analysis, contract/integration tests, static checks, dependency lock/SBOM, build provenance, rollback, monitoring, and accountable approval. |
| **NS2 — High impact** | Significant financial, security, privacy, availability, or mission impact | NS1 plus hazard/failure analysis, independent requirement and evidence review, fault injection, production-equivalent verification, signed evidence, stronger supply-chain controls, recovery rehearsal, explicit residual risk, and evidence freshness rules. |
| **NS3 — Critical** | Potential severe harm, major mission loss, or domain-designated critical function | NS2 plus executable separation-of-duty rules and organizationally independent V&V for profile-selected claims; justified selection of formally analyzed critical cores; recorded refinement chain through executable/configuration and relevant compiler/hardware assumptions; common-cause, safety-security, and human-factors analysis; tool qualification/validation plan; hardware/environment-in-the-loop where applicable; diverse evidence; strict configuration control; and domain-authority approval. |

Sector overlays map their actual objectives and work products onto the graph. NullSpec never claims that `NS3` automatically complies with aviation, medical, automotive, nuclear, financial, or other regulation. For example, the FAA recognizes DO-178C and supplements for formal methods, model-based development, and tool qualification through [AC 20-115D](https://www.faa.gov/airports/resources/advisory_circulars/index.cfm/go/document.information/documentNumber/20-115D); FDA materials include general validation principles and current submission documentation for device software ([2002 validation guidance](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/general-principles-software-validation), [2023 device-software submission guidance](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/content-premarket-submissions-device-software-functions)). Such overlays must be edition-checked and reviewed by qualified domain experts.

Each profile is a versioned executable rule bundle defining its partial order, risk-to-minimum-rigor mapping, obligation templates, evidence expression/diversity, freshness, discovery coverage, independence/competence, waiver limits, authority quorum, and deployment permissions. Judgment phrases such as “representative,” “adequate,” or “production-equivalent” create explicit expert-review obligations with named authority rather than hidden Boolean code. `NS0` artifacts are mechanically barred from production deployment profiles. Unknown profile/overlay semantics fail closed.

Minimum rigor is selected per end-to-end claim and propagated through allocation, privilege/data flow, state ownership, common dependencies, fault containment, and control paths. Decomposing a critical function into many low-risk files does not reduce rigor. Mixed-profile composition uses each field's registered partial-order join; incomparable or joinless rules block. A domain rule may select a lower rule only after an authorized scoped partition argument establishes that the higher-consequence claim cannot propagate across the boundary.

Safety and security cases remain separate but linked. Required joint analyses include malicious activation of hazards, security controls that inhibit safety behavior, safety fallbacks that expand attack surface, shared/common-cause dependencies, adversarial monitor suppression, and incident response that changes the operating envelope. A control's implementation, effectiveness, diagnostic coverage, and mitigation response are separate claims.

### 8.1 Independence is a typed property

Evidence records distinguish:

- same author/same model session;
- separate session with the same model and context lineage;
- different model or tool but common specification/oracle;
- independent person/team;
- organizationally independent V&V; and
- independent external assessor.

A second model call is useful diversity but is not automatically independent: training data, prompts, assumptions, generators, and test oracles may be correlated. High-risk profiles require separation appropriate to the claim and at least one non-LLM decision mechanism for machine-checkable obligations.

The evaluator computes an independence **facet vector**, not one fictitious total rank, from a lineage DAG spanning requirement and implementation authors, model/provider/family and runtime, prompts/context, training or evaluation data when knowable, oracle/test authors, tools and owners, runner infrastructure, organizations, controlling principals, funding/conflicts, reviewers, and risk authorities. Each facet has a versioned partial order; a profile applies a predicate or join over the vector and blocks when incomparable/unknown lineage cannot meet it. For example, organizational separation does not imply oracle diversity, and a different model does not imply different training influence. Competence and conflict-of-interest decisions are signed inputs. A producer cannot self-label its output independent; unavailable provider lineage lowers only the affected demonstrated facets. Profile rule packs enforce the required separations among intent validation, implementation, oracle design, evidence production, assurance review, and risk acceptance.

### 8.2 Evidence diversity

NullSpec supports these evidence methods:

- schema and semantic validation;
- type checking, linting, and static analysis;
- abstract interpretation, symbolic execution, and bounded model checking;
- model checking and theorem proving;
- example, boundary, property-based, metamorphic, contract, integration, and system tests;
- mutation/fault-seeding sensitivity checks;
- fuzzing, penetration testing, and adversarial analysis;
- simulation, hardware-in-the-loop, fault injection, and resilience exercises;
- performance/resource benchmarks with statistical design;
- expert review, inspection, and assurance argument;
- supply-chain provenance, signatures, SBOM, and reproducible-build comparisons; and
- runtime monitors, canaries, and incident evidence.

The method is chosen by the claim and profile. Formal verification of the seL4 kernel, for example, relies on explicit refinement between specification layers and implementation; it illustrates both the power and the scope discipline required of proof ([seL4 formal-verification paper](https://sel4.systems/Research/pdfs/sel4-formal-verification-os-kernel.pdf)).

### 8.3 Test sensitivity replaces the universal stub rule

The historical draft required every test to fail against one `NotImplemented` stub. That is unsound: a safe no-op legitimately satisfies many negative properties, and a stub can pass a meaningless latency test.

NullSpec instead requires claim-specific oracle validation:

- positive controls that should pass;
- negative controls or seeded faults that should fail;
- mutation score or representative contract mutants where appropriate;
- independent/reference oracles for high-risk behavior;
- explicit input-domain and coverage limits; and
- evidence that the test ran against the intended subject.

Implementation-blind test design remains useful, but generated tests and generated code can share the same mistaken interpretation. Critical claims therefore need independent review and/or heterogeneous evidence.

### 8.4 Tool and validator trust

The NullSpec compiler, policy engine, test harness, formal tools, scanners, and signing service are part of the trusted computing base for claims that rely on them. They require:

- pinned identity and digest;
- conformance fixtures and negative controls;
- versioned configuration;
- change impact and regression evidence;
- documented soundness/completeness limits;
- independent cross-checks or a second implementation for critical kernel rules; and
- qualification or validation where a domain standard requires it.

NullSpec cannot establish its own correctness merely by running itself. Its kernel should be small, deterministic, extensively fixture-tested, and capable of emitting a complete explanation that a second engine or reviewer can recompute.

Bootstrap trust is external and explicit: offline root identities authorize short-lived signing/delegation keys; signatures use domain-separated purposes; trusted time and transparency/append-only witnessing detect replay/freeze; revocation and compromise events update current eligibility; key rotation, recovery, quorum, crypto agility, and evidence-store disaster recovery are rehearsed. Higher profiles require independently administered evaluators/rebuilders and retained offline export. A historical decision is verified against its sealed trust snapshot and timestamp, while a current decision also considers later compromise and revocation.

### 8.5 Threat and privacy model for NullSpec itself

The control plane is tier-zero infrastructure. Its required threat model includes malicious/accidental graph deletion, scope laundering, poisoned import/discovery adapters, prompt instructions embedded in normative rationale or tool output, compromised canonicalizer/evaluator/runner, evidence substitution or selective upload, stale catalog rollback/freeze, signer or delegation compromise, colluding insiders/reviewers, denial of release or emergency response, evidence-store loss, dependency/registry takeover, model-provider drift, and telemetry/monitor suppression. Defenses include least privilege, two-person or quorum controls by profile, immutable attempt IDs, signed source-to-evidence custody, independent differential evaluation, append-only/transparency witnessing, anti-rollback state, offline verification/export, disaster recovery, rate/availability protection, and break-glass procedures.

All packets, prompts, trajectories, logs, evidence, and observations inherit at least the highest classification of their inputs and may be upgraded by their output content. Immutable metadata is separated from encrypted payloads. Purpose, access, residency, retention, legal hold, disclosure, and deletion rules apply to both. Where deletion is required, cryptographic erasure can remove protected payload keys while retaining a minimal non-sensitive signed tombstone/counterevent; plain hashes of low-entropy personal/secret values are prohibited because they can disclose the value. The tombstone preserves recorded identity and origin but explicitly marks substantive replay impossible; any reuse or current-eligibility rule requiring the payload becomes `UNKNOWN` and demands regeneration or a permitted bounded response. Privacy obligations and data-subject/regulatory authority decide which evidence may be retained, redacted, aggregated, or must be regenerated.

## 9. The NullSpec pillars

The original pillars—feature development, security, testing, logging, and project management—are necessary but incomplete. NullSpec treats the following as first-class, linked parts of one system record.

### 9.1 Intent, scope, and requirements

**Specify:** stakeholders, outcomes, system boundary, use/misuse cases, non-goals, assumptions, functional behavior, forbidden outcomes, quality attributes, and acceptance criteria.  
**Check:** ambiguity markers resolved; each approved requirement has origin, owner, allocation, obligations, and change authority; conflicts and intentionally unspecified behavior are explicit.  
**Evidence:** stakeholder validation, prototypes/simulations where needed, requirement reviews, and trace closure.

### 9.2 Architecture, interfaces, and resource governance

**Specify:** components, state ownership, partitions, contracts, data flows, protocols, resource budgets, trusted core, external dependencies, and architecture decisions.  
**Check:** dependency/refinement acyclicity, contract compatibility, budget allocation, privilege boundaries, state-machine reachability, and absence or explicit handling of coupling cycles.  
**Evidence:** architecture analysis, contract tests, formal models for selected cores, integration results, and resource measurements.

### 9.3 Safety, reliability, resilience, and failure behavior

**Specify:** losses, hazards, faults, failure modes, detection, containment, degraded modes, fail-safe/fail-operational rationale, common causes, recovery objectives, and residual risk.  
**Check:** each risk has disposition and controls; every control has evidence; supervisors/watchdogs have their own assurance; no assumed universal “safe state.”  
**Evidence:** top-down and bottom-up hazard analysis, fault trees or system-theoretic analysis as appropriate, fault injection, chaos/resilience tests, recovery rehearsal, and independent safety review.

### 9.4 Security, privacy, and software supply chain

**Specify:** assets, trust zones, threat actors, attack paths, authorization, secrets, data classifications, privacy purpose/retention, approved dependencies, build environment, vulnerability policy, and incident response.  
**Check:** least privilege, declared trust-boundary coverage with independent discovery status, prohibited data flows, dependency/source/digest/license policy, secrets policy, security-control inheritance, bounded SBOM/material coverage, and provenance.  
**Evidence:** threat-model review, static/dynamic analysis, adversarial tests, penetration results, dependency analysis with exploitability disposition, signed build attestations, and privacy assessment. NIST's [SSDF](https://csrc.nist.gov/pubs/sp/800/218/final) provides a useful secure-development vocabulary; SLSA/in-toto provide provenance building blocks. A clean vulnerability scan is not proof that no unknown vulnerability exists.

### 9.5 Verification, validation, and assurance arguments

**Specify:** claims, methods, oracles, quantified domains, environments, independence, confidence/statistical criteria, freshness, negative controls, and evidence-retention policy.  
**Check:** all applicable obligations have valid evidence; common-mode verification risks are addressed; evidence refers to frozen assurance-target subjects; assurance arguments expose assumptions and defeaters.  
**Evidence:** the heterogeneous methods in Section 8, plus the assurance-case review and residual-risk approval.

### 9.6 Data, state, migration, and rollback

**Specify:** ownership, schemas, invariants, lineage, retention/deletion, concurrency, backup, migration pre/postconditions, irreversible steps, forward/backward compatibility, rollback, and reconciliation.  
**Check:** every state transition preserves declared invariants; migrations are linked to exact schema/application versions; rollback is possible or explicitly prohibited with recovery plan; privacy constraints follow replicas and backups.  
**Evidence:** migration rehearsal on representative data, invariant checks, backup/restore tests, compatibility tests, and signed migration reports.

### 9.7 Observability, audit, and operations

**Specify:** structured event schemas, metrics/traces/logs, correlation IDs, sampling, sensitive-data handling, audit events, service objectives, assumption monitors, alert thresholds, runbooks, diagnostic modes, retention, and backpressure/failure behavior.  
**Check:** each critical failure/control has a diagnosable signal; alert and runbook references resolve; telemetry cannot silently bypass scrubbing; audit integrity matches its threat model.  
**Evidence:** telemetry contract tests, synthetic alert tests, runbook exercises, data-leak tests, retention checks, and incident drills. OpenTelemetry semantic conventions can provide interoperable signal vocabulary ([OpenTelemetry](https://opentelemetry.io/docs/concepts/semantic-conventions/)). A hash chain is only tamper-evident; stronger claims require protected keys, access control, trusted timestamp/anchoring, replication, and verification.

### 9.8 Change, configuration, build, release, and retirement

**Specify:** change cause, impacted nodes, compatibility, regeneration policy, build recipe, tool/dependency locks, deployment profile, evidence reuse, rollout/rollback, support window, and retirement/data-disposition plan.  
**Check:** causal delta is closed under the declared change procedure; assurance target and evidence manifest contain no inadmissibly stale artifact; build provenance and approvals match exact digests; deployed configuration matches baseline; retirement obligations are satisfied.  
**Evidence:** impact report, CI evidence, build/rebuild comparison, provenance attestation, deployment verification, rollback/canary result, and retirement record.

### 9.9 Delivery management, governance, and accountability

**Specify:** change owner, decision rights, reviewer/approver independence, risk authority, dependencies, budgets, milestone outcome, exceptions, and escalation path.  
**Check:** “done” is derived from evidence rather than manually asserted; approvals match authority; conflicting concurrent changes are detected semantically; waivers are bounded.  
**Evidence:** signed reviews/decisions, change-state transitions, cost and gate history, and audit of exceptions. Jira, GitHub, or other project tools may mirror NullSpec IDs; they do not become a competing behavioral authority.

### 9.10 Agent orchestration, context, and economics

**Specify:** task objective, graph slice, model capability requirements, data policy, tools/permissions, context and cost budgets, acceptance obligations, retry/escalation policy, and output schema.  
**Check:** packet closure and digest, model qualification, tool sandbox, attempt limits, author/verifier separation, provenance completeness, and no silent context truncation.  
**Evidence:** task transcript/structured trajectory as policy permits, context manifest, model/tool identity, actual cost, deterministic gate results, and escalation record.

### 9.11 Human factors, accessibility, ethics, and regulatory overlays

**Specify:** user capabilities, foreseeable use error, accessibility requirements, human/automation allocation, override and confirmation behavior, explainability needs, training, jurisdiction, and applicable standards.  
**Check:** high-consequence actions have appropriate confirmation/authorization; interfaces respect accessibility contracts; responsibility is not assigned to an AI; overlay mappings resolve to current controlled sources.  
**Evidence:** human-factors/usability studies, accessibility testing, training/rehearsal records, expert review, and regulator/customer-required artifacts.

## 10. End-to-end lifecycle

NullSpec is iterative, but every ordinary sealed release follows a closed evidence loop. Emergency deployment authorization is a separate provisional state with explicit skipped obligations; it is not an ordinary release.

1. **Frame the system.** Define purpose, stakeholders, boundary, non-goals, environment, impact, assurance profile, authority, and data/model constraints.
2. **Discover risk and uncertainty.** Model losses, hazards, threats, failure modes, assumptions, human interactions, external systems, and the operating envelope.
3. **Validate intent.** Turn needs into structured outcomes, requirements, forbidden behavior, controls, and acceptance concepts. Resolve or explicitly preserve ambiguity before implementation authority is granted.
4. **Design contracts and partitions.** Allocate behavior, state, resources, privileges, controls, observability, and failure responses to components and interfaces.
5. **Plan assurance.** Create verification obligations, independence requirements, evidence methods, negative controls, tool policy, and residual-risk authority before synthesis.
6. **Analyze before implementation.** Run schema/graph checks, satisfiability and compatibility analysis, model checking where selected, hazard/threat review, resource analysis, and change-impact computation.
7. **Compile task packets.** Generate minimal, content-addressed context closed under the registered packet rules and accompanied by discovery coverage; select qualified models/tools under policy.
8. **Synthesize candidates.** Generate or maintain code, tests, models, infrastructure, migrations, and documentation inside declared permissions. All outputs record causal provenance.
9. **Verify actual artifacts.** Execute applicable formal, static, dynamic, integration, fault, security, performance, supply-chain, and human-review obligations against exact subjects.
10. **Construct staged release records.** Resolve the assurance-case instance, technical assessment, defeaters and exceptions; verify evidence freshness; record residual risks; compute the gate; and collect required approvals.
11. **Build, deploy, and confirm.** Produce signed artifacts, SBOM/provenance, validate production-equivalent configuration, apply staged rollout where appropriate, and verify deployment identity.
12. **Operate and learn.** Monitor assumptions and invariants, respond to incidents, collect counterevidence, and feed every defect or environmental change back into the appropriate requirement, design, implementation, generator, test, policy, or tool record.
13. **Change or retire.** Compute impact, invalidate stale evidence, migrate state, re-establish assurance, and eventually decommission dependencies/data/access according to the retirement plan.

Every transition is event-sourced and guarded. Artifact revisions move only by catalog selection (`draft → proposed → selected → superseded/revoked`); evidence results are immutable and become superseded/stale rather than edited; release/deployment states follow Section 5.4. Each lifecycle activity declares frozen inputs, required outputs, responsible/approving authority, independence/competence, and executable exit predicates. Reopening creates a new transition and invalidates downstream candidates; rejected or counterevidence-producing work remains in history.

Acquired, supplier-developed, and externally operated elements follow an explicit acceptance path: supplier and beneficial-owner identity; source/material availability; license and support terms; interface/operating assumptions; build/model/service provenance; vulnerability and incident notification; acceptance evidence; maintenance and end-of-life responsibility; data transfer/residency; and replacement/exit plan. Transfer between organizations includes custody of catalogs, keys, evidence, competence, outstanding risks, waivers, and service obligations. Unavailable internals become explicit external-service assumptions and lower the claims that can be made.

The process does not assume that every discovered defect means the specification was wrong. The correction belongs at the earliest causal artifact that allowed the defect: intent, requirement, design, implementation, generator, test/oracle, tool, deployment, or operation.

## 11. AI orchestration: authority, context, routing, and loops

### 11.1 Models propose; policy and accountable people decide

NullSpec separates roles so scale does not turn into self-certification:

| Role | Typical executor | Authority |
|---|---|---|
| Intent/risk owner | Accountable human or authorized board | Validates need, accepts residual risk, and approves scoped decisions. |
| System architect/hazard analyst | Frontier model assisted by domain experts | Proposes decompositions, contracts, hazards, and counterexamples; cannot approve its own proposal. |
| Specification author | Human, frontier/medium model, or pair | Creates a change proposal and structured candidate nodes. |
| Context compiler/router | Deterministic service | Computes applicable graph slice, qualification constraints, budgets, and provenance. |
| Implementer | Qualified local, small, medium, or frontier model; human | Produces candidate artifacts inside a sandbox and declared scope. |
| Verification designer | Independent human/model/tool path as profile requires | Designs or reviews obligations and oracles without inheriting implementation assumptions. |
| Evidence producer | Deterministic tools, labs, reviewers, test systems | Emits signed, structured evidence bound to exact subjects. |
| Gate engine | Deterministic NullSpec kernel | Computes whether declared release rules are satisfied; emits reasons, not risk acceptance. |
| Release/risk authority | Accountable human or authorized process | Approves release and residual risk within delegated authority. |

An LLM may draft an assurance argument or identify likely gaps. It is not itself a proof checker, signing authority, or final arbiter of a machine-decidable gate.

### 11.2 Context packets are compiled artifacts

A model should not infer its job from a repository dump. The context compiler creates an immutable `TaskPacket`:

```yaml
api_version: nullspec.dev/v0alpha1
kind: TaskPacket
metadata:
  id: task.auth-token-parser.017
  base_catalog: urn:sha256:CATALOG
  base_workspace: urn:sha256:WORKSPACE_TREE
  change_lineage: urn:sha256:CHANGE_AUTH_HARDENING
  lease: {generation: 4, expires_at: '2026-07-08T18:00:00Z'}
spec:
  objective:
    operation: implement
    target: urn:sha256:COMPONENT_AUTH_TOKEN_PARSER
    display_id: component.auth-token-parser
  task_class: bounded-implementation
  model_profile: urn:sha256:QUALIFIED_MODEL_PROFILE
  prompt_template: urn:sha256:PROMPT_TEMPLATE
  serialization_profile: urn:sha256:PACKET_LAYOUT
  included:
    - ref: urn:sha256:REQ_PARSE_VALID_TOKEN
      reason: direct-allocation
      salience: must-attend
    - ref: urn:sha256:CONTRACT_TOKEN_PARSER
      reason: target-contract
      salience: must-attend
    - ref: urn:sha256:HAZARD_CROSS_TENANT
      reason: allocated-hazard
      salience: must-attend
    - ref: urn:sha256:CONSTRAINT_UNTRUSTED_INPUT
      reason: resolved-inherited-policy
      salience: must-attend
    - ref: urn:sha256:INTERFACE_VERIFY_SIGNATURE
      reason: dependency-contract
      salience: queryable
    - ref: urn:sha256:CURRENT_SOURCE_AND_DEVELOPER_TESTS
      reason: managed-zone-base
      salience: queryable
    - ref: urn:sha256:OBLIGATION_PARSER_SUITE
      reason: acceptance-obligation
      salience: must-attend
  explicit_exclusions:
    - {ref: 'urn:sha256:COMPONENT_BILLING', display_id: component.billing, reason: no registered relation from task closure}
    - {ref: 'urn:sha256:REQ_ISSUE_TOKEN', display_id: requirement.auth.issue-token, reason: separate interface operation}
  query_access:
    protocol: nullspec-content/v1
    allowed_refs: packet-manifest-only
    unavailable_ref_result: error-and-escalate
  writable_paths: ['src/auth/token_parser/**', 'tests/developer/auth/token_parser/**']
  protected_acceptance:
    harness: urn:sha256:INDEPENDENT_ACCEPTANCE_HARNESS
    access: execute-only
  sandbox:
    allowed_tools: [urn:sha256:RUST_COMPILER, urn:sha256:TEST_RUNNER]
    network: false
    credentials: none
    follow_symlinks_or_junctions: false
    environment_allowlist: [SOURCE_DATE_EPOCH]
    undeclared_subprocess: deny
    post_run_effect_diff: required
  output_contract: urn:sha256:TASK_RESULT_PATCH_AND_EVIDENCE_SCHEMA
  budgets:
    aggregate_key: urn:sha256:CHANGE_AUTH_HARDENING
    input_tokens: 24000
    output_tokens: 8000
    attempts: 3
    wall_time_seconds: 1200
    operational_cost_units: 200
  escalate_when:
    - unresolved-contract
    - packet-overflow
    - same-gate-fails-twice
    - requested-change-outside-scope
    - safety-or-security-ambiguity
```

The packet manifest contains the digest and inclusion reason for every normative input, the exact base snapshot/workspace, model and serialization profiles, prompt template, enforced sandbox, protected acceptance harness, lease/expiry, and change-lineage budget. Its human summary is a generated convenience; source node references remain authoritative. Execute-only challenge checks reduce direct overfitting, but assurance still relies on heterogeneous methods and oracle validation—not test secrecy.

### 11.3 Progressive disclosure algorithm

For target `T`, task type `K`, profile `P`, environment `Env`, and frozen catalog/workspace, the compiler:

1. starts with the target nodes, causal change, base implementation, and task objective;
2. evaluates applicability for the full project/system catalog and traverses context roles registered for `K`/`P`—contracts, requirements, hazards/controls, assumptions, semantic/build/runtime dependencies, data/state/migrations, resolved constraints, classifications, decisions, operations, and obligations;
3. includes global/system invariants in every affected component packet, not only local contract nodes;
4. selects dependency contracts by default but expands implementation detail when discovery shows shared resources, timing, side effects, generated code, data migration, or other contract leakage;
5. materializes inherited policies and exact revisions, deduplicates by digest, and orders deterministic channels: trusted instructions → must-attend normative constraints/conflicts → task state → queryable references → untrusted quoted data/tool output;
6. treats rationale, imported documents, source comments, dependency text, logs, and tool output as non-instruction data unless an authorized instruction type says otherwise; prompt-injection fixtures test this boundary;
7. validates referential/applicability closure under the pinned registry and records every considered catalog member's inclusion/exclusion rule;
8. reconciles declared closure with independent static imports/calls, build/material graphs, infrastructure, data-flow/schema/IAM catalogs, deployment inventory, and sampled runtime discovery; attaches coverage, errors, and unknowns;
9. guarantees authorized dereference for every queryable ref; inaccessible or changed content returns an error rather than a summary guess;
10. applies deterministic salience/token allocation and qualifies models using the exact serialization/order, not merely the same facts;
11. binds a lease, base revision, expiry/cancellation, model/prompt/tool/sandbox policy, protected oracles, and cumulative change-lineage budgets; and
12. signs the packet manifest.

The guarantee is **closure under the registered relation/applicability semantics plus measured discovery coverage**, never semantic completeness. If that closure does not fit, NullSpec must not silently truncate it. The router decomposes at a verified contract boundary, selects a larger-context qualified model, compresses only informative explanation while preserving exact refs, or escalates to architecture work. Repeated failures may indicate a bad module boundary. A result produced after lease expiry or base revision change is stale and rejected; merge creates a fresh packet.

`writable_paths` is enforced by an OS/container capability sandbox and a post-run full effect diff, not trusted as agent guidance. Enforcement covers case rules, symlinks/junctions, generated files, subprocesses/build scripts, environment, credentials, network/IPC, resource and output limits, and tool side effects. Packet conformance tests seed missing constraints and independently discovered dependencies. Agent output cannot claim to have considered an unseen or inaccessible normative node.

### 11.4 Model qualification and cost-aware routing

NullSpec routes by measured capability, not a permanent rule that “large models plan and small models code.” Each approved `ModelProfile` records:

- provider/runtime identity: local weights/runtime digest when available, or explicitly weaker hosted endpoint/version/parameters/time plus behavioral fingerprint when the provider can change hidden weights;
- context and output limits actually validated by the organization;
- sealed task-family qualification-set results, sample size, confidence bounds, leakage checks, and immutable task labels;
- failure modes, calibration, tool-use capability, and language/platform coverage;
- data residency, retention, privacy, licensing, and network policy;
- latency, token price, local compute/energy estimate, and operational availability;
- permitted assurance profiles and maximum blast radius;
- independence/common-lineage metadata; and
- review/expiry triggers, short qualification TTL, drift canaries, shadow results, and route-suspension rules after model/serving changes.

A route decision records the versioned task-class assignment, input features, confidence/unknowns, selector policy, eligible-set reasons, chosen route, deterministic tie-break, and authority for any override. Teams cannot relabel a failed task to obtain a cheaper threshold. A new or insufficiently sampled task class cold-starts on a predeclared conservative fixed/human-supervised route; candidate models run only in shadow until the qualification rule is met.

Routing is lexicographic, not one utility function. First apply non-tradeable constraints: assurance profile and blast radius, safety/security/privacy/regulatory policy, data residency/retention, context fit, sandbox/tool capability, required independence, qualification lower bound, availability, and maximum tail latency/cost. Severe or poorly identified harm is not converted to an expected-dollar term. If no model is eligible or uncertainty is too high, the router abstains and escalates to a human or stronger qualified path.

Only among eligible models does routing minimize commensurable operational cost:

```text
Eligible(m,t) :=
  all hard assurance/data/context/independence/tool constraints pass
  and lower_confidence_bound(success(m, task_class(t))) ≥ threshold
  and drift_status(m) = qualified

m* := argmin over Eligible(m,t) of forecast_p95(
  inference + local_compute + queue_and_latency + sandbox
  + verification_and_environment + expected_correlated_retries
  + human_review_and_handoff + merge/rework + invalidation_fanout
)

subject to profile-specific worst-case/tail budgets and deterministic tie-break
```

Qualification uses stratified held-out real tasks and adversarial/negative cases, minimum samples/power chosen by task/profile, conservative confidence bounds, periodic random audit, provider-fingerprint canaries, and requalification after drift or expiry. Randomized shadowing occurs only among already policy-eligible routes and logs assignment propensity/selection so comparisons are not silently biased. Success includes hidden evaluation, human rework, later independent audit, and delayed defect/incident outcomes—not gate pass alone. Benchmark construction, expert labeling, leakage detection, and requalification are themselves costs. Research on cascades and learned routers supports the general possibility of cost/quality tradeoffs ([FrugalGPT](https://arxiv.org/abs/2305.05176), [RouteLLM](https://arxiv.org/abs/2406.18665)); it does not establish fitness for a specific codebase or critical claim.

Every causal change has a forecast-versus-actual ledger—not resettable child-task budgets—covering p50/p95 tokens, local compute/energy/hardware depreciation, queue/latency, sandbox/tool calls, qualification, verification environments, licensed tools/labs, human review and approval delay, merge/rework, invalidation fanout, evidence/signing/storage, telemetry/on-call, and incident/reconciliation cost. Adoption TCO also amortizes importers/adapters, policy/registry maintenance, qualification-corpus labeling, reviewer training/calibration, key/trust operations, CI integration, evidence retention/export, incident exercises, schema migrations, platform staffing, and exit/migration cost over preselected task classes. Equivalent failure fingerprints model retry correlation. A retry is allowed only when its marginal total cost and evidence of changed approach beat escalation; repeated conceptual failure lowers, rather than resets, the success estimate.

Provider/model failure, route suspension, or privacy/residency change cannot silently substitute a backend: it cancels the lease and issues a new packet because model profile, prompt, data policy, and independence are identity inputs. Failed, cancelled, timed-out, and abstained attempts remain in the lineage and cost ledger. If no route is qualified, work stays blocked or goes to the predeclared human/conservative path; availability never manufactures eligibility.

A starting routing policy is:

| Work | Preferred starting tier | Escalate when |
|---|---|---|
| Schema normalization, formatting, mechanical refactor | Local/small | Output violates schema, context expands, or transformation is semantically ambiguous. |
| Bounded module implementation with executable oracle | Lowest-cost qualified local/small/medium | Repeated deterministic failure, low mutation sensitivity, interface uncertainty, or high-risk finding. |
| Test/fixture generation | Separate qualified model/tool path | Oracle cannot be formalized, same-lineage common-mode risk, or claim is NS2/NS3. |
| Cross-domain architecture and change impact | Frontier plus deterministic graph analysis | Competing designs, unresolved global invariants, or high blast radius. |
| Hazard/threat discovery | Frontier/domain experts with independent critique | Severe outcome, missing operational knowledge, or assessor disagreement. |
| Formal model/proof drafting | Capable model as assistant; formal checker is authoritative | Unproved obligation, added axiom, timeout, or refinement gap. |
| Release and residual-risk decision | Deterministic gate plus accountable human authority | Never delegated solely to a model. |

Local execution is valuable for privacy, offline availability, and low marginal inference cost, but “local” does not imply capable, secure, or free. Hardware, energy, maintenance, and review remain costs.

### 11.5 Bounded implementation and repair loops

Each agent task follows a state machine:

```text
READY → RUNNING → CANDIDATE → VERIFYING ──pass──→ ACCEPTED
                     ↑            │
                     └──REPAIR────┘
                                  ├──ambiguous/out-of-scope──→ ESCALATED
                                  ├──budget exhausted────────→ STOPPED
                                  └──contradictory spec──────→ SPEC_REWORK
```

The verifier returns minimal structured counterexamples and failed obligation IDs, not an ever-growing transcript. A repair attempt receives the original packet digest plus an evidence delta. The loop has hard limits for attempts, tokens, wall time, and cost. It escalates on repeated identical failures, changing unrelated files, discovered contract ambiguity, context overflow, security boundary questions, or insufficient oracle sensitivity.

Infinite generation is not an assurance strategy. A cheap model may iterate many times only while the deterministic signal remains meaningful and the expected total cost stays below the escalation alternative.

### 11.6 Runtime AI is a separate assurance problem

If the delivered system itself contains a probabilistic model, exact unit assertions apply to the deterministic boundary around it, while model behavior uses versioned statistical obligations:

- dataset identity, lineage, representativeness, prohibited leakage, and license;
- model/prompt/tool identity and inference configuration;
- metric definitions, sample size, confidence/uncertainty, subgroup results, and variance;
- adversarial and out-of-distribution evaluations;
- prompt/data/tool-result injection, adaptive multi-step behavior, memory poisoning, strategic users/adversaries, feedback loops, and provider opacity;
- action-level hazard/threat analysis, capability limits, least-privilege tool permissions, transaction limits, authorization separation, and human-review thresholds;
- drift monitors and fallback/degraded behavior; and
- change policy for model/provider updates.

Three repeated runs and a mean score are not a universal evaluation design. Statistical power and acceptance criteria must be derived from the consequence and distribution of use. Deterministic guardrails can establish that an action policy was applied; they cannot establish that arbitrary model output is factually true.

## 12. Change, regeneration, maintenance, and emergencies

### 12.1 A graph-native change proposal

The historical Spec Change Proposal is retained as a structured `ChangeProposal`, not a folder-based linear Kanban. Its fields become required progressively; the fully analyzed `READY` form records:

- desired outcome and source need/incident;
- exact normative and artifact delta;
- behavior added, changed, removed, or intentionally preserved;
- affected interfaces, data, hazards, threats, controls, and assumptions;
- computed transitive impact and proposed evidence reuse;
- compatibility and migration/rollback plan;
- security, privacy, safety, operations, and supply-chain impact;
- estimated model, compute, verification, and human cost;
- owners, reviewers, authorities, dependencies, and deadline if externally imposed; and
- unresolved questions and reasons for rejection/rework.

| State | Minimum required information and authority |
|---|---|
| `PROPOSED` | Initiating event or desired outcome, frozen base catalog/workspace, accountable intake owner, observed symptom/source, affected service if known, and explicit unknowns. It may be created from a short bug report or incident. |
| `TRIAGED` | Provisional change class, initial impact boundary, discovery-coverage status, data/security/safety/availability screen, urgency, and owner. Unknown high-consequence scope blocks a low-risk route. |
| `MODELING/VALIDATING` | Proposed normative versus implementation-only delta, affected facets, alternatives, risk/compatibility/migration findings, and questions awaiting authority. |
| `READY` | Exact normative/artifact delta, complete declared impact plus discovery status, migration/rollback or forward-recovery plan, obligation/evidence/reuse plan, cost/budget, reviewers/authorities, and resolved implementation scope. Only `READY` grants ordinary implementation authority. |

State schemas reject premature claims of completeness but do not force an intake reporter to know the solution. Promotion is a guarded event; missing fields remain visible questions, not invented defaults.

Its assurance summary supports rework and exceptions:

```text
PROPOSED → TRIAGED → MODELING → VALIDATING → READY
    → SYNTHESIZING → VERIFYING → ASSURING → APPROVED
    → RELEASING → OBSERVING → CLOSED

At applicable states: REWORK, BLOCKED, REJECTED, CANCELLED,
WAIVER_REVIEW, EMERGENCY, ROLLED_BACK, or SUPERSEDED.
```

Status is derived from completed transitions and evidence. External issue trackers may synchronize the change ID and presentation state.

This summary is not a scalar project plan. The event log maintains orthogonal workstreams—intent/specification, architecture/risk, implementation, migration/data, verification/assurance, operations/documentation, and release/deployment—each with its own state, owner, dependency gates, leases, and reopen events. External project tools remain the scheduling, capacity, staffing, and calendar system of record; NullSpec owns semantic change identity, assurance state, and conflict-aware synchronization. A release gate reads the workstream events and artifacts, never a manually moved status label.

### 12.2 Causal deltas replace “every code change needs a spec change”

Before classifying a causal delta, an ordinary change uses one common path: bind a `ChangeProposal` to an immutable catalog/workspace base; capture the initiating need, incident, or material event; compute applicability, discovery coverage, and affected facets; obtain any required intent/risk decision; compile leased task packets; produce an exact candidate and migration/configuration set; run every newly applicable or invalidated obligation; aggregate counterevidence; seal through the staged identities in Section 5.2; deploy by exact envelope identity; and feed observations into current eligibility. A low-risk route may reduce required methods and human quorum through an executable profile, but it cannot skip identity, causal trace, unknown handling, or the gate explanation.

Common changes differ in what must be re-established:

| Change class | Normative delta | Minimum change-specific work |
|---|---|---|
| Feature or behavior removal | Usually yes: need, requirement, contract, risk, and acceptance changes. | Stakeholder authority validates the new/removed outcome; compatibility, hazards/threats, negative behavior, rollout, and consumer evidence follow the affected graph facets. |
| Implementation defect | Often no: link the incident/defect to an unchanged violated claim. | Reproduce the failure, establish oracle sensitivity with a regression/negative control, repair the earliest causal artifact, search sibling/common-cause exposure, and re-run invalidated evidence. If observed behavior was actually desired, that is a separate authorized normative change—not a retrospective rewrite. |
| Dependency, toolchain, base image, or model update | Usually no intended product behavior change, but material identity and assumptions change. | Re-resolve source/package and supplier identity; license, vulnerability, provenance, build, interface, behavior, resource, and consumer compatibility checks; independent rebuild when required; and current-eligibility impact for already deployed versions. |
| Schema, data, configuration, or infrastructure migration | Maybe: data/operating contracts and constraints often change even when user-visible behavior does not. | State pre/post invariants, mixed-version behavior, backup/restore and forward recovery, privacy/residency, capacity, irreversible points, reconciliation, staged deployment, and exact per-slice migration state. |
| Backport, revert, or forward fix | Normally inherits the original intent but targets a different baseline or transition. | Bind original causal change and exact destination baseline; independently recompute semantic impact, compatibility, migrations/state, evidence, current risks, and approval. A cherry-pick or source reversal never transfers admission. |
| Policy-qualified low-risk dependency batch | No intended behavior change; each material remains a separate change member. | Batch only when each identity, delta, evidence, and owner remains attributable and bisectable and all semantic, vulnerability, license, provenance, resource, build, and consumer checks pass. Any unknown, shared failure, or profile threshold exits that member or the batch from the fast lane. |

Migrations use a profile-tailorable operational state machine:

```text
PREPARED → EXPANDED → BACKFILLED → RECONCILED
         → CUTOVER → CONTRACTED → COMPLETE
```

Every transition binds schema/application versions, release and fleet slice, checkpoint/progress cursor, mixed-version invariant, reconciliation evidence, privacy/retention effect, retry/idempotency rule, irreversible boundary, and abort/rollback/forward-recovery guard. Failed or partially completed transitions remain explicit states; no deployer may infer `COMPLETE` from process exit alone.

The UI presents this as a change workspace with generated impact, missing-decision, evidence, and reviewer queues. It does not require authors to edit graph edges manually when a typed form, code/import adapter, or semantic diff can create a reviewable proposed edge. Rejected proposals and failed attempts remain visible, so “try again until green” cannot erase learning or adverse evidence.

Every changed derived or implementation artifact must trace to a causal change, but that cause is not always a behavioral requirement. Valid causes include:

- requirement, contract, control, or design change;
- corrected implementation defect under an unchanged requirement;
- generator/prompt/template correction;
- toolchain or dependency update;
- vulnerability remediation;
- build reproducibility repair;
- performance optimization preserving the contract;
- operational configuration or deployment change; and
- emergency containment.

The trace record prevents unexplained drift without rewriting a correct specification to rationalize an implementation bug.

### 12.3 Implementation zones

Each source area declares a policy:

| Zone | Edit policy | Typical use |
|---|---|---|
| **Generated** | Replaced from identified synthesis inputs; direct edits rejected unless converted to an emergency deviation. | Bounded adapters, repetitive modules, clients, configuration. |
| **Managed** | Agents or people may patch; every delta traces to a change and remains regenerable in principle. | Most application code during current model/cost constraints. |
| **Trusted core** | Deliberately handwritten or formally developed; stricter review and evidence; regeneration optional. | Safety kernel, policy engine, cryptographic boundary. |
| **External** | Not edited locally; exact source/digest/license/provenance plus wrapper contract and supplier policy. | Libraries, platforms, model services. |
| **Experimental** | Sandboxed and prohibited from production closure. | Spikes and design discovery. |

This resolves the conflict between the ideal of full regeneration and the present cost/feasibility of maintaining code. A project can raise its regeneration coverage over time without pretending every artifact is already synthesizable.

### 12.4 Regeneration protocol

For an approved change:

1. compute the impacted graph subgraph and strongly connected units;
2. snapshot the prior release and preserve accepted source/binaries/evidence;
3. invalidate affected task packets, derived artifacts, and evidence;
4. choose selective regeneration by default, with full clean reconstruction as a scheduled assurance exercise;
5. compile fresh packets from the new candidate graph;
6. synthesize bottom-up by dependency tiers, parallelizing independent units;
7. run local obligations before allowing a tier to feed its consumers;
8. run system/composition obligations on the assembled candidate;
9. compare behavior, interfaces, resource use, and provenance with the change intent;
10. build a new assurance target/evidence manifest, evaluate the gate, and obtain fresh approvals.

Different source after synthesis is acceptable only if all applicable claims are re-established. Byte-identical source is not required for behavioral synthesis repeatability; reproducible builds from the accepted source remain a separate goal.

A clean-reconstruction drill measures:

- percentage of source and configuration reconstructable from retained normative inputs;
- manual interventions and undocumented state;
- context/tool/model dependencies no longer available;
- time, token, compute, energy, and human cost;
- behavioral and performance equivalence; and
- evidence that had to be recreated.

The result is a trend and risk signal, not a ritual to delete working code.

### 12.5 Emergency change path

Critical systems must prioritize containment of harm over procedural purity. An authorized emergency patch may precede full specification reconciliation when delay is more dangerous. The emergency controller must:

- identify the incident, affected release, authorized responder, and exact patch;
- restrict scope and privileges;
- run the fastest mandatory safety/security smoke obligations;
- record an automatic time-bounded deviation and all skipped obligations;
- deploy through the safest available rollout/rollback mechanism;
- increase monitoring and define an expiry or reconciliation deadline; and
- create a required follow-up change that updates the appropriate graph artifacts, re-runs every newly applicable or invalidated obligation, and either replaces or formally adopts the patch.

An emergency path is not a bypass hidden from the assurance case and cannot mint an ordinary `ADMISSIBLE` release. It enters a named `PROVISIONAL_EMERGENCY` deployment state under a profile-defined maximum lifetime and nonwaivable minimum checks. Pre-issued, narrowly scoped offline credentials permit control-plane/identity-provider outage response; two-person control is required where consequence and availability permit. When the external witness is reachable, the event is anchored immediately; during the very outage being handled, a pre-provisioned local tamper-evident journal with protected monotonic sequence/clock and redundant custody is permitted, with a profile-bounded anchoring deadline and mismatch alarm on reconnection. Enhanced monitoring, explicit containment/rollback criteria, named reconciliation SLO, cumulative emergency-use limits, and independent post-event review are mandatory.

Expiry never blindly restores a known hazardous version. It forces an eligibility decision: reconcile and seal normally, continue only under renewed higher-authority risk acceptance and compensating controls, suspend/contain, or execute a separately validated rollback/forward-recovery plan. Failure to reconcile escalates automatically and remains visible as unresolved assurance debt.

### 12.6 Brownfield adoption

Existing systems cannot stop until a complete graph is written. NullSpec supports progressive capture:

1. inventory deployable artifacts, dependencies, owners, data, environments, and current tests;
2. establish a release baseline, SBOM, build/deployment identity, and major trust boundaries;
3. add critical hazards/threats, externally observable contracts, and runtime monitors first;
4. wrap legacy components with explicit interfaces and characterization evidence;
5. declare unknowns and technical/specification debt rather than inventing confidence;
6. require every new change to improve trace coverage in its impact area; and
7. convert high-change or high-risk modules into managed/generated units when value exceeds migration cost.

Legacy evidence retains its real strength and limitations. NullSpec must not relabel undocumented behavior as an approved requirement merely because it currently exists.

A formal `LegacyBaseline`/`OBSERVE_ONLY` mode prevents false NS1 closure. It records exact current artifact/deployment identity, owner and risk authority, known system/trust boundaries, critical data/assets, dependencies/SBOM where discoverable, existing tests and incidents, monitoring/rollback capability, imported-node confidence/provenance, declared coverage, unknowns, assurance debt budget, and timeboxed uplift plan. Characterization tests remain `ObservedBehavior` until a stakeholder approves the behavior as normative.

Existing operation may continue only under an explicit legacy eligibility decision; it is not certified by NullSpec. Every change must close the full rules for its changed/high-risk impact scope and improve a coverage ratchet whose denominators are frozen per risk stratum—never one weighted percentage that can hide a critical gap. It forbids regression in high-risk contract, hazard/threat, obligation, and discovery coverage; forbids a new high-severity unknown in the impacted closure; and requires the change to close one predeclared debt item or increase the evidenced confidence/coverage of a named item. A bounded legacy-risk authority may approve an exact time/use-limited exception, but debt-age, unknown-severity, and cumulative-exception thresholds automatically restrict or suspend eligibility. Profile policy sets minimum controls and review cadence. Importers never invent authority: low-confidence extraction creates questions and discovery facts, not requirements.

### 12.7 Supply-chain and rebuild identity

A build-material manifest closed under the selected recipe, material registry, and discovery adapters covers source revisions, generated inputs, dependency source/package digests, compilers/linkers/interpreters, build scripts/plugins, base images, operating system/kernel, relevant firmware/hardware target, environment variables, network-fetched material, timestamps/randomness seeds, and signing steps. Undeclared network input makes the build non-hermetic. The record never claims that unobservable supplier internals were captured. When dependency source or hosted-model internals are unavailable, the record says so and profile policy limits the claims/reuse permitted.

Build equivalence is profile- and artifact-class-specific: byte identity is the default for unsigned binaries/packages and OCI/image content; signatures/timestamps may be detached and compared under a specified normalization; any weaker semantic equivalence predicate is versioned, justified, and separately evidenced. Higher profiles require rebuilds by an independently administered environment and compare both artifact and bounded material manifests. Registry mirrors, offline tool/evidence export, long-term schema/canonicalizer preservation, key lifecycle, and “as-of” trust/feed snapshots make historical decisions independently recomputable while required payloads remain retained; tombstones identify any replay loss after authorized deletion.

Key compromise, evidence-store corruption/loss, newly disclosed vulnerability, malicious package/registry event, supplier compromise/end-of-support, or regulator/customer notice enters as signed counterevidence. The graph locates every affected target/release/deployment; selection or current use of the affected trust/dependency identity is suspended while the immutable identity remains historical; present eligibility is recomputed; required parties are notified; keys/materials are rotated or replaced; evidence is restored/reproduced; and reapproval or containment occurs under the applicable incident policy. Historical envelopes remain preserved with the later counterevidence linked.

## 13. Human usability and project operation

NullSpec succeeds only if people can understand and change the system without becoming graph-database experts.

### 13.1 Authoring experience

The authoring surface should support three synchronized views over the same canonical nodes:

- **Guided form/wizard:** prompts for outcome, boundary, normal behavior, failure behavior, hazards, assumptions, owner, and evidence method; ideal for occasional contributors.
- **Text/YAML editor:** fast, reviewable, version-controlled authoring with schema completion and stable IDs.
- **Graph/assurance view:** shows trace paths, impact, unresolved obligations, assumptions, risks, and evidence without forcing users to read every file.

Narrative explanation is generated from structured records and can embed authored rationale. Generated prose is never a second normative copy.

All edits compile through the same node/edge transaction. Form and graph views may edit only fields they can round-trip losslessly; unsupported extension data is preserved and shown read-only, never dropped. Concurrent edits merge on semantic IDs/facets against a shared base catalog; unresolved semantic conflicts block publication. External trackers/service catalogs have field-level authority maps and idempotent synchronization—NullSpec owns assurance semantics, while those systems may own scheduling, staffing, or operational inventory.

### 13.2 Explainable gates

Every failed gate should answer:

1. which rule failed and which profile required it;
2. which exact node, edge, artifact, or evidence record was evaluated;
3. the path from release root to the failing obligation;
4. the expected and observed value;
5. whether the result is failure, error, inconclusive, missing, stale, or unauthorized waiver;
6. which upstream change invalidated prior evidence; and
7. safe remediation options without automatically weakening the rule.

“Policy failed” and “ask a larger model” are not acceptable explanations.

### 13.3 Parallel work and semantic merge

Agents and teams lease graph scopes, not merely files. Two changes conflict if they modify overlapping semantic facets of the same contract, assumption, state owner, resource budget, control, or evidence method—even if Git reports no line conflict. Conversely, independent components in the same file can be safely separated after canonical compilation.

The merge planner should:

- compare base and candidate graph revisions;
- detect overlapping applicability and invalidation facets;
- recompute combined impact and resource budgets;
- invalidate evidence against the merged result, not each branch independently;
- identify required cross-owner review; and
- generate a merge-specific task packet and verification plan.

### 13.4 Useful management metrics

NullSpec should report outcomes, not reward artifact volume:

- time and total cost from approved intent to admissible release;
- first-pass and eventual gate yield by task/model/profile;
- cost per accepted obligation and per released change;
- escaped defects and incidents by missing/incorrect causal artifact;
- open hazard/threat/control and waiver debt by severity/age;
- orphan, conflict, stale-evidence, and unmonitored-assumption counts;
- percentage of assurance-target artifacts with exact provenance and reproducible-build evidence;
- clean-reconstruction coverage, cost, and manual interventions;
- evidence reuse rate with invalidation accuracy audits;
- model routing success, escalation, and human rework by task class;
- mean time to detect, contain, recover, and reconcile incidents; and
- reviewer workload and false-positive/exception rates.

Test count, token count, lines generated, and graph-node count are diagnostics, not success metrics. Denominators and task/risk/complexity strata are stable and immutable; uncertainty/confidence is reported; every optimization metric has an escape-risk and quality guardrail; random audits test omitted dependencies and weak evidence. No single metric is used directly as a performance reward. Teams must not improve a dashboard by splitting claims, weakening predicates, relabeling task classes, omitting validity inputs, or adding low-value tests.

### 13.5 Authority, reviewer load, and adoption evidence

`AuthorityPolicy` defines principals, roles, decision types, scope, quorum, delegation depth/expiry, substitutes, separation of duties, competence requirements, conflicts of interest, revocation, succession, and emergency authority. Group ownership always resolves to an on-call accountable delegate with expiry/health checks. Standard RACI templates cover requirement validation, design, implementation, oracle/evidence, risk acceptance, release, operation, incident, and retirement.

Review packets are risk- and materiality-ranked: exact semantic delta, affected claims/risks, counterevidence, invalidated/reused evidence, conflicts, decision requested, and time budget appear before supporting detail. Policies set review service levels, maximum concurrent load, required substitute/escalation, false-positive tolerance, and independent sampling. Accessibility and training are measured obligations, not assumed competence.

Every profile publishes an allowed/forbidden role-combination matrix, default quorum by materiality, and review-reuse/batch predicate. NS1 may combine author/implementer roles and use automated evidence plus one accountable reviewer for a low-risk, oracle-strong change; it may not combine implementer with the sole oracle/evidence reviewer or risk/release authority when the profile requires separation. Review reuse has a complete fingerprint over target facets, decision requested, competence/conflict state, materiality, source information, and validity events. Unchanged material may collapse to digest-verifiable summaries; changed/adverse material never does. Appeals and disagreements enter `CONTESTED → ESCALATED → DECIDED/UNKNOWN`; no qualified reviewer or missed service level yields `UNKNOWN`, never implicit approval.

Usability, reviewer burden, false-positive rate, and time-to-value are empirical Phase 1 exit criteria. Before data are observed, pilots preselect an ordinary feature, defect, dependency update, migration, emergency, and brownfield class and register metric definitions, frozen baselines, task/risk strata, sample size/power, confidence or noninferiority margin, observation window, numeric threshold, owner, fixed/amortized TCO allocation, guardrails, and stop decision. No mandatory assurance, security, privacy, or safety guardrail may regress. A retrospectively chosen winning class is insufficient: if the preregistered portfolio does not meet its adoption threshold or cannot show credible impact-detection/evidence-reuse/rework value, the design is simplified, narrowed, or stopped.

## 14. Reference repository and command model

### 14.1 Proposed layout

This layout is illustrative; semantics are normative, directory names are not:

```text
repo/
├── nullspec/
│   ├── constitution.yaml       # project-wide authority, profiles, core rules
│   ├── system/                 # boundary, stakeholders, envelopes, assumptions
│   ├── needs/
│   ├── risks/                  # losses, hazards, threats, failure modes
│   ├── requirements/
│   ├── architecture/           # components, contracts, states, data, budgets
│   ├── controls/               # safety, security, privacy, operational policy
│   ├── assurance/              # claims, obligations, arguments, tool policies
│   ├── operations/             # signals, alerts, runbooks, recovery
│   ├── changes/
│   ├── deviations/
│   ├── overlays/               # domain/organization profiles and mappings
│   └── releases/               # signed immutable release manifests/pointers
├── src/                        # generated, managed, and trusted-core zones
├── tests/                      # authored and generated evidence producers
├── models/                     # formal models and conformance fixtures
├── build/                      # hermetic recipes and dependency locks
└── .nullspec/
    ├── ir/                     # generated canonical IR
    ├── index/                  # rebuildable query index
    ├── packets/                # generated task packets/manifests
    ├── reports/                # generated impact and gate explanations
    └── cache/                  # disposable local cache
```

Large evidence blobs should normally live in an append-only content-addressed evidence store; Git retains signed manifests, digests, metadata, and durable links. The evidence-store backend is replaceable as long as retention, authenticity, availability, and export requirements hold.

Attempt IDs, immutable metadata/digests, adverse-result history, invalidations, and signed deletion tombstones remain according to the governing records policy. Payloads may be encrypted, moved across storage tiers, expired, or crypto-erased only under declared retention/deletion authority; the resulting replay/reuse limit is explicit. Quota, durability, or backpressure failure cannot drop an attempt: issuance fails before execution or a durable terminal `ERROR` is recorded in a permitted local spool and later reconciled. A fork/gap blocks evaluation.

Authoring records under `nullspec/` and signed release/evidence manifests are version controlled. `.nullspec/ir`, indexes, and reports are reproducibly generated and normally ignored as caches; a sealed release exports its canonical IR bundle to content-addressed storage. Task packets/transcripts follow classification and retention policy and may be encrypted or deliberately not retained beyond their signed manifest. No derived database or cache becomes an independent authority.

The control plane has profile-specific availability, integrity, RPO/RTO, scale, latency, evidence-volume, and offline-operation objectives. Read-only catalog/evidence export and an independent evaluator must survive primary-service loss. Signing and evidence services use replicated backups, restore drills, and defined degraded modes. A control-plane outage blocks ordinary sealing when required truth inputs are unavailable but must not block the narrowly preauthorized emergency containment path.

The profile publishes an exact degraded-operation matrix; the default is:

| Required dependency unavailable | Local author/lint | Verification/evidence | Ordinary seal | New deployment | Continued operation | Emergency containment |
|---|---|---|---|---|---|---|
| Primary catalog/index service | Allowed from a signed local export; publication waits. | Allowed only from the complete frozen export and durable log. | Blocked unless a separately qualified offline evaluator has every input and authority service. | Existing sealed envelope only if current eligibility can be established. | Eligibility policy over local monitored facts; missing inputs become `UNKNOWN`. | Preauthorized offline path and journal. |
| Evidence/attempt-log store | Allowed. | No accepted new attempt without durable issuance/terminal recording; a policy-approved spool remains visibly pending. | Blocked. | Existing envelope only. | Allowed while current eligibility inputs remain available; evidence-loss event may restrict. | Minimum local checks and journal; reconcile later. |
| Signer, trusted time, or authority service | Allowed; unsigned proposals remain drafts. | Tool execution may continue with durable records. | Blocked. | Existing envelope only when its trust/current-eligibility rules pass. | Policy maps revocation/time uncertainty; never assumes validity. | Narrow offline credentials/quorum only. |
| Vulnerability/threat/supplier feed | Allowed. | Unaffected methods may run. | Allowed only within profile-specific last-known-good TTL/coverage; otherwise `UNKNOWN`. | Same. | `UNKNOWN` maps to restriction/degradation/suspension or bounded exception. | Allowed only for containment with recorded stale inputs. |
| Critical monitor/telemetry | Allowed. | Release-time monitor tests may run. | Cannot claim runtime readiness if the prerequisite is missing. | Blocked or provisional only under explicit policy. | `UNKNOWN`; restrict/degrade/suspend. | Local enhanced monitoring or containment required. |
| Selected model/provider | Human/different eligible tooling may author. | Deterministic evidence services are unaffected. | Unaffected once target/evidence are ready. | Unaffected for an existing envelope. | Unaffected unless the runtime product depends on that provider. | Failover creates a new packet/lease or uses manual containment. |

Last-known-good data always carries source, cutoff, coverage, and profile TTL and remains visibly stale as it ages. Unavailability never converts cached data into current truth.

### 14.2 Proposed commands

```text
nullspec init                 create a project constitution and schema lock
nullspec change new --type <feature|defect|dependency|migration>
                              create a typed proposal from a frozen base
nullspec change diff|status|submit
                              explain semantic delta, readiness, and promotion
nullspec baseline discover|import|seal|debt
                              build and govern a LegacyBaseline
nullspec review plan|decide   compile a review packet or signed decision
nullspec migration record    record a migration transition/checkpoint
nullspec lint                 structural and local semantic validation
nullspec compile              build canonical IR and resolved constraints
nullspec graph query          inspect typed relationships and closure
nullspec impact <change>      compute affected artifacts, evidence, owners, cost
nullspec packet <target>      compile and explain an agent task packet
nullspec verify plan <scope>  freeze applicable obligations and adapter plan
nullspec verify run <plan>    execute versioned adapters in their sandboxes
nullspec evidence ingest      validate/attest atomic external evidence records
nullspec explain <rule|id>    show authority, trace, failure, and remediation
nullspec release plan         freeze/inspect target and missing obligations
nullspec release assess       freeze cutoff/trust and emit technical assessment
nullspec release exception plan|decide
                              review/sign decisions against assessment digest
nullspec release evaluate     freeze exception manifest and emit gate decision
nullspec release seal         verify signed decision and emit release envelope
nullspec drift                compare deployed observations with the release envelope
nullspec eligibility          recompute present deploy/continue eligibility
nullspec reconstruct          run and score a clean-reconstruction exercise
```

The CLI must emit stable structured output in addition to human text. It generates stable IDs and digests, supplies state-appropriate templates, reports source-span diagnostics, labels confidence on imported edge suggestions, shows semantic rather than text-only diffs, and never requires a person to author a digest. Assessment/evaluation/sealing commands support `--explain`; mutating commands define an explicit plan/dry-run where meaningful. `verify plan` freezes the assurance-target digest before attempts run. `release assess` fixes the witnessed log/evidence cutoff, assessment instant/trust, assurance-case instance, and technical assessment. Exception authorities then decide against that immutable assessment. `release evaluate` freezes the exception manifest and gate instant/trust, revalidates assessment freshness, and emits the gate. `release seal` transactionally recomputes the frozen target and verifies every signed decision input unchanged; it cannot choose new assessment or gate inputs. Verifier adapters have versioned input/output contracts and separate execution sandboxes. The initial kernel should avoid embedding a particular model vendor, CI service, programming language, or project-management tool.

### 14.3 Identity and versioning layers

NullSpec separates identities that the historical draft conflated:

| Identity | Rule |
|---|---|
| Proposal/publication | Date version such as this `v2026-07-08`. |
| Schema/dialect | Explicit compatibility version such as `nullspec.dev/v0alpha1`; validator refuses unknown required semantics. |
| Node/edge revision | Branch-local human ordinal is an authoring aid outside IR identity; cryptographic digest of the pinned canonical projection forms the `CompiledRef`. Catalog decisions select lifecycle state externally. |
| Contract/API version | Human-facing compatibility label, informed by semantic analysis but never treated as proof. |
| Dependency/tool/local model | Exact material/runtime digest plus configuration; authoring ranges resolve exactly in the assurance target. |
| Hosted model/external service | Provider, endpoint, declared version, parameters, time, response metadata, qualification profile, and behavioral fingerprint. It is explicitly not claimed to identify hidden weights/runtime exactly. |
| Release | Product version plus staged assurance-target, evidence-manifest, assurance-case, technical-assessment, exception-manifest, gate-decision, approval, seal-verification, and release-envelope digests and deployment profile. |
| Evidence | Unsigned canonical payload digest plus detached attestation envelope, exact subject/input/tool identities, witnessed attempt-log membership, and later validity events. |
| Eligibility | Release envelope + exact deployment slice + witnessed operational checkpoint + feed/fact/trust snapshots + policy/evaluator + trusted instant. |

Wall-clock timestamps support audit and freshness; they are not sufficient artifact identity.

### 14.4 Conformance targets and interoperability boundary

Conformance is claimed by role, protocol version, and profile—not for a product by implication. A claim names the implemented conformance target, supported node/edge/predicate namespaces, canonicalization and evaluator versions, profile bundle, passed fixture-suite digest, deviations, and unsupported optional behavior. Unknown required core or extension semantics fail closed. Passing these protocol fixtures establishes interoperability with the declared rules; it does not certify a system, validate its intent, or prove the conforming implementation secure.

| Conformance target | Required externally testable behavior |
|---|---|
| **Authoring producer/synchronizer** | Emits schema-valid source with stable semantic IDs and explicit provenance; preserves unowned fields/comments through its declared round-trip contract; exposes proposed semantic merges and authority conflicts rather than silently resolving them. |
| **Strict compiler/canonicalizer** | Applies the pinned loader, schema, defaults, reference resolution, Unicode/number/time/blob rules, and canonical bytes; emits immutable revisions and a reproducible catalog/IR bundle; rejects every malformed, duplicate, unresolved, or unknown-required fixture. |
| **Graph and gate evaluator** | Implements the canonical applicability enum/AST, overlay merge/join algebra, per-stage traversal matrix, result lattices, evidence-bundle truth tables, counterevidence, validity fingerprints, exception limits, and deterministic explanation ordering; matches golden positive and negative vectors. |
| **Task-packet compiler** | Resolves the frozen base and change lineage, registered context closure, discovery status, trust/salience channels, exclusions/reasons, capability policy, budgets, and packet digest; demonstrates packet reconstruction and sandbox-policy handoff from fixtures. |
| **Evidence producer/ingestor** | Durably issues every attempt ID, records terminal/nonterminal outcomes under the method schema, binds exact target/obligation/subjects/oracle/inputs/environment/lineage/raw output, hashes the unsigned payload, and emits a detached attestation; cannot self-assert independence, omit an issued attempt, or silently replace a record. |
| **Release/authority service** | Freezes target and witnessed evidence cutoff at their proper stages, constructs target/case/technical/exception/gate/approval/seal/release identities without self-reference, verifies trust/quorum/delegation/separation and nonwaivable rules, and emits portable signed envelopes and explanations. |
| **Deployment/eligibility agent** | Admits only exact envelope artifact/configuration identities, records rollout/migration slices, verifies monitor/response prerequisites, and evaluates the frozen eligibility tuple, event checkpoint, total lattice, and provisional states without rewriting historical admission. |
| **Independent reader/exporter** | Reconstructs a named historical decision from the portable bundle without a vendor database, verifies signatures/digests and missing/deleted payload tombstones, and clearly distinguishes envelope verification, substantive replay, rule result, judgment, and unresolved unknown. |

The reference kernel must publish versioned schemas, registry and stage/direction data, expression grammar/four-valued truth tables, overlay join fixtures, state-transition tables, canonical byte vectors, closure/impact fixtures, witnessed-log gaps/forks, evidence aggregate/conflict/invalidation fixtures, exception/hash-cycle fixtures, authority/time/revocation fixtures, packet/adversarial-path fixtures, staged-seal and eligibility-event vectors, and cross-implementation differential tests. At least two independently implemented evaluators must agree on the Phase 1 corpus before the protocol is called interoperable.

## 15. Implementation roadmap

NullSpec should be built as a sequence of thin, falsifiable end-to-end increments rather than isolated kernel pieces or an attempt to encode every critical-system standard at once.

Before each pilot, its owner publishes a signed scorecard with metric definitions, frozen comparator, preselected task/risk strata, sample size/power rationale, confidence/noninferiority margins, observation window, numeric thresholds, fixed/amortized TCO allocation, and stop/rollback decision. Initial Phase 1 targets—revisable only in Phase 0 before outcome data—are: 100% of supported seeded P0 omissions and evidence-binding/reuse faults yield the expected non-green reason; gate-yield lower confidence bound is no worse than 5 percentage points below baseline; adjudicated false-block rate is at most 5%; median author-plus-review time is no more than 20% above baseline across the whole preregistered portfolio; at least two preselected ordinary change classes reduce total lead time or TCO by 10% without a guardrail regression; and a 90-day delayed audit shows no increase in escaped high-severity defects. Infeasible power or base-rate assumptions trigger a longer/narrower pilot, not a favorable conclusion.

### Phase 0 — Blocking semantic and trust decisions

Before interoperable code, accountable owners approve date-bounded ADRs for:

- product/conformance boundary and normative vocabulary;
- strict loader, canonical bytes, hash/domain-separation, immutable node/edge/catalog identity, and schema evolution;
- minimal kind/edge registry, stage/direction matrix, extension registration, applicability/fact AST, overlay merge/join algebra, and fail-closed unknown behavior;
- attempt-log/evidence/bundle/defeater algebra, complete validity fingerprint, staged target/case/technical/exception/gate/approval/seal/release identities, and historical/current-time semantics;
- authority/delegation/separation, root-of-trust/key/time/revocation, evidence storage/export/privacy/deletion, and control-plane threat model;
- executable NS0/NS1 rule packs, legacy baseline, nonwaivable rules, and emergency authority; and
- conformance corpus with public golden cases plus independently held/adversarial cases.

**Exit:** Two independent evaluators and reviewers produce identical canonical digests, closure, result lattice, and explanations for the public corpus; held-out cases expose no divergent semantic interpretation; every unresolved decision is explicitly phase-blocking rather than deferred.

### Phase 1 — One thin author-to-runtime NS1 slice

For one repository, one small networked service, and one deployment profile, build the minimum complete path:

```text
author/catalog → canonical IR → impact → minimal task packet/fixed route
→ candidate → test/SBOM/deployment-policy evidence adapters
→ witnessed attempt log + evidence/defeaters → technical/exception/gate
→ approval/seal
→ ephemeral deployment identity → drift/eligibility → offline export/recompute
```

The service includes one API, persistent migration, listener authorization, authentication/data flow, failure/degraded response, telemetry, and rollback/forward recovery. The fixed route can use existing agents; learned routing waits. Seed and hold back omissions, wrong-subject evidence, stale/revoked/contradictory evidence, digest tampering, policy/waiver abuse, dependency and migration faults, prompt injection, collector blindness, deployment substitution, and runtime drift.

**Exit:** Independent evaluators agree; every held-out blocker and reuse mismatch produces the right non-green result/reason; a real brownfield change uses `LegacyBaseline` without laundering observations into requirements; packet discovery catches supported seeded omissions; a clean offline machine recomputes the historical decision while required payloads are retained; and the preregistered portfolio meets its usability, gate-yield, false-block, delayed-outcome, lead-time, and full-TCO thresholds.

### Phase 2 — Kernel hardening and interoperability

Add differential/reference implementations, schema and extension migration, catalog branching/federation, trust/key recovery, transparency witness, independent rebuild, evidence disaster recovery, semantic merge, hidden-fault rotation, adapter conformance, performance/load testing, and usable failure/remediation views.

Initial falsifiable budgets for the reference environment are: 25,000 nodes, 250,000 edges, and 100,000 atomic evidence records; p95 local incremental structural lint under 2 seconds for a 1,000-node changed scope; canonical full compile/evaluate under 30 seconds excluding evidence execution; p95 impact query under 5 seconds; p95 NullSpec control-plane overhead on an unchanged-evidence CI path under 60 seconds; release seal verification under 30 seconds after local materialization; offline decision recomputation under 60 seconds; no loss of sealed manifests (`RPO 0`) and a four-hour recovery objective. Incremental/cache results are differentially compared with clean full recomputation on every conformance build and sampled in production. Phase 0 may revise budgets with documented workload evidence before measurements.

**Exit:** Independent implementations interoperate across schema/catalog migration, meet the preregistered latency/load/recovery budgets, restore from loss, reject rollback/freeze and compromised-key fixtures, and complete usability pilots within their preregistered review-load/false-positive bounds.

### Phase 3 — Context qualification and cost routing

Harden dual-certified task packets, salience/trust channels, content query, capability sandbox, leases/stale-result rejection, change-lineage budgets, model profiles, sealed qualification sets, drift canaries, forecast/actual ledger, correlated-retry stopping, and adapters for at least one local/small and one frontier model.

**Exit:** No packet silently truncates registered closure; discovery unknowns are visible; sandbox escape and instruction-injection fixtures fail; qualification confidence and drift rules suspend ineligible routes; cold-start/failover creates the required conservative route/new packet; and the route meets the preregistered cost/quality margin across its preselected task classes without reducing gate yield or increasing delayed escaped defects. Otherwise learned routing is stopped and fixed routing retained.

### Phase 4 — Runtime assurance, emergencies, and NS2

Add monitor-of-monitor assurance, fleet/partial rollout, current eligibility, incident and vulnerability/supplier/key events, offline break-glass, independent emergency reconciliation, irreversible-migration recovery, NS2 diversity/independence/fault injection, and multi-organization transfer.

**Exit:** Before injection, each scenario registers numeric detection, containment, recovery, journal-anchoring, and reconciliation SLOs. Injected monitor loss or operational violation creates `UNKNOWN/SUSPENDED` as policy requires and meets those SLOs; mitigation response is observed and checked; the control-plane-outage emergency path enters `PROVISIONAL_EMERGENCY`, contains and reconciles the incident without creating an ordinary green release; supplier/key compromise updates eligibility while preserving historical admission.

### Phase 5 — Qualified domain overlay

Choose one domain only after its qualified experts, exact controlled sources, clause/objective mapping, competence/independence rules, tool qualification needs, and regulator/customer engagement are available. Add NS3 mechanisms only where the domain assurance plan requires them.

**Exit:** Independent domain experts approve the mapping and explicitly state what compliance/certification credit is and is not claimed; a third-party implementation passes the overlay conformance corpus.

### What not to build first

Do not begin with a universal code generator, a graphical graph editor, automatic import of every standard, a marketplace of model prompts, or claims of life-safety certification. The kernel's identity, closure, invalidation, evidence, and explanation semantics are the differentiator. Code generation can initially be an adapter over existing agents.

## 16. Expected failure modes of NullSpec itself

NullSpec is a control system and can fail systematically. Its own threat and hazard model must include:

| Failure mode | Consequence | Required defense |
|---|---|---|
| Important intent/hazard is omitted | A perfectly closed graph justifies the wrong system. | Independent stakeholder/hazard validation, red-team discovery, operational feedback, explicit scope/nonclaims, and residual-risk authority. |
| Prose masquerades as a machine predicate | Gates appear deterministic but still rely on model interpretation. | Typed predicate/evaluator semantics; review obligations for judgment; fail closed on unknown semantics. |
| Spec, test, and code share one model's mistake | Correlated evidence produces false confidence. | Diverse methods, lineage-aware independence, mutation/negative controls, and human/domain review for high risk. |
| Validator or policy engine is wrong/compromised | Invalid releases receive a valid-looking decision. | Small trusted kernel, pinned binaries, conformance corpus, signed provenance, independent evaluator, and tool qualification by profile. |
| Evidence is valid but bound to the wrong subject | Stale or substitute artifacts enter a release. | Exact digests, resolved target sets, environment identity, attested execution, and closure recomputation. |
| Evidence producer selectively uploads only passes | Gate appears green despite failed, abandoned, or missing attempts. | Preregistered/runner-issued attempt IDs, durable terminal records, witnessed log roots/cutoffs, fork/gap detection, and adverse-result invalidation rules. |
| Candidate selects an older approved catalog | Revoked controls or hazards disappear through freeze/rollback. | Authority-designated environment head, verified transition chain, anti-rollback invariant, explicit scoped rollback authorization, and current eligibility. |
| Evidence payload is deleted while replay is promised | Signatures still verify but substantive historical evaluation cannot be reproduced. | Signed tombstone/counterevent, separate envelope-versus-substance claims, reuse/eligibility `UNKNOWN`, and regeneration where required. |
| Waivers become permanent policy | Risk accumulates behind green dashboards. | Time/condition bounds, visible waiver debt, authority separation, compensating controls, and fail-closed expiry. |
| Graph authoring becomes bureaucracy | Teams bypass or game the system. | Progressive capture, generated views, excellent explanations, risk-based profiles, reusable controls, and measurement of author/review burden. |
| Modules are over-fragmented for context size | Composition defects and interface overhead dominate. | Cohesion/coupling checks, context-fit metrics, system obligations, and joint units for unavoidable cycles. |
| Model/provider changes silently | Prior qualification and synthesis assumptions stop applying. | Exact profile identity, expiry/requalification triggers, portable packets, retained accepted source, and provider-independent gates. |
| Cheap retry loops consume more than escalation | Cost and latency grow without assurance. | Expected-total-cost routing, hard budgets, progress detection, and escalation thresholds. |
| Context packets leak sensitive material | Model routing creates a data breach. | Classification-aware slicing, minimization, redaction/tokenization where valid, provider policy, sandboxing, and local-only routes when required. |
| Metrics are gamed | More nodes/tests look healthy while confidence falls. | Outcome metrics, random audit of evidence quality, anti-gaming review, and no release credit for artifact quantity alone. |
| Runtime leaves the assurance envelope | Release evidence is no longer relevant. | Monitored assumptions/configuration, declared response, deployment eligibility revocation, incident linkage, and reapproval. |
| Generic profile is marketed as certification | Customers receive a false compliance claim. | Explicit overlay scope, edition locks, qualified assessors, regulator-specific evidence, and prohibited unsupported claims. |

Likely gaming requires paired controls:

| Gaming attempt | Detection/control |
|---|---|
| Omit an edge, validity input, hazard, or entire node and then claim closure/reuse | Independent discovery coverage, full catalog applicability, method-generated fingerprint fields, random audit, and explicit unknown state. |
| Label risky behavior external, assumed, unspecified, or out of scope | Independent boundary review, named domain risk authority, cumulative exclusions, and end-to-end effect analysis. |
| Rerun until one pass and omit failures | Runner-issued immutable attempt IDs, append-only manifest, counterevidence aggregation, and supersession rationale. |
| Launder independence through another session/model alias/reviewer | Computed lineage and controlling-principal graph, competence/conflict records, and separation-of-duty audit. |
| Split tasks to reset cost/retry limits or criticality | Budgets and rigor keyed to causal change/end-to-end claim and descendant lineage, not files/tasks. |
| Downgrade data classification to reach a cheaper hosted model | Independent DLP/classification adapter and data-owner approval; output inherits/upgrades classification. |
| Use serial waivers or emergency mode | Cumulative waiver/emergency debt, renewal/use limits, higher-authority review, and externally witnessed reconciliation. |
| Escape packet scope through symlink, generator, build script, subprocess, or network | Capability sandbox plus complete post-run effect diff and undeclared-material rejection. |
| Put agent instructions in rationale, dependency docs, test output, or logs | Typed trust channels, quoting/escaping, instruction-source allowlist, and prompt-injection fixtures. |
| Treat missing telemetry as no violation | Heartbeat/coverage/freshness facts, explicit `UNKNOWN`, monitor-of-monitor, and eligibility policy. |
| Narrow “production-equivalent” until evidence passes | Versioned environment-equivalence obligation and post-deploy identity/drift comparison. |
| Optimize first-pass yield by submitting easy work | Stable risk/complexity strata, immutable task labels, confidence intervals, and paired escape/rework metrics. |

The NullSpec kernel and governance are therefore themselves a NullSpec system and should be subjected to independent evaluation. Dogfooding is useful, but circular self-approval is not.

## 17. Resolved tensions and open decisions

### 17.1 Resolved by this proposal

| Tension in the source material | Resolution |
|---|---|
| “Perfect/no-bug first release” versus real critical-system practice | Target justified confidence and accepted residual risk for an exact configuration and envelope; never universal perfection. |
| Code is disposable versus audit/reproducibility | Code is replaceable as authority but released source/binaries remain immutable identified release artifacts; evidence and assurance history are separate durable records subject to declared retention. |
| Delete/regenerate everything versus current cost and model limits | Declare generated, managed, trusted-core, external, and emergency zones; selective regeneration is default. |
| Tests as the only proof | Use typed verification obligations and heterogeneous evidence; tests are one method. |
| Every test fails on a stub | Use claim-specific positive/negative controls, mutation, and oracle validation. |
| Spec-first versus implementation bug fixes | Every delta needs a causal record; a correct requirement need not change when implementation was wrong. |
| Security designed first but gated only at the end | Security/privacy/safety obligations are continuous graph constraints and evidence, with staged technical/exception/gate/approval evaluation before release. |
| One monolithic complete spec | Use linked artifacts with explicit semantics, applicability, unknowns, assumptions, and permitted nondeterminism. |
| Smaller modules are always better | Optimize cohesive, low-coupling, independently verifiable context units—not file count. |
| Large models plan and small models implement | Route the lowest-cost empirically qualified model under task, risk, context, data, and independence constraints. |
| SQLite registry as authority | Version-controlled source artifacts compile into a canonical IR; indexes/databases are derived and rebuildable. |
| Computed semver proves compatibility | Compatibility is a semantic claim supported by consumer/contract analysis and accountable approval. |
| Folder Kanban is the project system | Change state is typed and graph-native; external PM tools can mirror it. |
| Hash chain means immutable audit | Hash chains detect some tampering; stronger integrity requires a threat model, protected signing/anchoring, access controls, and redundancy. |
| Unconstrained assurance thought experiment versus cost-conscious production | Preserve the assurance ideal, then tailor rigor and route work using explicit total-cost/risk policy. |

### 17.2 Decisions still needed

These do not invalidate the concept, but several are hard blockers for an interoperable v0alpha. They must become owned ADRs, not indefinite questions:

1. **Canonical product name and casing.** The repository uses NullSPEC, NullSpec, and null spec. This proposal recommends **NullSpec**.
2. **Product boundary.** Is NullSpec primarily an open specification/protocol, a reference CLI, a hosted assurance platform, an agent skill/workflow, or a layered combination? Recommended: open semantic protocol plus reference kernel first.
3. **First target profile and domain.** Recommended: NS1 production software with security/availability impact, exercised with NS2-style hazard and fault mechanisms; do not begin by claiming life-safety suitability.
4. **Canonical predicate and policy language.** JSON Schema plus a small NullSpec expression AST is the conservative kernel. CUE/OPA/formal-language adapters can follow after conformance semantics are fixed.
5. **Catalog approval model.** Decide how semantic IDs map to approved immutable revisions, who can approve each risk class, and how multi-organization authority is delegated.
6. **Evidence storage and cryptographic trust.** Choose content-addressed storage, signing identities, timestamp/expiry model, key recovery/revocation, and offline export requirements.
7. **Regeneration target.** Set initial goals by zone and economics rather than asserting 100%. Define which components must pass clean reconstruction and at what cadence.
8. **Model provenance/privacy retention.** Decide whether full prompts/trajectories, only packet/result manifests, or redacted/encrypted records are retained for each data class.
9. **First domain overlay.** Security (NIST SSDF/OSCAL), general systems engineering, medical, aviation, automotive, or another domain each implies different experts and conformance artifacts.
10. **Licensing and extension governance.** Define how third parties register node/edge/predicate types without fragmenting release semantics.
11. **Meaning of “Null.”** Recommended technical meaning: implementation authority can be reduced to null while the durable system record remains sufficient to synthesize and independently accept a replacement within a declared scope. This should be validated as product language before it becomes normative.

| Decision | Accountable owner role | Recommended default | Required by |
|---|---|---|---|
| Name, meaning, product/conformance boundary | Product owner + standards chair | `NullSpec`; open semantic protocol and reference kernel | Phase 0 exit |
| Initial target and profile | System/risk owner | One NS1 non-life-safety reference service; exercise NS2-style faults without claiming NS2 | Phase 0 exit |
| Predicate, canonicalization, identity, catalog, extension rules | Kernel technical lead + independent reviewer | Small typed AST; strict YAML/JSON to pinned canonical JSON; digest-resolved refs; fail-closed extensions | Phase 0 exit |
| Authority, evidence, trust, storage, privacy/deletion | Governance, security, privacy, and records authorities | Detached decisions, offline roots/short-lived keys, encrypted CAS payloads, export/crypto-erasure | Phase 0 exit |
| Model provenance/retention | Data/privacy owner + agent platform owner | Manifest and behavioral fingerprint required; payload retention by classification; hosted models treated as mutable services | Phase 0 exit |
| Regeneration coverage/economics | Engineering owner | Selective managed/generated zones with measured Null Reconstruction Test | Phase 1 exit |
| First regulated/domain overlay | Qualified domain assurance owner | Defer selection until experts and controlled sources exist | Before Phase 5 |
| Extension licensing/governance | Standards chair + legal | Namespaced registry, semantic review, conformance fixtures, nonfragmentation rule | Phase 0 exit |

## 18. Relationship to existing work

NullSpec is a proposed synthesis. It should not claim that traceability, formal methods, policy as code, assurance cases, reproducible builds, supply-chain attestations, model routing, or generated code are individually new. Its proposed differentiator is their integration into one content-addressed claim/evidence graph that also compiles agent context, enforces cost/risk routing, calculates evidence invalidation, and seals the exact release decision while treating implementation as replaceable.

A broader documented prior-art survey is required before making exclusivity, patentability, or “nothing like this exists” claims. It must cover AI SDD tools, requirements/ALM, model-based systems engineering and digital threads, assurance/safety-case tooling, policy and compliance as code, evidence automation, supply-chain provenance, formal development, infrastructure as code, and agent orchestration. The following current product sample and primary foundations support the proposal's mechanisms and limits but are not an exhaustive search method:

### Current AI spec-driven landscape

Public product documentation reviewed on 2026-07-08 shows an active, overlapping field:

| System | Publicly documented center of gravity | NullSpec's proposed distinction |
|---|---|---|
| [GitHub Spec Kit](https://github.github.io/spec-kit/) | Agent-neutral `Spec → Plan → Tasks → Implement` workflow using Markdown artifacts, a project constitution, checklists, cross-artifact analysis, and extensible workflows. | NullSpec makes typed claims, hazards, staged target/evidence/gate/release identities, provenance, invalidation, assurance profile, and runtime envelope—not the workflow documents—the semantic kernel. |
| [Kiro](https://kiro.dev/) | Requirements/design/task specs, implementation with parallel agents, and property-based testing to improve code correctness. | NullSpec treats property tests as one evidence method and adds explicit risk authority, tool/evidence identity, sector overlays, release admissibility, and cost-qualified routing. |
| [OpenSpec](https://openspec.dev/) | Repository capability specs plus reviewable change proposals, design/tasks, and requirement deltas that persist across agent sessions. | NullSpec adds a normalized cross-domain graph, exact dependency/evidence closure, scoped proofs and nonclaims, operational feedback, and signed release decisions. |
| [Tessl Framework and Spec Registry](https://tessl.io/blog/how-tessls-products-pioneer-spec-driven-development/) | Natural-language component/usage specs, linked tests, plans, versioned agent context, and registry distribution. | NullSpec proposes machine predicates and typed obligations beyond natural-language intent, with high-assurance evidence independence, invalidation, deployment identity, and risk/economic policy. |
| OSCAL, SACM, SLSA/in-toto, formal-method and reproducible-build ecosystems | Machine-readable controls/assurance cases, provenance, scoped proofs, and reproducible artifacts—usually as separate systems. | NullSpec's thesis is a common identity/applicability graph that composes these evidence systems and uses the same closure to constrain AI work and release decisions. |

This comparison is based on public documentation, not exhaustive product testing, and may miss private or newly released capabilities. The defensible initial claim is therefore **architectural differentiation**, not exclusive invention: the reviewed tools emphasize specification-guided planning and implementation, while NullSpec proposes an assurance and release control plane whose AI workflow is downstream of a typed claim/evidence graph.

### Initial source-to-rule matrix

Accessed 2026-07-08. These are controlled inputs or informative foundations only when an overlay explicitly adopts them; every production overlay stores an archived copy/digest, exact edition/status, applicable clause/objective, interpretation, owner, and expert review.

| Source/version | Category | NullSpec rule informed |
|---|---|---|
| NASA SWE-052, NPR 7150.2D handbook context | Agency guidance tied to a named revision | Bidirectional traces among higher requirements, hazards, design, code, verification, and nonconformances; impact analysis. |
| NIST SP 800-160 Vol. 1 Rev. 1 (2022) | Government systems-security engineering guidance | Claim/evidence/assurance-case vocabulary, lifecycle security, explicit trustworthiness/risk limits. |
| NIST SP 800-218 SSDF v1.1 (2022) | Government secure-development framework | Security practice/control vocabulary, supplier/build protection, vulnerability response. |
| FAA AC 20-115D (2017), recognizing named DO-178C/330/331/332/333 editions | Active FAA advisory circular; acceptable means, not a regulation | Domain overlay must map exact objectives, independence, formal/model/tool evidence; generic NS3 grants no certification credit. |
| FDA Device Software Submission Guidance (June 2023) and General Validation Principles (2002) | Current submission guidance plus older general validation guidance | Medical overlay separates intended-use validation, development evidence, and submission documentation; requires current FDA navigator review. |
| ISO 26262-2:2018 Edition 2 | Published international standard under revision | Risk-based lifecycle and confirmation measures; edition/status locking and qualified automotive interpretation. |
| IEC TS 61508-3-2:2024 Edition 1 | IEC technical specification | Exact mathematical/logical assurance claims and formal-method scope. |
| OMG SACM 2.3 (October 2023) | Formal metamodel standard | Machine-readable claims, arguments, artifacts, counterevidence/defeaters; interoperability mapping rather than reinvention. |
| SLSA provenance v1.2 and in-toto Attestation Framework/spec v1.0 | Supply-chain specifications | Staged artifact/evidence provenance and attestations, while NullSpec supplies cross-domain applicability/release rules. |
| JSON Schema 2020-12 and RFC 8785 | Data/canonicalization specifications | Structural dialect and candidate canonical bytes, with additional NullSpec restrictions and fixtures. |
| TLA+/TLC and seL4 publications | Formal-method tools/research | Counterexample/model-checking and refinement examples; never blanket proof of deployed intent/world. |
| Lost in the Middle, SWE-bench, FrugalGPT, RouteLLM | Informative empirical research | Context and routing hypotheses that require local qualification; no assurance authority. |

Before a domain profile is called conformant, qualified experts must review the clause/objective mapping and the organization must record whether each source is normative law/regulation, recognized consensus standard, advisory guidance, informative research, or merely an illustrative tool.

### High-assurance and traceability

- [NASA SWE-052: Bidirectional Traceability](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695427/SWE-052%2B-%2BBidirectional%2BTraceability) links higher requirements, hazards, design, code, verification, and nonconformances and explains traceability's completeness/impact role.
- [NASA Software Engineering Procedural Requirements and Standards](https://www.nasa.gov/intelligent-systems-division/software-management-office/nasa-software-engineering-procedural-requirements-standards-and-related-resources/) identifies lifecycle, assurance, safety, and independent V&V resources.
- [FAA AC 20-115D](https://www.faa.gov/airports/resources/advisory_circulars/index.cfm/go/document.information/documentNumber/20-115D) recognizes DO-178C and supplements for tools, model-based development, object orientation, and formal methods in airborne certification contexts.
- [FDA General Principles of Software Validation](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/general-principles-software-validation) provides validation guidance for medical-device-related software.
- [FDA Content of Premarket Submissions for Device Software Functions (June 2023)](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/content-premarket-submissions-device-software-functions) identifies current recommended documentation for premarket evaluation of device software functions; it supplements rather than defines a universal development lifecycle.
- [ISO 26262-2:2018, Edition 2](https://www.iso.org/standard/68384.html) illustrates functional-safety management across the automotive safety lifecycle; it is currently published but marked by ISO as under revision.
- [IEC TS 61508-3-2:2024](https://webstore.iec.ch/en/publication/62902) addresses mathematical and logical techniques for assurance of safety-related software.

### Assurance, security, and machine-readable controls

- [NIST SP 800-160 Rev. 1](https://www.nist.gov/publications/engineering-trustworthy-secure-systems) frames trustworthy systems engineering, verification/validation, evidence, risk, and the full lifecycle.
- [NIST SP 800-218 SSDF](https://csrc.nist.gov/pubs/sp/800/218/final) supplies a common secure-development practice vocabulary.
- [NIST OSCAL](https://pages.nist.gov/OSCAL/) demonstrates interoperable machine-readable control catalogs, implementations, assessment plans, and results.
- [OMG SACM 2.3](https://www.omg.org/spec/SACM/) provides a standardized machine-readable assurance-case metamodel.
- [NIST SP 800-204D](https://www.nist.gov/publications/strategies-integration-software-supply-chain-security-devsecops-cicd-pipelines) addresses integration of supply-chain security, provenance, attestations, and SBOM concepts into CI/CD.

### Formal reasoning, provenance, and deterministic policy

- [TLA+ and its tools](https://lamport.org/tla/tla.html) support high-level modeling and checking of concurrent/distributed systems.
- [seL4 formal verification](https://sel4.systems/Research/pdfs/sel4-formal-verification-os-kernel.pdf) demonstrates refinement-based functional-correctness proof and the importance of clearly stated proof layers.
- [SLSA provenance](https://slsa.dev/spec/v1.2/provenance) defines verifiable information about where, when, and how artifacts were produced.
- [in-toto specifications](https://in-toto.io/docs/specs/) provide a software-supply-chain and attestation framework.
- [Reproducible Builds](https://reproducible-builds.org/docs/) documents stable inputs/outputs, environmental control, and independent rebuild comparison.
- [JSON Schema 2020-12](https://json-schema.org/draft/2020-12), [CUE](https://cuelang.org/docs/), and [OPA/Rego](https://www.openpolicyagent.org/docs) demonstrate complementary structural, constraint, and policy mechanisms.

### AI context and economics

- [“Lost in the Middle”](https://arxiv.org/abs/2307.03172) provides evidence that nominal long context does not guarantee uniform use of relevant information.
- [SWE-bench](https://arxiv.org/abs/2310.06770) frames real software changes as multi-file, long-context, execution-grounded tasks and supports project-specific agent evaluation rather than intuition.
- [FrugalGPT](https://arxiv.org/abs/2305.05176) and [RouteLLM](https://arxiv.org/abs/2406.18665) study cascades/routing for model cost-quality tradeoffs.

These sources justify design patterns, not NullSpec as a certified process. Each production overlay must record exact editions, applicable clauses/objectives, interpretations, and qualified review.

## 19. Proposal success criteria and review record

### 19.1 Acceptance rubric

This document is evaluated as a **research proposal and semantic constitution for a v0alpha**, not as a claim that the implementation, domain overlays, or certification evidence already exist. A score of 9 means the proposal is coherent, bounded, testable, and specific enough to guide independent Phase 0/reference implementations without a known fatal semantic ambiguity; remaining choices are explicitly owned and gated. A 10 would require normative schemas, executable fixtures, independent implementations, and pilot evidence beyond a proposal.

| # | Criterion | A score of 9 requires |
|---:|---|---|
| 1 | Thesis and claim discipline | One precise product thesis; empirical claims labeled and falsifiable; safety/correctness/certification/novelty nonclaims remain visible. |
| 2 | Terminology and normativity | Core terms do not collapse distinct concepts; proposal versus future normative keywords and conformance targets are explicit. |
| 3 | Lifecycle completeness | Ordinary, supplier, brownfield, migration, emergency, operation, incident, transfer, change, and retirement states have owned guarded paths. |
| 4 | Graph and release semantics | Identity, catalog projection, applicability, stage/direction closure, evidence, exceptions, approval, sealing, and eligibility are acyclic and unambiguous. |
| 5 | Deterministic enforceability | Strict loader/canonical bytes, typed four-valued AST, overlay joins, result lattices, snapshots/cutoffs, and unknown/error behavior are fixture-testable. |
| 6 | Traceability, evidence, and independence | Exact bindings, witnessed attempt completeness, adverse evidence, aggregation, invalidation/reuse, assurance arguments, and multidimensional independence resist cherry-picking/common mode. |
| 7 | Safety, security, privacy, and open-world limits | Hazards/threats/control effectiveness, control-plane trust/privacy, discovery limits, residual risk, domain overlays, and uncertainty fail safely without overclaim. |
| 8 | Change, release, and operations | Feature/defect/dependency/migration/backport paths, impact/invalidation, deployment identity, drift, degraded operation, incident response, and emergency reconciliation compose. |
| 9 | Agent context and isolation | Task packets have exact inputs/exclusions, closure/discovery limits, leases, provenance, injection-resistant trust channels, capability isolation, protected oracles, and stale-result handling. |
| 10 | Model qualification and economics | Assurance eligibility precedes cost; cold start, drift, failover, retries, delayed outcomes, local/frontier routes, marginal cost, and adoption TCO have stop rules. |
| 11 | Reproducibility and supply chain | Synthesis/build/assurance repeatability are separated; materials, provenance, rebuild, external opacity, key/trust/feed history, payload deletion, export, and recovery limits are explicit. |
| 12 | Human usability, brownfield adoption, and governance | Progressive forms/CLI, semantic merge/explanations, state-dependent completeness, coverage ratchet, reviewer combinations/load, accessibility, and anti-gaming rules are workable. |
| 13 | Internal consistency | Examples, node/edge directions, names, enums, timing, identity stages, state transitions, commands, and roadmap use the same semantics with no material contradiction. |
| 14 | Implementability and roadmap | Blocking ADRs, minimal kernel, vertical slice, conformance corpus, measurable performance/pilot exits, kill criteria, phase order, and non-goals are credible. |
| 15 | Sources and open questions | Claims trace to appropriate primary/current sources; editions/status and prior-art limits are explicit; unresolved decisions have owners/defaults/deadlines. |

Acceptance requires the **minimum independent-review score for every criterion to be at least 9.0/10** on one frozen document hash. Scores are evidence about proposal quality, not evidence that NullSpec itself is safe or effective. Reviewers must cite repairable reasons for any sub-9 score; the document is revised and rescored rather than averaging a weak dimension away.

### 19.2 Review history

| Round | Independent lens | Result | Principal changes triggered |
|---|---|---:|---|
| Initial draft | Graph/implementation semantics | 5.8 | Removed target/evidence/approval cycles; added catalog/applicability/edge semantics, canonicalization, validity fingerprints, staged identities, state guards, and reordered roadmap. |
| Initial draft | Adversarial safety/security assurance | 5.5 | Added counterevidence algebra, open-world/discovery limits, dimensional risk, independence lineage, trust/control-plane threat model, runtime eligibility, and bounded emergency authority. |
| Initial draft | Implementer/operator/adoption economics | 6.9 | Added exact packets/sandboxing, lexicographic routing, total-cost ledger, brownfield mode, usability/governance rules, supply-chain operations, and empirical exits. |
| Residual audit | Semantic constitution | 8.5 | Added stage-specific catalog projection and traversal matrix, assurance-case/technical/exception/seal stages, canonical applicability, overlay joins, witnessed attempts, anti-rollback, detached evidence attestations, and independence facets. |
| Residual audit | Safety/open-world | Targeted, unscored | Tightened exception cycles, current-eligibility tuple/lattice, selective-upload and supersession defenses, trust stages, deletion semantics, fact composition, and provisional outage states. |
| Residual audit | Implementer/operator/adoption | 8.7 | Added progressive change readiness, ordinary backport/batch/migration paths, brownfield ratchet, reviewer matrix, route lifecycle, degraded-mode matrix, storage backpressure, TCO, and preregistered numeric pilots. |

The final frozen-hash scorecard follows after the acceptance review; it reports each reviewer's score and the per-criterion minimum rather than only an overall average.

### 19.3 Final independent acceptance scorecard

The first acceptance attempt found four remaining semantic inconsistencies and a minimum of 8.6: full planning-catalog versus target-projection identity, missing bundle-result binding, one reversed packet traversal, and no realizable stage for decisions that bind a technical assessment. They were repaired and all reviewers rescored the same proposal body.

To avoid making the audit record part of the bytes it identifies, this subsection is a **detached review appendix**. The accepted proposal body is the exact UTF-8 prefix ending immediately before this heading: 1,945 lines, SHA-256 `E8AA7FE2127E3391BF7E2F1F5F90CF465CCA14BE25081CD1329137204281E7E9`. Each reviewer independently verified that digest and read the complete body; none edited it.

| # | Criterion | Graph/implementation | Semantic constitution | Operator/adoption | Minimum |
|---:|---|---:|---:|---:|---:|
| 1 | Thesis and claim discipline | 9.5 | 9.6 | 9.7 | **9.5** |
| 2 | Terminology and normativity | 9.3 | 9.5 | 9.5 | **9.3** |
| 3 | Lifecycle completeness | 9.0 | 9.3 | 9.2 | **9.0** |
| 4 | Graph and release semantics | 9.5 | 9.2 | 9.6 | **9.2** |
| 5 | Deterministic enforceability | 9.4 | 9.3 | 9.3 | **9.3** |
| 6 | Traceability, evidence, and independence | 9.5 | 9.6 | 9.7 | **9.5** |
| 7 | Safety, security, privacy, and open-world limits | 9.4 | 9.6 | 9.6 | **9.4** |
| 8 | Change, release, and operations | 9.2 | 9.4 | 9.4 | **9.2** |
| 9 | Agent context and isolation | 9.3 | 9.3 | 9.5 | **9.3** |
| 10 | Model qualification and economics | 9.3 | 9.5 | 9.5 | **9.3** |
| 11 | Reproducibility and supply chain | 9.2 | 9.5 | 9.3 | **9.2** |
| 12 | Human usability, brownfield adoption, and governance | 9.1 | 9.4 | 9.4 | **9.1** |
| 13 | Internal consistency | 9.2 | 9.1 | 9.3 | **9.1** |
| 14 | Implementability and roadmap | 9.2 | 9.3 | 9.5 | **9.2** |
| 15 | Sources and open questions | 9.1 | 9.2 | 9.2 | **9.1** |

**Acceptance result: PASS.** The lowest score assigned by any reviewer to any criterion is **9.0/10**. This means the proposal meets its research-proposal acceptance threshold; it does not claim implementation conformance, operational effectiveness, sector certification, or safety evidence that Phase 0–5 must still produce.
