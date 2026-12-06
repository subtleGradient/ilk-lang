---
id: task-mayaz-m4-cpu
level: low
status: pending
blocked_by: []
---

# Validate and complete the M4 CPU tier

Start with the existing [`t8132` tier](../proto/mayaz.ilk/impl/t8132/README.md):
Mach-O/AArch64 overrides based on the M1's NEON and AMX code. On `cake`,
`sysctl` reports NEON, FP16, FHM, DotProd, I8MM, BF16, SME and SME2.
The tier README records a prior AMX instruction probe and says the code
does not yet use SME2. Use the existing path first; compare SME2 for GEMM if
it can preserve the same laws and improve measured performance.

Done when normal host selection binds the validated M4 overrides, unsupported
columns fall back to C99, and `check` and `cap` pass on `cake`. Record the
actual instruction path and warm timings.
