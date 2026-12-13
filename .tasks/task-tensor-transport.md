---
id: task-tensor-transport
level: low
status: in-progress
blocked_by: ["task-tensor-overlap"]
---

# Which velocity transports the density during compression?

[Tensor guide](../proto/amtflow/sources/wiki/tensor.md) · [Batch rules](task-shatter-accelerator.md#active-tensor-diagnostics)

In [PP §§2–3](../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L145-L177) kinematics consume the reserve and a timelike axis sets the comoving frame. The [shear-free expansion](../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L421-L435) uses the boost to get momentum. The [product-rule cancellation](../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L466-L478) additionally assumes envelope continuity. Agreement of speeds on one slice need not give agreement of their derivatives.

- `transport`: trace which velocity and derivative identifications the original sources support during a transient. Check other editions, Lean premises and clarifications. Record the scope of the search and unresolved cases.
- `rate-split`: given the [compression tensor and spatial derivatives](../proto/amtflow/sources/TENSOR-FIRST-SLIP.md#minimal-discriminating-control-a-transverse-drift-through-compression), derive the independent rates of q and the boost from both ordered stress rows. Compare flat and covariant rows; identify rank loss and distinguish a zero skew value from zero skew growth.
- `cm-rate-jet` (cake): independently assemble the [linear stress](../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L226-L235) and [Levi-Civita connection](../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1774-L1798) on a skew-free first jet. Freeze exact signed fixtures before comparison with the derivation. Include zero drift and zero compression.

Compare the derived rates with shear-free tangency and the envelope equation separately. Close on agreement or a located discrepancy with a reproducible check. No independent velocity state, chosen slip source or physical launch.
