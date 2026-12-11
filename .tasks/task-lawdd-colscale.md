---
id: task-lawdd-colscale
level: medium
status: pending
blocked_by: ["task-lawdd-colscale-fmul", "task-lawdd-colscale-tests", "task-lawdd-colscale-law", "task-lawdd-colscale-proof", "task-lawdd-retro-3"]
---

# The third proved cell: `common:colscale/aarch64`, the first with float arithmetic

Chosen by [retro 2](../proto/notes/lawdd-retro-2.md), which predicts its cost and says when to stop. The cell is
[colscale.s](../proto/common.ilk/impl/aarch64/colscale.s), as it ships today. Don't change it to make the proof easier.

Done when `colscale/aarch64` is `proved (draft law)` or better, or a limit in retro 2's table was crossed and the work stopped there,
and [retro 3](task-lawdd-retro-3.md) has compared the cost with the prediction and applied the stop rule.
