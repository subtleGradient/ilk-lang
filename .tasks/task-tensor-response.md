---
id: task-tensor-response
level: low
status: in-progress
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
