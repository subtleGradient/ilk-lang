# The WebAssembly engines' differential test

A WebAssembly instruction enters [`subset.toml`](../../subset.toml)'s `[wasm]` only if the Lean model of it agrees with four real engines on
this test ([the admission SOP](../../SUBSET.md), the `isa` kind of [ADMISSIONS.md](../../ADMISSIONS.md)). WebAssembly has no hardware to run
on, so the engines stand where cake's M4 stands for [the AArch64 test](../README.md). The model is [IlkLean/Wasm](../../IlkLean/Wasm/README.md).
The plan is [the WebAssembly proof note](../../../../proto/notes/ilk-wasm-proof.md).

```sh
tools/ilk-remote tosh --detach -- ilk/lean/difftest/wasm/run.sh --phase 1     # then 2, then 3; fetch each job before the next
tools/ilk-remote tosh -- bash -c 'cd ilk/lean/difftest && python3 wasm/decode_parity.py'    # step 1, about 3 minutes
tools/ilk-remote tosh -- bash -c 'eval "$(tools/wasm-toolchain env)"; cd ilk/lean/difftest && python3 wasm/spec.py --phase 3'  # step 2
tools/ilk-remote tosh --detach -- bash -ec 'WASM_JOBS=1 ilk/lean/difftest/wasm/run.sh --phase all -n 128; cd ilk/lean/difftest; python3 wasm/mutants.py wasm/out --json wasm/results/mutants.json'
```

Options of `run.sh`: `--phase 1|2|3|all` (one family group at a time, or all three; only `spec.py` is cumulative),
`-n N` random cases per subject (default 100000), `--seed S`, `--only SUBJECT...` and `WASM_JOBS=P` shards.
The comparer requires all phase subjects, including on a filtered run. A small or filtered run cannot earn an admission.
`coverage` counts cases in modules tagged with that subject, including edges, with constants counted in batches of 16
(the last batch can be short). These are opportunities to exercise the instruction, not a dynamic execution count:
a control path may skip a branch, and some grow-family calls read only the size. The generator sets the random budget.

## Admission receipts (tosh, 2026-12-12)

Seed `wasm-difftest-1`, `-n 100000`. Fetch the JSON with `tools/ilk-remote fetch tosh JOB --fetch ilk/lean/difftest/wasm/results/phase1.json`
(substitute the receipt name). The phase 1 job started December 11. The [admissions](../../ADMISSIONS.md) name the jobs.

| evidence | scope |
|---|---|
| [phase 1](results/phase1.json) | 67 scalar, memory and control subjects, six shards. Before the decoder fix for a stray `else`, which cannot occur in a validated engine module. |
| [phase 2](results/phase2.json) | 10 SIMD subjects, three shards |
| [phase 3](results/phase3.json) | 6 floating-point subjects, three shards |
| [parity](results/parity.json) | 14 encoder functions and 1,000,000 random bodies, including malformed inputs; zero differences |
| [core suite](results/spec.json) | 6,595 of 14,804 invocations checked, zero failures. 7,914 excluded by instruction, value or state dependencies, 295 by module. |
| [mutants](results/mutants.json) | Each mutation rebuilt separately. The original first ran all 180,963 small-corpus calls; mutants replay the affected subjects. Only a decoded mismatch or a disagreement with the engines counts. |

The initial phase 2 and 3 runs produced engine outputs but the original 67-name decoder refused the new modules.
We kept the cases and all four engine outputs, rebuilt `wasmdiff` with the expanded list, ran it on each `cases.I`,
then reran `compare.py` as in [run.sh](run.sh). The small corpus used the same procedure in [mutants.py](mutants.py).
The [original plan](../../../../proto/notes/ilk-wasm-proof.md) proposed a uniform 256-byte window. Here we vary its size
by family and check changed bytes beyond it as well, to catch misplaced stores.

## The four engines, and the claim the admission rests on

| engine | how it runs here | version (tosh, 2026-12-11) |
|---|---|---|
| V8 | Node, `engines.js` | Node 26.13.0 |
| SpiderMonkey | Mozilla's `js` shell, `engines.js` | JavaScript-C162.0 (`tools/wasm-toolchain`, sha256-checked) |
| JavaScriptCore | WebKitGTK's `jsc` shell, `engines.js` | WebKitGTK 2.54.3 (`/usr/lib/webkit2gtk-4.1/jsc`) |
| Wasmtime (Cranelift) | its Python embedding, `wasmtime_run.py` | wasmtime 51.0.0 (PyPI wheel, `pip --require-hashes`) |

