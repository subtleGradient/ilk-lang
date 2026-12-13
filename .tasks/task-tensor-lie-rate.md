---
id: task-tensor-lie-rate
level: low
status: done
blocked_by: ["task-tensor-axial-history"]
---

# Recover the signed transverse frame-rate contrast

[Batch rules](task-shatter-accelerator.md#active-tensor-diagnostics) · [Tensor guide](../proto/amtflow/sources/wiki/tensor.md)

[PP §7](../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L846-L868) transports the full tensor with a directional term and two slot terms. Only uniform translation automatically removes both slot terms. Given full neighboring samples, use the [projector](../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L164-L177) to derive the frame and test `X=(1,W)` as a coordinate generator. Compare its symmetric spatial gradient to the [normalized Lie rate](../proto/amtflow/sources/TENSOR-LIE-RATE.md). No assumption of material transport, zero Lie derivative or physical launch.

- `cm-lie-rate` (cake): exact ordered contractions, including nonconstant skew, oblique axes, reversal, loaded rest and negative controls.
- `cm-lie-history` (tosh): reuse the full-record reader. Check signed normal differences, finite-difference product error and refinement. Close on the reviewed comparison with observed limitations, keeping material identification open.

**Reviewed.** [Exact ordered check](../proto/amtflow/report/cm-front3/LIE-RATE.md) `febbe99` matched all 136 cases; losing the slots or subtracting the background missed all 80 nonzero targets. [History comparison](../proto/amtflow/report/cm-front3/LIE-HISTORY.md) `d3074d5` showed second-order convergence rather than equality at finite spacing. Review extended the reader to an explicitly specified plane at loaded rest; the flat sample remains unresolved. The frame gradient is already in the operator. Agreement cannot select the material motion.
