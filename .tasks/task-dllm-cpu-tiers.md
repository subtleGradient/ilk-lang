---
id: task-dllm-cpu-tiers
level: low
status: pending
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
