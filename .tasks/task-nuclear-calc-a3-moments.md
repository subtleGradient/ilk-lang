---
id: task-nuclear-calc-a3-moments
level: low
status: pending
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
