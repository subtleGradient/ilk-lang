---
id: task-nuclear-gap-loop-correlated-states
level: low
status: in-progress
blocked_by: []
---

# Gap-loop mini-lap: correlated state export (tensor D-state and short-range correlation)

This is a gap cluster from 2026-12-07 (see the [gates note](../nuclear/decision-records/calculator-planning-gates.md),
"Gap cluster from today"). The theory's few-body *energies* include tensor and short-range
correlation through LOCV healing, but the exported *states* are effectively uncorrelated:

- A=3 magnetic moments sit at the pure-S limit, with D-state 0%
  ([a3-moments](../nuclear/theory/results/a3-moments.md))
- ⁴He form-factor zero at 22.65 vs about 10 fm⁻² ([he4-ff](../nuclear/theory/results/he4-ff.md))
- the A=3 form-factor pass is mostly radius
- ¹⁴C GT unhindered ([c14-gt](../nuclear/theory/results/c14-gt.md))

**Fix to build (our extension, zero new parameters):** apply M04's *own* LOCV correlation, the
central f(r) and the ³S₁–³D₁ tensor part as it enters the healed energies at `03af72a`, as a
pair-correlation operator acting on the exported states, i.e. Ψ_corr = 𝒮 Πᵢ<ⱼ Fᵢⱼ Ψ_0. Derive Fᵢⱼ
from the code, not by fitting. Renormalize. Label the result an extension.

**Gap-loop rules ([README](../nuclear/gap-loop/README.md)):**

- The four observables above are *dev* for this fix; report how they move, but they earn no
  credit.
- Preregister *validation* observables, committed before computing any of them with the fix:
  - ⁶Li ground-state quadrupole moment (famously tiny and negative) and magnetic moment, if M04
    supplies ⁶Li states
  - the ¹²C charge form-factor first zero, if feasible
  - the deuteron D-state probability and quadrupole moment from the same operator
    (A=2 calibration-adjacent, so a diagnostic only)
- Comparators: the strongest available published values within their valid range.
- Commit the fix first, then dev movement, then the prereg, then the validation run, then the
  score.

Done when committed in that order with a verdict, or with a documented stop if the correlation
operator cannot be extracted from M04 without our own choices (list them).
