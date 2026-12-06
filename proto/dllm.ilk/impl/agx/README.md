# agx: dllm on the M1's GPU through the Asahi Vulkan driver

**Shared code.** The runtime, `_prelude.glsl` and the `gemm` (8×8×8 cooperative matrices), `softmax`, `colscale`
and `expneg` kernels are common.ilk's (`../../../common.ilk/impl/agx/`). The tier's rules (one Vulkan command
buffer per process, unified memory, aborts on a GPU error) are written in [`../../../mayaz.ilk/impl/agx/README.md`](../../../mayaz.ilk/impl/agx/README.md).

**This folder is the vulkan tier's dllm code on agx's runtime.** It holds the same kernels (`<col>.comp`, unchanged
but for their first comment line), the same `_step.c`, `denoise_gpu.c` and `generate_gpu.c`, and grids that include
`ilk_agx.h`. Read [`../vulkan/README.md`](../vulkan/README.md) for what each one does. Two things differ:
- **gemm is agx's cooperative-matrix kernel.** The fp32 FMA kernel is vulkan's.
- **`_gpu.h` and `_gpu.c` use unified memory.** The weights are copied once into device-local, host-visible
  buffers, and the io slots at the arena's tail are written and read in place, with no staging copies.

**Memory: the handle borrows the model's panels.** The M1 commits device memory when it is allocated. On a
loaded gold, a handle holding `dllm_open`'s host panels (1.76 GB) and a device copy of them failed to open. So
`dllm_gpu_open` works layer by layer:
1. It allocates one device buffer for the layer and copies the layer in.
2. It points `m`'s layer pointers at that copy. The copy is host-visible, so CPU calls on `m` read the same values.
3. It drops the host pages (`madvise`).

`dllm_gpu_close` copies each layer back and points `m` at it again. At any moment the extra memory is one layer
(63 MB), plus the embedding's copy (0.62 GB) and the arena (0.17 GB). The cost is one GPU handle per model. Asahi
gives a freed buffer's memory back some time after vkFreeMemory, so each allocation is retried for up to 10 s.
On gold, run anything that opens a model through the gold slot.
