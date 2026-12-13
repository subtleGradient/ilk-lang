---
id: task-tensor-edge
level: low
status: in-progress
blocked_by: ["task-tensor-mixed"]
---

# Check compatibility between nodes without adding state

**Assignments:** `cm-edge` on cake → `amt_inc_edge.py` and `amt_inc_edge_check.py` in [shatter](../proto/amtflow/shatter/); independent algebra → `TENSOR-EDGE.md` in [sources](../proto/amtflow/sources/). Orchestrator verifies both against the volume fixture.

[PP 371–380](../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L371-L380) contracts second derivatives at one spacetime location. A single nonzero mixed derivative need not imply nonzero incompatibility: other terms can cancel it. Given a tensor history only, reconstruct **all** contributions at common edge midpoints, including different derivative orientations, before combining them. Compare against exact polynomial controls and the [alternating-grid counterexample](../proto/amtflow/report/cm-front3/STEP.md#compatibility-and-grid-parity) with fixed outer samples. Test even and odd grids, convergence on smooth compatible data and sensitivity to boundary support. Preserve the centered check. No smoothing, artificial damping, new fields or physical run.
