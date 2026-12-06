// The object-format adapter for AArch64 cells: one source for ELF (Linux) and Mach-O (macOS). ilk's unity build sets
// ILK_MACHO on macOS. Mach-O names carry a leading underscore and take no .type or .size; the code is the same.
//   CELL ilk_<col>__<tier>     opens a cell: aligned, global, a function
//   ENDCELL ilk_<col>__<tier>  closes it (its size, on ELF)
.ifndef ILK_AARCH64_ABI
.set ILK_AARCH64_ABI, 1
.macro CELL name
  .text
  .p2align 6
  .ifdef ILK_MACHO
  .globl _\name
_\name:
  .else
  .globl \name
  .type \name, %function
\name:
  .endif
.endm
.macro ENDCELL name
  .ifndef ILK_MACHO
  .size \name, .-\name
  .endif
.endm
.endif
