---
id: task-mayaz-tosh-cpu
level: low
status: done
blocked_by: []
---

# Add the Kaby Lake CPU path

On `tosh`, `lscpu` exposes AVX, AVX2, FMA, F16C, BMI1/2 and SSE4.1/4.2;
AVX-512 is absent. Run the C99 baseline on x86-64 first, then add guarded
AVX2/FMA overrides for measured hot columns, starting with GEMM.

Done when the normal selector chooses the validated x86 path on this host,
the C99 path still runs where overrides or required features are absent,
and both pass the applicable laws and golden decision evidence. Record warm
timings with the same workloads.

## Evidence (2026-12-06, `tosh`: i7-7700K, kernel 7.3.6-11-omarchy, gcc 16.2.1, glibc 2.44)

- **Tier.** [`impl/x86_64_v3`](../proto/mayaz.ilk/impl/x86_64_v3/README.md): AVX2/FMA assembly for gemm, softmax,
  geglu, expneg and gelu; the other columns run from c99. It is named after the psABI level, so ilk and the
  runner select it on any CPU whose `/proc/cpuinfo` flags meet x86-64-v3 (here `x86_64_v3 > x86_64_v2`).
  GEMM was 99% of a C99 decision.
- **check:** full, 34/34 `linux-x86_64` records pass (c99 14, x86_64_v3 5, vulkan 15; `proto/ledger.json`):
  - exhaustive expneg: 1.9 ulp
  - exhaustive gelu: max rel 6.81e-6, the same figures as t8103 and t8132
  - decide: 506 decisions (golden, golden-poisoned, pairs), worst excess −9.33e-5
- **cap:** 5/5, with the new x86-64 rules: leaf, no `%rip` reach, `ldmxcsr` only where `\cap` declares `mxcsr`.
  gemm, geglu and gelu count subnormals as zero (FTZ/DAZ, the caller's MXCSR restored). Masked attention
  weights made x86 take microcode assists: decisions ran 3.6× slower at 23 tokens without it, with the same
  logits.
- **Portable C99.** `check --target c99`: decide/c99 506 decisions, worst excess −9.14e-5.
- **Published** in `ce69d76`:
  - `bin/linux-x86_64-x86_64_v3` (unit `03dcbaedcb79815b`)
  - `bin/linux-x86_64` (unit `1d38bc188fec19b9`)
- **Selection, verified on `tosh` from `git archive ce69d76`** (no build tree):
  - `bin/mayaz` picks `linux-x86_64-x86_64_v3`, and both folders pass their self-tests.
  - In a copy of the runner whose psABI levels are emptied (a CPU below x86-64-v3), it picks the portable
    `linux-x86_64`, which still offers the GPU.
  - `MAYAZ_PLATFORM=linux-x86_64 bin/mayaz golden cpu` passes (8.58e-6).
- **Warm timings**, pinned to CPU 2 (`proto/notes/bench-latency-tosh-cpu.txt`, `bench-sustain-tosh-c99.txt`):

  | tokens | x86_64_v3 (medians of 50) | C99 (`bench sustain`) | t8103 on the M1 Air |
  |---|---|---|---|
  | 23 | 4.80 ms | 223 ms | 0.77 ms |
  | 71 | 11.0 | 458 | 1.79 |
  | 272 | 43.6 | | 6.45 |
  | 565 | 122 | 9,540 | 18.7 |
