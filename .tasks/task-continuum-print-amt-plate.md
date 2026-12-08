---
id: task-continuum-print-amt-plate
level: low
status: done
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

- **Commit `dfcc29c`.** [`plates_amt.py`](../proto/clebsch/print/plates_amt.py) writes 17 plates to `proto/clebsch/print/plates/`. No engine run was repeated or changed, and nothing was tuned.
- **Main plate** `amt-z0.04-g0`: 5 strokes, `compute_s` 38.59, `fitted_on` none. A = 1 is 0 by construction (and below the judge's `min_A`), so it has no row.

  | A | 2 | 3 | 4 | 5 | 6 |
  |---|---|---|---|---|---|
  | B/A, keV | 59,912 | 232,145 | 264,430 | 290,960 | 326,374 |

- **Sweep plates** `amt-sweep-<theory>`: 6 predict A = 2–4, `z0.08-g0` predicts A = 2–3, `z0.08-g0.03` predicts A = 2, and the 8 with γ ≥ 0.3 have a header and no rows. `compute_s` is the wall time of the one batch all 16 shared (198.7 s).
- **Checked:** every value equals the `b` in the run's own `score` record × 938918.7 (asserted, relative tolerance 1e-9), with the same set of missing A. All 17 load and score under `judge-v0:83fba00d9cc93f05`.
- **Judge, coverage only:** the main plate covers 3 dev, 0 holdout and 2 of 25 lockbox A-axis cells (0.08), so it is **not eligible** for the podium. Its description length ratio is 1.065 (above 1: worse than raw).
- **Caveat, recorded in each plate JSON:** A = 2 and A = 4 are lockbox cells, and `loop.py` scored the sweep against them before the judge was frozen. They are not unseen by whoever chose theory constants.
