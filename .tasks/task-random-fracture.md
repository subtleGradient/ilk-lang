---
id: task-random-fracture
level: low
status: pending
blocked_by: ["task-random-load"]
---

[Moving-face representation checks](../proto/amtflow/MATERIAL-FACES.md) passed for prescribed geometry only. Loaded refinement, sliding contact, fluid rearrangement and fracture dynamics remain open.

Continue [random loading](../proto/amtflow/RANDOM-LOAD.md) **from rest**, not from imported threshold snapshots. Require stable undisturbed matter, causal propagation, finite-strain stress and local energy accounting for elastic storage, fracture and unloading. Check actual stiffness and loss before separation. Compare fast/slow and strong/weak disturbances plus matched no-break law. No preselected cut, pressure clipping, deleted mass or injected vorticity. Preserve moving faces and momentum through any closure. Only after this works test fresh seeds for independently tracked enclosed vacuum, new circulation, survival and box-independent recovery.
