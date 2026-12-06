---
id: task-ddpm-cpu-tiers
level: low
status: pending
blocked_by: ["task-ddpm-c99"]
---

# ddpm.ilk CPU tiers

Profile the c99 tier first (`ilk.py profile`); convolution as gemm is
expected to dominate. Then override columns only where the profile pays
for it:

- **aarch64_amx.** Reuse the shared AMX gemm. The other AMX candidates are
  the im2col packing and groupnorm.
- **aarch64 (NEON).** groupnorm, silu, and the elementwise sampler steps.
- **x86_64_v3 on tosh.** The shared gemm, plus whatever the profile shows.
  Watch for denormals: Mayaz needed FTZ/DAZ for this.

Done when `check` and `cap` pass for aarch64 and aarch64_amx on `gold`,
`bud` shows the speedup over c99, and x86_64_v3 has either been checked on
tosh or been marked as not run, with the reason.
