---
id: task-continuum-print-score
level: low
status: pending
blocked_by: ["task-continuum-judge-v0", "task-continuum-print-baselines", "task-continuum-print-model-plates", "task-continuum-print-amt-plate"]
---

# Score every plate by judge v0

`proto/clebsch/print/score.py` reads every plate in `plates/` and writes `out/scoreboard.json`. For each plate it gives:
- per-cell residuals (keV and σ units);
- RMS on dev, holdout and lockbox, each excluding cells with `in_fit` set;
- coverage;
- description length and its ratio to raw;
- strokes, compute;
- podium status, plus the reason when a plate is not eligible.

It also appends the continuum's best score to `out/history.jsonl`. It must run in under 10 s, and its formulas must be exactly the frozen ones in `judge-v0.toml`.

## Evidence