**The claim**: where four independent engines, three of them shipped in every browser and one built on a different compiler (Cranelift), agree
on what an instruction does to a state, that is what the specification says it does. The claim is the weak point, and an admission states it
plainly. Engines share bugs only rarely, and they are tested against the spec's own suite. Step 2 below holds the model to that suite
directly, so on the cases it covers the engines are not the only witness.

## What it does

| file | role |
|---|---|
| [gen.py](gen.py) | the cases: families of small modules, each case a function index, arguments, a memory window and globals |
| [engines.js](engines.js) | runs the cases in V8, SpiderMonkey or JavaScriptCore (one plain script for all three) |
| [wasmtime_run.py](wasmtime_run.py) | runs them in Wasmtime |
| [../WasmDiff.lean](../WasmDiff.lean) | runs them in the model (`decodeBody`, then `invoke`); also `--decode` and `--script` |
| [compare.py](compare.py) | the verdict: engines against each other, then the model against them |
| [run.sh](run.sh) | generate in shards, run all five, compare |
| [decode_parity.py](decode_parity.py) | step 1: the model's decoder against `ilk/mc/wasm.py` on the encoder's functions and a million random bodies |
| [spec.py](spec.py) | step 2: the spec's core tests (WebAssembly/testsuite, pinned) through the model |
| [mutants.py](mutants.py) | step 4: plants bugs in the model one at a time; each must be caught |

**A case** is one call of one exported function. Before it, memory is zero except for a window of test bytes (usually 64 bytes, or 1,024 for
`memory.copy` and `memory.fill`), and the globals have the case's values. After it, each side reports:
- whether it trapped, and the results;
- the window's bytes;
- every other byte that changed, and on the model's side every byte it says it stored;
- the pages and the globals.

The memory comparison is exact. A byte an engine changed outside the window must be one the model stored, with the same value, and every
nonzero byte the model stored there must be one the engine shows. So a store the model writes to the wrong place, or one it forgets, fails.

**Values crossing JavaScript.** i32 and i64 cross as numbers and BigInts. Floats never cross as arguments: they enter as i64 bits and are
reinterpreted inside the function (`f64.reinterpret_i64`), since a JavaScript engine need not keep a NaN's payload. A float result's bits are
seen exactly only on Wasmtime; JavaScript engines show only that it is a NaN. A v128 never crosses at all: vector tests load from and store
to the window.

**NaN results.** For `f64.trunc` the spec lets a NaN result be any arithmetic NaN (a canonical one for canonical inputs, 4.3.3). The test
accepts any NaN from a JavaScript engine and, on Wasmtime, any NaN with the quiet bit. The model gives the input with its quiet bit set. For
`f64.const` and `f64.reinterpret_i64`, which keep bits, Wasmtime's bits must equal the model's exactly.

**Families** (gen.py's docstring has the details):
- `unop` and `binop`: every admitted integer operator. Binary cases cross 58 i32 or 71 i64 edge values; then random bits, and values near the edges.
- `const`: edge and random immediates, 16 per function.
- `locals` and `globals`: random moves between slots of one type.
- `select`.
- `load` and `store`: 32 offsets, from 0 to 2^32-1, with random alignments. Addresses are in bounds, in the last bytes of memory, and far out.
- `grow`: a fresh instance per case, within and beyond the maximum of 4 pages.
- `bulk`: `memory.copy` (overlapping both ways) and `memory.fill`, at the ends of memory and beyond.
- `control`: random structured programs. They have blocks and ifs with and without results, loops with a counter that nothing else
  writes, and `br`, `br_if` and `br_table` to every enclosing block. They also have `return`, `unreachable`, `select`, and calls between the
  module's functions (each calls only those before it, so every program ends). A `br_table` ladder shows which label was taken.
- `simd`: every lane-wise operator on byte pools crossed lane by lane, plus random vectors with equal lanes made likely. Also
  `v128.load` and `v128.store` at the same 32 offsets, and random `v128.const`.
- `float`: f64 edges (both zeros, infinities, NaNs of every kind, subnormals, the integer and conversion borders and their neighbours), crossed for `eq` and `lt`.

## Not covered

- Validation. Every module the generator makes validates, and the engines check that. Invalid bodies are the decoder's and `invalid`'s business, not the engines'.
- Stack exhaustion: the model has no call-depth limit. Recursion is not generated.
- `memory.grow` failing for want of memory. The engines here never refused a grow within the maximum, and the model assumes they don't.
- Instructions outside the 83 the Flight encoder uses, and features outside the model (tables, `call_indirect`, imports, multiple memories,
  SIMD beyond the 10 instructions).
