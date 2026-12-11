---
id: task-lawdd-bias-use-library
level: low
status: pending
blocked_by: []
---

# Make `bias`'s proof use the library's row and region lemmas

Found by [task-lawdd-gather-proof](task-lawdd-gather-proof.md), 2026-12-11. [The `bias` proof](../proto/mayaz.ilk/impl/aarch64/bias.ilk.lean)
keeps its own `row_bound`, `cell_far`, `region_far` and `region_above`, and the order step inside `rowM_next`. The second proof
needed the same facts and put them in the library: `row_fits`, `cell_before`, `before_next_row`
([Rows.lean](../ilk/lean/IlkLean/A64/Rows.lean)) and `Access.inside`, `touches_inside`, `inside_above`
([Frame.lean](../ilk/lean/IlkLean/A64/Frame.lean)).

Replace `bias`'s copies with the library's where the statements match, and move what is left and reusable (`region_far`, for
16-byte stores) beside them. Time it: retro 2 wants the cost of a small edit to a proved cell's proof, and this is one.

Done when `ilk prove proto/mayaz.ilk --col bias` passes on cake and tosh, `bias_mutants.py` still rejects all eight, and the
proof file has no lemma that restates a library one.
