---
id: task-lawdd-retro
level: low
status: done
blocked_by: ["task-lawdd-bias-functional", "task-lawdd-ledger", "task-lawdd-a64-difftest"]
---

# Retro: what the first proof cost, and which cell earns the next one

Write [`proto/notes/lawdd-retro-1.md`](../proto/notes/lawdd-retro-1.md). It should cover:
- The hours or tokens spent per task, proof size, and check times.
- Every admission made, and whether its pain and fear entries were honest.
- What the trusted base is now.
- What surprised us.

Then apply the SOP to choose the next step. The candidates are L1 footprint
proofs for every other non-AMX aarch64 cell, `colscale`'s single-rounding
law, or a C99 cell compiled to AArch64. Create its tasks.

Done when the note exists and the next tasks are in `.tasks/`, depth first.

## Evidence (2026-12-11, lane/lawdd-retro)

The note is [lawdd-retro-1.md](../proto/notes/lawdd-retro-1.md). Its counts and drafts can be re-run from `proto/notes/lawdd-retro-1/`.

- **Next cell:** `dllm:gather/aarch64`, a new 24-instruction listing that needs no new encoding. Runner-up: `dllm:mask`.
- **Predicted:** 500 proof lines, 5 new library lemmas, 0 admissions, 45 minutes for the proof and 75 for the whole cell.
- **Tasks:** [gather](task-lawdd-gather.md), with [cell](task-lawdd-gather-cell.md), [law](task-lawdd-gather-law.md),
  [proof](task-lawdd-gather-proof.md) and [retro 2](task-lawdd-retro-2.md). Ready now: the cell, and
  [words from a listing](task-ilk-mc-source-prove.md).
- **Not chosen,** from this task's own list: footprint proofs for every cell and `colscale` both need float encodings admitted first,
  and a compiled C99 cell would measure the compiler's output, not reuse.
- **Limits:** tokens were not recorded anywhere, so they are `unknown`. The footprint proof's start time is too.
