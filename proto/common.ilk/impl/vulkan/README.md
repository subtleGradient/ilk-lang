# vulkan: common.ilk's kernels and the tier's runtime

- **`_runtime`** (`.c`/`.h`, or `.m` for Metal): the device, buffers, the checker's guarded temporaries,
  dispatch, barriers and submit. It names no model and includes no package header. ilk's device probe compiles it
  alone.
- **`gemm`, `softmax`, `colscale`, `expneg`, `gelu`**: each kernel and its dispatch grid (`<col>.c`).
- **`_prelude`**: the exp and erfc helpers every kernel of the tier may include, the consumers' too.

A consumer keeps its own kernels, drivers and GPU handle (`_gpu.c`/`_gpu.h`: `<NAME>_gpu_open|close|poison`) in
its own `impl/vulkan/`. The tier's rules and evidence are in [`../../../mayaz.ilk/impl/vulkan/README.md`](../../../mayaz.ilk/impl/vulkan/README.md).
