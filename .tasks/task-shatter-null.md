---
id: task-shatter-null
level: low
status: pending
blocked_by: ["task-shatter-collider-plan"]
---

# Calibrate the whole selection process against a continuous null

Before species scoring, freeze a mock catalogue with continuously varying sizes/circulations, measurement floors, correlated targets, duplicated deterministic starts, grid repeats and censoring like the search. Include a second catalogue with a known discrete family. Freeze feature definitions, allowed rescalings, cluster selection, independent seed unit, trial budget and acceptable false-selection rate/power before unblinding. Replay the same adaptive choices, stopping and best-over-variants reporting as in [COLLIDER-PLAN.md](../proto/amtflow/COLLIDER-PLAN.md), including the random share, against a cost-matched random baseline. Use mock dev targets only, never H1–H7.

Done when the procedure, seeds, trial counts, false-species and best-score null distribution, recovery rate and uncertainty are logged, with a pass or a stated limit on inference. Use tosh/cake for the replay. If the scheduler is unavailable, freeze the design now and complete the replay with its toy interface before scoring.
