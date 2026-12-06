---
id: task-dllm-cpu-tiers
level: low
status: in-progress
blocked_by: ["task-dllm-c99"]
---

# dllm.ilk CPU tiers

Profile the c99 tier first with `ilk/ilk.py profile`. At about 0.6B
parameters per pass, the gemm dominates. Then override columns only where
the profile pays for it:

- **aarch64_amx.** Reuse the shared AMX gemm. Also consider AMX for
  `vocab_top1`'s head.
- **aarch64 (NEON).** rmsnorm, qknorm, swiglu, and the top-1 reduction.
- **x86_64_v3 on tosh.** The shared gemm, plus whatever the profile shows.

Also measure whether keeping the weights in bf16 and widening them inside
the gemm beats fp32 weights at this size. Treat that as a tier-level
choice under the same `\law`, not a change of contract.

Done when `check` and `cap` pass for aarch64 and aarch64_amx on `gold`,
and `bud` shows the speedup over c99, in tokens per second for a 256-token
generation. x86_64_v3 is either checked on tosh or marked not run, with
the reason.

## Interim (2026-12-06, lane/dllm-cpu, gold) — aarch64_amx passes; merge-ready

`ilk check proto/dllm.ilk --target aarch64_amx,aarch64` passes on gold: 30 records, 0 failures (ledger committed
at the commit that adds this note). Bound: gemm and vocab_top1 → aarch64_amx (dllm's own cells in
`proto/dllm.ilk/impl/aarch64_amx/`), softmax, colscale, expneg → aarch64 (common.ilk), the rest c99. denoise golden
8 / poisoned 8 / pairs 12 (max |Δ top-1 logit| 9.5e-5), generate golden 8/8 exact + poisoned 1 exact, 38–51 s per
128-token generation (c99: 468–623 s).

- `vocab_top1.c`: AMX 32×32 blocks over E tiles transposed with NEON on the stack; online lse per column.
- `gemm.s`: an override of common's AMX gemm, the same GEMM_BLOCK (from common's `_amx.inc`) with weight blocks
  outer and tokens inner in chunks of 256 tokens, so each weight panel is read once per call (common's order
  re-reads every panel per 32 tokens). ~2× on dllm's shapes; a candidate to move into common.ilk later (that would
  stale Mayaz's gemm evidence, so not done here).
- Profile, one warm step (in C): L128 0.32 s (c99 6.3 s), L512 1.26 s (c99 36.7 s).
- Published `proto/dllm.ilk/bin/linux-aarch64-apple-amx-neon/` (commit 9237669, unit 54b495fbf40462d1).
  Next in this lane: NEON rmsnorm/qknorm/swiglu/transpose, threads (UNRATIFIED contract change), bf16 measurement,
  x86_64_v3 on tosh, cap, bud.
