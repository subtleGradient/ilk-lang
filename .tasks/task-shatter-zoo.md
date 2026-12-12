---
id: task-shatter-zoo
level: low
status: done
blocked_by: ["task-shatter-collider-plan"]
---

# Planted shapes, as instrument checks only

Builders for a hollow vortex, rings, linked rings, trefoils of both hands, a figure-eight knot and a twisted unknot, every run labelled `planted`. Include empty, full, replacement and wrapping cases. Test the instruments, never select launches, fit thresholds to survivors or enter evidence ([collider plan](../proto/amtflow/COLLIDER-PLAN.md) §1).

Done when each has a check receipt and the map builder is shown to refuse a `planted` row.

2026-12-12: [15 planted receipts and replay command](../proto/amtflow/ZOO3.md) passed single-threaded on tosh. The detector input map refused every row and a relabelled row bound to the planted recipe. The checks use supplied polygons and manufactured voxel masks; [blind detection and calibration](task-shatter-detect.md) remain open. No launch or physical evidence.

Reopened: at `7458a6d` jointly relabelling the row and recipe bypassed
the input-map guard. Neither label establishes independent launch custody.

Correction: [admission contract and limits](../proto/amtflow/ZOO3.md)
and [adversarial checks](../proto/amtflow/shatter/zoo3_provenance_check.py).
Require independent ledger pins, E3 seed custody and matching run,
recipe, payload and ordered-row hashes. Production admission is closed:
no pins, fresh seeds or live consumer. The [freeze](task-shatter-freeze.md)
must test the eventual integration.

Reverified on tosh, single-threaded: 5 custody tests passed, including
75 joint relabel attempts; all 15 fixture receipts reproduced and were
refused by the map. No physical runs.
