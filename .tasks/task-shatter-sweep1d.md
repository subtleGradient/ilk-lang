---
id: task-shatter-sweep1d
level: low
status: pending
blocked_by: ["task-shatter-radial", "task-shatter-prereg", "task-shatter-razor-map", "task-shatter-record"]
---

# S1: the first sweep

Both bases one axis at a time, then the seeded Latin-hypercube sample, per [SHATTER-PLAN.md](../proto/amtflow/SHATTER-PLAN.md) §4 and §7. Per variant: sizes over four decades, the Γ scan, the negative controls and the planted targets. Run on tosh and cake, not gold.

Done when the kept list (m, k per variant), the map of what kills where, the progress measures of §6 and the go/no-go are committed.

Changed by [COLLIDER-PLAN.md](../proto/amtflow/COLLIDER-PLAN.md): the same 1D sample is cut by razors R1–R6, chosen by information per cost through the razor driver ([task-shatter-razor-map](task-shatter-razor-map.md)), not swept axis by axis. Done as above, with the razor map in place of the sweep table.
