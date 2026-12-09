---
id: task-lawdd-a64-semantics
level: low
status: pending
blocked_by: []
---

# Decode and give semantics to the instructions `bias.s` uses

Context: [task-lawdd](task-lawdd.md). Write ILK's own AArch64 model in Lean
under `ilk/lean/` (core Lean only; follow
[the subset charter](task-lawdd-subset-sop.md) once it exists and record
what you needed in `ADMISSIONS.md`). Cover only the encodings that appear in
the assembled
[proto/mayaz.ilk/impl/aarch64/bias.s](../proto/mayaz.ilk/impl/aarch64/bias.s)
(`abs add and b b.ge b.lt bic cmeq cmge cmp csetm dup ld1 ldr lsl mov movi
movz mul orr ret st1 str sub`, plus macro expansions from `_abi.inc`; derive
the exact list from the object, not from this line).

- **State:** X0–X30, SP, PC, NZCV, V0–V31 as 128-bit vectors, and a
  byte-addressed memory. Choose a memory model that suits footprint proofs:
  for example, a total function plus an access log, or a region map that
  faults outside declared regions.
- **Decoder:** 32-bit word → instruction, for the admitted encodings only.
  Anything else decodes to an explicit `unsupported`. Cross-check the decoder
  against `objdump -d` on the cell's object (cross binutils are fine on tosh).
- **Step function:** semantics follow the Arm ARM pseudocode (cite section
  and revision per instruction). LNSym (leanprover/LNSym) and Sail's Arm
  model are references to read, not dependencies to import.
- **Loader:** a small, auditable tool that extracts the cell's words from the
  object `ilk` builds (the bytes its cell hash covers) into a Lean term.
  It also exports the address of every source line (DWARF line table, or
  labels), so that `//@` comment annotations in the `.s` file can bind to
  instructions later.

Done when the decoder agrees with objdump on every word of `bias`'s cell,
the step function runs `bias` concretely in Lean on a few inputs (`#eval`
is fine in tests outside proof files) and matches the NumPy `mask_bias`
outputs, and the trusted pieces are listed for the charter.
