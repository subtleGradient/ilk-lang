---
id: task-tensor-cold-launch
level: low
status: done
blocked_by: ["task-tensor-cold-ball", "task-tensor-cold-slice"]
---

# What would a front leaving full rest have to change?

[Batch rules](task-shatter-accelerator.md#active-tensor-diagnostics) · [Tensor guide](../proto/amtflow/sources/wiki/tensor.md)

[PP §3](../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L213-L218) charges slip directly but weights rotation by a length that [can vanish](../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1271). [§4](../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L225-L246) changes the stress near saturation. [§5](../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L421-L425) conserves total stress. Do not assign the nonlinear coefficient or equate reserve with full rest.

Given spacetime tensor samples, test both the [combined flux](../proto/amtflow/sources/TENSOR-COLD-COMBINED.md) and the constitutive assumptions. Compare against exact algebra and manufactured histories only.

- [Independent bound](../proto/amtflow/sources/TENSOR-COLD-COMBINED-CHECK.md) `d5849ee` and [rotation cases](../proto/amtflow/report/cm-front3/COLD-COMBINED.md) `a3a74a0` → `e098925`: 64 positive minors and eight negative controls on tosh. The fixed weight failed on the growing-boost sequence at `r=64`, as predicted.
- [Raw nonlinear stress](../proto/amtflow/sources/TENSOR-COLD-HYPER-CHECK.md) `9a0e641` can lose positivity at full reserve. The [adjusted test](../proto/amtflow/sources/TENSOR-COLD-HYPER.md) recovers the open-region bound for fixed `|2C₁/Pc|<1/4` under the additional affine, cyclic, slip and boost assumptions. No branch activation inferred.
- [Pointwise reader and reproduction](../proto/amtflow/report/cm-front3/COLD-RESIDUAL.md) `bcc6b7f` freeze, [independent controls](../proto/amtflow/report/cm-front3/COLD-RESIDUAL-CONTROLS.md) `434abe1`: seven groups passed on cake after preserving and correcting the slip prediction. All four affine regressions passed on tosh. Both lanes removed.

**Next engineering check:** on a proposed single-source history, mark the externally driven domain independently, then compare the [signed imbalance](../proto/amtflow/sources/TENSOR-COLD-HYPER.md#what-must-a-measured-imbalance-explain) on nested shells that exclude the drive. Establish the applicable cyclic, frame and branch hypotheses from the [drive reading](../proto/amtflow/sources/TRANSLATE-DRIVE.md) and originals before interpreting the result. A residual cannot be installed as its own cause. The [physical replay](task-shatter-fronts.md) remains gated.
