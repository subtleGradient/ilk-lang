# wasm: the Flight encoder as one WebAssembly module

[task-flight-wasm](../../../../.tasks/task-flight-wasm.md). The encoder of the basic subset ([the package README](../../README.md)): an
arena in, React's bytes out, as one module of 14 functions, written as machine code and kept as a listing.

| file | what |
|---|---|
| [encode.wat](encode.wat) | the source: the text format with names and comments; the tables between its markers come from [ref/wasm/tables.py](../../ref/wasm/tables.py) |
| [encode.ilk.wasm.htm](encode.ilk.wasm.htm) | the listing: the module, one instruction per line, canonical (`ilk wasm --accept` writes it from the source) |
| [../../bin/wasm32/encode.wasm](../../bin/wasm32/encode.wasm) | the published module, 13,903 bytes (`ilk wasm` writes it from the listing) |
| [../../js/](../../js/README.md) | the JavaScript host, the shape of an npm package (not published): value → arena → module → pieces |
| [../../ref/wasm/](../../ref/wasm/) | the checks: `impl.mjs` (conform's `--impl`), `numbers.mjs`, `browser.mjs`, `test_js.mjs`, `bench.mjs`, `ops.py`, `evidence.sh` |

## The gate and the identity (`ilk wasm`, [ilk/mc/wasmgate.py](../../../../ilk/mc/wasmgate.py))

Three files hold the same bytes: the source `encode.wat`, the listing and `bin/wasm32/encode.wasm`. `ilk wasm --check` refuses them when any two
differ, and prints the listing diff. The listing is what a reviewer reads, and what a proof will be about. The source is what people and
models edit: WebAssembly addresses everything by index, so a listing without names is hard to change by hand. The module's identity is
`wasm:` + 16 hex digits of the sha256 of its bytes, which is hash rule 2 for Arm (words only, no notes). Every results file under
[ref/results/](../../ref/results/) names the identity it is about, and `--check` reports a file that names another one as stale.

Why not through `spec.ilk`, `ilk check` and the ledger: this package is an experiment with no `spec.ilk` (as `flight` is for Arm), and `ilk check`
calls cells through the C ABI, which a module doesn't have. Wiring a `wasm` tier into `discover` and `cell_hash` would have been code that
nothing exercises. `ilk checks` printed the same on master and here, so no check version moved.

## Design

- **Interface.** `prepare(len)` returns where the host writes the arena (65536). `start(chunk)` reads its header: 0, or 1 for a bad one.
  Each `next()` returns n and leaves n bytes at `out()`: at least `chunk` bytes, except the last piece, and 0 at the end. `number(bits)` is there for tests.
  The host copies each piece out before the next call.
- **Two forward passes, one stack.** Pass 0 scans the string nodes and writes the text rows (a flat scan, since keys have their own tag). Pass 1
  writes row 0 from the nodes in order, with a 64-level stack of (values left, kind, first). This is the reference's `pieces`, in the same order.
- **Streaming at node granularity.** A piece ends after the node that takes it to `chunk` bytes. Before each node the module makes room for that
  node's worst case: 6 bytes per string byte plus 104, or the string itself for a text row. It grows its memory when needed, so a single
  huge token makes one large piece. React does the same: a text row is one chunk.
- **Memory.** Tables (11 KB), the stack and scratch are at fixed addresses. The arena is at 64 KiB, and the output follows the arena. Memory grows to the largest
  arena plus output and never shrinks.
- **Preconditions.** The module trusts that the arena is well-formed, which `js/flight.mjs` guarantees by building it. On any other input it still stays inside
  its own memory (WebAssembly's bounds checks) and every loop ends, because each step moves forward.

## Numbers: Schubfach, as on AArch64

The AArch64 lane chose R. Giulietti's Schubfach, the JDK's `DoubleToDecimal`, with one change for ECMA-262: the shortening step is tried from two
digits, not three (`ref/schubfach.py` on lane/flight-a64). It is correct by construction: one 126-bit constant per decimal exponent, three products
rounded to odd, no search and no fallback. It uses fixed-size integer arithmetic only, and that is what a proof of `ShortestRule` can follow.
**The same choice is right here**, and this module does what that lane does: the same constants, the same steps, a tables generator written
again from the paper, not copied. One algorithm, so one future proof serves both targets. What WebAssembly changes:

- **No 64 × 64 → 128-bit multiply.** `i64.mul_wide_u` belongs to the wide-arithmetic proposal, not to the standard yet. `umulh` is four 32 × 32 products,
  and each number needs seven of them: two per rounded product, plus one to divide by ten. Even so, the module formats numbers about as fast as V8's own
  `JSON.stringify` (the speed table below).
- **The table is most of the module**: 9,872 of 13,903 bytes (617 × 16). A smaller table would cost multiplications for every number; the
  module is still a tenth of React's encoder in bytes.
- **An integer below 2^53 skips Schubfach**: its digits are the integer's. Every integer below 2^53 is a double, and its neighbours are at most 1
  away, so no shorter decimal rounds to it. Ids, counts and timestamps take this path. It is one more case a proof has to cover: the
  integer is exact, and Number::toString writes it whole because n ≤ 16 ≤ 21.
- **Digits** come two at a time from a 200-byte table. The divisions by 100 are multiply-shifts, and one 64-bit division splits a 17-digit value. Trailing
  zeros are removed from the text, not by dividing.

Rejected: Ryu (bigger tables, the same 128-bit products), Grisu (needs a slow fallback for about 0.5% of values), V8's own
`Number.prototype.toString` through an import (not machine code, and one boundary crossing per number), and float tricks
(`x · 10^d` and a round-trip test), which are fast on short decimals but correct only by testing, not by an argument.

## SIMD: measured, kept where it paid

Two places, each A/B-tested against the scalar module in the same session on tosh (`ref/wasm/ab.sh`; the speed table's `wasm-arena` rows are the module alone):

| change | workload | scalar | SIMD |
|---|---|---|---|
| `$textrow`: 16 bytes at a time, look for 0xED and count UTF-16 units with `i8x16.bitmask` + `i32.popcnt` | text (long strings) | 235–238 MB/s | 1,502–1,692 MB/s |
| `$quote`: store 16 bytes, move past those that need no escape (`<0x20`, `"`, `\`, 0xED) | prose (ASCII) | 321–375 MB/s | 775–1,062 MB/s |
| both | products | 163–195 MB/s | 219–237 MB/s |
| both | escapes (an escape every few bytes) | 240–243 MB/s | 221–286 MB/s: no clear change |

Both stay. The escape-heavy case neither gains nor loses beyond noise. Numbers and structure have nothing to vectorise. For a proof, SIMD adds
10 instructions of the `fd` prefix to model. Each is a lane-wise byte operation or a bitmask, so the Lean model treats a `v128` as 16 bytes.

## Instructions used (what [task-flight-wasm-model](../../../../.tasks/task-flight-wasm-model.md) must cover)

`python3 proto/flight.ilk/ref/wasm/ops.py --md` prints this list from the listing: 83 distinct instructions, 1,681 in all, in 14 functions.

| class | instructions (times used) |
|---|---|
| alu | `i32.clz` (1), `i32.ctz` (1), `i32.popcnt` (2), `i32.add` (80), `i32.sub` (33), `i32.mul` (2), `i32.and` (15), `i32.or` (8), `i32.shl` (13), `i32.shr_u` (5), `i64.add` (26), `i64.sub` (6), `i64.mul` (14), `i64.div_u` (1), `i64.and` (9), `i64.or` (2), `i64.shl` (11), `i64.shr_s` (3), `i64.shr_u` (15), `f64.trunc` (1) |
| cmp | `i32.eqz` (8), `i32.eq` (14), `i32.ne` (7), `i32.lt_s` (3), `i32.lt_u` (10), `i32.gt_s` (2), `i32.gt_u` (2), `i32.le_s` (4), `i32.ge_s` (1), `i32.ge_u` (11), `i64.eqz` (3), `i64.ne` (3), `i64.lt_s` (4), `i64.gt_u` (1), `i64.le_u` (5), `i64.ge_u` (3), `f64.eq` (1), `f64.lt` (1) |
| const | `i32.const` (235), `i64.const` (76), `f64.const` (1) |
| conv | `i32.wrap_i64` (10), `i64.extend_i32_s` (3), `i64.extend_i32_u` (14), `i64.trunc_f64_u` (1), `f64.reinterpret_i64` (1) |
| ctl | `unreachable` (1), `block` (18), `loop` (11), `if` (51), `else` (8), `end` (94), `br` (20), `br_if` (14), `br_table` (1), `return` (20), `call` (38) |
| mem | `i32.load` (9), `i64.load` (3), `i32.load8_u` (23), `i32.load16_u` (4), `i32.store` (4), `i32.store8` (25), `i32.store16` (12), `memory.size` (2), `memory.grow` (1), `memory.copy` (2), `memory.fill` (2) |
| simd | `v128.load` (2), `v128.store` (1), `v128.const` (7), `i8x16.eq` (4), `i8x16.lt_s` (1), `i8x16.lt_u` (1), `i8x16.ge_u` (1), `v128.or` (3), `v128.any_true` (1), `i8x16.bitmask` (3) |
| var | `select` (10), `local.get` (416), `local.set` (137), `global.get` (37), `global.set` (22) |

Four floating-point instructions sit on the integer fast path: `f64.reinterpret_i64`, `f64.lt`, `f64.eq`, `f64.trunc`, plus `i64.trunc_f64_u` and one
`f64.const`. They are deterministic for the values that reach them (positive, finite, not NaN), so the model needs no NaN sets for them. A model
that left floats out entirely could instead admit an integer-only test (the exponent and the low mantissa bits), at a cost the bench would show.
