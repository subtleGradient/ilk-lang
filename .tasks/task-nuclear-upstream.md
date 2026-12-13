---
id: task-nuclear-upstream
level: medium
status: pending
blocked_by: ["task-nuclear-asymmetric-tensor-import", "task-nuclear-asymmetric-tensor-updates", "task-nuclear-upstream-internalize-646c679", "task-nuclear-upstream-internalize-92d3f2a", "task-nuclear-upstream-internalize-17b29b2", "task-nuclear-upstream-internalize-ba1cddc", "task-nuclear-upstream-internalize-7548590", "task-nuclear-upstream-internalize-274105f"]
---

# Keep the asymmetric-tensor source current and traceable

Done when the squashed subtree is in place and the recurring update
procedure is verified. Keep historical solution receipts pinned to the
upstream revisions that produced them.

## Evidence

**2026-12-13 · source reading only.** Binyamin distinguishes the
[five-shear calculation from its future incorporation into a many-body bank](../repos/asymmetric-tensor/Nuclear%20Geometry/Nuclear%20Geometry.tex#L1776-L1777).
The [02617fb → b31ebfc reading](../proto/amtflow/sources/UPSTREAM-b31ebfc.md)
traces all twelve changed files, including the spectroscopy forecasts.
Merge `e643d5b` matches upstream exactly. Older internalization tasks
remain separately blocked; do not replay or repin their results.

**Historical import procedure.** The procedure (`tools/subtree-pull`, run in a temporary clean worktree
when the lane has untracked worker files, then fast-forwarded) was used twice on 2026-12-07:

- `37fbc6d` imported upstream `01ada1f`
- `ea357c3` imported `03af72a`

Each time, `git rev-parse <commit>:repos/asymmetric-tensor` equalled the fetched upstream tree.
Cadence is manual and event-triggered, per [ilk-lang #2](https://github.com/subtleGradient/ilk-lang/issues/2).
Receipts cite their pin: `d2bda8d` for the Astra-ranked tests, `01ada1f` for the M05 crossing and
anchor replay, `03af72a` for the final-M05 audit.
