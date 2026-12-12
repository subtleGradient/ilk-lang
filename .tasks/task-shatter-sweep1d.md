---
id: task-shatter-sweep1d
level: low
status: stale
blocked_by: ["task-shatter-radial", "task-shatter-prereg"]
---

Stopped, not awaiting restart. Regularized probes and partial confirmations are [diagnostics only](../proto/amtflow/SHATTER-STRICT.md).

# S1: the first sweep

Both bases one axis at a time, then the seeded Latin-hypercube sample, per [SHATTER-PLAN.md](../proto/amtflow/SHATTER-PLAN.md) §4 and §7. Per variant: sizes over four decades, the Γ scan, the negative controls and the planted targets. Run on tosh and cake, not gold.

Done when the kept list (m, k per variant), the map of what kills where, the progress measures of §6 and the go/no-go are committed.

Changed by [COLLIDER-PLAN.md](../proto/amtflow/COLLIDER-PLAN.md): the same 1D sample is cut by razors R1–R6, chosen by information per cost through the razor driver ([task-shatter-razor-map](task-shatter-razor-map.md)), not swept axis by axis. Done as above, with the razor map in place of the sweep table.

Corrected by [COLLIDER-PLAN.md](../proto/amtflow/COLLIDER-PLAN.md) §1: these runs start from planted shapes, so they are labelled `planted`. They check instruments and give the scheduler priors. They kill nothing and score nothing.

Review 2026-12-12: close on [the frozen S1 protocol](../proto/amtflow/SHATTER-PREREG.md) and S1's own replay receipts, independent of the future shared recorder. Reconcile 924 probes + 70 ideal controls. Report strict `dies` on both neighbours/off-balance starts beside the original `!= persists` table: the two flagged rows have `slowly dying` comparators. Done when the confirmation status and corrected prior flags are documented with receipts, preserving the old table; no m, kills or automatic extension to a larger scan.

## Evidence

2026-12-12: all 994 S1 runs done natively (bit for bit, ideal controls persist, native = numba on 327/327): [SHATTER-S1.md](../proto/amtflow/SHATTER-S1.md), `shatter/receipts/s1.json`. Open: the frozen confirmation runs (1200 shells, c_q = 2) were running on tosh when it went offline; reading B's large-size classes are unconfirmed until they are done.
