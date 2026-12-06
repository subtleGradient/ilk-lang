Source: [[log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5|coronagraph run 2: AI systems code (the pick)]]
Context: [[log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1743-mayaz-17m-groundwork-opus-5.5|MayaZ-17M groundwork]]

# Interlinear MayaZ-17M: a semantic-decision primitive on the M1

**What was asked:** “a ludicrously fast, directly callable semantic decision primitive” on this M1, running
MayaZ-17M, “taking a question, context and candidate choices and returning a probability distribution without
generating text.” It was to be built in the notation the coronagraph run picked, and to show where that notation is
strong and where it falls short.

**What was built:** `proto/` at the project root.

- **`mayaz.ilk`** is the program: an *interlinear kernel*, which is the least unfit idea of the run. It is one store
  with 14 columns, one per cell. Each column carries these tiers:
  - `\in`: plain words, quoting the user where possible
  - `\law`: a float64 numpy reference
  - `\ev`: the evidence that was run
  - `\bud`: the budget
  - `\cap`: the cage and preconditions
  - `\c99`: portable C
  - `\t8103`: M1 AArch64 with NEON and AMX
  - `\ane`: an explicit gap, with its reason
- **`ilk/ilk.py`** (984 lines) and `ilk/bud.py` are the tools. They parse and align the store, show lenses, extract
  plain `.c` and `.s` files for stock gcc and as, and bind each column to the best cell that passed. They also run the
  glossing checker, the cage lint, budgets and a profile lens, and keep the ledger.
- **`build/libmayaz.so`** (72 KB) exports `mayaz_open`, `mayaz_decide_ids` and `ilk_decide`. `mayaz_ctypes.py`
  wraps them for text: `Model().decide(type, state, question, options)`. Text is tokenized at the boundary by the
  upstream MayaZ renderer, using HF tokenizers.
