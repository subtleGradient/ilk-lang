Source: [[log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1845-interlinear-mayaz-prototype-opus-5.5/2026-12-05-1845-interlinear-mayaz-prototype-opus-5.5|Interlinear MayaZ-17M prototype]]

# The GPU tier (`\agx`): MayaZ-17M on the M1's G13 through the Asahi Vulkan driver

The user asked: “I'd like to see a GPU version also.”

The store gained a third machine tier, `\agx`, plus a GPU driver and a routing driver:
- **The same laws and evidence.** Every column's `\law` and `\ev` are unchanged, and the checker runs the GPU cells
  against them exactly as it runs the C and assembly cells, exhaustive evidence included.
- **The engine.** The GPU is the Apple G13G, driven through mesa's Asahi Vulkan driver, which is open-source reverse
  engineering. It is reached with stock Vulkan 1.3/1.4, `glslc`, and the Khronos headers pinned at 1.4.363 in
  `proto/third_party/` (Apache-2.0/MIT, fetched read-only because the system package needs root).

## How the tier is written

- **A `\agx` cell** is a GLSL compute body under one launch line: `grid gx, gy, gz · local lx, ly, lz`. The grid is a
  set of C expressions over the column's integer parameters. Inside the body, `$name` refers to a signature parameter.
- **The generator (`ilk.py`)** builds the rest from the signature:
  - every array becomes a **buffer device address** in push constants, so there are no descriptor sets
  - `in` arrays get **readonly** types, so a write to an input does not compile (a static cage)
  - optional arrays get `has_` flags
  - the SPIR-V is compiled by glslc and embedded in the library
  - `ilk_rec_<col>` records the cell into a command buffer, for drivers
  - `ilk_<col>__agx` gives the cell the column's own C ABI, so the existing checker runs it unchanged. It copies the
    arrays into GPU buffers with 4 KB canary guards, and any GPU write past a buffer fails the case.
- **`_agx_host`** is the runtime, 151 lines: one device, one pipeline layout, pipelines made on first use, one command
  buffer, and unified memory (device-local, host-visible and coherent, so nothing is copied).
- **`decide_agx`** (78 lines of host C) records the whole decision into one command buffer, over weights and an arena
  resident in unified memory. Barriers sit only between dependent stages, and the 4 heads run concurrently.
- **`decide_auto`** routes by length: the CPU below 289 tokens, the GPU from there.
- **Size:** 13 GPU cells, 229 lines of GLSL including the shared `exp` and `erfc` helpers. These are the same Cephes
  and Numerical Recipes methods as the `\t8103` macros, so the tiers differ in rounding but not in method.

## Evidence (all pass at their current hashes)

| Evidence | Result |
|---|---|
| 13 GPU cells against the same laws as `\c99` and `\t8103` | all pass, including `gemm`'s 42 cases (K = 1, odd K, both layouts, Z0 aliasing) |
| `expneg`, exhaustive over every fp32 in [−87.34, 0] | ≤ 1.9 ulp, max relative error 2.2e-7 (identical to the CPU tiers) |
| `gelu`, exhaustive over every finite fp32 (4.28 × 10⁹ values) | max abs 3.8e-7, max relative 6.7e-6 where \|gelu\| > 1e-20 |
| `decide_agx`: 22 golden items, the arena poisoned with NaN, all 462 pairs on one handle | max \|Δlogit\| 8.1e-6, 0 flips, 0 failures |
| `decide_auto`: the same three lines | max \|Δlogit\| 8.9e-6, 0 flips |
| 6 new rendered items, 307 to 1,535 tokens, up to 64 options | both engines within 1e-5 of onnxruntime |
| GPU canaries | no GPU cell wrote outside a buffer in any case |

## Performance (C bench, one P-core host thread, medians)

| tokens / options | CPU (NEON + AMX) | GPU (G13) | `decide_auto` |
|---|---|---|---|
| 23 / 2 | **0.77 ms** | 2.17 ms | CPU |
| 71 / 5 | **1.79 ms** | 3.11 ms | CPU |
| 272 / 64 | **6.45 ms** | 7.49 ms | CPU |
| 307 / 4 | 7.95 ms | **7.51 ms** | GPU |
| 506 / 6 | 16.96 ms | **11.87 ms** | GPU |
| 565 / 6 | 18.66 ms | **14.13 ms** | GPU |
| 1015 / 40 | 66.5 ms | **32.0 ms** | GPU |
| 1535 / 64 | 144.8 ms | **60.6 ms** | GPU |

- **The crossover is about 300 tokens.** The GPU's lead grows with length, to 2.4× at 1,535, because attention is
  quadratic and the GPU has more of it to spread.
- **The engines run side by side** (`bench duo`, separate handles, host threads on cores 4 and 5):
  - 565 tokens: the CPU's 54/s and the GPU's 71/s become **123 decisions/s** together, 2.3× the CPU alone.
  - 71 tokens: **867/s** together, against 543/s for the CPU alone.

  Even where the GPU loses on latency, it adds capacity.
