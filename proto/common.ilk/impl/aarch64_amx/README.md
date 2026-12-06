# aarch64_amx: the Apple AMX tier (AArch64 with Apple's matrix coprocessor; Linux and macOS)

A CPU tier: it overrides `../c99/` column by column, ahead of `../aarch64/`. **It requires AArch64 and AMX running
from user space.** Neither Linux nor macOS advertises AMX, so the tier is selected by its probe, not by a name:

- **`_probe.c`** is a program, not a cell. ilk builds it alone, runs it in a child process, and uses the tier only
  where it exits 0. The probe runs the gemm instruction path (SET, LDZ, LDX, LDY, FMA32, STZ, CLR) on one row and
  checks the result. On a CPU or kernel without AMX it dies of SIGILL, or it computes the wrong row. Either way the
  build falls back to `aarch64`, then `c99`. `--target aarch64_amx` skips the probe.
- **The runner** (`bin/mayaz`) can't compile a probe. Its `aarch64_amx` token is discovery only: Apple silicon on
  macOS, or an `apple,` device tree on Linux. The published build's native self-test is the real check. If it
  fails, the runner moves to the next folder.

This tier replaces the per-chip `t8103` (M1) and `t8132` (M4) gemm cells, which were the same code.

- **`gemm.s`** defines `ilk_gemm__aarch64_amx` (AMX fp32, 32×32 blocks). It uses `CELL`/`ENDCELL` from
  `../aarch64/_abi.inc`, so one source serves ELF and Mach-O.
- **`_amx.inc`** holds the AMX encodings (from corsix/amx) and `GEMM_BLOCK`.

**Rules the laws can't see.** These are the aarch64 tier's rules, plus:
- **AMX pair loads** fault below 128-byte alignment.
- **AMX use is bracketed:** `AMX_SET` … `AMX_CLR` on every path out.

AMX is undocumented. Apple's M4 also has SME2, which Apple's own libraries use for matrix work, and later chips may
drop AMX. An SME2 `gemm` would be a separate tier (`aarch64_sme2`, with its own probe). It would not be a change to
this one.

## Support

**Expected compatible** means inferred, not checked. The probe and the self-test still decide on each machine.
- Apple M1 to M4 family SoCs (M1 `t8103`, M1 Pro/Max/Ultra `t600x`, M2 `t8112` and `t602x`, M3 `t8122` and `t603x`,
  M4 `t8132` and `t604x`), under macOS or Asahi Linux. They share AMX's user-space encoding. The M1 and M4 have run
  this exact code (below). Untested here: M2, M3, and the Pro/Max/Ultra parts.
- Unknown: A-series phones and tablets (no ILK run on iOS) and anything after the M4.
- Not compatible: non-Apple AArch64 (Cortex-A53 on `renegade`, for example). The probe fails there, and the
  `aarch64` tier serves those machines.

**Tested on hardware:** the evidence, with its build identity, is in the
[capability task](../../../../.tasks/task-ilk-capability-based-platform-support.md#evidence) and `ledger.json`
(`<column>/aarch64_amx@<os>-<arch>`).
