# c99: the base tier

**Shared code.** `gemm`, `softmax`, `colscale`, `expneg` and `rope_heads` live in `../../../common.ilk/impl/c99/`
(imported with `@uses`); this folder holds dllm's own columns.

Portable C, and complete: every column in `../../spec.ilk` has a file here. Every other tier overrides it column by
column, and any column without an override, or whose override hasn't passed, runs from here. Write it to be obviously
correct, not fast.

- **`_dllm.h`** is the public C API: `dllm_open`, `dllm_close`, `dllm_poison`, `dllm_info`, `dllm_denoise`,
  `dllm_generate`. Consumers (demo/, bin/dllm, bindings) include it and link libdllm; they never call `ilk_*`.
  Its calls stay stable while the columns evolve.
- **`_prelude.h`** holds the handle (`struct dllm_model`), `DLLM_MAXL` (1024, the longest row), and the arena layout
  `dllm_layout` that `denoise` and `dllm_open` share. Model sizes are not constants: they come from `weights.toml`.
- **`_model.c`** is the handle and the public calls:
  - `dllm_open(weights.f32)` reads `weights.toml` beside it ([config] and the [tensors] offsets), maps the file
    read-only, packs every matrix into 32-wide panels (gemm's `ldq = 32, qb = 32·K`: about 5× faster for c99's
    gemm than reading the row-major file), folds the attention scale 1/sqrt(head_dim) into the q norm weights
    (or into the q weights and bias when a model has no q/k norm), makes the rope tables in double, and allocates
    the arena for the longest row. The embedding stays mapped: it is both the gather and the tied head.
  - Memory for Qwen3-0.6B: 1.76 GB packed matrices, 0.62 GB mapped embedding, about 90 MB arena.
  - It isn't a column, so nothing checks it on its own; it is part of every driver's end-to-end evidence.
- **The step** (`denoise.c`): embed, rope_gather, mask (only for padding to 16 columns or BD3LM's staircase), then
  per layer rmsnorm, one q|k|v gemm, [addbias], [qknorm], rope_heads, transpose v, per head scores gemm (q·k
  over head_dim, the mask as Z0), softmax, values gemm, colscale; the output gemm adds into the residual; rmsnorm,
  gate|up gemm, swiglu, down gemm into the residual. Final rmsnorm, gather the masked columns, vocab_top1.
- **`generate.c`** runs the README schedule over `ilk_denoise`, keeping its per-block top and confidence in the
  arena after denoise's.
