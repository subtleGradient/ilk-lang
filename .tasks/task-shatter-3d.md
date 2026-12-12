---
id: task-shatter-3d
level: low
status: pending
blocked_by: ["task-shatter-axi", "task-shatter-collide-axi"]
---

# The 3D compressible solver

The axisymmetric scheme in 3D on the GPU, with amtstream output and void-surface instruments. Checks: the ring of S2 reproduced in 3D; the floor at two grids; memory and time at 256³ and 384³ on tosh.

Done when the checks pass and the costs are measured.
