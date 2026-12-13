---
id: task-tensor-overlap
level: low
status: in-progress
blocked_by: ["task-tensor-symbol", "task-tensor-response"]
---

# Which constraint fails first at overlap?

[Tensor guide](../proto/amtflow/sources/wiki/tensor.md) · [Batch rules](task-shatter-accelerator.md#active-tensor-diagnostics)

The [source-free wave equation](../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L819-L843) gives a common propagation speed under a stress premise. The [pressure partition and projector](../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L145-L203) constrain entries at each event. Test their intersection using only tensor samples and derivatives. An independent synthetic check may falsify a proposed continuation; it cannot install a response, certify the initial state or establish yield.

- `cm-free-overlap` (tosh): apply the [frozen 16-site shift](../proto/amtflow/sources/TENSOR-FREE-DIAGONALS.md) to two supplied slices. Verify constraints separately and stop at first failed margin. `free-moving`: check the same restrictions for a varying frame, keeping the [total divergence](../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L996-L1001) distinct from separate skew conservation.
- `curvature-quadratic` and `cm-curvature` (cake): compare analytic and exact indexed jets for the [conditional curvature bridge](../proto/amtflow/sources/TENSOR-CURVATURE-BRIDGE.md). Include both derivatives and products from [PP §12](../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1774-L1825). Test whether the correction can pay the [required second variation](../proto/amtflow/sources/TENSOR-SECOND-VARIATION.md).
- `covariant-jet`: repeat the [compression rate checks](../proto/amtflow/sources/TENSOR-CONTINUITY.md) including the connection and [two stress branches](../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L226-L246). Identify the first differing order and exceptional coefficients without fitting them.

Record each test and its assumptions in [sources](../proto/amtflow/sources/) or [reports](../proto/amtflow/report/cm-front3/). Close on independently checked outcomes and a concrete next discriminator, not on a presumed physical answer.
