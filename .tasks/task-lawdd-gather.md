---
id: task-lawdd-gather
level: medium
status: done
blocked_by: ["task-lawdd-gather-cell", "task-lawdd-gather-law", "task-lawdd-gather-proof", "task-lawdd-retro-2"]
---

# The second proved cell: `dllm:gather/aarch64`, to learn whether proofs get cheaper

Chosen by [retro 1](../proto/notes/lawdd-retro-1.md), which predicts its cost. The cell matters less than the measurement.

Done when `gather/aarch64` is `proved (draft law)` or better, or a limit in the retro's table was crossed and the work stopped
there, and [retro 2](task-lawdd-retro-2.md) has compared the cost with the prediction.

## Evidence (2026-12-11)

`gather/aarch64` is `proved (draft law)`, no limit was crossed, and [retro 2](../proto/notes/lawdd-retro-2.md) has the comparison. The cell is slower
than C99 and is held out of builds.
