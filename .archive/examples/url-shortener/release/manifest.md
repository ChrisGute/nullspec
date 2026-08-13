# Release manifest — shortener.core (dry-run)

This is the Release-stage artifact: spec version + code + evidence bound
together as one identified unit, per `design.md`'s lifecycle. Hashes below
are `shasum -a 256` of the exact files as they stood when this manifest was
written.

## Specs released

| Spec ID | Version | SHA-256 |
|---|---|---|
| `shortener.core.CodeStore` | 0.1.0 | `e01ec612be380da8b41cfac691f2d08ab1d1e5b31117d0c693f2243c5ce9e1d9` |
| `shortener.core.Shortener` | 0.1.0 | `5fb714d1dbff2ed88a38badad015d3f39b4837e324d96b03148260dd485819c7` |

## Code released

| File | SHA-256 |
|---|---|
| `src/code_store.py` | `4cbfc23639a582dcf0a8ce8aaa24d41afa2e827d57cd69235374417c01d8c906` |
| `src/shortener_core.py` | `d0dc4da74ee41985a7c10538d1abd79392d08298fbea86efc1eb224d776439c9` |
| `src/errors.py` | `c543888e541656a80d4fe7a309ba815e832f9d3014e386c13d14bd4eb4717cc6` |

## Evidence

| File | What it proves |
|---|---|
| [evidence/01-harness-red.txt](../evidence/01-harness-red.txt) | Stub Verification Gate: all 19 harness tests failed against a `NotImplementedError` stub |
| [evidence/02-generate-first-run.txt](../evidence/02-generate-first-run.txt) | All 19 harness tests pass against the real implementation |
| [evidence/03-verify-independent.txt](../evidence/03-verify-independent.txt) | A separately-written check script (not reusing `tests/`) agrees, and surfaced one undocumented boundary case (see JOURNAL.md) |

## What this release does NOT claim

Per `Conformant ≠ Correct` and `Every Claim Has an Envelope`:

- This does not claim the spec captured full product intent — the
  idempotency-on-repeat-shorten question and the retry-bound question in
  [QUESTIONS.md](../QUESTIONS.md) are still open.
- This does not claim independent verification in the sense `principles.md`
  means it — see the Verify section of [JOURNAL.md](../JOURNAL.md). Same
  author, same session, wrote spec, tests, code, and the "independent"
  check.
- This does not claim performance, concurrency safety, or persistence
  properties — none were specified, so none are claimed. `InMemoryCodeStore`
  is not thread-safe and loses all data on process exit; that's expected for
  this capability's declared scope, not a hidden defect.

## GAP — Release stage has no defined mechanic yet

`design.md` says "the spec version + generated code + evidence ship
together as one identified unit," but nothing says *how* — a manifest file
like this one? A signed attestation? A registry entry (the old draft's
`.specregistry/` SQLite idea)? I picked "hand-written markdown manifest
with sha256 hashes" because it's the simplest thing that actually binds the
three things together, not because anything told me to.
