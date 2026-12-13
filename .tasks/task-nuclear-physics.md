---
id: task-nuclear-physics
level: high
status: pending
blocked_by: ["task-source-reset", "task-nuclear-upstream", "task-nuclear-calibration", "task-nuclear-coverage", "task-nuclear-inference", "task-nuclear-exploration", "task-nuclear-cards", "task-nuclear-calculators"]
---

# Make atomic and nuclear physics problems solvable on available hardware

**Paused.** [Source reconstruction](task-source-reset.md) replaces
the old orders below. Re-read Cavitation lectures 5–8 and Nuclear
Geometry before carrying forward any upstream or calibration decision.

The inquiry is which arrangements are possible, which persist under which
conditions, and how they respond to change. The measured atlas maps evidence;
it does **not** enumerate the possible arrangements. The upstream software
is a starting implementation, not an admissibility criterion. Derive or
implement missing calculations where justified, labeling our extensions
separately from Binyamin's claims.

Use [asymmetric-tensor](../repos/asymmetric-tensor/) as an upstream research
source. Compare its applicable predictions with conventional ones on the same
observables. Record which claims are conditional mathematical results, which
are fitted, and which survive independent measurements.

Start one case at a time. Then decide how far the same contracts can cover
nuclides, energy levels and half-lives, and rank explanations for measurements.
Use a portable baseline on available hardware and measure both gas and time.

Done when the calibration cases can be replayed and compared, and the forward
coverage and inverse inference reports make their tested domains, limits and
unresolved cases explicit. The domain for calling the project “solved” comes
from `task-nuclear-define-solved`.
