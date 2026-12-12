---
id: task-shatter-ring
level: low
status: stale
blocked_by: ["task-shatter-axi", "task-shatter-sweep1d"]
---

# S2: rings and the electron

Stale 2026-12-12: the planted dev-score scan below is superseded by [generic axial collisions](task-shatter-collide-axi.md). Keep ring checks in the [planted zoo](task-shatter-zoo.md) and [axisymmetric solver](task-shatter-axi.md).

For each kept variant: toroidal voids, plain and with swirl, relaxed to a steady state if one exists; then targets E1, E2, Q1, Z1, S1, C1, G1 and M1 of [SHATTER-PLAN.md](../proto/amtflow/SHATTER-PLAN.md) §3, with reruns at a second seed and grid.

Done when each kept variant has its dev score and the kept list is updated by the knob rule.

Corrected by [COLLIDER-PLAN.md](../proto/amtflow/COLLIDER-PLAN.md) §1: these runs start from planted shapes, so they are labelled `planted`. They check instruments and give the scheduler priors. They kill nothing and score nothing.
