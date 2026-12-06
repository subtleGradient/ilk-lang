# aarch64: the NEON tier (AArch64, baseline Advanced SIMD; Linux and macOS)

common.ilk's NEON cells (`softmax`, `colscale`, `expneg`, `gelu`) and the tier's shared macros, which consumers'
own aarch64 cells include too (`mayaz.ilk/impl/aarch64/` holds Mayaz's `ln`, `rope`, `bias`, `geglu`):

- **`_abi.inc`**: the object-format adapter (`CELL` / `ENDCELL`; ILK_MACHO on macOS).
- **`_neon.inc`**: NEON exp (Cephes) and GELU (Numerical Recipes erfc) macros and their constant tables.

The tier's rules are in [`../../../mayaz.ilk/impl/aarch64/README.md`](../../../mayaz.ilk/impl/aarch64/README.md): baseline ARMv8.0-A only, AAPCS64, `x18`
untouched, no AMX, every cell a leaf with its constants inside it. Keep this heading's form: ilk names published
folders from it (`neon`).
