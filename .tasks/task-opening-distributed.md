---
id: task-opening-distributed
level: low
status: done
blocked_by: []
---

# Test a distributed release at smooth first contact

On paper, test a specific-volume split with complementary pressure and empty
length against the [single-cut obstruction](../proto/amtflow/OPENING-OBSTRUCTION.md)
and the [strict audit](../proto/amtflow/SHATTER-STRICT.md). Check uniform and
isolated onset, moving-edge conservation, admissibility and what geometry
the state can actually represent.

Done when [the calculation](../proto/amtflow/OPENING-DISTRIBUTED.md) identifies
the equivalent constitutive branch, explicit failure tests and missing inputs.
No solver changes or simulations.

## Evidence

2026-12-12 · [Moving match and falsifiers](../proto/amtflow/OPENING-DISTRIBUTED.md).
The continuous match conserves momentum and energy at early times; a slower
than acoustic sweep fails its empty-length sign test. The closure is the
excluded plateau and yields distributed volume, not a resolved cavity.
Paper only; strict stop retained.
