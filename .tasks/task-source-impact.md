---
id: task-source-impact
level: low
status: done
blocked_by: ["task-source-cavitation"]
---

# Trace which scales belong to an existing projectile

**Source trace complete.** [Transport scales](../proto/amtflow/sources/IMPACT-TRANSPORT.md) and [impact and yield](../proto/amtflow/sources/IMPACT-YIELD.md) classify the inputs and record unresolved transfers. The [encounter](task-shatter-impact.md) still needs a supported impact clock, rupture and continuation for its domain.

Begin with [the accelerator reading](../proto/amtflow/sources/wiki/accelerator.md). [CM 1027–1064](../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L1027-L1064) normalizes viscosity on a resting vortex before considering an impact. [Condensed 2621–2635](../repos/asymmetric-tensor/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L2621-L2635) places the compliance factor in inertia.

Extend the [impact row](../proto/amtflow/ACCELERATOR.md) with a source table for intact medium, stationary skin, translating defect and impact. Trace density, mass, length, shear and bulk viscosity, relaxation time, frequency, yield and post-yield transport. Compare [the defect projection](../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L516-L575) and [dynamic probe](../repos/asymmetric-tensor/Nuclear%20Geometry/Nuclear%20Geometry.tex#L318). Mark universal, conditioned, measured from the state or unresolved. Identify where the source permits transfer across regimes.

Done with cited premises, search record for unresolved transitions and a list of forbidden circular inputs for [reconciliation](task-source-reconcile.md). No runs or parameter selection.
