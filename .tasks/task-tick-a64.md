---
id: task-tick-a64
level: low
status: pending
blocked_by: ["task-tick-laws"]
---

# `tick` in AArch64 machine code

Write the cells and the event loop as listings only (`ilk fmt`), build a static ELF from them, and pass `conform`. Check on tosh under qemu and lightly on
gold through `tools/gold-slot`; no load tests on gold. Cells get `ilk check`, a bounded run and blind mutants, as every cell does.

Done when `conform` passes on gold and under qemu, the cells are `bounded`, and the binary's size and RSS are recorded.
