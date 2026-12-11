---
id: task-shatter-gate
level: low
status: pending
blocked_by: ["task-shatter-collide-3d", "task-shatter-prereg"]
---

# The holdout gate

Run by the orchestrator, not by the search: evaluate the holdout targets H1–H7 of [SHATTER-PLAN.md](../proto/amtflow/SHATTER-PLAN.md) §3 once for each variant that earned it, from stored runs, and log every look.

Done when each gated variant is marked passed or failed and the log is committed.

Per [COLLIDER-PLAN.md](../proto/amtflow/COLLIDER-PLAN.md): holdout targets are evaluated on species from evidence runs only, on a holdout seed block.
