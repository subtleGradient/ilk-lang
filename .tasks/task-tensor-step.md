---
id: task-tensor-step
level: low
status: pending
blocked_by: ["task-front3-state"]
---

# What fixes the next tensor sample from rest?

[Tensor guide](../proto/amtflow/sources/wiki/tensor.md) · [Reconstruction checks](../proto/amtflow/report/cm-front3/TENSOR.md).

[PP §5](../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L421-L435) takes the spacetime divergence of stress. It reduces to partial derivatives in the flat weak regime. The signed symmetric mixed component in the shear-free example is cubic at low speed. Losing its linear sensitivity at flat rest is not evidence of a permanently fixed medium.

On manufactured 3D tensor stencils, identify which combinations of time derivatives the divergence constrains. Test independent perturbations near and at flat rest. Trace other required constraints back to the original equations, including compatibility, induction, connection and boundary assumptions. Check the hypotheses in [v6.1 DynamicClebschFields](../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L1194-L1207) before counting conservation as an independently derived evolution equation.

Return a reproducible rank/ambiguity check and a source map for the unresolved directions or a uniquely determined update with falsifiers. No separate fields, prescribed cavity, invented closure or physical runs. Separate a missing local constraint from information available in neighboring tensor samples and their history.
