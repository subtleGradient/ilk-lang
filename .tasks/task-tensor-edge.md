---
id: task-tensor-edge
level: low
status: done
blocked_by: ["task-tensor-mixed"]
---

# Check compatibility between nodes without adding state

**Assignments:** `cm-edge` on cake → `amt_inc_edge.py` and `amt_inc_edge_check.py` in [shatter](../proto/amtflow/shatter/); independent algebra → `TENSOR-EDGE.md` in [sources](../proto/amtflow/sources/). Orchestrator verifies both against the volume fixture.

**Volume controls frozen before integration:** for lower `i0` differences only, test the original alternating fixture and a random interior sign mask on 5³, 6³ and 5×6×7 with fixed faces. Invert the measured spatial block and compare the along-edge row with the adjacent tensor difference divided by `2 h₀ hᵢ` at each supported edge, max absolute error ≤1e-18. Require detection on every axis, zero for constant input. Report any outer edges not covered rather than extrapolating a uniqueness result.

**Passed on tosh and cake.** [Results and reproduction](../proto/amtflow/report/cm-front3/STEP.md#edge-check). All free nodes connect to fixed faces; this establishes detection only for the restricted column differences. [Next: distinguish a compatible wave from a compatible full tensor](task-tensor-wave-load.md).

[PP 371–380](../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L371-L380) contracts second derivatives at one spacetime location. A single nonzero mixed derivative need not imply nonzero incompatibility: other terms can cancel it. Given a tensor history only, reconstruct **all** contributions at common edge midpoints, including different derivative orientations, before combining them. Compare against exact polynomial controls and the [alternating-grid counterexample](../proto/amtflow/report/cm-front3/STEP.md#compatibility-and-grid-parity) with fixed outer samples. Test even and odd grids, convergence on smooth compatible data and sensitivity to boundary support. Preserve the centered check. No smoothing, artificial damping, new fields or physical run.
