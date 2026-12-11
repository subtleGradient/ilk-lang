---
id: task-cavity-bim3d
level: low
status: pending
blocked_by: ["task-cavity-rung2"]
---

# Primary in 3D: the boundary-integral hollow tube

A float64 boundary-integral solver for a closed hollow tube in an ideal exterior (720 × 16 nodes), time-reversible, stopping with a receipt at wall contact. Code checks: the ring of rung 2, energy and circulation conserved, forward then backward returns the start, and agreement with the hollow-core slender filament for a thin tube.

Done when the checks pass on tosh and the cost per 100 τ₀ is measured.
