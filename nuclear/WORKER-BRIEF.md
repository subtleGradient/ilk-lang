# Worker brief (read this first)

You are one of several parallel workers on the nuclear project, in the git worktree
`/home/tom/Work/tries/2026-12-05-assembly-code-wt/nuclear` (branch `lane/nuclear`).

## Ground rules

- **Git.** Work only from the worktree root. Never `cd` elsewhere, never push or merge, never use
  bare `git stash`.
- **Read before starting:**
  - root `AGENTS.md`
  - [`.tasks/AGENTS.md`](../.tasks/AGENTS.md)
  - [`tools/README.md`](../tools/README.md)
  - your task file
  - the files it links
- **Status of the work:**
  - [calculator gates and outcomes](decision-records/calculator-planning-gates.md): every
    result so far
  - [upstream replies](theory/upstream-replies-2026-12-07.md): Binyamin's answers
  - [gap-loop rules](gap-loop/README.md): frozen holdout and lockbox
- **Upstream theory:** `repos/asymmetric-tensor/` is at upstream `22b2b43` (pulled 2026-12-08;
  [impact](theory/results/upstream-22b2b43-impact.md)). Most of our results, kernels and goldens
  are pinned to `03af72a`. Load pinned files with `nuclear/theory/machines/upstream_pin.py`,
  which serves the sha-checked copy in `nuclear/upstream-pins/03af72a/` when the vendored file
  has moved on. Older pins are readable through local commits:
  - `03af72a` via `39e97a1`
  - `d2bda8d` via `e013323`
  - `01ada1f` via `b58a7ff`

  Hashes changed in the 2026-12-07 and 2026-12-08 history rewrites; see
  `decision-records/history-rewrite-2026-12-0{7,8}.md`.

  Never edit anything under `repos/`. Patch through your own drivers.
- **Rules of evidence:**
  - Never invent a measurement, citation or number. Published values carry source, edition and
    uncertainty.
  - Keep calibration, replay, fitted and preregistered-test results separate.
  - A preregistration is committed *before* the comparison it governs; commit order is the
    proof.
  - Report failures plainly.
  - Our changes to Binyamin's theory are allowed, but they are labelled as ours.
- **Comparators.** A pass rule must name the *strongest* available comparator, checked within
  its own range of validity (see [`nuclear/cards/data/comparators/README.md`](cards/data/comparators/README.md)). Beating a weak or
  extrapolated baseline is not evidence.
- **Unseen data.** Don't compute or look at anything a task reserves as unseen. Opening the
  gap-loop lockbox gets logged.
- **Hosts:**
  - heavy work (more than about 1 CPU-minute) runs on cake (preferred) or tosh via
    `tools/ilk-remote HOST --lane <your-lane> -- CMD`; never on gold
  - copy remote outputs back before your next sync, because the sync removes non-ignored files
    it doesn't know about
  - clean your lane when done
  - record host, wall time and peak memory
  - start any remote run longer than about 20 minutes detached: `--detach`, then
    `tools/ilk-remote status|fetch HOST JOB` ([usage](../tools/README.md#long-runs---detach)).
    A foreground local shell times out and kills its launcher (exit 143), while the remote
    solver keeps running as an orphan. Check for orphans with
    `tools/ilk-remote ps HOST <your-lane>`.
- **Commits:**
  - Several workers share the worktree. Modify only the paths your task assigns, plus your task
    file.
  - Stage and commit with explicit paths: `git add -- paths`, then `git commit -m MSG -- paths`.
  - If you hit `index.lock`, wait and retry.
  - Commit after each verified step.
- **Task status:**
  - set `in-progress` when you start
  - set `done` with an `## Evidence` section (commands, files, commits, hosts, numbers) when its
    "Done when" holds
  - otherwise leave a `## Status` section
- **Forecasts:** every committed prediction for something not yet measured gets a row in
  [forecasts/README.md](forecasts/README.md), citing its commit.
- **Classify what you find.**
  - A physics *edge case* that needs the author's decision goes in a short draft at
    `nuclear/edge-cases/<slug>.md`, in the format of
    [edge-cases/README.md](edge-cases/README.md). Don't post it; an edge-case worker posts after
    checking for duplicates.
  - General, engineering or performance work goes back to the orchestrator as a proposed task.
  - Data notes go in your results file.
- **Final reply:** short and factual. What was done, the key numbers, commits, and what's left.
