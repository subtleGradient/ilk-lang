---
id: task-continuum-print-baselines
level: low
status: done
blocked_by: ["task-continuum-judge-v0"]
---

# The baseline ladder as plates: null model and the semi-empirical mass formula

Write `proto/clebsch/print/plates_baselines.py` to produce two plates via `judge.py`:
- **`null`:** B/A equals the mean measured B/A on **dev** cells. k = 1.
- **`semf`:** the Bethe–Weizsäcker formula (volume, surface, Coulomb, asymmetry, pairing), fitted to dev total binding energies by least squares. k = 5.

Both are evaluated on every reference cell. Record the fitted constants in the plate JSON.

## Evidence

- **Script:** [`plates_baselines.py`](../proto/clebsch/print/plates_baselines.py) (pure Python). `python3 proto/clebsch/print/plates_baselines.py` rewrites both plates; a rerun gave byte-identical CSVs (`compute_s` in the JSON varies).
- **Plates:** [`null.csv`](../proto/clebsch/print/plates/null.csv) with [`null.json`](../proto/clebsch/print/plates/null.json), and [`semf.csv`](../proto/clebsch/print/plates/semf.csv) with [`semf.json`](../proto/clebsch/print/plates/semf.json). Judge `judge-v0:83fba00d9cc93f05`, judge files unchanged. ZN axis, 2,548 of 2,548 reference cells each, `in_fit` = 1 on exactly the 1,518 dev cells.
- **Fit (dev only):** the script drops non-dev values before fitting. Constants in keV:

  | Plate | k | Constants | dev RMS of B/A |
  |---|---|---|---|
  | `null` | 1 | mean B/A 8110.04 | 514.1 keV |
  | `semf` | 5 | volume 15574.51, surface 17413.91, Coulomb 704.86, asymmetry 22814.50, pairing 12883.79 | 113.2 keV |

- **Checks:** the SEMF residual in dev total binding energy is orthogonal to all five terms (|cos| < 1e-13), so it is the least-squares solution; its RMS is 2,940 keV. The judge loads both plates and scores every cell in each split. Only scored counts and dev RMS were printed; no holdout or lockbox score was looked at.
- **Choices the task left open:**
  - The fit is unweighted, on total binding energy as the task says, so it does not minimise the judge's B/A loss.
  - `Z(Z-1)` and the `A^(-1/2)` pairing power are textbook conventions fixed in advance, with no variants tried. They are not counted in k.
  - `unc_keV` is each plate's dev RMS residual, one model error bar for every cell.
  - The formula is evaluated as is on very light cells, where it is poor (for example, negative B/A at A = 2).
