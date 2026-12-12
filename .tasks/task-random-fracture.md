---
id: task-random-fracture
level: low
status: pending
blocked_by: ["task-random-load", "task-shatter-baseline", "task-shatter-opening", "task-opening-softening"]
---

[Moving-face representation checks](../proto/amtflow/MATERIAL-FACES.md) passed for prescribed geometry only. Loaded refinement, sliding contact, fluid rearrangement and fracture dynamics remain open.

The [softening audit](../proto/amtflow/OPENING-SOFTENING.md) distinguishes discontinuous release from smooth rest-start evolution. The SC-1 thresholds are shear-free controls, not launch targets. Test finite-density load depletion separately from multidimensional focusing; neither zero q nor a 1D speed threshold certifies missing material.

[First dynamic separation](../proto/amtflow/MEET-RESULTS.md) passed temporal checks at fixed mesh but [failed spatial checks](../proto/amtflow/MEET-MESH-RESULTS.md) and [causality](../proto/amtflow/MEET-CAUSAL.md). Mechanism probe only. [Finite expansion energy](../proto/amtflow/SC1-ENERGY.md) does not specify work per new area.

Continue [random loading](../proto/amtflow/RANDOM-LOAD.md) **from rest** on a baseline-passing law. Derive and implement a local transition with finite separation work independent of mesh subdivision. Measure stiffness, loss and stress retention over fast/slow load–hold–unload cycles, distinguishing rate and state De from actual solid-like behavior, yield and new free surfaces. Compare strong/weak disturbances and matched no-break controls. No preselected cut, deleted mass or injected vorticity.

Done with signed traction, independent volume checks, fracture and unloading energy books, convergence and a positive or falsified opening recipe. Only a passing continuation feeds [contact](task-shatter-contact.md). Keep the zero-cost limit diagnostic.
