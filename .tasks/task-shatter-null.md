---
id: task-shatter-null
level: low
status: done
blocked_by: ["task-shatter-collider-plan"]
---

# Calibrate the whole selection process against a continuous null

Before species scoring, freeze a mock catalogue with continuously varying sizes/circulations, measurement floors, correlated targets, duplicated deterministic starts, grid repeats and censoring like the search. Include a second catalogue with a known discrete family. Freeze feature definitions, allowed rescalings, cluster selection, independent seed unit, trial budget and acceptable false-selection rate/power before unblinding. Replay the same adaptive choices, stopping and best-over-variants reporting as in [COLLIDER-PLAN.md](../proto/amtflow/COLLIDER-PLAN.md), including the random share, against a cost-matched random baseline. Use mock dev targets only, never H1–H7.

Done when the procedure, seeds, trial counts, false-species and best-score null distribution, recovery rate and uncertainty are logged, with a pass or a stated limit on inference. Use tosh/cake for the replay. If the scheduler is unavailable, freeze the design now and complete the replay with its toy interface before scoring.

## Evidence

2026-12-12: [SHATTER-NULL.md](../proto/amtflow/SHATTER-NULL.md).
- **Process:** design frozen (§1–§4) before the replay; amendment N-1 (two features, as 2D measures) frozen before its run. Toy interface [nullmock.py](../proto/amtflow/shatter/nullmock.py), with known-answer tests.
- **Runs:** 4500 catalogues per design on cake. Receipts `shatter/receipts/nullmock.json` and `nullmock-N1.json`.
- **Result: a stated limit, not a pass.**
    - **False species:** with two features, the strict rule makes them in 67.5 % of null catalogues at λ = 3 and 4.6 % at λ = 1. The loose reading is at 81 % from λ = 1.
    - **Power:** at q = 0.03 it is 28 %, against the 80 % bar.
    - **Adaptive gating** is worse than cost-matched random.
    - **The 95th percentile of the null's best score** is 0 for the strict reading.
- **Proposed fixes** (scale invariance across l, a tighter tolerance, ungated confirmations) need an amendment and a fresh calibration.
- **Must be repeated** through the real detector, clustering and scheduler once they exist, before any species is scored.
