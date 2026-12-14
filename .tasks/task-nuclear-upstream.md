---
id: task-nuclear-upstream
level: medium
status: pending
blocked_by: ["task-nuclear-asymmetric-tensor-import", "task-nuclear-asymmetric-tensor-updates", "task-nuclear-upstream-internalize-646c679", "task-nuclear-upstream-internalize-92d3f2a", "task-nuclear-upstream-internalize-17b29b2", "task-nuclear-upstream-internalize-ba1cddc", "task-nuclear-upstream-internalize-7548590", "task-nuclear-upstream-internalize-274105f", "task-nuclear-upstream-internalize-966b766", "task-nuclear-upstream-internalize-50fd9a2", "task-nuclear-upstream-internalize-33dcae6", "task-nuclear-upstream-internalize-46c7726", "task-nuclear-upstream-internalize-f96daa3", "task-nuclear-upstream-internalize-ca6ff98", "task-nuclear-upstream-internalize-02617fb", "task-nuclear-upstream-internalize-f2ffc61", "task-nuclear-upstream-internalize-7be1b84", "task-nuclear-upstream-internalize-acf2c46", "task-nuclear-upstream-internalize-c0effeb", "task-nuclear-upstream-internalize-901959f", "task-nuclear-upstream-internalize-a70124c", "task-nuclear-upstream-internalize-23a8042", "task-nuclear-upstream-internalize-7258520", "task-nuclear-upstream-internalize-901b0f7", "task-nuclear-upstream-internalize-24905eb", "task-nuclear-upstream-internalize-62b8b71", "task-nuclear-upstream-internalize-fc42280", "task-nuclear-upstream-internalize-2e10c0f", "task-nuclear-upstream-internalize-c5477b4", "task-nuclear-upstream-internalize-1f27f56", "task-nuclear-upstream-internalize-0c9efb4", "task-nuclear-upstream-internalize-b31ebfc", "task-nuclear-upstream-internalize-7927319", "task-nuclear-upstream-internalize-e28843b", "task-nuclear-upstream-internalize-71e52ce", "task-nuclear-upstream-internalize-1e07bee"]
---

# Keep the asymmetric-tensor source current and traceable

Done when the squashed subtree is in place and the recurring update
procedure is verified. Keep historical solution receipts pinned to the
upstream revisions that produced them.

## Evidence

Both blockers are done. The procedure (`tools/subtree-pull`, run in a temporary clean worktree
when the lane has untracked worker files, then fast-forwarded) was used twice on 2026-12-07:

- `37fbc6d` imported upstream `01ada1f`
- `ea357c3` imported `03af72a`

Each time, `git rev-parse <commit>:repos/asymmetric-tensor` equalled the fetched upstream tree.
Cadence is manual and event-triggered, per [ilk-lang #2](https://github.com/subtleGradient/ilk-lang/issues/2).
Receipts cite their pin: `d2bda8d` for the Astra-ranked tests, `01ada1f` for the M05 crossing and
anchor replay, `03af72a` for the final-M05 audit.
