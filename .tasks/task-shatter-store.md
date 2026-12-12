---
id: task-shatter-store
level: low
status: done
blocked_by: ["task-shatter-record"]
---

# Tiers, eviction and budgets

Apply [recipe and independent-state rules](task-shatter-record.md) to amtstream mesh epochs and replay tiers. Preserve seeds, failures, holdout provenance and irreplaceable state. Regenerate derived products, never store them as redundant samples. Test flagging and eviction with the [storage budgets](../proto/amtflow/COLLIDER-PLAN.md) (400 GB tosh, 10 GB cake).

Done when a filled test store evicts in the stated order without touching a protected run, an evicted run is regenerated from its recipe and matches (`exact` or `close`), and the mesh kind round-trips.

## Evidence — 2026-12-12

[STORE3](../proto/amtflow/STORE3.md) passed on cake and tosh in disposable
scaled stores. T2 demoted `000002`, `000000` in surprise-per-byte order;
T1 demoted `000004`. Protected files and T0 receipts were unchanged.
Regenerated all 18 MEET states from T0 exactly on each build. Both hosts
passed 21 Python container tests and a JS mesh round trip. Live transport,
production pruning and concurrent store recovery remain untested.
