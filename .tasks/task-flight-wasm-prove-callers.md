---
id: task-flight-wasm-prove-callers
level: low
status: done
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

### Exported flat array streams — 2026-12-12

- From `80b688e`: `b77e5a7` reduces the draft law, `ba76a80` collects the checked walk across
  chunk cuts, `ece3375` derives dispatch from `next` through pass 0, `fa8831d` proves alignment
  and one-page growth, `c6a348f` connects upload and `start`, and `a3db1f9` bounds every host read
  and checks the capacity boundary in Node.
- [Flat.arrayStream](../proto/flight.ilk/ref/wasm/Array.lean): fresh canonical no-heap arrays,
  0–4089 fixed literals in arbitrary order, every i32 chunk. The exported trace concatenates to
  draft `Flight.encode` and ends in zero. See [domain, assumptions and fuel](../proto/flight.ilk/impl/wasm/README.md#checked-flat-array-streams).
- [Full replay on tosh](../proto/flight.ilk/ref/results/wasm-lit.json): `wasm:ede65051cdc2c112`,
  147 audited theorems, only `propext` and `Quot.sound`. All 20 array and 28 scalar Node cases
  matched; leaf, address, saved-cursor and traversal mutants rejected. No trusted-base change.
- Caller task remains in progress: larger layouts and growth during traversal, nested arrays
  and objects, text rows, escaping, hex and numeric formatting. No general encoder label.

### Dynamic flat-array growth — 2026-12-12

- From `b2fea6a`: `b215d8d` checks variable i64 requests, page rounding and cache refresh;
  `422c47e` derives `prepare` and `start` layout across the 4,089 boundary; `231a144` carries
  actual page/cache changes through each child and restart. [Flat.arrayStream](../proto/flight.ilk/ref/wasm/Array.lean)
  now covers all canonical fixed-literal arrays with `n+1 < 2^27` nodes, all i32 chunk
  arguments, assuming the engine supplies required memory and stack. See [bounds and growth paths](../proto/flight.ilk/impl/wasm/README.md#checked-flat-array-streams).
- `7720083`: [Flat.stringReserve](../proto/flight.ilk/ref/wasm/Flat.lean) checks string/key
  reservation from PC 137 to 154 for `pos + 6*len + 120 ≤ 2^32`. No string output claim.
- [Receipt](../proto/flight.ilk/ref/results/wasm-lit.json) for `wasm:ede65051cdc2c112`:
  dynamic traversal replayed on cake, final replay on tosh, 157 audited theorems, only
  `propext` and `Quot.sound`; 58 array and 28 scalar Node cases, four rejected mutants.
  Node checked page transitions around 4,089 and 6,772 children and reached 20,000 children.
  The symbolic limit was not allocated. No trusted-base change or general encoder verdict.
- Remaining: nested traversal and object keys, text scanning, escaping, hex and number
  formatting, and integration with the [encoder proof](task-flight-wasm-prove.md).

### Checked string segments and examples — 2026-12-12

- From `ae32238`, `5cab47f` and `e4677b9` check decoded `$quote` against `Flight.quote`,
  including all single ASCII bytes and all first backslash lanes. Lean rejects a changed
  escape byte and a SIMD threshold change that preserves bytes but changes the footprint.
- `3f504bf` composes `Flat.stringReserve` through short root dispatch; `1adffc3` brings
  the exported `Flight.encode` examples to four, including a shared key/value slice.
  `f7ddf13` proves the opening store, signed cutover and speculative vector store.
  See [domains and limits](../proto/flight.ilk/impl/wasm/README.md#checked-string-segments-and-examples).
- [Replay on tosh](../proto/flight.ilk/ref/results/wasm-lit.json): `wasm:ede65051cdc2c112`,
  182 audited theorems, only `propext` and `Quot.sound`, six Lean controls, 48 Node
  string streams and one additional Node-only text threshold control. No trusted-base
  change or encoder label.
- Next: prove first flagged lane and scalar consumption against the draft laws, then
  induct over the remaining WTF-8 slice with speculative writes and cursor bounds.
  General text rows, nested traversal, hex, numbers and resumption remain open.

### Symbolic SIMD and ASCII quote loop — 2026-12-12

- From `5bdae98`: `bbe385d` proves [mask bits and first flagged lane](../proto/flight.ilk/ref/wasm/Scan.lean)
  for every vector; `b66a38a` proves the [memory window](../proto/flight.ilk/ref/wasm/Window.lean),
  including speculative writes, signed length and empty input. `cd1fab2` binds the complete
  function 9 body and checks the [scalar branches](../proto/flight.ilk/ref/wasm/Scalar.lean).
- `fed14c0`, `73e3cee`, `7269187`: [Quote.loopRun and Quote.quoteAscii](../proto/flight.ilk/ref/wasm/Loop.lean)
  cover arbitrary ASCII lengths fitting the reservation, including every JSON control
  escape, scalar tails and lane-zero overwrites. All stores stay inside the final row
  fragment; memory outside it is preserved. `7931c8a` composes a fetched short root
  through return to `next` PC 295 against `Flight.scalar`, deriving safety of the
  unconditional empty-string read. See [domains](../proto/flight.ilk/impl/wasm/README.md#checked-string-segments-and-examples).
- [Tosh receipt](../proto/flight.ilk/ref/results/wasm-lit.json), `wasm:ede65051cdc2c112`:
  231 audited theorems, only `propext` and `Quot.sound`, 54 string and 58 array Node
  cases, seven Lean mutant rejections including `ctz` → `clz`, plus the Node-only
  text threshold rejection. No trusted-base change or general encoder verdict.
- Next: extend scalar handling to non-ASCII bytes and `0xED`, reconcile byte progress
  with the law's WTF-8 code points across block boundaries, derive heap slices from
  upload and compose text scanning, keys and resumption. Number formatting and text
  row hex are separate from the ASCII control escape digits proved here.

### Valid WTF-8 and vector splits — 2026-12-12

- From `24ca30e`, `11030c1` proves [byte rendering and suffix safety](../proto/flight.ilk/ref/wasm/Wtf.lean)
  from `Flight.wtf8Ok`. `860ad7a` and `fdf366a` check [both ED paths](../proto/flight.ilk/ref/wasm/ED.lean),
  including every surrogate digit combination, exact spans and store bounds.
- `ad42690` generalizes the [loop and caller](../proto/flight.ilk/ref/wasm/Loop.lean) to
  `Quote.quoteWtf` and `Quote.inlineWtf`. Any byte split is allowed. The internal
  theorem covers lengths fitting the ordered source and sixfold reservation; the fetched
  depth-zero root through PC 295 requires fewer than 1024 bytes. See [full bounds](../proto/flight.ilk/impl/wasm/README.md#checked-string-segments-and-examples).
- [Tosh replay](../proto/flight.ilk/ref/results/wasm-lit.json) on `wasm:ede65051cdc2c112`:
  265 audited theorems, only `propext` and `Quot.sound`, 76 string streams, eight
  rejected Lean mutants plus the Node threshold control. Byte 2083 `A0` → `A1` copies
  U+D800 raw; Lean checks that changed observation. No trusted-base change.
- Still open: derive heap slices from upload, prove longer text classification and
  text-row emission, keys and nested traversal, numbers, and exported resumption.
  No general encoder verdict.

### Checked text classification and row suffix — 2026-12-12

- From `39e9ca7`, `06359ac` and `844962a` bind function 8, relate byte progress to
  UTF-16 units and surrogate absence, and prove the [SIMD popcounts](../proto/flight.ilk/ref/wasm/Text.lean).
  `9144141` and `f6b45ac` compose the inner ED loop, scalar tail and outer blocks
  through [Quote.classify](../proto/flight.ilk/ref/wasm/Classify.lean). It returns
  `Flight.isTextRow` with no writes for readable valid WTF-8 below `2^31` bytes,
  including splits and the 1024/3072 shortcuts.
- `7c41b2c` lifts the fetched non-text root cutoff and connects the pass-zero call
  at PC 38. `2900050` joins the [comma and payload](../proto/flight.ilk/ref/wasm/Row.lean)
  to `Flight.textRowsGo` **assuming the header**. See [bounds and PC gaps](../proto/flight.ilk/impl/wasm/README.md#checked-string-segments-and-examples).
- [Tosh replay](../proto/flight.ilk/ref/results/wasm-lit.json): 292 audited theorems,
  only `propext` and `Quot.sound`, 268 string streams and 58 array cases. Nine Lean
  mutant rejections, including the previously Node-only byte 1399 threshold change.
  The mutant returns zero at 1024 bytes instead of entering the scan. No trusted-base change.
- Next: pass-zero PCs 40–61 (ensure, ID, hex, `:T`), pass-one reference, arena
  mapping and streaming across yields. Keys, nesting and numbers remain open.

### Text rows and references — 2026-12-12

- From `71c5555`, `e1dbaef` and `b7061f4` bind function 7 and prove
  [Quote.formatHex](../proto/flight.ilk/ref/wasm/Hex.lean) for every nonzero
  unsigned i32. The byte-1334 mutant changes 35 to 34: Lean verifies it writes
  before the destination at input 16 and rejects the original boundary witness.
- `88c3b61` and `b995884` compose [Quote.emitRow and the reference proofs](../proto/flight.ilk/ref/wasm/Emit.lean).
  Pass zero PC 36–80 now includes `len+48` total reservation, ID increment,
  hex fields, `:T`, comma and raw payload against `Flight.textRowsGo`. Pass one
  PC 253–348 matches `Flight.scalar` after separators, or from PC 137 including
  reservation at depth zero. See [domains and bounds](../proto/flight.ilk/impl/wasm/README.md#checked-string-segments-and-examples).
- `15814f4` adds six exported text-array streams spanning digit-width changes
  and yields. [Tosh receipt](../proto/flight.ilk/ref/results/wasm-lit.json) for
  `wasm:ede65051cdc2c112`: 319 audited theorems, only `propext` and `Quot.sound`,
  ten Lean mutant rejections, 268 string and 58 flat-array streams in addition
  to the six text arrays. No trusted-base change or general encoder verdict.
- Next: derive local slice correspondence from upload and node loads, link
  pass-zero IDs through reset to pass-one preorder across yields, and compose
  nested separators, keys and numbers. The caller task remains in progress.

### Exported string roots — 2026-12-13

- From `8c176e6`, `bce97cc` derives the tag, length, exact low-word offset
  and `strOf` slice for any in-range node with an uploaded, bounded slice.
  The shared layout now tracks arena size and model ID. `9fa451d` proves
  the pass-one fetch through resumption, newline and terminal zero.
- `02fc410` proves [Quote.stringStream](../proto/flight.ilk/ref/wasm/Root.lean)
  from fresh `prepare`, upload and `start` to `Flight.encode` for well-formed
  one-node tag-4 arenas and all i32 chunks, with initialized tables, successful
  growth and `outputBase + textRows.length + 6*fieldA + 122 ≤ 2^32`.
  See [domains and progress](../proto/flight.ilk/impl/wasm/README.md#checked-exported-string-roots).
- `c5236aa` generalizes scan resumption to arbitrary cursor and ID. The
  byte-705 reset mutant preserves piece lengths but changes `$1` to `$2`
  at all four cut combinations. [Tosh replay](../proto/flight.ilk/ref/results/wasm-lit.json):
  `wasm:ede65051cdc2c112`, 338 audited theorems, only `propext` and
  `Quot.sound`, eleven Lean mutant rejections. No trusted-base change.
- Still in progress: induct over multi-node scans and model traversal to
  relate IDs to the count of preceding text values, including separators,
  keys and nested containers. Number formatting and general exported
  composition remain open. No general encoder verdict.

### Multi-node IDs and flat mixed streams — 2026-12-13

- From `8837773`, `18af37a` indexes both draft walks by the number of
  preceding text nodes. Changing only the third reference from `$3` to `$4`
  leaves all three rows, both earlier references and every piece length
  intact at six chunk sizes. Lean rejects the changed call at `Quote.refPrefix`.
- `6790495`: [Quote.scanAllIds and Quote.modelAllIds](../proto/flight.ilk/ref/wasm/Mixed.lean)
  carry that count through both chunk branches at each node. The checked
  [switchModel](../proto/flight.ilk/ref/wasm/Root.lean) resets the ID with
  arbitrary saved cursor, live locals and buffered output.
- `2d2ffe7`: [Quote.mixedStream](../proto/flight.ilk/ref/wasm/Mixed.lean) composes fresh
  `prepare`, upload, `start`, `next` and `out` through terminal zero against
  draft `Flight.encode` for every i32 chunk. Nonempty flat arrays may mix
  fixed literals and valid WTF-8 slices, including repeated offsets. Require
  `n+1 < 2^27` nodes, initialized tables, successful preparation and the
  [prepared cache budget](../proto/flight.ilk/impl/wasm/README.md#checked-mixed-flat-arrays).
- [Tosh replay](../proto/flight.ilk/ref/results/wasm-lit.json) against
  `wasm:ede65051cdc2c112`: 377 distinct audited theorems, only `propext`
  and `Quot.sound`, twelve targeted Lean mutant rejections. Receipt inputs
  match locally. No trusted-base change.
- Still in progress: allow cache refresh and growth during mixed traversal,
  then cover nesting, object keys, number formatting and general exported
  composition. No general encoder verdict.

### Mixed streams with dynamic growth — 2026-12-13

- From `2976254`, `e87cf89` adds [Flat.resizeBounds](../proto/flight.ilk/ref/wasm/Flat.lean), which
  supplies the post-reservation domain and physical room on cache hits,
  refreshes and successful multi-page growth. Both
  [mixed walks](../proto/flight.ilk/ref/wasm/Mixed.lean) now recurse with
  the actual post-reservation layout, preserving the uploaded arena, tables,
  buffered prefix, text ID and live array stack across yields. The pass switch
  and root opening check their own reservations. The quote lemma allows for
  the byte spent on a comma after reserving.
- `Quote.mixedStream` still covers every i32 chunk through terminal zero
  against draft `Flight.encode`. The previous prepared-cache ceiling becomes
  a Wasm32 bound: `B + E + 6*M + 14*n + 122 ≤ 2^32`, alongside
  `B + 65552 ≤ 2^32` and `1 ≤ n`, `n+1 < 2^27`. See the
  [domain and reservation sites](../proto/flight.ilk/impl/wasm/README.md#checked-mixed-flat-arrays)
  for definitions and host assumptions.
- `d93ea06`: byte 468 changes the rounding bias to 65534. At one byte
  beyond three pages the mutant stays at three instead of growing to four
  in both passes. Equality and two bytes over agree, as do all emitted bytes
  and piece lengths. The driver requires a type mismatch in `Next.rounding`.
  [Tosh replay](../proto/flight.ilk/ref/results/wasm-lit.json) for
  `wasm:ede65051cdc2c112`: 383 distinct audited theorems, only `propext` and
  `Quot.sound`, thirteen targeted Lean mutant rejections. Receipt inputs
  match locally. No trusted-base change or general encoder verdict.
- Still in progress: nested containers, object keys, number formatting and
  general exported composition. The sufficient bound budgets an uncut
  stream; inputs that fit only with early yields are outside the result.

## Evidence — nested arrays from `dc3f5b7`

- `2e64e63`: [Flat.lean](../proto/flight.ilk/ref/wasm/Flat.lean) generalizes the
  separator, push, empty pair, decrement and pop steps to the actual depth
  global. [Quote.unwindAll](../proto/flight.ilk/ref/wasm/Nested.lean)
  implements `Flight.complete` down the live stack with a fixed node cursor.
  Byte 1250 changing the pop decrement to zero loses two brackets on
  `[[text,[[]]],text]` without changing either text ID. The driver requires
  a type mismatch at the constant push in `Flat.popAt`. Tosh replay:
  398 audited theorems, fourteen targeted rejections, staged inputs
  matched the receipt.
- `9654818`: `Quote.nestedStream` composes `scanAllIds`, the pass switch and `walkAll`
  through terminal zero. `shapeStep` carries the law's remaining shape
  check; `segmentLaw` relates the bytes to `modelGo`. Pushes skip the
  chunk test; values unwind before the test. Both continuation and restart
  consume one node, carrying the post-reservation layout and live frames.
  See [bounds and invariant](../proto/flight.ilk/impl/wasm/README.md#checked-nested-arrays).
  [Full tosh replay](../proto/flight.ilk/ref/results/wasm-lit.json) for
  `wasm:ede65051cdc2c112`: 418 distinct audited theorems, only `propext`
  and `Quot.sound`, fourteen targeted mutant rejections. Receipt inputs
  match locally. No trusted-base change or general encoder verdict.
- Supplemental Node probes on tosh (outside the receipt) matched expected
  bytes through zero at chunks 0, 1, 128 and `0xffffffff`. A chain of 64
  unary arrays ending in `[]` gave lengths `132,1,0` at chunk 1. With
  63 unary arrays between two references in a root array, both strings
  sharing 98,000 bytes, chunk 1 gave `98009,98009,7,129,6,1,0`; memory
  reached five pages in the scan and twelve in the model.
- Still in progress: objects and keys, number formatting, inputs fitting
  only with early yields, and general exported composition.

## Evidence — mixed arrays and objects from `b7ccca9`

- `ee8c19d`: [Quote.nestedStream](../proto/flight.ilk/ref/wasm/Nested.lean)
  now composes keys, empty objects and mixed nesting with the two passes,
  growth and resumptions through zero. The memory invariant tracks the
  frame kind, count and first flag. `shapeStep` carries the law's key
  histories and pending-key state; `shapeClose` relates the remaining
  counts to `Flight.complete`. Each step consumes one node. Keys skip
  the chunk test; only completed values decrement the parent count.
- [Bounds and assumptions](../proto/flight.ilk/impl/wasm/README.md#mixed-arrays-and-objects):
  `Flight.WellFormed`, non-number nodes, `1 ≤ N < 2^27` total nodes,
  at most 64 live frames, `B + 65552 ≤ 2^32` and
  `B + E + 6*M + 120 ≤ 2^32`. `M` now bounds key and value byte lengths.
- [Tosh replay](../proto/flight.ilk/ref/results/wasm-lit.json) on
  `wasm:ede65051cdc2c112`: 428 distinct audited theorems, only `propext`
  and `Quot.sound`, fifteen targeted rejections. Changing byte 970 adds
  a dollar to every key without changing value escaping, text rows or
  IDs. Lean rejected the PC 241 step at `Quote.keyFlag`. Receipt inputs
  matched locally. No trusted-base change.
- Supplemental Node probes on tosh (outside the receipt) matched expected
  bytes at chunks 0, 1, 63, 98009 and `0xffffffff`. Cases included `{}`,
  shared key/value slices, a lone surrogate and a 113-node mixed tree
  with 64 live frames. That tree emitted 490,443 bytes; at chunk 1 the
  scan reached five pages and the model thirteen.
- Still in progress: number formatting, streams fitting only with early
  yields and general exported composition. No general encoder verdict.

## Evidence — number paths from `2a9be56`

- `c10f3cc`: [checked formatter](../proto/flight.ilk/ref/wasm/Number.lean)
  and [domain](../proto/flight.ilk/impl/wasm/README.md#checked-number-paths).
  Internal `$num` returns the exact state and writes for signed zeros,
  infinities and every NaN payload. `Decimal.exactEntry` takes the two
  signs of nonzero exact integers below `2^53` through call 10, including
  unsigned conversion. `integerLaw` proves the signed digits from the
  draft search and rounding interval, independently of the formatter.
  `unpack` relates PC 92–115 to the draft mantissa and binary exponent.
- [Tosh replay](../proto/flight.ilk/ref/results/wasm-lit.json) on
  `wasm:ede65051cdc2c112`: 475 distinct audited theorems (47 number
  results), only `propext` and `Quot.sound`, 16 targeted rejections.
  Byte 2804 sent fractions down the integer path; Lean rejected
  `Decimal.testGate`. Receipt inputs matched. No trusted-base change.
- Next: prove `$utoa`'s pair loops, scratch range and copy through return;
  connect `$umulh`, `$rop`, the powers table and Schubfach selection to
  the draft rounding and shortest rules. The four complete Schubfach
  executions are witnesses only. Tag 3 stream composition, early-yield-only
  fits and the general encoder verdict remain open.

## Evidence — integer returns and number streams from `27d0466`

- `f662bfe`: [digit proof](../proto/flight.ilk/ref/wasm/Digits.lean)
  covers both checked `$utoa` loops below `10^17`, including zero-padded
  low groups. `exactPrint` composes sign, confined scratch, `$lit` and
  return against the independent `integerLaw`. Increasing the divisor
  at byte 2243 made `±100000000` print nine zeros with the original sign;
  both positive neighbors still matched. Lean rejected `Decimal.divisor`.
- `703f046`: [covered numbers](../proto/flight.ilk/ref/wasm/NumberNode.lean)
  now compose through [nestedStream](../proto/flight.ilk/ref/wasm/Nested.lean)
  for every i32 chunk under the [stream bounds](../proto/flight.ilk/impl/wasm/README.md#mixed-arrays-and-objects).
  This includes both zeros, infinities, all NaNs and signed exact integers
  of magnitude below `2^53`. The Node probe matched 196,289 bytes at
  five chunk sizes with 64 live frames.
- [Tosh replay](../proto/flight.ilk/ref/results/wasm-lit.json) on
  `wasm:ede65051cdc2c112`: 513 distinct audited theorems, only `propext`
  and `Quot.sound`, 17 targeted rejections. Receipt inputs matched
  locally. No trusted-base change.
- Still open: general Schubfach arithmetic, selection and layout against
  the draft law, remaining finite doubles in streams, early-yield-only
  fits and the general encoder verdict.

## Evidence — Schubfach arithmetic from `38eeb11`

- `e5d1336`: [decoded helpers](../proto/flight.ilk/ref/wasm/Product.lean)
  prove unsigned multiply-high and the actual truncated sticky operation
  for 63-bit limbs and even i64 input. Byte 2619 changed OR to XOR:
  `0.013` became `0.012999999999999999` and `5e-324` became `4e-324`.
  Lean rejected `Decimal.roundBit` at `$rop` PC 24.
- `8a1101f`: [scaling](../proto/flight.ilk/ref/wasm/Scale.lean),
  [execution and separation](../proto/flight.ilk/ref/wasm/Bounds.lean)
  and [grid laws](../proto/flight.ilk/ref/wasm/Grid.lean) cover both
  branches for `-1074 ≤ e ≤ 971`, `0 < m < 2^53`. PC 115 through
  arrival at 217 includes the two table loads and all three products.
  With initialized powers and one page, the lower candidate is the draft
  floor at `k`; even-grid comparisons and `Flight.roundsTo` at `k`
  are exact. See [domains and bounds](../proto/flight.ilk/impl/wasm/README.md#schubfach-arithmetic).
- [Tosh replay](../proto/flight.ilk/ref/results/wasm-lit.json) on
  `wasm:ede65051cdc2c112`: 553 distinct audited theorems, only `propext`
  and `Quot.sound`, 18 targeted rejections. Receipt inputs matched
  locally. No trusted-base change.
- Next: PC 217 onward, prove the multiple-of-ten and unit candidates,
  tie selection and equivalence to the first successful `shortestAux`
  precision. General layout, finite-number stream composition,
  early-yield-only fits and the general encoder verdict remain open.

## Evidence — shortest selection from `2991c58`

- `14b19c8`: [checked selection](../proto/flight.ilk/ref/wasm/Select.lean)
  from PC 217 to PC 322, including reciprocal division, tens and unit
  tests and signed midpoint/parity. Changing byte 3249 from 1 to 0
  forced the lower candidate on ties. `±(2^50 + 0.75)` ended in `.7`
  instead of `.8`; the `.25` and `.5` controls agreed. Lean rejected
  the altered constant at `Decimal.tieMask`.
- `68fd29a`: [window](../proto/flight.ilk/ref/wasm/WindowLaw.lean),
  [search](../proto/flight.ilk/ref/wasm/Decision.lean) and
  [composition](../proto/flight.ilk/ref/wasm/Shortest.lean) prove
  equivalence to the first successful draft `Flight.shortestAux`
  precision after normalization. Domain `0 < m < 2^53`,
  `−1074 ≤ e ≤ 971`; the coefficient is positive and below `10^17`.
  `fallbackSelection` connects PC 67 to PC 322 without writes on finite
  nonzero integer-gate misses with one or more pages and initialized
  powers. See [proof boundary](../proto/flight.ilk/impl/wasm/README.md#shortest-selection).
- [Tosh replay](../proto/flight.ilk/ref/results/wasm-lit.json) on
  `wasm:ede65051cdc2c112`: 603 distinct audited theorems, only `propext`
  and `Quot.sound`, 19 targeted rejections. Receipt inputs matched.
  No trusted-base change or counterexample to the normalized law.
- Next: compose the PC 322 digit call, prove actual zero trimming and
  fixed/scientific layout against `Flight.toStringPos`, then return and
  extend the stream theorem. Early-yield-only fits and the general
  encoder verdict remain open.

## Evidence — layout and all binary64 nodes from `ecc5b46`

- `ceeff21`: [digit write and actual trimming](../proto/flight.ilk/ref/wasm/Trim.lean)
  from PC 322 through dispatch. The threshold control changes byte 3421
  from −6 to −5 at PC 407. Node printed `±1e-6` instead of `±0.000001`;
  `1e-7`, `1e-5`, `1e20` and `1e21` agreed. Lean rejected `Decimal.layoutLimit`.
- `af9cf2d`: [layout and return](../proto/flight.ilk/impl/wasm/README.md#layout-and-return)
  against draft `Flight.toStringPos`, including exponent scratch reuse.
  `Quote.formatNumber` covers every binary64 word, with a caller and
  initialized tables, `65536 ≤ p`, `p+25 ≤ pages*65536`, `p+25 < 2^32`.
  At most 25 bytes including sign; every store confined to scratch
  `[11776,11808)` or the returned output span.
- [Nested stream](../proto/flight.ilk/ref/wasm/Nested.lean): no numeric
  payload restriction. Fresh well-formed arenas with `Nodes`, bounded
  key/string lengths `M`, `1 ≤ N < 2^27`, at most 64 live frames,
  `B+65552 ≤ 2^32`, `B+E+6*M+120 ≤ 2^32`, initialized tables,
  successful required grows and sufficient stack. Every i32 chunk;
  remaining nodes decrease through yields, and the finite trace through
  zero concatenates to draft `Flight.encode`. See [domain](../proto/flight.ilk/impl/wasm/README.md#mixed-arrays-and-objects).
- [Tosh replay](../proto/flight.ilk/ref/results/wasm-lit.json) for
  `wasm:ede65051cdc2c112`: 687 distinct theorems, only `propext` and
  `Quot.sound`, 20 targeted rejections. Receipt inputs matched locally.
  No trusted-base change or counterexample to the original layout.
- The caller work is complete on this sufficient domain. Separate work:
  [early-yield-only fits](task-flight-wasm-yield-fits.md) and the
  [whole-cell footprint and encoder verdict](task-flight-wasm-prove.md).
