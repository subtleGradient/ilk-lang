---
id: task-cavity-field
level: low
status: pending
blocked_by: ["task-cavity-rung0b"]
---

# Cross-check: a compliance field in the M3e solver

A new level beside `M3e`, outside the frozen campaign: the medium loses shear rigidity where α_s → 0, by the law rung 0b fixed. No interface, no code shared with the sharp-wall solvers. Check it against rung 0b in a 2D slice and against rung 2's ring.

Done when it reproduces both within the frozen tolerance, or the disagreement is explained, and its cost at 256³ is measured on tosh and cake.
