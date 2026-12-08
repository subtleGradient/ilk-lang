---
id: task-nuclear-calc-gt-matrix
level: low
status: done
blocked_by: []
---

# Compute Gamow–Teller matrix elements from the theory's own wavefunctions

M05 Stage 4B's β half-lives (n, ³H, ¹⁵O, ¹⁷F, ³⁹Ca, ⁴¹Sc; ratios 0.93–1.11) use **typed**
|M_F|² and |M_GT|² plus six typed per-transition Σ values (see the
[final-M05 audit](../nuclear/theory/results/m05-final-audit.md), item 4). Replacing the typed
|M_GT|² with values computed from the model's own states turns the formula into a predictor.

1. **³H → ³He first.** Compute |M_GT|² = |⟨³He‖Σᵢ σᵢ τᵢ⁺‖³H⟩|² with the A=3 states the theory
   provides. Use the M03 correlated Gaussians at `d2bda8d` (the form-factor machine already
   exports them), and the M04 LOCV states at `03af72a` if the
   [LOCV form-factor task](task-nuclear-calc-trinucleon-ff-locv-self.md) has exported them;
   coordinate through its committed files only. Before computing, preregister the operator
   (impulse approximation, g_A convention), the comparator (the measured ³H ft value with its
   source, and a published ab initio value), and the tolerance. Then compute and score in
   separate commits.
2. **Then** feed the computed |M_GT|² into M05's Stage 4B half-life formula unchanged, and report
   T½ with the typed Σ and with Σ = 0. This separates the matrix element from the typed knobs.
3. **Feasibility note for ¹⁴C → ¹⁴N:** can M04's ¹⁴C (0⁺) and ¹⁴N (1⁺) states give a GT matrix
   element without our own configuration choices? Don't compute it. This is the famous hindered
   decay (Maris et al., PRL 106, 202502, 2011) and a candidate unseen test; report what a
   preregistered attempt needs.

Done when ³H prereg, computation and score are committed in order, plus the Stage 4B
substitution table and the ¹⁴C feasibility note.

## Evidence

- `7f5bb7e` [preregistered operator, sources and tolerances](../nuclear/theory/results/gt-matrix-prereg.md);
  `f0c7484` [M03 contraction](../nuclear/theory/results/gt-matrix-m03.json);
  `95de471` [M04 contraction](../nuclear/theory/results/gt-matrix-locv.json)
  from the LOCV worker's `0156457` export; `e50c190`
  [score, Stage 4B table and ¹⁴C feasibility](../nuclear/theory/results/gt-matrix.md).
- Computed tritium \(B_{\rm GT}\): 2.89437 (M03), 2.99526 (LOCV). Both
  fail both frozen comparisons. Stage 4B T½ at Σ = 0.18 / 0:
  14.088 / 12.296 y (M03), 13.701 / 11.949 y (LOCV).
- Cake, lane `gt-matrix`. Model runs using `ilk-python` and one BLAS thread:
  M03 6.39 s / 194.4 MiB peak RSS; LOCV 0.40 s / 126.6 MiB.
  Score 0.046 s / 88.4 MiB (driver timer). Each receipt fetched before resync;
  `tools/ilk-remote clean cake gt-matrix` removed the lane.

```sh
tools/ilk-remote cake --lane gt-matrix --no-merge --fetch nuclear/theory/results/gt-matrix-m03.json -- env VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 ilk-python nuclear/theory/machines/gt_matrix.py --out nuclear/theory/results/gt-matrix-m03.json
tools/ilk-remote cake --lane gt-matrix --no-merge --fetch nuclear/theory/results/gt-matrix-locv.json -- env VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 ilk-python nuclear/theory/machines/gt_matrix_locv.py --out nuclear/theory/results/gt-matrix-locv.json
tools/ilk-remote cake --lane gt-matrix --no-merge --fetch nuclear/theory/results/gt-matrix-score.json -- ilk-python nuclear/theory/machines/gt_matrix_score.py
```
