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

## Threads: the intent holder's decision (2026-12-06, after merge)

The intent holder decided: "should default to max threads to be fast by default". Before that, option D' had
been chosen by golf scoring.
- `dllm_open_threads(path, n)`: n ≤ 0 is auto, and `dllm_open` is auto too. The library reads no environment.
  `DLLM_THREADS` is read only by runners and bindings: `dllm_ctypes`, `bench`, and the engines that use them.
- Auto means one thread per physical core of the fastest class (`dllm_auto_threads`, in `_pool.c`).
- n = 1 keeps the no-threads, no-syscalls-per-call behavior, with bit-identical results.
- The drafted "no threads" came from mayaz.ilk's primitive `\in`; dllm's task never asked for it. Noted in
  `spec.ilk`, per AGENTS.md "When references disagree".

Measured, best of rounds, one denoise step, L128 / L512 in ms:
- gold, M1 4P+4E, aarch64_amx, under load: 1 thread 421 / 1583; 4 threads 239 / 946; 6 threads 393 / 1079;
  8 threads 443 / 1103. Workers on E-cores slow the lock-step stages.
- tosh, i7-7700K 4C/8T, x86_64_v3, load 12 to 19: 1 thread 4832 / 23680; 4 threads 3213 / 14534; 6 threads
  3708 / 16975; 8 threads 4471 / 16805. Hyperthreads share the FMA units.
- Auto resolves to 4 on gold and on tosh. On cake (M4, hw.perflevel0.physicalcpu) it resolves to 4 as well.

`\ev golden-threads` compares 1 thread with auto (poisoned) bit for bit: 8 rows and 2 generations. Both comparisons
passed on gold and cake. On tosh, the denoise comparison passed; the latest captured log had not reached the
generation comparison.

Consolidated publish after merging master (GPU tiers):
- gold: a full `ilk check` gives 70 PASS, 0 FAIL. `bin/linux-aarch64-apple-amx-neon` holds bench, libdllm and
  libdllm_agx. `bin/dllm routes` shows 4 ok, and `complete --golden chat-math` matches on cpu and on gpu.
- cake: a full check gives 54 PASS, and cap passes. `bin/macos-arm64-apple-amx-neon` holds bench, libdllm and
  libdllm_metal.
- tosh: the consolidated run reported 42 passing records so far, including the eight denoise rows bit-identical
  and all eight CPU golden generations exact. The generation thread comparison, Vulkan driver results, and
  publication were not confirmed in that log.
- Fixed in passing: `dllm_engine.Native` refused device engines. It now passes the manifest's handle calls to the
  binding.
