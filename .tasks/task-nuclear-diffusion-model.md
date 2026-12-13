---
id: task-nuclear-diffusion-model
level: low
status: pending
blocked_by: ["task-nuclear-relativity"]
---

# Side quest: a diffusion model trained on nuclear data, scored on unseen nuclei

User idea (2026-12-07), for a separate orchestrator thread. Fine-tune or train a diffusion model
on nuclear physics data and test whether it can outperform the conventional and continuum-theory
calculators. Also see whether it generates unexpected predictions that later hold up. This task
is deliberately not under `task-nuclear-physics`, so that thread's pace doesn't block that
project.

## What already exists

- **Data:** `nuclear/cards/data/`
  - AME2020 masses and NUBASE2020 states (`measured/`)
  - ENSDF levels and gammas, 194,983 levels / 299,105 γ (`ensdf/`)
  - post-2020 measurements (`post2020/`)
  - 23 published model tables (`models/`)
  - IAEA decay radiation fetches (`reference/`)
- **Frozen splits:** [`nuclear/gap-loop/holdout.py`](../nuclear/gap-loop/holdout.py) (random ~20%,
  interpolation) and [`lockbox.py`](../nuclear/gap-loop/lockbox.py) (726 cards at the measured
  edges, plus post-2020: extrapolation). Use them as-is for comparability, and log every lockbox
  opening in the [gap-loop README](../nuclear/gap-loop/README.md). Caveat: the lockbox data is
  public, and pretrained models may have seen it. Say so.
- **Strong baselines to beat on the same cards:**
  - masses: WS4+RBF at about 0.18 MeV rms on dev cards, and liquid drop at 14.7 MeV, per
    [gap-loop lap 1](../nuclear/gap-loop/lap1.md)
  - radii: published tables
  - levels and spins: shell-model or Woods–Saxon comparators as used in
    `nuclear/theory/results/`
- **Discipline** (same as the main thread):
  - preregister by committing the frozen inputs, method and tolerance before any comparison
  - keep calibration, fitted and held-out results separate
  - never invent measurements

## The real test

**Committed, timestamped forecasts for things not yet measured:** nuclides past the drip-line
edge, unplaced levels, gamma branches. Scored when measurements appear. "Unexpected" predictions
are only interesting with stated uncertainty and with a reason they differ from the baselines.

## Hosts

Training runs on tosh (GTX 1080) or cake (M4). A gold GPU job longer than about 10 minutes, or
any notable spending, needs the user's go-ahead first (root AGENTS.md, hosts section).

Done when the side-quest thread has a committed design (model, data representation, splits,
baselines, stop rule), a first scored result against the baselines on holdout, and, if earned,
a frozen forecast list.
