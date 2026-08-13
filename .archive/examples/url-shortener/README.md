# Example: URL Shortener (process dry-run)

This folder is not a product — it's a controlled experiment. The goal is to
walk one small capability through the null.spec lifecycle as literally as
possible, using only what [`null.spec/design.md`](../../null.spec/design.md)
and [`null.spec/principles.md`](../../null.spec/principles.md) currently say,
and to write down every place the current spec doesn't say enough to proceed
without guessing.

Where the new spec is silent on a mechanic (spec file format, assertion
types, what "harness" literally is, etc.), this exercise borrows from the
older, more concrete draft at
[`research/old_draft/develop/`](../../research/old_draft/develop/) and notes
that borrowing in the journal. Nothing here is meant to be the "real" NullSpec
mechanics yet — it's raw material for deriving them.

## Scope

**Capability under test:** shorten a long URL to a short code, and resolve a
short code back to the original URL.

Deliberately **out of scope** for this pass (called out here so the
decomposition itself is visible, per `Small is Correct`):

- HTTP transport / web framework layer
- Durable persistence backend (a real DB, TTLs, eviction)
- Rate limiting, auth, abuse prevention
- Analytics / click tracking

Those would be separate capabilities/specs depending on this one in a real
build. Bundling them in here would already violate the module-sizing
principle we're trying to test.

## How to read this folder

| File | Purpose |
|---|---|
| [JOURNAL.md](JOURNAL.md) | Chronological log of what I did and every friction point/gap I hit, in the order I hit it |
| [QUESTIONS.md](QUESTIONS.md) | The distilled, decision-worthy subset of the journal — for a faster pass |
| `spec/` | The Define-stage artifact |
| `tests/` | The Harness-stage artifact |
| `src/` | The Generate-stage artifact |
| `evidence/` | The Verify-stage output |
| `release/` | The Release-stage manifest |

## Lifecycle followed

Per `design.md`: **Define → Harness → Generate → Verify → Release**, then a
stress test of the "code is disposable" claim by deleting and regenerating
the implementation from the spec + harness alone.
