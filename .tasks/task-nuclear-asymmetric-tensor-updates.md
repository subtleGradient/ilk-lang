---
id: task-nuclear-asymmetric-tensor-updates
level: low
status: done
blocked_by: ["task-nuclear-asymmetric-tensor-import"]
---

# Pull asymmetric-tensor subtree updates regularly

Set up a recurring squashed pull from upstream `main`; propose weekly unless
the intent holder wants another cadence. Preserve subtree history and keep
local research changes outside the vendored prefix. Skip dirty worktrees
and surface conflicts or fetch failures for review. Follow the repository's
local-commit workflow.

Done when the cadence, pull command, and last imported upstream revision
are recorded and a dry run or no-change pull verifies the procedure.

## Evidence (procedure verified; the recurring job still waits on the human)

- Pull command: `tools/subtree-pull` (commit `9b169c8`). `--dry-run` fetches and reports without changing
  anything. A real run does `git subtree pull --prefix=repos/asymmetric-tensor
  https://github.com/lilalittle/asymmetric-tensor.git main --squash` as one local commit. It skips a worktree with
  modified tracked files, aborts on conflict (exit 3), reports an unreachable upstream (exit 75), never pushes.
  The fetched tip is kept as the local ref `refs/upstream/asymmetric-tensor/main`.
- Dry run on gold, 2026-12-06T20:23Z: imported `cb149d3ba7d35b41749ba769be4ae56bf76b13db`; upstream `main` is
  `d2bda8d83b861568d0b79c8ab5d3c7d25769c766`, 4 commits ahead, all dated 2026-12-06 (`Nuclear Geometry.tex`
  rewritten: 1879 lines changed; preprint 202 lines; a new `Cavitation Mechanics.tex`; the cheat sheet). Exit 0,
  worktree unchanged.
- Proposed cadence: weekly (unratified). Upstream moved on the same day as the import, so a claim inventory must
  name its revision, and a comparison between revisions is itself evidence about which numbers are stable.
- Not done: no recurring job is installed. That needs the go-ahead in
  [`blocked-by-user/needs-attention-2026-12-06.md`](blocked-by-user/needs-attention-2026-12-06.md). One-off pulls are run by the orchestrator at quiet points and
  recorded here.

Manual pull `37cc9ff` on gold at 20:52 UTC imported `d2bda8d83b861568d0b79c8ab5d3c7d25769c766`; `git rev-parse HEAD:repos/asymmetric-tensor 'd2bda8d^{tree}'` gave `bfe7a5107f5a5f1a29df1c7b2af3bed1f601fcef` twice. Subsequent `tools/subtree-pull --dry-run`: no change. The command now squash-merges the fetched SHA (not a second fetch of mutable main) and skips untracked files too. No scheduler installed for subtree pulls.

## Human decision

[GitHub issue #2](https://github.com/subtleGradient/ilk-lang/issues/2) tracks the open decision for this task. Record the resolution here before clearing the human blocker.

## Resolution

Decided (2026-12-06, issue #2 closed): no recurring job. Check upstream when a property machine starts; pin the revision on each derived value. Procedure `tools/subtree-pull` already verified.

Superseded 2026-12-08 by the user: pull upstream regularly and add a task for each change. `tools/upstream-sync` (on
`master`) runs every 15 minutes, pulls into `lane/nuclear`, and adds a `task-nuclear-upstream-internalize-<rev>` task.
