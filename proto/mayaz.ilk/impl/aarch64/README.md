# aarch64: the NEON tier (AArch64, baseline Advanced SIMD; Linux and macOS)

**Shared code.** Since 2026-12-06 `_abi.inc`, `_neon.inc` and the `softmax`, `colscale`, `expneg` and `gelu` cells live in
`../../../common.ilk/impl/aarch64/`, and `gemm` with `_amx.inc` and `_probe.c` in
`../../../common.ilk/impl/aarch64_amx/` (imported with `@uses`). This folder keeps Mayaz's `ln`, `rope`, `bias` and
`geglu`; they include the shared macros from there. The rules below apply to both folders.

A CPU tier: it overrides `../c99/` column by column. **It requires only AArch64.** Advanced SIMD (NEON) is part of
the architecture's baseline, so the tier needs no probe. It is used wherever the machine is AArch64: `uname -m`
reads `aarch64` on Linux, and on macOS, which reports `arm64`, ilk adds the `aarch64` token. Use `--target
aarch64` to force it. One source serves ELF (Linux) and Mach-O (macOS); see `_abi.inc`.

This tier replaces the per-chip `t8103` (M1, Linux) and `t8132` (M4, macOS) tiers. Their NEON cells were the same
code, one copy per chip and object format.

- **`<column>.s`** opens with `CELL ilk_<column>__aarch64` and closes with `ENDCELL ilk_<column>__aarch64`. A column
  without a file here runs from c99. `gemm` lives in `../aarch64_amx/`, because it needs AMX.
- **`_abi.inc`** is the object-format adapter. ilk's unity build sets `ILK_MACHO` on macOS. Mach-O names take a
  leading underscore and no `.type` or `.size`. `../aarch64_amx/` uses the same adapter.
- **`_neon.inc`** holds the NEON exp (Cephes) and GELU (Numerical Recipes erfc) macros and their constant tables.

**`bias.s` has a proof.** [bias.ilk.lean](bias.ilk.lean) proves that the cell's machine words obey `law_aarch64`
([the law](../../laws/bias.aarch64.ilk.lean): it returns, every cell of `bg` and `bl` is `mask_bias` bit for bit,
it touches only what the law names, and it restores SP and the callee-saved registers). The proof is pinned to the words: after any change to `bias.s`, `ilk prove` fails until the
cell term is regenerated (`ilk/a64cell.py`, on an AArch64 host) and the proof's `insts` and block lemmas are repaired.

**Rules the laws can't see.** Keep them by hand. `ilk cap` lints the last two.
- **Baseline only:** ARMv8.0-A Advanced SIMD and FP, with no dotprod, fp16 arithmetic, LSE, SVE or SME. The cells
  must assemble with `-march=armv8-a`.
- **AAPCS64,** as Linux and Apple use it: arguments 1–8 arrive in `x0`–`x7`, the rest on the stack. All of ours are 8
  bytes, so Apple's packing of stack arguments changes nothing. Save `x19`–`x30` and `d8`–`d15` if you touch them.
- **`x18` is reserved on macOS.** No cell touches it.
- **No AMX here** (`cap` fails an AMX word in a tier whose name doesn't include `amx`).
- **A cell is a leaf:** no calls, no syscalls, no global data (`adr` to a table inside the cell, never `adrp`).

**To change a cell:** edit `<column>.s`, then run `ilk check --col <column>` on each platform you claim. Evidence is
per os and arch (`linux-aarch64`, `darwin-arm64`), so a pass on one does not cover the other. Once a cell passes,
`ilk build` binds it.
