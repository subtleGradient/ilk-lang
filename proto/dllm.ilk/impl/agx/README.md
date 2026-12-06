# agx: dllm on the M1's GPU through the Asahi Vulkan driver

**Shared code.** The runtime, `_prelude.glsl` and the `gemm` (8×8×8 cooperative matrices), `softmax`, `colscale`
and `expneg` kernels are common.ilk's (`../../../common.ilk/impl/agx/`). The tier's rules (one Vulkan command
buffer per process, unified memory, aborts on a GPU error) are written in `../../../mayaz.ilk/impl/agx/README.md`.

**This folder is the vulkan tier's dllm code on agx's runtime.** It holds the same kernels (`<col>.comp`, unchanged
but for their first comment line), the same `_step.c`, `denoise_gpu.c` and `generate_gpu.c`, and grids that include
`ilk_agx.h`. Read `../vulkan/README.md` for what each one does. Two things differ:
- **gemm is agx's cooperative-matrix kernel.** The fp32 FMA kernel is vulkan's.
- **`_gpu.h` and `_gpu.c` use unified memory.** The weights are copied once into device-local, host-visible
  buffers, and the io slots at the arena's tail are written and read in place, with no staging copies.

**Memory.** A handle holds the host panels of `dllm_open` (1.76 GB) and its own device copy (1.76 + 0.62 GB), plus
a 0.17 GB arena, all in the M1's 16 GB. On gold, run anything that opens one through the gold slot.

**Spare buffers.** On the M1 Air (2026-12-06), Asahi did not reliably give a freed 1.76 GB allocation back within
the process. vkAllocateMemory right after closing a handle failed with VK_ERROR_OUT_OF_DEVICE_MEMORY for seconds,
across retries, with 5 GB available. The same sizes allocated side by side succeed. So `dllm_gpu_close` keeps the
three buffers for the process's next open, which reuses them when the sizes match.
