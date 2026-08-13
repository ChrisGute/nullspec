# Questions — URL Shortener dry-run

The distilled, decision-worthy subset of [JOURNAL.md](JOURNAL.md). Filled in
as the exercise progresses; meant to be read on its own without the full
journal. Each item names the gap and, where I had to guess to keep moving,
what I guessed and why — so you can confirm, correct, or override.

*(populated as the exercise proceeds — nothing to review yet)*

## From the Define stage

1. **Idempotent shortening?** If the same URL is shortened twice, should it
   return the *same* code both times, or is minting a new code each time
   fine? I left `SHORT.GWT.same-url-shortened-twice` disjunctive (either
   passes) instead of guessing — this is a product decision, not something
   derivable from `principles.md`/`design.md`.
2. **Should a spec be allowed to say "deliberately unconstrained"?** I hit a
   case (how a short code is generated internally) where the right answer
   is "the spec shouldn't constrain this at all," but the `.spec.yaml`
   format has no way to record that on purpose — silence looks identical to
   an oversight. Worth a real field/convention for this?
3. **Where should a NEVER assertion's justification live?** Right now the
   *rule* (`SHORT.NEVER.non-http-scheme-accepted`) and the *reason* (why
   only http/https) ended up in two different parts of the file
   (assertions block vs. top-level description prose). Should the format
   have a `rationale:` field directly on NEVER/security-relevant
   assertions?

## From the Generate stage

4. **Is "this loop must terminate" a first-class assertion type?** The
   collision-retry loop in `shorten()` has no bound and could spin forever
   against a broken store. Neither `GIVEN_WHEN_THEN`, `INVARIANT`, nor
   `PERFORMANCE` (as borrowed from the old draft) cleanly covers "this must
   not loop unboundedly." Worth a `LIVENESS`/`TERMINATION` assertion type,
   or is this over-engineering for what's ultimately an implementation
   detail?
5. **Should implementation-time judgment calls be blocked until the spec is
   updated, or logged and allowed to proceed?** I decided to strip
   whitespace from URLs while writing `src/`, not while writing `spec/` —
   backwards per `The spec is always ahead of the code`. In this exercise I
   just went back and added the assertion after the fact. In a real
   pipeline, should an implementer (human or agent) be *blocked* from
   making a judgment call like this without a spec update first, even for
   something this small?

## From the Verify stage

6. **What operationally counts as "independent" verification?** A
   different script by the same author in the same session clearly isn't
   independent, but where's the line? Different model? Different context
   window? Different team? Right now the principle has no test for
   whether a given verification setup actually qualifies.
7. **Boundary assertions need explicit inclusive/exclusive wording.** ">
   2048 characters" left the exactly-2048 case undefined, and 19 passing
   tests never caught it. Should the spec format *require* boundary
   assertions to state both sides of a threshold explicitly (`<=2048
   accepted, >2048 rejected`) rather than allowing one-sided phrasing?

## From the Release stage and regeneration test

8. **What does the Release-stage artifact actually look like?**
   `design.md` says spec+code+evidence ship as "one identified unit" but
   never says in what form. I improvised a markdown manifest with sha256
   hashes ([release/manifest.md](release/manifest.md)) — is that the right
   shape, or should this be closer to the old draft's `.specregistry/` DB?
9. **Is "delete" one operation or two?** Mid-development "delete and
   regenerate" (Stub Verification Gate) and full reconstruction-test
   "delete" behaved very differently here — full deletion collapsed test
   discovery into one crude failure instead of 19 individual ones. Should
   the mechanics distinguish "replace with a stub" from "actually delete"
   as two distinct, named operations?
10. **Is behavioral equivalence the actual regeneration bar, not
    byte-identical code?** Two structurally different implementations
    (`random` vs. `secrets`, regex vs. `urllib.parse`) both satisfied every
    assertion identically, including reproducing the same undocumented
    edge-case behavior. That matches the proposal's "synthesis
    repeatability" idea rather than "build reproducibility" — worth
    confirming that's the bar we actually want for `Code is Disposable`.

## From your review of store.interface.spec.yaml

11. **What's the first document created on a new project, before any spec
    file?** Nothing played that role here — I went straight to writing
    `store.interface.spec.yaml` with no capability-level map above it
    saying "the URL Shortener capability = `CodeStore` + `Shortener`, in
    this order, for this reason." The old draft's own project-start
    sequence (vision → capabilities → architect conversation → *then*
    interface specs) says this document should exist first. It doesn't
    exist anywhere in this exercise yet.
12. **What's the versioning policy, concretely?** `0.1.0` was picked
    because it looked reasonable, not because anything defines it. Does
    every new spec start at `0.1.0` (draft, nothing may depend on it) and
    graduate to `1.0.0` on first successful Verify+Release? Are pre-1.0
    specs exempt from the MAJOR/MINOR/PATCH bump rules?
13. **Should the `regeneration:` block exist per-spec at all?** It's
    identical, word for word, in both spec files in this exercise. Identical
    boilerplate repeated everywhere is a sign it belongs in one global
    policy (overridable per-spec when a spec genuinely needs something
    different), not copy-pasted into every file.
14. **Are assertions prose or code?** Right now `given`/`when`/`then`/
    `condition` are structured YAML but free-text prose — turning them into
    an actual test still requires interpretation (by a human or an LLM),
    which is a real tension with `Prove With Code, Not Inference`. Worth
    naming explicitly: assertion *authoring* is where judgment/inference
    legitimately happens (and needs review — that's what the Stub
    Verification Gate is for), while the *compiled test* is what must be
    pure code, rerun without inference. Should more of the assertion format
    be mechanical (explicit `pattern:`, `max_length:` fields) instead of
    prose, to shrink how much has to be inferred at all?

## From your security review of store.interface.spec.yaml

15. **Where should shared security constraints actually live?**
    `references/security.md` describes constraint specs
    (`security.constraints.CredentialHandlingConstraint`) that multiple
    modules `inherit:` from, so a rule is written once and enforced
    everywhere. This exercise only has one module needing the
    envelope/injection rules so far, so I inlined them directly in
    `store.interface.spec.yaml` instead of factoring out a constraint spec.
    That's fine at n=1 — but there's no defined threshold for "now it's
    time to factor this out," and no worked example yet of what a
    constraint spec looks like when there's a second consumer.
16. **Does `USER_DATA` classification's audit-trail requirement actually
    apply here, and if so, to what?** Per `references/security.md`'s
    classification table, `USER_DATA` "MUST have an audit trail hook." I
    classified `CodeStore` as `USER_DATA` (urls can carry sensitive query
    params) and wrote that obligation into the spec's invariants — but
    nothing audits anything anywhere in this exercise. Is an audit trail
    genuinely in scope for a toy example, or does classifying this as
    `USER_DATA` at all need to be revisited (maybe it's closer to
    `INTERNAL` for this exercise's purposes)?
17. **Two things surfaced that are bigger than this one file:**
    - The security taxonomy in `references/security.md` has 10 categories
      and doesn't include "resource exhaustion via unbounded input" — which
      is exactly the gap you caught (unbounded `code`/`url` length). Worth
      adding as an 11th category rather than leaving it implicit.
    - `STORE.BND.code-envelope` shrinks the SQL-injection attack surface by
      bounding length/charset, but a spec assertion can't *prove* a future
      SQL-backed implementation uses parameterized queries — that has to be
      an implementation-level obligation (lint rule / SAST check per
      `references/security.md` Phase 2–3), not something a `.spec.yaml`
      assertion can discharge on its own. Where does that obligation get
      recorded so it isn't just a comment in one file?

