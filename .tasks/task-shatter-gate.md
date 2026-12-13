---
id: task-shatter-gate
level: low
status: pending
blocked_by: ["task-shatter-interactions", "task-shatter-species", "task-shatter-freeze", "task-alt-charge-map", "task-shatter-calibrate", "task-alt-shatter-boost"]
---

# The holdout gate

Require a positive [boost and clock decision](task-alt-shatter-boost.md) for the exact species and law. A completed negative or undecided audit keeps the holdout sealed. Reblock on repair and fresh validation.

Run by the orchestrator, not by the search: evaluate the holdout targets H1–H7 of [SHATTER-PLAN.md](../proto/amtflow/SHATTER-PLAN.md) §3 once for each variant that earned it, from stored runs, and log every look.

Done when each gated variant is marked passed or failed and the log is committed, or no gate was opened and the reason is recorded. Before opening, freeze the species-to-observable map, units, missing-quantity policy and independent seed IDs. No surrogate substitutes for a missing current or coupling.

Per [COLLIDER-PLAN.md](../proto/amtflow/COLLIDER-PLAN.md): holdout targets are evaluated on species from evidence runs only, on a holdout seed block.
