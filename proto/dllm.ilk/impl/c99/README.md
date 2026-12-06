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
- **`_pool.c`** holds the handle's worker threads (the intent holder's decision, 2026-12-06: "should default to
  max threads to be fast by default"; see `denoise`'s `\cap`). `dllm_open_threads(path, n)` starts n - 1
  workers. n ≤ 0 and `dllm_open` mean auto, `dllm_auto_threads()`: the physical cores of the fastest class,
  measured fastest on gold (the 4 P-cores; E-cores slow the lock-step stages) and on tosh (4 cores, not 8
  hyperthreads). n = 1 starts none: no threads, no syscalls per call. The library reads no environment: runners
  and bindings pass 0 (auto), or `$DLLM_THREADS`.
  `dllm_par(m, n, fn, ctx)` runs n tasks on them and the caller. Tasks are claimed from one counter that packs the dispatch number, so a late worker can
  only take tasks of the current dispatch. Workers spin during a denoise call and sleep on a condition variable
  between calls.
  - `denoise` cuts every stage by the sizes alone: gemm by 128 output features, attention by head, q/k norm and
    rope by head, the v transpose by 128 rows, rmsnorm and swiglu by 32 columns, and the head by 8 vocabulary
    slices merged in slice order. So the output bits do not depend on the thread count (checked: 1, 3 and 4
    threads are bit-identical).
  - Each thread's attention scores and 1/sums have their own slice of the arena.
  - On gold (M1, under load from other lanes) 4 threads gave about 1.3× over 1. The P cluster shares one AMX unit,
    so AMX gemm throughput scales only about 1.8× over 4 cores even in isolation. On tosh (x86, also loaded) 4
    threads gave 3.2× at L = 128.

