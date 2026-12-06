# x86_64_v3: the x86-64-v3 tier (AVX2 and FMA)

**Shared code.** Since 2026-12-06 `_prelude.inc` and the `gemm`, `softmax`, `expneg` and `gelu` cells live in
`../../../common.ilk/impl/x86_64_v3/` (imported with `@uses`); `geglu` stays here and includes the shared macros.
The rules below apply to both folders.

A CPU tier: it overrides `../c99/` column by column. It is named after a capability, not a chip: the x86-64 psABI
level v3 (AVX, AVX2, BMI1, BMI2, F16C, FMA, LZCNT, MOVBE, XSAVE). ilk and the runner read `/proc/cpuinfo`, so any
Linux x86-64 CPU at that level matches (Haswell and later, Excavator and Zen). It was written and checked on `tosh`,
an i7-7700K (Kaby Lake). `--target x86_64_v3` forces it; `--target c99` builds without it.

- **`<column>.s`** defines `ilk_<column>__x86_64_v3` in GNU as, Intel syntax (`.intel_syntax noprefix` at the top,
  `.att_syntax prefix` at the end, since the build assembles every tier's files as one unit). Comments are `#`:
  on x86, `//` is not a comment.
- **`_prelude.inc`** holds the stack frame of broadcast constants, `LEFT` (tail masks), `EXP` and `GELU` (the same
  Cephes exp and Numerical Recipes erfc as the aarch64 tier's NEON macros (`../aarch64/_neon.inc`), operation for operation), and `MXCSR_FAST`.

## Cells

| column | how | in a 565-token decision |
|---|---|---|
| gemm | tiles of 4 rows by 24 columns (16 for the last 32), 12 ymm accumulators, columns in blocks of 96 for L2 | 9.4 s → 111 ms |
| softmax | 16 columns per group, masked to L | 60 → 6.7 ms |
| geglu | 8 columns per step, masked to L | 24 → 2.8 ms |
| expneg, gelu | the same macros on their own, so they can be checked on every float32 | (not in decisions) |

The c99 cells left (ln, rope, colscale, embed, bias, pool, bilin) take 6 to 9% of a decision (ln most of it).

## Rules the laws can't see

Keep them by hand. `ilk cap` lints the last three.
- **System V AMD64:** arguments in `rdi rsi rdx rcx r8 r9`, the rest on the stack. Save `rbx rbp r12`–`r15` if you
  touch them. No vector register survives a call, and every cell ends with `vzeroupper`.
- **Exactly the law's elements:** the last group of a row is masked (`vmaskmovps`), so a cell reads and writes nothing
  past L or n. Softmax, geglu, expneg and gelu have no length preconditions. GEMM needs I to be a multiple of 8 and J
  a multiple of 4.
- **Subnormals count as zero in gemm, geglu and gelu.** `MXCSR_FAST` sets FTZ and DAZ and restores the caller's MXCSR
  on exit. Masked attention weights (≈1.2e-38) times values underflow, and x86 takes a microcode assist for each such
  instruction. Without it, a 23-token decision took 18.5 ms instead of 5.1, with the same logits. `\cap` declares
  `mxcsr` for those columns.
- **A cell is a leaf:** no call, syscall or interrupt, no indirect jump or jump out of the cell.
- **No global data.** Constants are immediates stored to the cell's own stack frame, never `%rip`-relative.

**To add a cell:** write `<column>.s`, then run `ilk check --col <column>` and `ilk cap`. Once it passes, `ilk build`
binds it in place of c99.
