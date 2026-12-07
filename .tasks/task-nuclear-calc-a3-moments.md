---
id: task-nuclear-calc-a3-moments
level: low
status: done
blocked_by: []
---

# ³H/³He magnetic moments from the theory's own A=3 states (a second observable)

The M04 LOCV A=3 states passed the charge form-factor screen
([results](../nuclear/theory/results/trinucleon-ff-locv.md)), mostly on radius. The magnetic
moments are an independent, very precisely measured observable that no model run has looked at.
They test the spin structure (S, S′ and D-state mixing), not the size.

1. **Prereg, committed first:** the impulse-approximation operator μ = Σᵢ (g_l lᵢ + g_s sᵢ)
   with free-nucleon g-factors (two-body currents excluded, labelled as such); both state sources
   (M03 at `d2bda8d`, M04 LOCV at `03af72a`; reuse the exports from `trinucleon_ff*.py` and
   `gt_matrix*.py` by import). Comparators: measured μ(³H) and μ(³He) with sources and
   uncertainties from `nuclear/cards/data`, plus a published impulse-approximation ab initio value
   (e.g. AV18+UIX one-body) as the strongest fair comparator, since IA misses two-body currents
   by a known few percent. Pass rule: within a fixed tolerance of the *IA benchmark*, and the
   isoscalar/isovector split reported.
2. Compute, then score, in separate commits. Also report the D-state and S′ probabilities as
   diagnostics.

Done when prereg, compute and score are committed in order.

## Evidence

- Preregistration `84cfc22` froze the
  [operator, comparators and gate](../nuclear/theory/results/a3-moments-prereg.md) before any
  moment run. Compute commit `d45475d` added the model-only
  [output](../nuclear/theory/results/a3-moments-model.json); the
  [score](../nuclear/theory/results/a3-moments-score.json) is committed separately with this receipt.
- See [results and reproduction commands](../nuclear/theory/results/a3-moments.md).
  Model run: `tosh`, lane `a3-mom` (cleaned), 19.01 s wall / 125.55 MiB peak RSS. Score:
  `gold`, 0.029 s / 85,616 KiB peak RSS. The original state drivers and export were unchanged.
- Against HH IA (+2.569 / −1.749 \(\mu_N\)), M03 predicts +2.754071 / −1.872424;
  M04 LOCV predicts +2.792847 / −1.913043. Both sources fail the 0.050 \(\mu_N\) band
  on both nuclei. \(P_D\) is about 0.0026% (M03) and zero (M04);
  \(P_{S'}\) is 1.224% / 1.371% (M03) and 0.0329% / 0.0595% (M04 lab orbital).
