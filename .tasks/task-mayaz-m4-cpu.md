---
id: task-mayaz-m4-cpu
level: low
status: done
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

## Evidence (2026-12-05, `cake`, macOS 27.0.1)

- **Instruction path.** `impl/t8132/` is the M1 tier's AMX and NEON code in Mach-O form. A probe on `cake`
  confirmed that the M4 still runs AMX (LDX, LDY, FMA32, STZ) from user space. In
  `bin/darwin-arm64-t8132/libmayaz.dylib`, `_ilk_gemm` resolves to `_ilk_gemm__t8132` (78 AMX words). SME2
  isn't used yet. An SME2 GEMM is the open comparison this task allowed for, not a done criterion.
- **Host selection.** On `cake` the CPU chain is `t8132 > c99`. `ilk build` binds nine columns to t8132:
  gemm, ln, rope, softmax, colscale, geglu, expneg, gelu and bias. The rest fall back to c99: embed,
  rope_gather, pool, bilin and decide. `bin/mayaz` picks `darwin-arm64-t8132` by itself, and the portable
  `darwin-arm64` (all c99) also passes its self-test.
- **check:** full, 38/38 records pass for darwin-arm64 (in `proto/ledger.json`, keys `@darwin-arm64`):
  - exhaustive expneg: 1.9 ulp
  - exhaustive gelu: max rel 6.81e-6, 0 NaN
  - decide: max |Δlogit| 8.94e-6
- **cap:** 9/9 t8132 cells pass (leaf, no syscalls, no global reach). The AMX word counts that cap prints on
  macOS also count the constant tables inside softmax, geglu, expneg and gelu, because LLVM's objdump decodes them
  as unknown instructions. The verdicts are unaffected; the counts need a fix in `ilk cap`.
- **Warm timings** (`proto/notes/bench-latency-m4-cpu.txt`, medians of 50):
  - 23 tokens: 0.58 ms
  - 71: 1.29 ms
  - 272: 4.67 ms
  - 565: 12.1 ms
  - On the M1 Air: 0.77, 1.79, 6.45 and 18.7 ms.

