---
id: task-continuum-first-fight
level: medium
status: done
blocked_by: ["task-continuum-first-print", "task-continuum-t00-energy", "task-continuum-linear-ea-test"]
---

# Milestone 2: First fight

The first theory change judged on the page. The paper's T₀₀ energy becomes a second continuum contestant, and the linear-E(A) invalidation test runs. Done when both plates are on the First print page and the graveyard or podium has changed accordingly.

## Evidence

**Done 2026-12-08** (lane/continuum). The T₀₀ contestant and the linear-E(A) test are on the First print page, scored once by `judge-v0:83fba00d9cc93f05` (`python3 proto/clebsch/print/print.py`). The graveyard changed accordingly.

**Contestants.**
- `t00-z0.04-g0-t1` is the paper's T₀₀ contestant.
- `t00-z0.04-g0-t2` is our labelled variant (T₀₀ + vorticity, stroke T3).
- Both come from the T₀₀ main run `20261208-114827`, together with 13 follow-up variants (`t00-*`), built by `print/plates_runs.py`.
- They predict nothing: no charge-1 knot held, so their plates have no rows.
- Each has a `failed-as-run` record. Knots unwind through cavitated links: T₀₀ prices a cavitated cell at a finite 1/ζ.

**Linear-E(A) test.** The [linear-E(A) task](task-continuum-linear-ea-test.md) holds the result: 22 preregistered variants, no pass, p = 0.73–0.78 wherever it was measurable. They have 22 `linea-*` plates and 22 records (6 `invalidated`, 16 `failed-as-run`).

**Scoreboard changes** (history line `22ee78cefc0bfc13`, commit `84fceb9` stamped by score.py).
- Plates: 24 → 61, of which 17 → 54 continuum.
- Podiums unchanged: ZN {semf, unedf1}, A {semf}. No continuum plate is eligible: at most 2 of 25 A-axis lockbox cells are covered, against the 90% needed.
- Continuum best DL ratio: `amt-sweep-z0.08-g0` 1.0555 → **`linea-z0.16-g0` 1.0535**. That is L at ζ = 0.16, and it predicts A = 2 only, with a 37,300 keV error. DL rewards saying little, so this "best" is a plate that barely predicts. Every continuum plate is still above 1, worse than the raw overprint.
- Measured continuum plates:
  - `linea-z0.04-g0-t5` (det) has lockbox MSE 3.19e10 keV², against 3.50e10 for `linea-z0.04-g0` (L). Both are about 180,000 keV RMS.
  - `linea-z0.04-g0.1-t3` (SS + γ) has the lowest lockbox MSE of the A = 2–6 continuum plates, 2.49e9 keV².
  - None of these is close to `null`.

**Graveyard.** 16 → 53 records:
- 16 sweep records, unchanged;
- 15 `t00-*` records, all `failed-as-run`;
- 22 `linea-*` records: 6 `invalidated` and 16 `failed-as-run`.

`failed-as-run` is a new category, documented in [the kills README](../proto/clebsch/kills/README.md). The page counts it on its own.

**Lockbox looks.** This scoring is one look by judge-v0 at A = 2 and A = 4, which are A-axis lockbox cells. The runs and the records themselves read no measured data.
