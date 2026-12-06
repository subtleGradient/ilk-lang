# metal: dllm on an Apple GPU through Metal (macOS)

**Shared code.** The runtime (`_runtime.m`), `_prelude.metal` and the `gemm` (simdgroup 8×8 matrices), `softmax`,
`colscale` and `expneg` kernels are common.ilk's (`../../../common.ilk/impl/metal/`). The tier's rules (kernels
compiled at run time with safe math, shared storage, a concurrent encoder ordered by metal_barrier) are written in
[`../../../mayaz.ilk/impl/metal/README.md`](../../../mayaz.ilk/impl/metal/README.md).

**This folder is the vulkan tier's dllm code, translated.** Each `<col>.metal` is the vulkan tier's `<col>.comp` in
Metal Shading Language, doing the same arithmetic in the same order. Each `<col>.c` gives the threadgroup count and
size. `_step.c`, `denoise_gpu.c` and `generate_gpu.c` are the vulkan tier's. `_gpu.h` and `_gpu.c` use unified
memory, as agx's do. Read [`../vulkan/README.md`](../vulkan/README.md) for what each one does.

`_gpu.c` borrows the model's host panels layer by layer, as agx's does ([`../agx/README.md`](../agx/README.md)). Shared storage is
the same memory the CPU uses, so this keeps one copy of the panels instead of two.

## Evidence

**cake** (M4 mini, macOS): every kernel passes. denoise_gpu passes golden 8 / poisoned 8 / pairs 12 with max
|Δ top-1 logit| 8.5e-5. generate_gpu reproduces all 8 golden generations exactly, plus the poisoned run. Warm
timings, 2026-12-06:

| workload | time |
| --- | --- |
| one denoising step, L = 128, 64 masked | 69 ms |
| one denoising step, L = 512, 64 masked | 212 ms |
| 128-token generation from chat-dfs (128 steps, block 64) | 11.3 s: 11.3 tokens/s |
| 256-token generation from chat-dfs (256 steps, block 64) | 34.2 s: 7.5 tokens/s |

