# vulkan: a GPU tier for any Vulkan 1.2 GPU, in plain fp32

**Shared code.** Since 2026-12-06 the runtime (`_runtime.c`, `_runtime.h`), `_prelude.glsl` and the `gemm`, `softmax`, `colscale`,
`expneg` and `gelu` kernels live in `../../../common.ilk/impl/vulkan/` (imported with `@uses`). The GPU model handle
(`mayaz_gpu_open`, `_close`, `_poison`, `VULKAN_IO`) is Mayaz's own, in `_gpu.c` and `_gpu.h` here. The rules below
apply to both folders.

A device tier: it holds shaders, so it builds into its own library, `libmayaz_vulkan.gpu.so`, which links `libmayaz.so`.
- **Where it builds:** wherever `glslc` and the Vulkan headers (`ilk/third_party/` at the repository root) are present.
- **Where it is used:** where its runtime finds a device for it. `vulkan_default()` takes the best Vulkan 1.2
  device with buffer device addresses and 64-bit shader integers: a discrete GPU first, then an integrated one, never
  a CPU device such as lavapipe. ilk asks with a small probe program (see `ilk/ilk.py`).
- **Tested on hardware:**
  - `tosh`: GTX 1080 (Pascal GP104), NVIDIA 580.196.11, where this tier holds the GPU binding
  - the M1 Air: Asahi's Vulkan driver, where agx holds the binding and this tier's evidence sits beside it

  Other GPUs with those features are expected to work, untested.

## Kernels

As in agx: **`<column>.comp`** (GLSL 4.50) and **`<column>.c`** (its grid, `ilk_grid_<column>`). Twelve kernels are
agx's, unchanged but for their first comment line: they use no subgroup or cooperative-matrix operations. They are
candidates for sharing between the two tiers instead of copying (`task-ilk-capability-based-platform-support`).

**`gemm.comp` is this tier's own.** Plain fp32 FMA through shared memory, for GPUs without cooperative matrices.
Every element is bounds-checked, so it has no shape preconditions. It has two paths, chosen from the shape (the same
test in `gemm.c`):
- **big** (40 or more 64×64 tiles): a 64×64 tile per workgroup of 256, 4×4 per invocation, K in steps of 16
- **small:** a 32×32 tile per workgroup, as four groups of 64 that split K and sum their partials in a fixed order.
  A short decision's GEMMs get 4× the workgroups and a quarter of the serial steps. On the GTX 1080, a 23-token
  decision went from 1.20 to 0.76 ms.

## Host code

A lone **`<column>.c`** defines `ilk_<column>__vulkan`:
- `decide_gpu`: the whole decision as one command buffer. It also holds the copies of the inputs into the arena
  and of the logits back. It refuses a model and GPU handle that don't belong together (−5) and returns −10 if
  the GPU fails.
- `decide_auto`: the GPU from 1 token on tosh, where the GTX 1080 won at every length it was measured at. It calls
  its own tier's `decide_gpu` by cell name, because where agx holds the binding (the M1) this library has no
  `ilk_decide_gpu`.

## Shared files

- **`_prelude.glsl`:** agx's exp and erfc, unchanged.
- **`_runtime.h` and `_runtime.c`:** the runtime. It handles device choice, memory, pipelines made on first use,
  commands, and the GPU model handle (`mayaz_gpu_open`, `_close`, `_poison`).

## What differs from agx

- **Kernels see device-local memory only.** The host reaches it through staging buffers, copied in the same
  command buffer as the kernels: the weights once at `mayaz_gpu_open`, and per decision the inputs (a few KB) and
  the logits. On a discrete GPU that keeps the weights and arena off PCIe, and on unified memory it costs a copy of
  the inputs. The checker's buffers go the same way, guards included, so a write outside a buffer is still counted
  and a read outside it still poisons the result.
- **Each GPU handle has its own command buffer.** Separate handles may be used from separate threads, one call at a
  time per handle.
- **Nothing aborts.** No device, a failed pipeline, or a GPU error comes back as NULL or −10. The one exception is a
  checker buffer that can't be allocated.