- **`ledger.json`** records every cell's pass or fail. Each record carries the cell's hash (law, evidence, cage,
  machine text and that tier's prelude), the toolchain pin, and the binding under which the driver's end-to-end
  evidence was obtained.
- **`bench/bench.c`** is a C-only harness with latency, sustained and energy modes. **`counsel/`** holds opposing
  counsel's attacks and report.

## Results

Fidelity is measured against onnxruntime 1.32 running `mayaz_fp32.onnx` in fp32.

| Evidence | Result |
|---|---|
| 22 golden items: every type and bucket, 23 to 565 tokens, 2 to 64 options | max \|Δlogit\| **8.9e-6**, 0 argmax flips |
| the same items with the whole arena set to NaN before every call | identical, 0 failures |
| all 462 ordered pairs of golden items on one handle | identical, 0 failures |
| counsel's 17 new rendered items (L up to 1536, K up to 64, position 511, unicode, JSON, K = 1, duplicates) | max \|Δlogit\| 2.3e-5, 0 flips (fresh handles, pre-fix build) |
| text-level demo, 3 questions | max \|Δprob\| ≤ 1.1e-6 |
| `expneg` (shared exp macro), exhaustive over every fp32 in [−87.34, 0] (1.12 × 10⁹ values) | ≤ 1.9 ulp, max relative error 2.2e-7 |
| `gelu` (shared erfc macro), exhaustive over every finite fp32 (4.28 × 10⁹ values) | max abs 3.8e-7, relative ≤ 1e-5 (see the notation note on tail conditioning) |
| 9 `\t8103` cells, cage lint | all leaves; no calls, syscalls or global reach |

Latency is the C bench (`bench/bench.c`) on one P-core, warm, median of 50. onnxruntime is run on the same items.

| tokens / options | interlinear (1 P-core) | onnxruntime, 1 thread | onnxruntime, 4 threads |
|---|---|---|---|
| 23 / 2 | **0.77 ms** | 4.12 ms (5.4×) | 1.96 ms (2.5×) |
| 71 / 5 | **1.79 ms** | 11.21 ms (6.3×) | 4.23 ms (2.4×) |
| 272 / 64 | **6.34 ms** | — | — |
| 565 / 6 | **18.0 ms** | 124.7 ms (6.9×) | 42.0 ms (2.3×) |

- **Text in, distribution out:** 1.4–2.0 ms including tokenizing, against 8.5–14.2 ms for the reference server path
  on one thread (`demo.py`).
- **Sustained** (`notes/bench-sustain.txt`): 120 s of 71-token decisions on the fanless Air holds a flat 559
  decisions/s at a 1.79 ms median. The P-cores stayed at 2988 MHz, with about 10.3 W system power and no throttling.
- **Energy** (`notes/bench-energy.txt`): 12.8 mJ per 71-token decision above idle, which is 78 decisions per joule.
- **Load:** `mayaz_open` reads the 70.7 MB f32 blob, packs weight panels, builds the tables and the arena in 23–55 ms.
- **Budgets** (drafted and unratified, recorded in the ledger): ≤ 1 ms, ≤ 2.5 ms and ≤ 25 ms for 23, 71 and 565
  tokens are all met. So are ≥ 500 decisions/s sustained and ≤ 20 mJ per decision.

### Where the time goes (`notes/profile.txt`, the profile lens)

| tokens | gemm (AMX) | geglu (NEON) | softmax (NEON) | rest |
|---|---|---|---|---|
| 23 | 61% | 23% | 3% | 13% |
| 71 | 56% | 23% | 7% | 14% |
| 565 | 39% | 16% | 35% | 10% |

- **Short decisions are bound by weight streaming, not arithmetic.** All 18 MB of fp32 weights pass through on every
  decision, and they don't fit the 12 MB L2. AMX itself reaches 1.25–1.34 TFLOP/s on panel-packed weights, against a
  measured peak of 1.49.
- **Long decisions are bound by exp.** The column softmax spends its time in the exponential.

### The engines

- **CPU (NEON) and AMX: used.** AMX is driven through the corsix/amx reverse-engineered encodings from Linux
  userspace. The operand semantics were pinned by experiment (`proto/probes/amx_bits.c`), including the 128-byte
  alignment that pair loads require.
- **GPU: not used.** The Asahi Vulkan driver is present. No GPU tier was built, and the prototype doesn't show whether
  a 1–2 ms decision could amortize dispatch. It is the natural tier for long contexts.
- **Neural Engine: blocked.** The `ane` kernel driver is loaded, but an ANE program must be compiled by CoreML under
  macOS (`.hwx`), then converted by eiln/anecc. There is no open compiler for the register format. `\ane` is written
  as a gap tier with that reason in every column.

## What the prototype shows

How the run's least unfit idea held up as a working language, its deficiencies included, is in
[[log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1845-interlinear-mayaz-prototype-opus-5.5/interlinear-notation-opus-5.5|the interlinear notation under load]].
What opposing counsel broke, and how each break became new evidence, is in
[[log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1845-interlinear-mayaz-prototype-opus-5.5/opposing-counsel-opus-5.5|opposing counsel]].

The headline:
- **The checker found what tests usually miss.** It ran laws per cell, kept its evidence honest about scope, and used
  a lane that didn't write the code.
- **The notation was weakest exactly where the speed is**: fusion across cells, and state across calls.

The raters' four mutations, as applied:

| Mutation | How it was applied | Status |
|---|---|---|
| `\bud` | budgets are tiers; `ilk bud`, the profile lens, and the bench's sustained and energy modes | measured; budgets unratified |
| Capability cage (B1) | `\cap` tiers plus `ilk cap`, which checks every `\t8103` cell is a leaf with no syscalls and no `adrp` global reach. Canary guards and input-unchanged checks run on every evidence case. | static and dynamic; write footprints are declared, not yet checked |
| Ledger and generator pin (R3) | cell hashes include the prelude; the toolchain pin covers gcc 16.1.1, binutils 2.46, numpy 2.5.5, scipy 1.18.1, kernel 7.3 and the `ilk.py` hash; 35+ check runs are in history | in place; there is no undo command |
| Opposing counsel (J1) | an isolated lane attacked a frozen snapshot. It is the same model lineage, labeled as such. | 29 findings; the actionable ones are fixed and became evidence lines |

## Open (the user's call)

- **Ratify `\in` and `\law`.** Both were drafted: the laws from the ONNX graph, the intent from the user's quotes.
  `@ratified no` stands until the intent holder signs.
- **Next speed moves, by expected gain:**
  1. An fp16-weight tier, a labeled approximation at about 3e-3 in logits. It halves the bytes and keeps the weights
     resident in L2.
  2. Attention block skipping. At 565 tokens the local layers need only 28% of the blocks; with 64 options, 31%.
  3. GELU fused into the Wi GEMM, with NEON overlapping AMX. That needs fused-cell support in the notation.
  4. `embed` in assembly.
  5. A GPU tier for long contexts.
  6. A native byte-level BPE as more columns.
- **The intelligence ceiling is the model's.** The demo's own answers include a clean release judged unsafe and an
  outage judged routine. MayaZ-68M is in the same collection. `gemm` and `softmax` are shape-generic, but `ln`,
  `geglu` and `rope` hardcode the 17M widths (256, 384, 8 × 64), and so does the driver. A 68M version therefore
  means making those widths parameters: a bounded change, not a new `@source` line.

## Notes added later (navigation)

- [[log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1845-interlinear-mayaz-prototype-opus-5.5/2026-12-05-2047-agx-gpu-tier-opus-5.5|the GPU tier (agx)]]
  (20:47). It covers the GPU, which "The engines" above records as not used at 18:45.

## Reproduce

```sh
cd proto
python3 -I ilk/ilk.py align mayaz.ilk                  # 14 columns, aligned
python3 -I ilk/ilk.py view mayaz.ilk --tier in         # the intent tier alone (or --tier law, t8103, ...)
.venv-ref/bin/python -I ilk/ilk.py check mayaz.ilk     # every cell against its law (about 6 minutes, exhaustive included)
.venv-ref/bin/python -I ilk/ilk.py build mayaz.ilk     # binds only checked cells; refuses a stale driver binding
.venv-ref/bin/python -I ilk/ilk.py cap mayaz.ilk       # cage lint
cd bench && python3 -I export_items.py && gcc -O2 -o bench bench.c -L../build -lmayaz -Wl,-rpath,'$ORIGIN/../build' -lm
taskset -c 4 ./bench latency                           # C-level latency and |dlogit| on the 22 golden items
cd .. && taskset -c 4 .venv-ref/bin/python -I demo.py  # text in, distribution out, next to onnxruntime
```
