---
id: task-flight-wasm-prove
level: low
status: pending
blocked_by: ["task-flight-wasm-model", "task-flight-wasm", "task-flight-wasm-prove-callers"]
---

# Prove the Flight WebAssembly encoder

Bind the [Lean model](../ilk/lean/IlkLean/Wasm/README.md) to the checked module bytes. Start with a leaf function
and a mutation that changes its result. Reuse the package laws; name the well-formed arena, memory growth and
stack assumptions. Keep host scheduling and the duplex protocol outside the encoder claim.

Done when the actual module earns `proved (draft law)` for byte output, termination and memory footprint on
valid arenas, proof reuse tracks the module and model, and the proof rejects a behaviour-changing mutant.

## Evidence — 2026-12-12

- [Leaf replay](../proto/flight.ilk/ref/wasm/prove.py), tosh: checked module `wasm:ede65051cdc2c112`,
  function 6 `$lit`, instruction bytes `200020012002fc0a0000200020026a0b` at offset 1311.
  [Lit.witness](../proto/flight.ilk/ref/wasm/Lit.lean) checks the result of `$lit(100,200,3)` on one
  page: 103. Reassembling with `i32.sub` at offset 1325 instead of `i32.add` returns 97 in Node
  and rejects the same Lean witness. This is a leaf example, no encoder label.
- Generalized in `26389fd`, `e6cde4b` and `648ca17`: exact eight-step standalone result, trap and write
  footprint, arbitrary in-bounds caller continuation, copied `Flight.byteAt` values, and initialization of
  the 59 literal bytes against package definitions. [Replay and assumptions](../proto/flight.ilk/impl/wasm/README.md#checked-leaf-lit-function-6).
  [Receipt](../proto/flight.ilk/ref/results/wasm-lit.json): eight theorems audited on tosh, only `propext`
  and `Quot.sound`. Freshness tracks module, model and proof inputs. No whole-cell proof or reuse verdict.
- Remaining: [caller and loop proofs](task-flight-wasm-prove-callers.md), then bind the full invocation
  sequence and byte/termination/footprint theorem to the module and ledger, with drift and mutant rejection.
