---
id: task-nuclear-calc-gt-matrix
level: low
status: in-progress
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
