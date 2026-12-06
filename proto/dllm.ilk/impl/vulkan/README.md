# vulkan: dllm on any Vulkan 1.2 GPU, in plain fp32

**Shared code.** The runtime (`_runtime.c`, `_runtime.h`), `_prelude.glsl` and the `gemm`, `softmax`, `colscale` and
`expneg` kernels are common.ilk's (`../../../common.ilk/impl/vulkan/`, imported with `@uses`). The tier's rules
(device choice, staging copies, guarded checker buffers, nothing aborts) are written in
[`../../../mayaz.ilk/impl/vulkan/README.md`](../../../mayaz.ilk/impl/vulkan/README.md). This folder holds dllm's own kernels, its GPU handle and its two drivers.

The agx tier (`../agx/`) runs the same kernel sources and the same host code on agx's runtime; the metal tier
(`../metal/`) is a line-by-line translation. Read the three side by side.

## Kernels

One `<column>.comp` (GLSL 4.50, no subgroup operations) and its grid `<column>.c` for every dllm column a step needs,
plus rope_heads (common.ilk has no GPU cell for it):

- **rmsnorm, qknorm**: 32 columns × 8 interleaved row slices per workgroup; the sums of squares meet in shared memory
  in a fixed order. qknorm takes one head per workgroup row.
- **embed, rope_gather, gather, mask, addbias, swiglu, rope_heads**: one invocation per element.
- **transpose**: 32 × 32 tiles through shared memory.
- **vocab_part + vocab_merge**: the tied head in two passes, in place of vocab_top1, which is one sequential online
  pass. vocab_part gives each workgroup a chunk of 64 ids × 64 columns, staged 16 features at a time. It reads E's
  rows as they lie in the file, so no transposed copy of the 622 MB embedding is needed. Each chunk then writes its
  best logit, that logit's id and its log-sum-exp. vocab_merge folds the 2374 chunks per column in chunk order,
  with Kahan summation. Ties go to the lowest id, as in vocab_top1. Precondition: C = 64.
- **maskcols, commit**: the sampler's two device steps, one workgroup each. maskcols places the masked positions of
  a block in windows of 64 by prefix count. commit ranks the n choices, then one invocation writes ranks 0 .. k-1
  in order. Preconditions: n ≤ 1024, conf not NaN.

## Host code

- **`_gpu.h`, `_gpu.c`**: the GPU handle, `dllm_gpu_open(m)`:
  - device buffers: one per layer, holding that layer's packed matrices as `m->packed` lays them out, so a CPU
    pointer maps by its offset (`dllm_w`); `e` (embedding, norms, rope tables); and the arena `a`, which holds
    every activation for L ≤ 1024: one score buffer per head, the vocabulary partials, and nine io slots
  - host staging `io`
  - the weights go up in 64 MB pieces through one staging buffer
  - Qwen3-0.6B takes 1.76 + 0.62 GB of weights and 0.17 GB of arena on the device
  - `_gpu.h` also names the tier's command calls (`dllm_cmd_start`, `dllm_barrier`, `dllm_io_put|back|get`), so
    `_step.c` and the drivers read the same in every GPU tier
- **`_step.c`**: one step's encoder (c99's `denoise.c`, with every head's scores in their own buffer so the 16 heads
  run side by side) and the head (gather, vocab_part, vocab_merge).
- **`denoise_gpu.c`**: one step as one command buffer: ids (and the padding/staircase mask's block numbers) in,
  encoder, head, four outputs back.
- **`generate_gpu.c`**: the README sampler with the canvas, step stamps, masked positions and confidences resident.
  Each step is maskcols, the encoder, the head and commit. The host never reads anything back mid-call. It knows
  each step's masked count from the schedule: the block's count at the call's canvas, less min(k, n) per step.
  Steps go out 8 per submit, and the canvas comes back once at the end.
- **Allocation retries.** On Asahi (gold, where this tier also runs), a freed buffer's memory comes back some time
  after vkFreeMemory, so each allocation is retried for up to 10 s.

## Evidence

- **tosh** (GTX 1080, NVIDIA 580): denoise_gpu passes golden 8 / poisoned 8 / pairs 12, with max |Δ top-1 logit|
  3.2e-5 against the float64 oracle. generate_gpu reproduces all 8 golden generations exactly, plus the poisoned
  step-by-step run. Warm timings, 2026-12-06:

  | workload | time |
  | --- | --- |
  | one denoising step, L = 128, 64 masked | 42 ms (c99: 6.3 s) |
  | one denoising step, L = 512, 64 masked | 139 ms |
  | 128-token generation from chat-dfs (128 steps, block 64, L = 163) | 6.7 s: 19.0 tokens/s |
  | 256-token generation from chat-dfs (256 steps, block 64, L = 291) | 21.0 s: 12.2 tokens/s |
- **gold**: the M1's Asahi driver also offers this tier. agx holds the binding there.
