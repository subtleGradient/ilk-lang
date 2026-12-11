---
id: task-shatter-store
level: low
status: pending
blocked_by: ["task-shatter-record"]
---

# Tiers, eviction and budgets

The storage rules of [COLLIDER-PLAN.md](../proto/amtflow/COLLIDER-PLAN.md) §6: tier T0 for every run, T1 summaries, T2 by regeneration when flagged; the written flag rule; eviction by surprise per gigabyte with the never-evict list and a log; caps of 400 GB on tosh and 10 GB on cake; and a `mesh` kind for amtstream (vertices, faces, per-vertex attributes) with its Python and browser readers and round-trip evidence.

Done when a filled test store evicts in the stated order without touching a protected run, an evicted run is regenerated from its recipe and matches (`exact` or `close`), and the mesh kind round-trips.
