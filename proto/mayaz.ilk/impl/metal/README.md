# metal: the Apple GPU tier, through Metal (macOS)

**Shared code.** Since 2026-12-06 the runtime (`_runtime.m`, `_runtime.h`), `_prelude.metal` and the `gemm`, `softmax`, `colscale`,
`expneg` and `gelu` kernels live in `../../../common.ilk/impl/metal/` (imported with `@uses`). The GPU model handle
(`mayaz_gpu_open`, `_close`, `_poison`, `METAL_IO`) is Mayaz's own, in `_gpu.c` and `_gpu.h` here. Not yet rebuilt
on macOS after the move (cake must re-check). The rules below apply to both folders.

A device tier: it holds shaders (`.metal`), so it builds into its own library, `libmayaz_metal.gpu.dylib`, which links
`libmayaz.dylib`. It is built on macOS only. Only its own drivers call its kernels; they never mix into the CPU
binding. It is the agx tier's design, translated: the 13 kernels compute the same things in the same order, so the
two GPU tiers can be read side by side.

## Kernels

A kernel is two files.
- **`<column>.metal`** is a Metal Shading Language compute function named `ilk_<column>`. It takes its arguments as
  `constant ilk_<column>_pc &pc [[buffer(0)]]`, a struct generated from the column's signature (`ilk_<column>.h`):
  - arrays are GPU addresses: `pc.<name>[i]`, `device const` for inputs
  - integers are `pc.<name>`
  - optional arrays have `pc.has_<name>`
- **`<column>.c`** sets the dispatch: `ilk_grid_<column>` gives the threadgroup counts (`g`) and the threads per
  threadgroup (`t`). Metal takes the threadgroup size at dispatch; Vulkan's kernels declare theirs in the shader.

The translation from GLSL:
| GLSL (agx) | Metal (here) |
|---|---|
| `coopmat` 8×8×8 | `simdgroup_float8x8` |
| `coopMatLoad` column-major | `simdgroup_load(…, transpose = true)` |
| `coopMatMulAdd` | `simdgroup_multiply_accumulate` |
| `shared` | `threadgroup` |
| `barrier()` | `threadgroup_barrier(mem_flags::mem_threadgroup)` |
| subgroups | simdgroups (32 wide on every Apple GPU; the runtime refuses any other width) |

## Compiling and running

- **ilk inlines each kernel's includes and embeds the source in the library.** The Metal framework compiles it on
  first use, so no offline Metal toolchain is needed. `ilk build` also compiles every kernel once, through the
  runtime's own compile call, so a shader error fails the build rather than the first decision.
- **Shaders compile with safe math and precise functions.** Metal's default is fast math, which would break the exp
  and erfc accuracy the laws require. The OS version that compiles them is part of the build identity.

## Host code

A lone **`<column>.c`** defines `ilk_<column>__metal`:
- `decide_gpu`: the whole decision as one command buffer
- `decide_auto`: the CPU below this machine's measured crossover, the GPU from there

## Shared files

- **`_prelude.metal`:** exp and erfc, by the same methods as the CPU macros and the agx helpers.
- **`_runtime.h` and `_runtime.m`:** the runtime. A C API over Objective-C: device and queue, shared-storage buffers
  with GPU addresses, pipelines made on first use, the GPU model handle (`mayaz_gpu_open`, `_close`, `_poison`).

## What differs from agx

- **Each call makes its own command buffer.** Separate handles may be used from separate threads; one call at a time
  per handle.
- **Nothing aborts.** No device, a kernel that won't compile, or a GPU error comes back as NULL or a negative code
  (`decide_gpu` returns −10, and −5 for a model and GPU handle that don't belong together).
- **Dispatches run concurrently within a command, ordered by explicit barriers.** These are the same barriers as the
  agx driver's. Every live buffer is made resident for each command, because the kernels reach buffers by address.
