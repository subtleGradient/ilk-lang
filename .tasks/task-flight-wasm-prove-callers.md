---
id: task-flight-wasm-prove-callers
level: low
status: in-progress
blocked_by: ["task-flight-wasm-model", "task-flight-wasm"]
---

# Compose Flight's Wasm helpers and prove the traversal invariants

Continue from [the checked leaf](../proto/flight.ilk/impl/wasm/README.md#checked-leaf-lit-function-6).
Start at `next`'s fixed-literal cases: discharge the actual call step, address/length selection,
table preservation, bounds and non-wrapping next position before using `Lit.internal`.

Done when the checked `prepare`, `start`, `out` and `next` paths, including growth, hex, quoting, text
and number helpers, have composable state, byte, fuel and footprint lemmas. State the representable arena
domain explicitly: `Flight.WellFormed` alone does not entail `start`'s tighter node-count bound or enough
Wasm32 output space. Give a decreasing measure across resumptions. The [encoder proof](task-flight-wasm-prove.md)
then composes these against the package laws and checks freshness and rejection on the full module.
