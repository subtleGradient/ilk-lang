---
id: task-tensor-cold-slice
level: low
status: done
blocked_by: ["task-tensor-mixed", "task-tensor-frame-load"]
---

# What can enter a fully flat initial patch with torsion?

[Batch rules](task-shatter-accelerator.md#active-tensor-diagnostics) · [Tensor guide](../proto/amtflow/sources/wiki/tensor.md)

[PP §12](../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1774-L1798) takes torsion from a covariant skew gradient. [The weak wave argument](../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1848-L1859) uses cyclic closure. Treating it as exact across a mixed front is conditional. At [the centerline](../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1267-L1271) full reserve need not imply zero skew.

Given full tensor histories and derivatives, derive the [torsion contributions](../proto/amtflow/sources/TENSOR-COLD-TORSION.md) `4ece9fa` and compare the [initial-slice bound](../proto/amtflow/sources/TENSOR-COLD-SLICE.md) with the noncyclic control. No physical launch or inferred material velocity.

- [Independent cone proof](../proto/amtflow/sources/TENSOR-COLD-SLICE-CHECK.md) `7199fbc`: the gradient test needs the full base row. A null front bounds the subsystem result but violates the slip charge. The main proof uses the symmetric trace instead of bounded rapidity.
- [Ordered check](../proto/amtflow/report/cm-front3/COLD-FLUX.md) `72a4606` on cake: 144 jets, including 72 nonclosed cases. The first opposite-ray prediction was 1 versus 3; corrected the missing squared term and retained the failure. Null squares can vanish.
- Next: [test open flat neighborhoods and the stress branch](task-tensor-cold-launch.md).
