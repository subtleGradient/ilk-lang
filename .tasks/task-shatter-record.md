---
id: task-shatter-record
level: low
status: pending
blocked_by: ["task-shatter-collider-plan"]
---

# Recipes and the determinism check

One module every runner uses: `run.json` as a complete recipe with its hash ([COLLIDER-PLAN.md](../proto/amtflow/COLLIDER-PLAN.md) §6); the determinism check per build and host (`exact` or `close`, with the event-log comparison); the T0 records (`diag`, books, events, structure table); the T1 summary writer; regeneration of a run at T2 from its recipe.

Done when a run on each host carries its determinism result, a deliberately non-reproducible run is caught, and T0 and T1 sizes are measured against the budget.
