---
id: task-flight-wasm-yield-fits
level: low
status: pending
blocked_by: ["task-flight-wasm-prove-callers"]
---

# Prove stream fits that depend on early yields

The [caller theorem](task-flight-wasm-prove-callers.md) budgets the
entire uncut encoding. Extend the [nested traversal](../proto/flight.ilk/ref/wasm/Nested.lean)
to a chunk-dependent bound on the largest reservation before each yield.
Include pass zero, keys, pushes and multi-level closes: the chunk is a
threshold, not a maximum piece length.

Done when the checked trace theorem covers a demonstrated case excluded
by the uncut bound, with nonwrapping reservations, preserved stack and
tables, termination and draft byte equality. Replay on tosh or cake and
record the new domain and a targeted boundary control.
