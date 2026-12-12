---
id: task-shatter-store
level: low
status: pending
blocked_by: ["task-shatter-record"]
---

# Tiers, eviction and budgets

Apply [recipe and independent-state rules](task-shatter-record.md) to amtstream mesh epochs and replay tiers. Preserve seeds, failures, holdout provenance and irreplaceable state. Regenerate derived products, never store them as redundant samples. Test flagging and eviction with the [storage budgets](../proto/amtflow/COLLIDER-PLAN.md) (400 GB tosh, 10 GB cake).

Done when a filled test store evicts in the stated order without touching a protected run, an evicted run is regenerated from its recipe and matches (`exact` or `close`), and the mesh kind round-trips.
