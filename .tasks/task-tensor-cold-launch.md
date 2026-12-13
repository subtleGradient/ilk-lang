---
id: task-tensor-cold-launch
level: low
status: in-progress
blocked_by: ["task-tensor-cold-ball", "task-tensor-cold-slice"]
---

# What would a front leaving full rest have to change?

[Batch rules](task-shatter-accelerator.md#active-tensor-diagnostics) · [Tensor guide](../proto/amtflow/sources/wiki/tensor.md)

[PP §3](../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L213-L218) charges slip directly but weights rotation by a length that [can vanish](../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1271). [§4](../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L225-L246) changes the stress near saturation. [§5](../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L421-L425) conserves total stress. Do not assign the nonlinear coefficient or equate reserve with full rest.

Given spacetime tensor samples, test both the [combined flux](../proto/amtflow/sources/TENSOR-COLD-COMBINED.md) and the constitutive assumptions. Compare against exact algebra and manufactured histories only.

- Orchestrator: integrate [independent bound](../proto/amtflow/sources/TENSOR-COLD-COMBINED-CHECK.md) `d5849ee` and [frozen rotation cases](../proto/amtflow/report/cm-front3/COLD-COMBINED.md) `a3a74a0`, review nonlinear sign conditions and their independent audit.
- Orchestrator: build the [pointwise reader](../proto/amtflow/report/cm-front3/COLD-RESIDUAL.md). Independent control lane derives affine predictions; compare all four lift/completion choices on capped cake lane `cm-cold-residual`. Stop on missing samples or singular systems.
