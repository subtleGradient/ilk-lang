---
id: task-lawdd-retro-2
level: low
status: done
blocked_by: ["task-lawdd-gather-proof"]
---

# Retro 2: did the second proof cost what we predicted?

Put `gather`'s measured numbers beside the prediction in [retro 1](../proto/notes/lawdd-retro-1.md), changing nothing in that
table. Then:

- Make one small real edit to the cell (for example, pointer increments in place of `mul`), repair the proof, and time it.
- Say which mutants only the proof caught.
- Decide: go on to `colscale` (the first float cell), do `dllm:mask` first (if the result is in between), or stop proving cells
  and widen the tests instead.

Done when [`proto/notes/lawdd-retro-2.md`](../proto/notes/lawdd-retro-2.md) has the table, the edit's cost and the decision, and the next tasks exist.

## Evidence (2026-12-11, lane/retro-2)

The note is [lawdd-retro-2.md](../proto/notes/lawdd-retro-2.md). Retro 1 is unchanged.

- **Table:** no limit crossed. Proof lines were over the predicted range, and the time was a third of the prediction.
- **The edit:** row pointers advanced in place of two multiplies (24 words to 22). Started 02:07:45, `lean-ok` on cake 02:09:21, all other evidence
  redone by 02:10:53. Both the edit and the repaired proof are in commit `3ba7ac6`. Speed was the same ([ab.c](../proto/notes/lawdd-retro-2/ab.c), two runs on
  cake), so the proved cell was restored. `ilk prove` reports both cells `reused`, and the ledger is untouched.
- **Only the proof caught:** three mutants of twelve, none an everyday slip, and one of those rejections is weak.
- **Decision:** `colscale`, with a stop rule. [Its tasks](task-lawdd-colscale.md) start with
  [the model](task-lawdd-colscale-fmul.md) and [the tests](task-lawdd-colscale-tests.md), both ready. Also ready:
  [two cheap checks for every cell](task-ilk-check-registers-and-empty-sizes.md).
- **Tokens** were in OpenCode's session records all along. The new tasks say how to read them.
- **[fmul.py](../proto/notes/lawdd-retro-2/fmul.py)** ran on gold (M1): 0 of 1,000,000 products differ from the integer draft.

**Limits:** the repair was timed on one mechanical edit, by an agent of the same model family that had just read the proof.
