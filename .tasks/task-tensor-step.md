---
id: task-tensor-step
level: low
status: done
blocked_by: ["task-front3-state"]
---

# What fixes the next tensor sample from rest?

[Tensor guide](../proto/amtflow/sources/wiki/tensor.md) · [Reconstruction checks](../proto/amtflow/report/cm-front3/TENSOR.md).

[PP §5](../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L421-L435) takes the spacetime divergence of stress. It reduces to partial derivatives in the flat weak regime. The signed symmetric mixed component in the shear-free example is cubic at low speed. Losing its linear sensitivity at flat rest is not evidence of a permanently fixed medium.

On manufactured 3D tensor stencils, identify which combinations of time derivatives the divergence constrains. Test independent perturbations near and at flat rest. Trace other required constraints back to the original equations, including compatibility, induction, connection and boundary assumptions. Check the hypotheses in [v6.1 DynamicClebschFields](../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L1194-L1207) before counting conservation as an independently derived evolution equation.

Return a reproducible rank/ambiguity check and a source map for the unresolved directions or a uniquely determined update with falsifiers. No separate fields, prescribed cavity, invented closure or physical runs. Separate a missing local constraint from information available in neighboring tensor samples and their history.

**Frozen algebra and stencil checks.** For a loaded rest-frame sample (q below one, p=0) require rank four for the weak time row, three additional spatial skew derivatives from cyclic closure, and only count separate skew divergence under [§13.1](../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1847-L1873). At exact flat rest test the representation boundary, not an unrestricted tangent. Compare direct indexed and cyclic signs to analytic waves. On periodic grids 16³, 32³, 64³, test for order ≥1.9 on an oblique transverse mode at fixed time, max divergence drift <1e-12, exact undriven rest, time reversal error <1e-12. These are normalized numerical fixtures only. No physical launch or extrapolation to a mixed front.

**Scoped result:** [rank, source distinctions and wave checks](../proto/amtflow/report/cm-front3/STEP.md). This closes the ambiguity test, not intact-law admission. [Next: mixed constraint test](task-tensor-mixed.md).
