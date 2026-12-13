---
id: task-tensor-overlap
level: low
status: done
blocked_by: ["task-tensor-symbol", "task-tensor-response"]
---

# Which constraint fails first at overlap?

[Tensor guide](../proto/amtflow/sources/wiki/tensor.md) · [Batch rules](task-shatter-accelerator.md#active-tensor-diagnostics)

The [source-free wave equation](../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L819-L843) gives a common propagation speed under a stress premise. The [pressure partition and projector](../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L145-L203) constrain entries at each event. Test their intersection using only tensor samples and derivatives. An independent synthetic check may falsify a proposed continuation; it cannot install a response, certify the initial state or establish yield.

- `cm-free-overlap` (tosh): apply the [frozen 16-site shift](../proto/amtflow/sources/TENSOR-FREE-DIAGONALS.md) to two supplied slices. Verify constraints separately and stop at first failed margin. `free-moving`: check the same restrictions for a varying frame, keeping the [total divergence](../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L996-L1001) distinct from separate skew conservation.
- `curvature-quadratic` and `cm-curvature` (cake): compare analytic and exact indexed jets for the [conditional curvature bridge](../proto/amtflow/sources/TENSOR-CURVATURE-BRIDGE.md). Include both derivatives and products from [PP §12](../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1774-L1825). Test whether the correction can pay the [required second variation](../proto/amtflow/sources/TENSOR-SECOND-VARIATION.md).
- `covariant-jet`: repeat the [compression rate checks](../proto/amtflow/sources/TENSOR-CONTINUITY.md) including the connection and [two stress branches](../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L226-L246). Identify the first differing order and exceptional coefficients without fitting them.

Record each test and its assumptions in [sources](../proto/amtflow/sources/) or [reports](../proto/amtflow/report/cm-front3/). Close on independently checked outcomes and a concrete next discriminator, not on a presumed physical answer.

## Reviewed controls

- [Exact shift](../proto/amtflow/report/cm-front3/FREE-OVERLAP.md) `8fc71fc`: all 96 tensors matched, both divergences and closure vanished on 80 cells, yet the normalized margin was −1 at step 4, site 8. No continuation. [One moving plane](../proto/amtflow/sources/TENSOR-FREE-MOVING.md) `71aadc7` permits changing compliance with unrestricted compensating skew, but not with separate skew conservation.
- [Covariant compression](../proto/amtflow/sources/TENSOR-COVARIANT-JET.md) `fc9fb39`: Levi-Civita does not remove the leading discrepancy on the shear-free spacetime jet. The stress extension is a sensitivity test.
- [Single null profile](../proto/amtflow/sources/TENSOR-CURVATURE-QUADRATIC.md) `e4cb6d3` and [exact jets](../proto/amtflow/report/cm-front3/CURVATURE-JET.md) `b8cea14`: under the metric completion, all 256 purely skew quadratic curvature entries vanish for the tested null jet.
- [Crossing calculation](../proto/amtflow/sources/TENSOR-CURVATURE-CROSS.md) `1d76971` and [independent basis](../proto/amtflow/report/cm-front3/CURVATURE-JET.md#independent-counterpropagating-basis) `b5349de` agree. Of 36 mixed pairs, eight produce curvature and two survive contraction. Nonorthogonal slopes leave a directional term no scalar deficit or second skew can cancel under this continuation. A vanishing contraction can hide curvature for orthogonal polarizations.

Next discriminator: [split the frame and load rates](task-tensor-transport.md) on the same initial compression jet. The crossing obstruction tests a choice of nonlinear contraction, not a general impossibility of overlap.
