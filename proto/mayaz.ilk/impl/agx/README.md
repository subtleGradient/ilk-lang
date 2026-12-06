# agx: the Apple GPU tier (G13, through Mesa's Asahi Vulkan driver)

**Shared code.** Since 2026-12-06 the runtime (`_runtime.c`, `_runtime.h`), `_prelude.glsl` and the `gemm`, `softmax`, `colscale`,
`expneg` and `gelu` kernels live in `../../../common.ilk/impl/agx/` (imported with `@uses`). The GPU model handle
(`mayaz_gpu_open`, `_close`, `_poison`, `AGX_IO`) is Mayaz's own, in `_gpu.c` and `_gpu.h` here. The rules below
apply to both folders.

A device tier: it holds shaders, so it builds into its own library, `libmayaz_agx.gpu.so` (in `bin/<platform>/`), which links
`libmayaz.so`.
- **When it builds:** whenever `glslc` and the Vulkan headers (`ilk/third_party/` at the repository root) are present.
- **Who calls its kernels:** only its own drivers. They are never mixed into the CPU binding.

## Kernels

A kernel is two files: **`<column>.comp`** (a GLSL 4.50 compute shader) and **`<column>.c`** (its grid,
`ilk_grid_<column>`, which sets the workgroup counts from the push constants).

The shader includes `ilk_<column>.glsl`, generated from the column's signature:
- push constants `pc`
- arrays as `pc.<name>.v` (buffer device addresses; inputs are readonly)
- integers as `pc.<name>`
- optional arrays as `pc.has_<name>`

ilk also generates `ilk_rec_<column>`, which records one dispatch for a driver, and `ilk_<column>__agx`, a synchronous
wrapper with the column's C signature that the checker runs against the same law as c99.

## Host code

A lone **`<column>.c`** defines `ilk_<column>__agx` directly:
- `decide_gpu`: the whole decision as one command buffer. It refuses a model and GPU handle that don't belong
  together (−5).
- `decide_auto`: the CPU below 289 tokens (the M1 Air's measured crossover), the GPU from there

## Shared files

- **`_prelude.glsl`:** exp and erfc, by the same methods as the t8103 macros.
- **`_runtime.h` and `_runtime.c`:** the device, memory, pipelines, the command buffer, and the GPU model handle
  (`mayaz_gpu_open`, `_close`, `_poison`).

## Assumptions to keep

- subgroups of 32
- 8×8×8 fp32 cooperative matrices
- unified memory
- one call at a time per process (one command buffer)

`agx_default()` checks the first two: it returns NULL (no device for agx here) unless the device's default
subgroup is 32 wide and it lists an fp32 8×8×8 subgroup-scope cooperative matrix. RADV on a Radeon 780M (64 wide,
16×16×16 only) is refused, so the vulkan tier takes that GPU.

Any Vulkan error aborts the process. The review's GPU1 and GPU2 are still open here; the metal tier doesn't
have them. The checker's GPU canaries are NaN bytes, so an over-read poisons its result (review C3).
