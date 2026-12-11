---
id: task-lawdd-gather-proof
level: low
status: pending
blocked_by: ["task-lawdd-gather-cell", "task-lawdd-gather-law", "task-ilk-mc-source-prove"]
---

# Prove `gather/aarch64` for every input, and record what it cost

Prove footprint, functional and return together, following [the `bias` proof](../proto/mayaz.ilk/impl/aarch64/bias.ilk.lean) and
[the model's README](../ilk/lean/IlkLean/A64/README.md). The cell has no `.s`, so its Lean words come from the listing
([task-ilk-mc-source-prove](task-ilk-mc-source-prove.md)).

The new part is the load from `x[r, cols t]`: its address depends on memory, so the invariant must say `x` and `cols` still hold
their entry values while `y` is being written.

**Measure honestly.** [Retro 1](../proto/notes/lawdd-retro-1.md) predicts 500 proof lines, 5 new library lemmas, no admissions and
45 minutes. Don't trim the proof to fit, and don't hide lemmas in the proof file: anything the next cell could use goes in
the library and counts as new. If a limit in the retro's last column is crossed, record it and stop to think before going on.

Done when `ilk prove` passes under the gate on tosh and cake, the axioms are `propext` and `Quot.sound`, the four mutants of the
cell task are rejected, and Evidence gives each number in the prediction table, with start and end times.

## Note from the law lane (2026-12-11)

Replace the placeholder `proto/dllm.ilk/impl/aarch64/gather.ilk.lean`; `ilk prove` fails on it by design. The cell's words are generated
and committed. The proof is the first test of the binding in `law_aarch64` and of `footprint`
([what the cross-check leaves out](task-lawdd-gather-law.md)), so if one of those conjuncts won't go through, suspect the law too.
