# aarch64_amx: the Apple AMX tier (dllm's cells; AArch64 with Apple's matrix coprocessor)

Keep this heading's form: ilk names the published folder from it (`apple-amx`, as common.ilk's). The tier's rules,
probe and support matrix are in [`../../../common.ilk/impl/aarch64_amx/README.md`](../../../common.ilk/impl/aarch64_amx/README.md); this folder adds dllm's own cells:

- **`gemm.s`** overrides common's AMX gemm for dllm. It uses the same 32×32 `GEMM_BLOCK` (from common's `_amx.inc`)
  in another loop order: weight blocks outer, tokens inner, in chunks of 256 tokens. Each weight panel is then read
  from memory once per call, where common's order reads it again for every 32 tokens. On gold it is about 2× faster
  on dllm's shapes, with the same bits (every output is the same block's k-ordered sum). It could move to common.ilk
  later, but that would stale Mayaz's gemm evidence. Measured (one P core, cold weights, GFLOP/s, common → this):
  I=128 J=4096 K=1024 133 → 316; I=512 J=4096 K=1024 234 → 671; I=128 J=1024 K=3072 176 → 532.
- **`vocab_top1.c`** is the tied head on AMX. Each tile of 32 vocabulary rows of the mapped `E[V, D]` is
  transposed with NEON into a `[D][32]` stack buffer. AMX then forms 32×32 logit blocks against the hidden columns
  (groups of up to 128 columns), and NEON runs an online log-sum-exp with a vector expf and double running sums.
  One step's head (64 masked columns, V = 151936) takes 75 ms, against 1.33 s for c99. The transpose is about
  45 ms of that; streaming E alone takes about 15 ms. A pre-transposed copy of E would need a contract change
  (E's layout) and another 0.6 GB.
  pre (aarch64_amx): h is 128-byte aligned and ld is a multiple of 32 (AMX pair loads), as for gemm.

**Cage.** `gemm.s` is assembly and `ilk cap` lints it. `vocab_top1.c` is C with inline AMX words. Like the c99
cells, it calls libm (exp, log), and the compiler may add the stack protector and constants in .rodata. `cap` only
lints assembly cells, so this cell is not linted.

**bf16 weights** (task-dllm-cpu-tiers). M1's AMX has no bf16. Widening a bf16 panel with NEON into an L2 buffer
before the AMX gemm was 7–18% slower than fp32 panels on every dllm shape measured (gold, one P core): the gemm is
compute-bound at about 0.8 TFLOP/s, not bandwidth-bound. The weights stay fp32. bf16 would only save memory
(0.9 GB per handle).
