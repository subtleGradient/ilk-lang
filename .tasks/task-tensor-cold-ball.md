---
id: task-tensor-cold-ball
level: low
status: done
blocked_by: ["task-tensor-weak-patch", "task-tensor-axial-history"]
---

# Test departure from unloaded rest in an unforced spacetime domain

[Batch rules](task-shatter-accelerator.md#active-tensor-diagnostics) · [Tensor guide](../proto/amtflow/sources/wiki/tensor.md)

[PP §5](../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L421-L449) conserves total stress and illustrates the boost on a shear-free branch. The [linear deviation](../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L225-L235) has positive rest diagonals under load. Given neighboring tensors derive directional coefficients and compact divergence moments. Compare only with algebraic controls. Do not infer a continuous solution from discrete zeros.

- [Frame recovery](../proto/amtflow/sources/TENSOR-COLD-FRAME.md) `8a48be8` and [exact check](../proto/amtflow/report/cm-front3/COLD-JET.md) `1bdcf99`: the tied branch recovers a signed derivative from cubic momentum. All 81 rational jets and 324 columns passed on tosh. Zero divergence at a point does not imply its derivative vanishes.
- [Symmetric proof](../proto/amtflow/sources/TENSOR-COLD-STRESS.md) `79b8ae9` and [independent radial check](../proto/amtflow/sources/TENSOR-COLD-BALL-CHECK.md) `7d7f147`: test [total stress on balls](../proto/amtflow/sources/TENSOR-COLD-BALL.md). Preserve the smooth example with unbounded boost.
- [Ball diagnostic](../proto/amtflow/report/cm-front3/COLD-BALL.md), `97f2787` then `e2231fe`, tosh: retain both integrals, skew cancellation and signed mixed contributions. Review with a separate direct contraction and close with errors recorded.

**Reviewed.** The [independent CLI check](../proto/amtflow/report/cm-front3/COLD-BALL.md#independent-command-line-comparison) matched rational sums within `1.631e−16` absolute. The constant boost residual changed sign and grew at the last refinement; both separate sums improved. Exact partial or Levi-Civita conservation with bounded boosts and inverse reserve propagates `q=1` from an open spacetime region, not from arbitrary isolated grid zeros. [Torsion and the initial slice](task-tensor-cold-slice.md) need different tests.
