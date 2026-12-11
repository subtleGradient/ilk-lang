---
id: task-lawdd-retro-2
level: low
status: pending
blocked_by: ["task-lawdd-gather-proof"]
---

# Retro 2: did the second proof cost what we predicted?

Put `gather`'s measured numbers beside the prediction in [retro 1](../proto/notes/lawdd-retro-1.md), changing nothing in that
table. Then:

- Make one small real edit to the cell (for example, pointer increments in place of `mul`), repair the proof, and time it.
- Say which mutants only the proof caught.
- Decide: go on to `colscale` (the first float cell), do `dllm:mask` first (if the result is in between), or stop proving cells
  and widen the tests instead.

Done when `proto/notes/lawdd-retro-2.md` has the table, the edit's cost and the decision, and the next tasks exist.
