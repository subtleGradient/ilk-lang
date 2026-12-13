---
id: task-flight-wasm-prove
level: low
status: in-progress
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

## Evidence — whole exported trace from `220a8a7`

- `fd34139`: [Access.lean](../proto/flight.ilk/ref/wasm/Access.lean) derives
  live bounds for loads, stores, fill and both copy ranges at every reached
  prefix of a returning invocation. Page count is monotone through 65536;
  each step and call preserves memory outside its store log.
- `d10644d`: [Quote.wholeEncoder](../proto/flight.ilk/ref/wasm/Whole.lean) composes this
  footprint with the [caller theorem](task-flight-wasm-prove-callers.md).
  The same finite trace covers prepare, bounded upload, start, every positive
  next/out and host read, and terminal zero. Concatenation equals draft
  `Flight.encode`. Every i32 chunk; fresh instances on the [documented
  domain](../proto/flight.ilk/impl/wasm/README.md#whole-encoder-checked-stream-and-linear-memory-footprint).
  [Early-yield-only fits](task-flight-wasm-yield-fits.md) remain separate.
- The [extractor](../proto/flight.ilk/ref/wasm/prove.py) now binds all 14
  bodies including slot 3, types and the complete initial image. The Python
  section reader, span selection, metadata checks, image construction and
  serialization into Lean remain trusted. Lean checks body decoding and
  module equality. [ISA admissions](../ilk/lean/ADMISSIONS.md) do not prove
  the extractor, validation, resource availability or engine equivalence.
- [Tosh receipt](../proto/flight.ilk/ref/results/wasm-lit.json) for
  `wasm:ede65051cdc2c112`: 721 distinct audited theorems, only `propext`
  and `Quot.sound`, 21 targeted rejections. Changing bytes 2811 and 2823
  shifts the integer scratch end to 11809. Node returned identical rows
  for `42` and `1.5`; only `42` changed byte 11808 from zero to 50.
  Lean rejected the PC 81 step at `Decimal.toDigits`. The remote process
  finished after the local timeout; the fetched receipt matched locally.
  In-memory changes to module bytes, the proof files, driver and model
  each changed the freshness key. No model, axiom, gate or ledger change.

## Remaining for a cell verdict

1. Specify and check the Wasm region policy over the same trace. Live page
   bounds plus a frame outside actual writes do not enforce a write
   whitelist. Carry the helper bounds through all yields, including stack,
   scratch and speculative output. Account for eager reads at empty slice
   ends and through byte 639; do not assert arena-only reads.
2. Admit a checked multi-export statement and its extraction boundary.
   The [draft shapes](../proto/flight.ilk/laws/encode.ilk.lean) leave
   machine safety as a hook, and their fixed-size `StreamLaw` is not this
   threshold protocol. The [current gate](../ilk/labels.py) expects a
   words-bound cell statement; a local theorem name or receipt cannot
   substitute for that. Require current module, initialization, laws,
   model, toolchain, proof and gate identity with stale, mismatched and
   weakened-statement controls before issuing or reusing `@proof`.
