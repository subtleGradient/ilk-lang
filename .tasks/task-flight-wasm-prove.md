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

## Evidence — region checks from `f7ced22`

- `3bf34ca`: [Quote.regionalEncoder](../proto/flight.ilk/ref/wasm/Regions.lean)
  ties a successful `inspectStream` replay to every reached instruction
  of the same exported trace as `wholeEncoder`. The check takes only a
  fuel ceiling and proposed return lengths in addition to arena and chunk.
  It executes `step`, checks all returns and follows the actual state
  through growth and yields. See the [whitelist and exact scope](../proto/flight.ilk/impl/wasm/README.md#region-confinement-for-checked-traces).
- `5dc0fd2`: [prefixReads and streamFrame](../proto/flight.ilk/ref/wasm/RegionFrame.lean)
  give the load/copy spans, every actual store's membership and preservation
  through terminal zero. Each piece protects its own tail, even for
  overwritten speculative stores. The whole stream preserves the arena,
  tables, stack padding and all bytes outside the three writable regions.
- Kernel examples cover the empty end read, integer scratch, a mixed
  SIMD/string/decimal stream across yields and a 64-frame monitor run.
  `lookupRegion` covers all 256 possible lookup indices. The larger
  [growth run](../proto/flight.ilk/ref/wasm/RegionGrowth.lean) is sampled
  evidence, not an axiom or a kernel evaluation.
- `6e07eee`: [tosh replay](../proto/flight.ilk/ref/results/wasm-lit.json)
  for `wasm:ede65051cdc2c112`: 750 distinct audited theorems, only
  `propext` and `Quot.sound`, 21 targeted mutant rejections. The
  [scratch control](../proto/flight.ilk/ref/wasm/RegionControl.lean)
  independently rejects the existing output-preserving mutant at the
  first forbidden in-page store, function 10 writing `[11807,11809)`.
  The growth sample returned `12008,6,1,0`, pages 3 to 4 across resumption.
  The intermediate receipt went stale on the frame proof and driver;
  the final inputs matched locally. No model, gate, axiom or ledger change.
- Extra tosh sample (outside the receipt): the checker accepted Node's
  lengths for a well-formed 196-byte output at chunks `0,1,2,10,50,100,200`
  and `0xffffffff`. The object had a dollar key, array, lone surrogate,
  escapes, empty end slice, fixed literals, number layout boundaries,
  negative zero, a subnormal and NaN. At chunk zero it rejected an empty
  list, an oversized singleton, a missing last piece and an extra piece.

## Evidence — symbolic region composition from `83d1519`

- `131eed4`: [Passage](../proto/flight.ilk/ref/wasm/Passage.lean)
  pairs execution with permissions at every reached instruction prefix.
  [Exports](../proto/flight.ilk/ref/wasm/Exports.lean) covers prepare,
  start, successful out and terminal zero. The executable checker and
  symbolic proof use the same policy.
- `cedfd12`: [Flow](../proto/flight.ilk/ref/wasm/Flow.lean) takes the
  length from the actual return, carries that bound back over earlier
  legs, and resets the prefix on resumption. Both traversal inductions
  cover cuts, the pass switch and final newline.
- `8c8f88e`: [bySegments](../proto/flight.ilk/ref/wasm/Traversal.lean)
  needs no `inspectStream` certificate. It derives node spans, completes
  non-string scans and handles model reservation including growth.
  **Conditional:** it needs `StringRule` and `DispatchRule` at the
  [remaining program points](../proto/flight.ilk/impl/wasm/README.md#symbolic-traversal-and-remaining-node-rules).
  The rules are theorem premises, not axioms or new host obligations.
- `cea02bc`: `shortScan` proves the classifier's no-read return below
  1024 bytes. With `M < 1024`, `shortStrings` discharges `StringRule`.
  The reset control now targets the execution equality in `switchRoute`,
  which supplies `switchModel` with its path.
- [Full tosh replay](../proto/flight.ilk/ref/results/wasm-lit.json) at
  `cea02bc`: 798 distinct audited theorems, only `propext` and `Quot.sound`,
  21 targeted mutant rejections including reset and the forbidden scratch
  write. Growth sample `12008,6,1,0`, pages 3 to 4. Receipt inputs matched
  locally. The whitelist is byte-identical to `83d1519`; no model, gate,
  axiom or ledger change.

## Evidence — scan and separators from `cd0590c`

- `c0761c1`: [longStrings and firstPass](../proto/flight.ilk/ref/wasm/Traversal.lean)
  discharge `StringRule` without a certificate. [classifyLoop](../proto/flight.ilk/ref/wasm/Classify.lean)
  carries the input bounds through SIMD blocks, byte probes including
  cross-block lookahead, tails and early returns. [emitRow](../proto/flight.ilk/ref/wasm/Emit.lean)
  joins growth, both reverse hex spans, punctuation and the copy. The
  heap bounds follow from the uploaded node and slice; the output ceiling
  follows from the returned piece via the row's accumulated prefix.
- `36f5334`: [separateNode and enterNode](../proto/flight.ilk/ref/wasm/Nested.lean)
  carry the permission proof through the model's PC 154–187 paths.
  Frame offsets 4 and 5 follow from the live stack and depth bound.
  The comma consumes a byte of the current piece; a first-item flag
  update consumes none. `bySegments` now needs only `DispatchRule` at
  PC 188. See [the symbolic domain](../proto/flight.ilk/impl/wasm/README.md#symbolic-traversal-and-remaining-node-rules).
- Extra tosh kernel boundary check outside the receipt, using constructed
  pre-step states, not a reachability proof: with a 1024-byte heap ending
  at 66592 and output base 66656, `$textrow` PC 22 allowed a 16-byte load
  at 66576 but not 66577. `next` PC 73 allowed copying `[65568,66592)` to
  `[66663,67687)` at returned length 1031. Moving either address up by
  one or reducing the length ceiling to 1030 was rejected.
- [Full tosh replay](../proto/flight.ilk/ref/results/wasm-lit.json) at
  `36f5334` for `wasm:ede65051cdc2c112`: 806 distinct audited theorems,
  only `propext` and `Quot.sound`, 21 targeted mutant rejections including
  reset and the output-preserving scratch overrun. Growth sample
  `12008,6,1,0`, pages 3 to 4. Receipt inputs matched locally. No change
  to the whitelist, instruction model, axioms, extraction, gate or ledger.

## Remaining for a cell verdict

1. Discharge `DispatchRule` on the entire `wholeEncoder` domain. Start
   at model PC 188 with the marked stack and buffered separator, following
   [nestedStep](../proto/flight.ilk/ref/wasm/Nested.lean) through keys,
   open containers, scalar and empty values, and closing frames. Carry
   `Leg` through the actual steps: `Steps` alone forgets internal reads.
   Include both sides of copies, eager reads, scratch and speculative stores.
2. Admit a checked multi-export statement and its extraction boundary.
   The [draft shapes](../proto/flight.ilk/laws/encode.ilk.lean) leave
   machine safety as a hook, and their fixed-size `StreamLaw` is not this
   threshold protocol. The [current gate](../ilk/labels.py) expects a
   words-bound cell statement; a local theorem name or receipt cannot
   substitute for that. Require current module, initialization, laws,
   model, toolchain, proof and gate identity with stale, mismatched and
   weakened-statement controls before issuing or reusing `@proof`.
