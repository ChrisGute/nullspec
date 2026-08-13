# Design

The core thought of this design is to implement something where you can define everything that you need using the specification to regenerate the entire code base. Dependencies, promises and inputs, etcetera, are defined before any code is written in the system's can be tested and verified before any actual code is written to ensure they do what they're supposed to do.

# Life cycle

## Creating something new

1. **Define** — write the spec for the capability: what it does, what it promises (inputs/outputs), what it forbids, what it depends on. No code yet.
2. **Harness** — generate the verifiers/tests from that spec. Run them against nothing — they must all fail (red). This proves the harness actually checks something.
3. **Generate** — implementer (cheap/local model) writes code against the spec, reading harness failures, looping until every obligation is green.
4. **Verify** — run the full verifier set independently of whatever generated the code. Pass = the spec's obligations are discharged, nothing more claimed.
5. **Release** — the spec version + generated code + evidence ship together as one identified unit.

## Changing something that exists

1. **Edit the spec** — never the code. The change is what you'd want different: a new promise, a new constraint, a corrected obligation.
2. **Find impact** — what else depends on this spec (blast radius), so you know what else might need to regenerate.
3. **Regenerate** — delete and rebuild only the affected code against the updated spec + harness.
4. **Re-verify** — same gate as creation. Nothing ships on "it probably still works."
5. **Version** — bump derived from the kind of change (breaking / additive / clarification), not chosen by feel.

## Open questions to work through

- How small is "affected" on regenerate — one function, one module, everything downstream?
- What's the actual escape hatch when regeneration doesn't converge (loop forever vs. fall back to hand-edit)?
- Does step 1 (define) always start from a blank spec, or can it start from reading existing code (import)?

