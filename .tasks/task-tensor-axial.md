---
id: task-tensor-axial
level: low
status: in-progress
blocked_by: ["task-tensor-transport"]
---

# Is the signed axial strain a pointwise tensor reading?

[Batch rules](task-shatter-accelerator.md#active-tensor-diagnostics) · [Onset](../proto/amtflow/sources/wiki/onset.md)

[CM 169–188](../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L169-L188) resolves tangential stress from shortening with lateral expansion before considering oppositely sliding layers. [PP 713–726](../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L713-L726) instead extracts volumetric packing. Given ordered samples satisfying the [ledger and projector](../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L145-L177), derive directional signs and principal differences in specified frames. Reserve CM's signed pattern for comparison, never as input. No physical run.

- `c21a48d` [source reading](../proto/amtflow/sources/TENSOR-AXIAL-READING.md): distinguish strain, stress, displacement and rate.
- `cm-axial` (cake): independent exact controls at rest, with boosts, skew, reflections and invalid domains. Test whether matching resolved shear suffices to identify signed strain. Close on comparison and name the next tensor-history question.
