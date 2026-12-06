---
id: task-nuclear-asymmetric-tensor-updates
level: low
status: pending
blocked_by: ["task-nuclear-asymmetric-tensor-import", "task-needs-attention-2026-12-06"]
---

# Pull asymmetric-tensor subtree updates regularly

Set up a recurring squashed pull from upstream `main`; propose weekly unless
the intent holder wants another cadence. Preserve subtree history and keep
local research changes outside the vendored prefix. Skip dirty worktrees
and surface conflicts or fetch failures for review. Follow the repository's
local-commit workflow.

Done when the cadence, pull command, and last imported upstream revision
are recorded and a dry run or no-change pull verifies the procedure.
