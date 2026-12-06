---
id: task-dllm-cpu-tiers
level: low
status: done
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

## Evidence (2026-12-06, lane/dllm-cpu)

**gold (M1 Air, Linux aarch64; machine loaded by other lanes throughout).** `ilk check --target aarch64_amx,aarch64`
passes: 34 records, 0 failures. denoise golden 8, poisoned 8 and pairs 12 have a max |Δ top-1 logit| of 1.0e-4.
generate golden 8/8 exact and poisoned 1/1 exact. `cap` passes, but it lints assembly cells only: gemm.s here,
plus common's softmax, colscale and expneg. dllm's C cells are not linted (see the READMEs). Published
`bin/linux-aarch64-apple-amx-neon` (unit b3ac4810c03b42a6).
Bound: gemm and vocab_top1 run on aarch64_amx; rmsnorm, qknorm, swiglu, transpose, softmax, colscale and expneg
on aarch64; the rest on c99. There are 4 worker threads (UNRATIFIED; needs-attention).

`ilk bud` (bound build via ctypes, 4 threads):

| workload | c99 (c99 lane, 1 core) | now | speedup |
| --- | --- | --- | --- |
| one step L = 128 | 6.30 s | 0.178 s | 35× |
| one step L = 512 | 36.7 s | 0.697 s | 53× |
| 128-token generation (prose-short) | 468 s (0.27 tok/s) | 28.8 s (4.45 tok/s) | 16× |
| **256-token generation (chat-dfs)** | **2866 s (0.089 tok/s)** | **114.6 s (2.23 tok/s)** | **25×** |

Single-threaded one step (profile): L128 0.227 s, L512 0.78 s. Of a single-thread L128 step, gemm (AMX) takes 54%
and the head 33%; the head is dominated by the NEON transpose of E. bf16 weights were measured and are slower on
M1's AMX (aarch64_amx/README.md). The weights stay fp32.

**tosh (i7-7700K, x86_64_v3; fully loaded by other jobs, load 9 to 14 on 8 threads).** `ilk check --target
x86_64_v3` passes: cells, denoise golden/poisoned/pairs and generate 8/8 exact. `cap` passes (common's gemm,
softmax and expneg). The ledger is merged. Published `bin/linux-x86_64-x86-64-v3` (unit e2cdb33d8a588048).
Its own cell is the AVX2 vocab_top1 (head 1.40 s → 0.50 s). Measured under load: one step L128 is 4.26 s on 1
thread and 1.31 s on 4 (c99: 5.45 s single). Every timing on tosh is unreliable while the other jobs run.

**Left / follow-ups.**
- Move the weight-outer AMX gemm loop order into common.ilk. That would stale Mayaz's gemm evidence.
- AMX head without the NEON transpose (E pre-transposed at open would be a contract change, plus 0.6 GB).
- Rewrite the NEON C cells as `.s` so that `cap` covers them.
- x86 gemm on an idle tosh (a swapped-roles override was tried, measured no better under load, and was dropped).
- Ratify or revert the threads change (needs-attention-2026-12-06).
- Note: a full `check` builds with the binding from when it starts. A cell whose record went stale before the run
  (here, after removing an override) leaves the drivers checked under c99 for that column, so `build` then
  refuses. Re-run `check --col <drivers>`.
