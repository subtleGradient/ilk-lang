---
id: task-source-fronts
level: low
status: in-progress
blocked_by: ["task-source-cavitation"]
---

# Trace one incoming front from rest to first slip

Start with [onset](../proto/amtflow/sources/wiki/onset.md). In [CM 141–188](../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L141-L188) elastic displacement gives strain; the later couple describes velocities on opposite sides of a slip plane. Which data produce those velocities?

Fill the [intact and overlap rows](../proto/amtflow/ACCELERATOR.md) with a term-by-term source record for rest, driven propagation, first contact and free evolution. For each field name its units, frame, initial data, derivative, constraint, forcing and source range. Follow both curl derivatives and all transport terms back to the incoming state. Check the [v6.1 momentum hypotheses](../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L1609-L1627) against the preprint.

Done with a trace another reader can follow without choosing a new stress law. For uncertain links exhaust and log the source family and clarifications, name the first undecided input and carry it as a blocker on [law admission](task-shatter-law.md). Source work only.
