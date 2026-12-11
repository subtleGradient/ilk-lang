---
id: task-ilk-mc-source-prove
level: low
status: pending
blocked_by: []
---

# Prove a listing-only cell

`ilk/a64cell.py extract` builds the Lean words file from a `.s` cell's line table, and it refuses a listing-only
cell (no source lines). Take such a cell's words from its listing (`mclist.words_of`), checked equal to the built
words as the gate already does. Then `ilk prove` can run on a cell that has no `.s`. Split from
[task-ilk-mc-source](task-ilk-mc-source.md).

Done when a listing-only copy of `bias` (the `ilk/test_mcgate.py` fixture) gets the same Lean words file as the `.s`
build, apart from its source lines.
