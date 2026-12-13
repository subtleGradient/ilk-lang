---
id: task-tensor-axial-history
level: low
status: done
blocked_by: ["task-tensor-axial"]
---

# Can neighboring samples distinguish deformation rate from changing packing?

[Batch rules](task-shatter-accelerator.md#active-tensor-diagnostics) · [Onset](../proto/amtflow/sources/wiki/onset.md)

[CM's spin example](../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L404-L408) splits the velocity gradient into strain rate and rotation. [Lecture 1](../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L169-L188) starts from signed strain and then considers sliding velocities. Do not transfer either the motion or a time integral between examples by notation alone.

Given [full common-frame recordings](../proto/amtflow/report/cm-front3/TENSOR.md), recover the [projector axis](../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L164-L177) where identifiable. Compare its symmetric spatial gradient and curl with local and advective rates of [packing](../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L713-L718). Keep the assignment of material velocity conditional. No second state or physical launch.

- `axial-rate`: derive a directional comparison independent of unknown first time derivatives on the drift fixture. Distinguish the clock, frame and any reference configuration.
- `cm-axial-history` (tosh): offline reader on a centered stencil. Check predicted signs, changing load, curl cancellation or rotation, and rejection of unidentified axes and unsupported samples. Close on reviewed results including failures.

**Reviewed.** [Directional proof](../proto/amtflow/sources/TENSOR-AXIAL-RATE.md) `0a3702a`: the transverse normal difference eliminates every unknown time derivative at the drift event. Both packing rates then give zero; the symmetric frame gradient gives `p`. [Reader and checks](../proto/amtflow/report/cm-front3/AXIAL-HISTORY.md) `daf7674` passed five fixtures and 19 rejections on tosh. An independent CLI comparison also passed on a noncubic grid. These are frame measurements only. Next: [test the spatial connection correspondence](task-tensor-connection-shear.md).
