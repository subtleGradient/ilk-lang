# metal: dllm on an Apple GPU through Metal (macOS)

**Shared code.** The runtime (`_runtime.m`), `_prelude.metal` and the `gemm` (simdgroup 8×8 matrices), `softmax`,
`colscale` and `expneg` kernels are common.ilk's (`../../../common.ilk/impl/metal/`). The tier's rules (kernels
compiled at run time with safe math, shared storage, a concurrent encoder ordered by metal_barrier) are written in
`../../../mayaz.ilk/impl/metal/README.md`.

**This folder is the vulkan tier's dllm code, translated.** Each `<col>.metal` is the vulkan tier's `<col>.comp` in
Metal Shading Language, doing the same arithmetic in the same order. Each `<col>.c` gives the threadgroup count and
size. `_step.c`, `denoise_gpu.c` and `generate_gpu.c` are the vulkan tier's. `_gpu.h` and `_gpu.c` use unified
memory, as agx's do. Read `../vulkan/README.md` for what each one does.
