---
id: task-continuum-print-amt-plate
level: low
status: pending
blocked_by: ["task-continuum-judge-v0"]
---

# The continuum (AMT knot) plate from the engine's committed runs

Convert `proto/clebsch/runs/20261208-011343.json` (theory `z0.04-g0`, A = 1–6, the E ∝ A^0.75 run) into an `A`-axis plate:
- predicted B/A = b(A) × 938918.7 keV, where b = 1 − E(A)/(A·E(1)), from the best steady state per A (the same filter as `loop.py`'s `score()`);
- `unc_keV` empty;
- strokes from the run's `score` record (5);
- `compute_s` = the run's `wall_s`;
- `fitted_on` = `none`.

Also write plates for the 16 ζ×γ variants in `20261208-011151.json` (A ≤ 4). They feed the graveyard.

## Evidence
