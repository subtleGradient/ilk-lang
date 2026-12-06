# t8103: the Apple M1 tier (AArch64, NEON and AMX)

A CPU tier: it overrides `../c99/` column by column. It is used on a host whose device tree names `apple,t8103`
(the M1), or with `--target t8103`. Other Apple chips (M1 Pro `t6000`, M2 `t8112`, …) don't match the name. Use
`--target t8103` there, or add a tier named after the chip, as `../t8132/` does for the M4 under macOS.

- **`<column>.s`** defines `ilk_<column>__t8103` in GNU as. A column without a file here runs from c99.
- **`_prelude.inc`** holds the AMX encodings (from corsix/amx), `GEMM_BLOCK`, and the NEON exp and GELU macros. Each
  `.s` file includes it; its guard keeps it to once per build.

**Rules the laws can't see.** Keep them by hand. `ilk cap` lints the last one.
- **AAPCS64:** arguments 1–8 arrive in `x0`–`x7`, the rest on the stack. Save `x19`–`x30` and `d8`–`d15` if you touch
  them.
- **AMX pair loads** fault below 128-byte alignment.
- **AMX use is bracketed:** `AMX_SET` … `AMX_CLR` on every path out.
- **A cell is a leaf:** no calls, no syscalls, no global data (`adr` to a table inside the cell, never `adrp`).

**To add a cell:** write `<column>.s`, then run `ilk check --col <column>`. Once it passes, `ilk build` binds it in
place of c99.
