---
id: task-continuum-first-print
level: medium
status: done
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

## Evidence

- 2026-12-08: all seven blockers are done. `python3 proto/clebsch/print/print.py` writes `out/index.html`. It was checked in headless Chromium, and a synthetic plate from a new family rendered without page changes (`3a254fb`).
- Judge `judge-v0:83fba00d9cc93f05` (`b72c2dd`) scored 24 plates once: null and semf (`63f763d`), five conventional models (`8f3d6e0`), and 17 continuum plates (`dfcc29c`). Graveyard (`f269317`).
- Result: all 17 continuum plates have DL/raw > 1. ZN podium: unedf1 (best) and semf (p = 0.57); A podium: semf.
- Open issue for judge v1: the podium compares plates only on shared cells, so semf (lockbox RMS 501 keV over 636 cells) ties unedf1 (166 keV over 580). Uncovered lockbox cells cost neither plate anything.
