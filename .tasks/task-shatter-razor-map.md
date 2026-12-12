---
id: task-shatter-razor-map
level: low
status: stale
blocked_by: ["task-shatter-collider-plan", "task-shatter-planar"]
---

Old 2D scheduler retired. Freeze and calibrate the actual selection procedure under [the new protocol](task-shatter-freeze.md).

# The scheduler and the razor map

[COLLIDER-PLAN.md](../proto/amtflow/COLLIDER-PLAN.md) §4–5. The belief (a logistic model per razor on axis values, cell and probe outcomes), the value H(p̂) × n / ĉ with a measured cost table and early stops, the one-tenth random share with its calibration test, one queue for both hosts, the learning rate and the diminishing-returns rule with its four changes of axis. The map: kill rules in axis terms with a 20-variant validation, survivors, `walls.md`; it refuses `planted` and SYNTHETIC rows. Self-test on a toy space with a planted answer: the scheduler must reach it in fewer host-minutes than a grid scan, must report a wall when a razor kills everything, and must stop on diminishing returns.

Done when the self-test passes and a dry cycle has run on both hosts.
