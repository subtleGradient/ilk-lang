---
id: task-flight-wasm-prove-callers
level: low
status: in-progress
blocked_by: ["task-flight-wasm-model", "task-flight-wasm", "task-flight-wasm-prove-resume"]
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

## Evidence — 2026-12-12

- `3d078d5`: all four `br_table` paths, actual `call 6`, `Lit.internal`, result assignment and branch
  to PC 348. `913cd8f` and `d7142cb`: PC 137 through reservation, including the cap hit, cap refresh
  and one-page growth branches. `e69ff8a` and `6f2f17b`: arena reads through the chunk-test entry,
  scalar bytes, exact stores and preservation. See [domain and step counts](../proto/flight.ilk/impl/wasm/README.md#checked-caller-one-fixed-literal-root)
  and [audited inputs](../proto/flight.ilk/ref/results/wasm-lit.json).
- Replay on tosh: `Next.traverseRoot` on decoded bytes, 41 audited theorems across caller and leaf,
  only `propext` and `Quot.sound`. Byte 890 changed null to true in Node with the same output length;
  Lean rejected `Next.enter`. The original leaf control also failed at `Lit.witness` as required.
- [Yield and resumption](task-flight-wasm-prove-resume.md) now establishes entry and exhaustion
  for fresh canonical fixed roots with no heap. Generalize to nonzero depth, other arena sizes,
   arbitrary valid node indices, text scanning, escaping, hex and number formatting. No encoder label.

### Flat arrays — 2026-12-12

- From `fc87a93`: `c9820b6` checked restart and counter control; `8d78686` indexed fetch and
  reservation; `09c55c2` separators, scalar dispatch and closing; `b06b55c` representability,
  stack reload and preservation. `faab166` inducts over arbitrary literal suffixes, `482db76`
  adds local output bytes and prefix preservation, `91bad18` establishes the stack at opening,
  and `73690e3` checks `[]`, newline and zero. See [the proof](../proto/flight.ilk/ref/wasm/Flat.lean)
  and [entry assumptions, bounds and fuel](../proto/flight.ilk/impl/wasm/README.md#checked-flat-arrays-from-dispatch).
- Full replay on tosh, `wasm:ede65051cdc2c112`: [114 audited theorems](../proto/flight.ilk/ref/results/wasm-lit.json)
  (40 `Flat`), only `propext` and `Quot.sound`. All four mutants rejected. Byte 1206 changes
  subtraction to addition; Node loses `]` after a yield at chunk 7; Lean rejects `Flat.subtract`.
  No new trusted semantics, axioms or ledger verdict.
- Still in progress: derive PC 188 from exported entry for arrays, compose buffer reads into
  `Flight.encode`, handle growth, deeper stacks and the remaining helpers above.
