---
id: task-shatter-replay
level: medium
status: pending
blocked_by: ["task-shatter-record", "task-shatter-store", "task-shatter-replay-tool"]
---

# What we keep: recipes, tiers, eviction and replay

[COLLIDER-PLAN.md](../proto/amtflow/COLLIDER-PLAN.md) §6. Done when every run is a checked recipe, the store evicts by its rule within its caps, and one flagged run has been replayed in the tool.

The [viewer checks](task-shatter-replay-tool.md) used a compact archive directly. Verify the full path with a flagged diagnostic run: ingest, exercise eviction under the cap, resolve through the store, regenerate in the viewer and compare against the original run identity and samples. Keep the [store's production limits](../proto/amtflow/STORE3.md) explicit.
