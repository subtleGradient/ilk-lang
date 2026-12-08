---
id: task-continuum-print-score
level: low
status: done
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

- **Script:** [`score.py`](../proto/clebsch/print/score.py). Every score is `judge.score()`'s; the script adds per-cell residuals (keV, σ), a plain-words reason for each podium miss, and the history line.
- **One scoring, 2026-12-08T16:56:33Z:** judge `judge-v0:83fba00d9cc93f05`, inputs `70a1d2c73da13a5d`, 24 plates, 0.53 s (0.65 s wall). Judge files unchanged; `selftest_judge.py` ALL OK before the run. No plate or judge file was touched afterwards.
- **"Once" is enforced:** the scoreboard stores a hash of the judge, reference, split rules and plate files. A rerun with the same hash does not score. A fresh clone has no `scoreboard.json`, so it recomputes the same numbers but adds no history line.
- **Result.**

  | Plate | Axis | k | DL/raw | dev RMS (n) | holdout RMS (n) | lockbox RMS (n) | Podium |
  |---|---|---|---|---|---|---|---|
  | `ws4` | ZN | 18 | 0.432 | 5.4 (1475) | 1.6 (5) | 6.0 (94) | not eligible |
  | `bskg3` | ZN | 29 | 0.532 | 11.7 (1475) | none (0) | none (0) | not eligible |
  | `frdm2012` | ZN | 17 | 0.537 | 12.9 (1475) | 3.2 (18) | 15.1 (230) | not eligible |
  | `hfb24` | ZN | 29 | 0.544 | 12.6 (1475) | 3.2 (5) | 17.1 (94) | not eligible |
  | `unedf1` | ZN | 12 | 0.809 | 128.1 (1510) | 98.6 (373) | 166.1 (580) | ZN, best |
  | `semf` | ZN | 5 | 0.892 | 113.2 (1518) | 261.9 (394) | 500.9 (636) | ZN (p = 0.57), A best |
  | `null` | ZN | 1 | 1.002 | 514.1 (1518) | 646.5 (394) | 1044.7 (636) | off |
  | `amt-sweep-z0.08-g0` (best continuum) | A | 5 | 1.056 | 47,282 (1) | none (0) | 47,165 (1) | not eligible |
  | `amt-z0.04-g0` | A | 5 | 1.065 | 281,150 (3) | none (0) | 186,667 (2) | not eligible |

  All 17 continuum plates have DL/raw 1.056–1.080 (RMS in keV of B/A). None is eligible for a podium.
- **Judge v0 behaviour worth a v1 look (not changed):** the bootstrap is paired over shared cells. `semf` shares the ZN podium with `unedf1` although its own lockbox RMS is 3× larger: on the 580 cells both score it is 157.7 vs 166.1 keV, and the 56 lockbox cells `unedf1` does not score count against neither.
- **Choices the task left open:**
  - σ is the reference's measured uncertainty. It has no model error or between-source spread.
  - The continuum's "best score" is the lowest DL/raw among continuum plates covering at least one cell. A plate with no rows (DL/raw 1.072) predicts nothing and is not counted. With every plate above 1, this favours whichever is wrong on the fewest cells; the page says so.
  - [`out/history.jsonl`](../proto/clebsch/print/out/history.jsonl) is tracked, unlike the rest of `out/`, so the record of every scoring survives a clean checkout.