- **Energy is indicative only.** Background system power was 9–11 W during the run (desktop, likely charging),
  against 1.5 W earlier. At 565 tokens the two engines are about even: 116 mJ on the GPU, 122 mJ on the CPU. At 71
  tokens the CPU is cheaper: 9.3 mJ against 13.6 mJ.
- **Budgets in the ledger:** `decide_auto` meets ≤ 1, ≤ 2.5 and ≤ 16 ms. `decide_agx` is over budget on short
  inputs, and the ledger says so.

## What the GPU taught (measured, in order)

1. **The driver.** `VK_KHR_cooperative_matrix` exposes 8×8×8 fp32 tiles at subgroup scope, plus fp16 forms. Buffer
   device addresses, int64 and unified memory all work. GPU timestamps read back as zero, so all timing is wall-clock.
2. **The fixed costs.** About 100–300 µs per submit (GPU wake), and about 5 µs per dependent dispatch with a barrier.
   A decision is ~210 dispatches and ~110 barriers, so short decisions cannot beat the CPU's 0.77 ms on this design.
3. **The peaks.** Scalar fp32 FMA reaches 0.95 TFLOP/s. Cooperative fp32 multiply-adds from registers reach
   **2.28 TFLOP/s**. The clock ramps under load: the same GEMM ran at 0.32 TFLOP/s cold and 0.70 TFLOP/s warm.
4. **The GEMM went through four designs:**
   - direct cooperative loads: 0.22 TFLOP/s
   - named tile variables in place of arrays of matrices: no change, so spilling was not the cause
   - **split-K inside the workgroup** for small shapes, summed in shared memory in a fixed order: 77 → 25 µs for
     32×512×256
   - a fast path that starts the accumulators from Z0 and stores straight to C for big shapes: about 0.8 TFLOP/s warm
     on 576×768×256

   Shared-memory staging with vec4 loads gave no gain and was reverted. The remaining gap to 2.28 TFLOP/s (most likely
   load/compute overlap or occupancy) is **open**.
5. **The real bottleneck was the thread-per-column cells.** The first `ln`, `softmax` and `embed` gave each thread a
   serial walk down hundreds of rows, and GPU threads don't overlap their own loads. Rewriting them as 32 columns × 8
   row slices, reduced in shared memory in a fixed order:
   - `ln`: 178 → 47 µs
   - `softmax`: 321 → 68 µs

   At 565 tokens the decision fell from 18.2 ms to 14.1 ms, which is where the GPU first beat the CPU.

## What the GPU tier showed about the notation

- **Strong:**
  - One law served three very different tiers (portable C, AMX assembly, GLSL on another processor) with no change
    to `\law` or `\ev`. The GPU cells were judged by exactly the evidence that judged the CPU cells, and 12 of 13
    passed on their first run.
  - The one failure (`gemm`) came from the generated wrapper, not the shader: it did not copy an output buffer in, so
    the aliased residual (Z0 = C) read NaN. That is the aliasing case the evidence line was built to exercise.
  - `readonly` turned part of the B1 cage into a compile-time fact.
  - The driver-binding rule refused a build when a new column changed the binding, which is exactly what it is for.
- **Strained:**
  - **One cell means one dispatch.** Split-K had to live inside one kernel because a cell cannot be two dispatches
    with a reduction between them.
  - **No batching.** The four heads are four dispatches each, because the laws have no batch dimension.
  - **The `big` test is written twice**, in the C grid expression and in GLSL, and nothing checks that the two agree.
  - **The synchronous wrapper copies everything,** so cell-level timings on the GPU mean nothing. GPU cells are
    timed in context by `probes/agx_stages.c` instead.
  - **The ANE remains a gap.** `\ane` is still written in every column with its reason: no open compiler for its
    program format.

## Reproduce

```sh
cd proto
.venv-ref/bin/python -I ilk/ilk.py check mayaz.ilk --col gemm,decide_agx,decide_auto   # GPU cells and drivers vs the laws
cd bench && gcc -O2 -I../third_party/vulkan-headers-1.4.363/include -o bench bench.c -L../build -lmayaz \
  -Wl,-rpath,'$ORIGIN/../build' -lm -lpthread
taskset -c 4 ./bench latency agx           # or cpu
./bench duo 10 synthetic/020               # both engines at once
cd .. && probes/agx_stages                 # each GPU cell's cost at the 565-token shapes
```

Measurements are in `proto/notes/`: `bench-latency-cpu.txt`, `bench-latency-agx.txt`, `bench-duo-*.txt`,
`bench-energy-engines.txt`, `agx-stages-565.txt` and `bud-drivers.txt`. The probes (device facts, dispatch costs,
GPU arithmetic peaks, GEMM variants) are in `proto/probes/vk_*.c`, `gpu_peak.c` and `gemm_var.c`.
