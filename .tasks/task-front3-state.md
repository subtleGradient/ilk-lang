---
id: task-front3-state
level: low
status: done
blocked_by: ["task-front3-backend"]
---

# Recover observables from tensor samples alone

[PP 158–209](../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L158-L209) builds a symmetric sector from a normalized timelike direction and reciprocal rest diagonals, plus six skew components. In a common coordinate frame the symmetric mixed entries can carry a sign lost by keeping just the local rest matrix. Recover them from the tensor, never from a separately evolved velocity.

**Tom's correction:** tensor samples are the only medium state. Cancel the proposed displacement/velocity checkpoints before running. The linear box is a control, not the AST state. No independent wall state.

**Frozen algebra controls.** On both hosts, reconstruct the full lower tensor from ten tensor coordinates with no frame sidecar. Test Minkowski rest, opposite directions, independent Lorentz-transformed samples including skew, and the [shear-free momentum example](../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L421-L435). Require max absolute error ≤1e-13 for the stated fixtures, exact rest, 80 bytes/sample, reject nonfinite or unrepresentable samples, and never invent a direction at flat rest. No fitted constants or physical evolution claims.

[Passed](../proto/amtflow/report/cm-front3/TENSOR.md) on tosh and cake. [Next task](task-tensor-step.md).

**Recording extension, frozen before test.** Fixed cubic spacing and uniform time samples. Require exact float64 tensor coordinates on disk, byte-identical patch and full-grid reads, and identical derived pressure and weak divergence for an interior patch with its stencil halo. Reject invalid samples, incomplete files, bad spacings and extra bytes. No derived history or per-cell metadata.

[Recording test passed](../proto/amtflow/report/cm-front3/TENSOR.md#recording-contract) on both hosts.
