---
id: task-tensor-response
level: low
status: done
blocked_by: ["task-tensor-wave-load"]
---

# Which response follows from a weak tensor history?

[Tensor guide](../proto/amtflow/sources/wiki/tensor.md) · [Batch rules](task-shatter-accelerator.md#active-tensor-diagnostics)

The [pressure partition and comoving matrix](../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L145-L203) charge squared speeds but encode rotation as a scaled two-form. [Weak transverse closure](../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1847-L1873) gives propagation under restricted premises. Neither a rotation speed nor the next symmetric sample should be supplied to complete that calculation.

Given only manufactured tensor samples near unloaded rest and their supported spacetime differences, return separate derivations in [sources](../proto/amtflow/sources/):

- `first-slip` → `TENSOR-FIRST-SLIP.md`: identify what fixes the first slip departure; compare exact rest with a perturbed stencil.
- `rotation-bound` → `TENSOR-ROTATION-BOUND.md`: test whether fixed spatial skew bounds rotational cost; give a proof or an explicit ambiguity check.
- `mixed-order` → `TENSOR-MIXED-ORDER.md`: inventory terms at first mixed order, checking [conservation and the shear-free limit](../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L421-L435) separately.
- `second-variation` → `TENSOR-SECOND-VARIATION.md`: derive second-order restrictions and test them against a direct expansion of an admissible sample family.
- `operator-bridge` → `TENSOR-OPERATOR-BRIDGE.md`: compare [linearized incompatibility](../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L371-L380) with the transverse equations on common modes; prove any implication with hypotheses or exhibit its limit.
- `cm-affine` (tosh) → `TENSOR-AFFINE-DOMAIN.md` plus `amt_affine.py` and `amt_affine_check.py` in [shatter](../proto/amtflow/shatter/). [PP §12](../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1770-L1798) requires invertible symmetric strain for Levi-Civita and identifies contortion with half torsion only under the stated antisymmetry. From tensor samples and their first differences, test the implicit connection: the covariant gradient defining torsion itself uses the connection. State the raising convention, compare independent equation residuals and the flat limit, and flag singular or nonunique recovery.

Each note must distinguish necessary conditions from a unique response and identify any missing information without adding state.

## Reviewed evidence

[Operator bridge](../proto/amtflow/sources/TENSOR-OPERATOR-BRIDGE.md) `ce1337e` · [first slip](../proto/amtflow/sources/TENSOR-FIRST-SLIP.md) `62cc058` · [rotation bound](../proto/amtflow/sources/TENSOR-ROTATION-BOUND.md) `f82502d` · [mixed order](../proto/amtflow/sources/TENSOR-MIXED-ORDER.md) `e32245d` · [second variation](../proto/amtflow/sources/TENSOR-SECOND-VARIATION.md) `eb4d729` · [conditional affine domain](../proto/amtflow/sources/TENSOR-AFFINE-DOMAIN.md) `146aed0`.

## Additional assignments beyond frozen acceptance

`cm-quad` (tosh) → `amt_mixed_quadratic_check.py` in [shatter](../proto/amtflow/shatter/): independently expand indexed quadratic terms and compare signs, traces and residuals with the mixed-order derivation.

Additional notes in [sources](../proto/amtflow/sources/), using the same tensor-only fixtures:

- `mixed-slab` → `TENSOR-MIXED-SLAB.md`: derive the mixed constraints across a finite spacetime slab, stating face data.
- `mixed-slab-check` → `TENSOR-MIXED-SLAB-CHECK.md`: independently check boundary contributions and cancellations on a common fixture.
- `continuity` → `TENSOR-CONTINUITY.md`: separate assumed continuity from consequences of conservation; test the rest limit.
- `jet-admission` → `TENSOR-JET-ADMISSION.md`: check whether candidate local derivatives arise from admissible tensor families, including the flat endpoint.
- `curvature-bridge` → `TENSOR-CURVATURE-BRIDGE.md`: compare the [conditional affine construction](../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1774-L1798) after linearization with the [ordered double dual](../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L371-L380) on the same perturbation.
- `spatial-inc` → `TENSOR-SPATIAL-INC.md`: test which parts of the spacetime contraction agree with [spatial compatibility of symmetric strain](../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L715-L726); track the half factor and time derivatives.
- `free-diagonals` → `TENSOR-FREE-DIAGONALS.md`: test reciprocal diagonals against the [source-free full wave equation](../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L819-L843). Check its stress premise separately from [weak transverse closure](../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1847-L1873).

## Disposition

The [symbol](task-tensor-symbol.md) shows closure annihilates the skew double dual, while [spatial compatibility](../proto/amtflow/sources/TENSOR-SPATIAL-INC.md) `251b409` is a different condition. [First spatial data](../proto/amtflow/sources/TENSOR-JET-ADMISSION.md) `b2a4fe3` can be prolonged without fixing a rate. [Envelope continuity](../proto/amtflow/sources/TENSOR-CONTINUITY.md) `1c69372` does not follow from temporal stress balance on this jet.

On tosh, the [affine checks](../proto/amtflow/shatter/amt_affine_check.py) `b498f5d` passed all three methods: four lift/closure choices, oblique errors within `1e−14`, independent residuals within `1e−13` and singular rejection. This does not choose between the [curvature completions](../proto/amtflow/sources/TENSOR-CURVATURE-BRIDGE.md) `ec493dc`. [Eight exact mixed checks](../proto/amtflow/report/cm-front3/QUADRATIC.md) `8e07f74` confirmed the corrected crossing coefficient and retained the original factor-of-two miss.

The [finite slab](../proto/amtflow/sources/TENSOR-MIXED-SLAB.md) `0dbe9c0` and [independent audit](../proto/amtflow/sources/TENSOR-MIXED-SLAB-CHECK.md) `7f91805` distinguish endpoint existence from stable forward prediction. [Free propagation](../proto/amtflow/sources/TENSOR-FREE-DIAGONALS.md) `635635b` alone need not preserve the slip inequality. This completes the requested necessary tests. Continue with [overlap and nonlinear corrections](task-tensor-overlap.md).
