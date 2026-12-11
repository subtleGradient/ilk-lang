---
id: task-ilk-check-registers-and-empty-sizes
level: low
status: pending
blocked_by: []
---

# `ilk check`: verify callee-saved registers, and try empty sizes

Found by [retro 2](../proto/notes/lawdd-retro-2.md). Two plausible mistakes in `gather` got past `\ev`: a counter kept in x19, and a row written
when `R = 0`. Only the slower bounded run caught them. Both checks are cheap and would cover every CPU cell, proved or not.

- **Registers:** on AArch64, call each cell through the sentinel trampoline in [a64_call.h](../ilk/bounded/a64_call.h), so that a changed
  x19 to x29, low half of v8 to v15, SP or FPCR fails the check.
- **Empty sizes:** for each size a column's `\cap` allows to be 0, run a case with it 0. Where a cell can't take 0, `\cap` must say so.
  `colscale/aarch64` is one: it still writes when `R = 0` or `L = 0`.

Done when both `gather` mutants fail `ilk check` on cake, with tests, every CPU cell still passes there or has its `\cap` corrected, and the added time is in
Evidence.
