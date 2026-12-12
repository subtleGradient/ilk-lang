---
id: task-shatter-3d
level: low
status: pending
blocked_by: ["task-shatter-crosscheck", "task-shatter-record", "task-amtflow-no-fudge", "task-shatter-strict", "task-shatter-admission"]
---

# The 3D compressible solver

Integrate the validated law, loading, topology changes, contact and sampling in an unattended full-volume runner. ILK reference first, then benchmark available CPU/GPU/NPU paths on tosh and cake under memory and host locks. Check strict arithmetic, invalid-state diagnostics and restart parity at each physical transition. Measure cost and convergence before scaling.

Done with build identities, scaling table, replayable end-to-end control and perturbation, reference parity and unsupported paths explicitly gated. No requirement to find a 2D species first.
