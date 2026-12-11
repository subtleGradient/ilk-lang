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

## Sealed mutants (orchestrator, 2026-12-11)

Eight per cell, by Claude Opus 5.5, each written in an empty folder outside the repository from the cell listing and its Lean law alone, after
the domains were frozen in `a2e9dee`. sha256:

```
a0ea590a770dee7dc72fd5c41aaba38d38e7b0584961a6b2fba6ff27520cab9a  parse/mutants.md
966ed7e5a739ebe7962eb75ecd3212320d8d0d330620e329385ef906afe1ca05  render/mutants.md
d8d488ada965e45aa6eb589d3f5778b4ac80fe49248beda0a7afdd5cafda63d9  slots/mutants.md
```
