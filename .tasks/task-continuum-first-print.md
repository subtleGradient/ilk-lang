---
id: task-continuum-first-print
level: medium
status: pending
blocked_by: ["task-continuum-judge-v0", "task-continuum-print-baselines", "task-continuum-print-model-plates", "task-continuum-print-amt-plate", "task-continuum-graveyard", "task-continuum-print-score", "task-continuum-print-page"]
---

# Milestone 1: First print

One command, `python3 proto/clebsch/print/print.py`, writes `proto/clebsch/print/out/index.html` in seconds. It must show:
- the chart of nuclides (Z × N) coloured by measured binding per nucleon (ink N2), with post-2020 measurements as their own plate;
- every contestant plate in the same layout, with residual maps in σ units;
- the binding curve projected onto A, every plate overlaid;
- a scoreboard per judge v0 (description length, gaps on dev, holdout and lockbox, coverage, strokes, compute, podium);
- the graveyard;
- a progress line of the continuum's best score over time.

No scheduler, farm, evolution or new physics.

**Acceptance:**
- The user can open one file and see where the continuum stands against real competition, fairly.
- Adding a plate (CSV plus JSON in `plates/`) needs no change to the page code.
