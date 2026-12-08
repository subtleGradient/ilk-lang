---
id: task-continuum-print-baselines
level: low
status: pending
blocked_by: ["task-continuum-judge-v0"]
---

# The baseline ladder as plates: null model and the semi-empirical mass formula

Write `proto/clebsch/print/plates_baselines.py` to produce two plates via `judge.py`:
- **`null`:** B/A equals the mean measured B/A on **dev** cells. k = 1.
- **`semf`:** the Bethe–Weizsäcker formula (volume, surface, Coulomb, asymmetry, pairing), fitted to dev total binding energies by least squares. k = 5.

Both are evaluated on every reference cell. Record the fitted constants in the plate JSON.

## Evidence
