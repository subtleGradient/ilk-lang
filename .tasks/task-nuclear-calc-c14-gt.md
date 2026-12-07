---
id: task-nuclear-calc-c14-gt
level: low
status: in-progress
blocked_by: []
---

# Forecast the ¹⁴C → ¹⁴N Gamow–Teller hindrance from M04's states

¹⁴C's 5,700-year half-life comes from a near-total cancellation in the GT matrix element
(log ft ≈ 9). Conventional ab initio work attributes it to three-nucleon forces: Maris et al.,
PRL 106, 202502 (2011). No M04/M05 output computes it, so it is model-unseen; the half-life is
public.

The [GT matrix task](../nuclear/theory/results/gt-matrix.md) (`e50c190`) built the operator and
found that M04 at `03af72a` supplies both ground-state configuration spaces (¹⁴C 0⁺, ¹⁴N 1⁺).

1. **Prereg, committed before any ¹⁴C/¹⁴N matrix element is computed:**
   - configuration lists frozen as M04 builds them, with no additions; or a fixed growth rule
     with a convergence stop
   - the operator, as in the GT task
   - observables: |M_GT|² and the implied T½ via the frozen Stage 4B formula, with Σ typed and
     with Σ = 0
   - comparators: the measured log ft and T½ (NUBASE2020 5.70(3) ky), plus the published NN-only
     vs NN+3N values from Maris et al.
   - pass rule: e.g. predicted |M_GT|² within a factor fixed now of the value implied by the
     measured ft, and in particular **suppressed by at least ×100 relative to an unhindered
     allowed transition**. That is the qualitative test.
2. Before scoring, check that the model binds ¹⁴C and ¹⁴N sensibly against their own
   thresholds. If not, stop with a finding, as with ¹³C.
3. Compute, then score, in separate commits.

Done when prereg, compute and score (or a documented stop) are committed in order.
