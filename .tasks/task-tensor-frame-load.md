---
id: task-tensor-frame-load
level: low
status: done
blocked_by: ["task-front3-state", "task-tensor-wave-load"]
---

# What load can a full sample resolve in its own frame?

[Tensor guide](../proto/amtflow/sources/wiki/tensor.md) · [Batch rules](task-shatter-accelerator.md#active-tensor-diagnostics)

[PP §§2–3](../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L145-L203) ties the reciprocal diagonals to comoving reserve and mixed skew to slip. In the [moving shear-free example](../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L421-L435), symmetric mixed entries carry signed momentum. Dropping them before recovering the frame can erase information.

- `cm-frame-load` (cake) → `amt_frame_load.py` in [shatter](../proto/amtflow/shatter/): derive identifiable frame, reserve and slip cost from full common-frame samples. Check boosted round trips, opposite motions, flat degeneracy and invalid matrices. Keep generating frames solely for comparison.
- `cm-frame-precision` (tosh) → `FRAME-PRECISION.md` in [cm-front3](../proto/amtflow/report/cm-front3/): independently compare near-rest samples against higher precision or exact references; record loss of distinguishability and consequences for recovered loads.

Separate mathematical ambiguity from rounding. Report unresolved cases without frame defaults, floors or assigned rotation cost.

## Reviewed evidence

[Common-frame precision audit](../proto/amtflow/report/cm-front3/FRAME-PRECISION.md) and [Decimal control](../proto/amtflow/shatter/amt_frame_precision.py) `28f6261`.

## Follow-up: signed margin

The [pressure reader](../proto/amtflow/shatter/amt_frame_load.py) `b93b2a6` passed its original four checks on cake. The [alternate chart](../proto/amtflow/report/cm-front3/FRAME-CHART.md) `1cc3113` resolved the frame and its timelike margin on 83 synthetic inputs on tosh. But [boosted charge controls](../proto/amtflow/report/cm-front3/FRAME-CHARGE.md) `f91b8d4` then found **both directions of sign error** on the original reader. Replacing the timelike margin alone did not fix the projected numerator.

`cm-frame-load` (cake): recompute from the represented tensor coordinates. Require the correct sign and the frozen tolerance for all four adversarial cases, including the near cancellation. Recheck the original fixtures and [free overlap](../proto/amtflow/report/cm-front3/FREE-OVERLAP.md); retain the original failure.

**Verified `ac57791`.** The [corrected reader](../proto/amtflow/shatter/amt_frame_load.py) evaluates the charge and margin separately using exact rational coefficients and bounded square roots. [Cake receipt](../proto/amtflow/report/cm-front3/FRAME-CHARGE.md#corrected-cake-cpu-receipt--2026-12-13): eight checks and four adversarial signs passed. The overlap still stops at step 4, site 8. This reference operates on the represented q chart; a flat symmetric sector still supplies no unique time axis.
