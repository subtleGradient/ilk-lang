---
id: task-lawdd-bias-invariants-listing
level: low
status: pending
blocked_by: []
---

# Move the `bias` proof's invariants into the listing

Split from [task-lawdd-bias-footprint](task-lawdd-bias-footprint.md), which proved the footprint with its cut-point
invariants written in the proof file. [The listing design](../proto/notes/ilk-mc-listing-design.md) says they live
in the committed listing as `<ilk-inv>` lines, next to the instructions they describe, and that the proof discharges
them as obligations.

The proved invariants are `Frame`, `AtCopy`, `AtLatch`, `AtRow`, `AtCol`, `AtColLatch` and `AtRowLatch` in
[bias.ilk.lean](../proto/mayaz.ilk/impl/aarch64/bias.ilk.lean), at words 8, 18, 33, 50, 72 and 74.
[The listing](../proto/mayaz.ilk/impl/aarch64/bias.ilk.a64.htm) still carries the three hand-made samples (`copy`,
`row`, `col`), which differ from what was proved:

- they name three cut points; the proof needed six, because each loop's test sits at its bottom;
- at the column latch `x13` and `x14` are equal to the cell address only modulo 2^64 (one past the last row is
  address 0 when the matrix ends at 2^64);
- they do not carry `x30`, `x0`–`x5` and `x11`, which every later block needs.

Since [task-lawdd-bias-functional](task-lawdd-bias-functional.md) (2026-12-11) each invariant also carries values:
`VConst` and `RowV` (vector registers, as four lanes), `CopyM` and `RowM` (what the scratch and the two matrices
hold, in terms of the memory at entry), with the definitions they use (`padP`, `padS`, `Copied`, `Cells`, `gcell`,
`lcell`). An `<ilk-inv>` therefore needs to name a memory, not only registers, and to refer to shared definitions.

Do: have the loader emit each `<ilk-inv>` as a Lean definition bound to its word's address
([prove.cell_hook](../ilk/prove.py) splices the cell term; annotations are not bound yet), replace the listing's
samples with the proved invariants, and make the proof file take the definitions from the generated text instead of
defining them.

Done when the proof file defines no invariant of its own, `ilk prove` passes on tosh and cake with the invariants
read from the listing, and changing one `<ilk-inv>` line to a false statement makes `ilk prove` fail in the block
that must establish it.
