---
id: task-mayaz-tosh-cpu
level: low
status: pending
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
