---
id: task-nuclear-gap-loop-correlated-states
level: low
status: done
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

## Evidence

- **Documented stop:** [source audit and missing choices](../nuclear/theory/results/corr-states-audit.md) and [gap-loop verdict](../nuclear/gap-loop/lap-corr-states.md) committed in `01e542c` (claim `adca783`). M04 fixes radial channel solutions, not a unique action on a projected many-body ket. No fix, observable calculation, validation exposure, or lockbox opening.
- `sha256sum 'repos/asymmetric-tensor/Nuclear Geometry/trefoil_04_part2_quantum_gcm_z3_to_z7.py'` on gold matched the existing exporter's SHA-256. The audit follows lines 291–469 from radial amplitudes to energy coefficients, and lines 1043–1352 into the Slater energy and norm kernels.
- Import/pin check on `tosh` using `tools/ilk-remote --no-merge tosh --lane corr-states --rm --`, `OPENBLAS_NUM_THREADS=1`, `PYTHONPATH=nuclear/theory/machines`, and `ilk-python -B`: imported `a3_moments`, `c14_gt`, `c14_gt_states`, `gt_matrix`, `gt_matrix_locv`, `he4_ff`, `trinucleon_ff`, and `trinucleon_ff_locv`; asserted the synced M04 digest equaled `trinucleon_ff_locv.SHA_M04`. Pin `03af72a68c705d12448070b69044686253d787eb`; 0.136 s wall and 32,732 KiB peak RSS for imports and digest. Lane removed. The state exports and operators were not modified.
