# x86_64_v3: the x86-64-v3 tier (dllm's cells; AVX2, FMA, BMI; Linux)

Keep this heading's form: ilk names the published folder from it (`x86-64-v3`, as common.ilk's). The tier's rules are
in [`../../../mayaz.ilk/impl/x86_64_v3/README.md`](../../../mayaz.ilk/impl/x86_64_v3/README.md). common.ilk's AVX2 `gemm`, `softmax` and `expneg` serve dllm as
they are. This folder adds:

- **`vocab_top1.c`**: tiles of 6 vocabulary rows by 16 hidden columns, with 12 FMA accumulators and broadcasts of
  `E[v, d]` from the row-major mapped embedding. An online log-sum-exp follows (vector Cephes expf, double running
  sums). C with intrinsics under `#pragma GCC target("avx2,fma")`, so the unity build keeps its portable flags. On
  tosh (i7-7700K, one thread, heavily loaded by other jobs) one step's head took 503 ms, against 1.40 s for c99.

**Tried and dropped:** an override of gemm with the roles swapped (16 features by 6 tokens per register tile, K in
chunks of 256), meant to read the packed panels as vectors. Under the load on tosh it measured the same as common's
cell (about 30 GFLOP/s either way, a quarter of the core's peak), so it was not kept. Measure again on an idle
tosh before trying it.

**Cage.** This is a C cell, so `ilk cap` (assembly only) does not lint it. It calls libm (exp, log), like c99.
