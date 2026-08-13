# Principles

These are the guiding principles that make up null.spec. These are designed as non Non negotiable assertions that are utilized in defining the implementation of null.spec. 

## Core Philosophy

`Forget the code, Own the spec`

- `Code is Disposable` - Code carries no authority of its own. It is a regenerable build artifact, not a source of truth. The spec is the only durable asset.
- `The Spec is the Only Authority` — behavior with no source obligation is a defect, even if it works.
- `Trust is Earned, Never Inferred` — no property is true because a model or a human believes it; only a verifier grants trust.
- `Prove With Code, Not Inference` — if a script/type-check/proof can validate it, asking a model is a spec defect.
- `Assurance is Proportional to Risk` — not everything needs a proof; the stakes decide the rigor.
- `Small is Correct` — modules are sized to fit a cheap model's context, not a preference.
- `Verification Must Be Independent` — the thing that checks is never the thing that generated.
- `Correction Flows to the Definition` — fix the spec/obligation/verifier and regenerate; never hand-patch output.
- `Conformant ≠ Correct` — NullSpec proves obligations are met, not that intent was fully captured.
- `Data is Not Cattle` — state, audit trails, and migrations are permanent; only code is disposable.
- `Every Claim Has an Envelope` — assurance is scoped to declared load/config/assumptions; outside it, nothing is claimed.
- `Verifiers Must Themselves Be Verified` — a verifier that can't fail on a known-bad case is a false verifier.