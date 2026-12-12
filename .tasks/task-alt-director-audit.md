---
id: task-alt-director-audit
level: low
status: pending
blocked_by: ["task-alt-director-cones", "task-alt-charge-map"]
---

# Can P4 distinguish formation, relaxation and missing observations?

Reconcile [run 3](../proto/amtflow/ALT-PREREG.md) with [director.py](../proto/amtflow/alt/director.py) and [p4gate.py](../proto/amtflow/alt/p4gate.py) before accepting an evidence table. Count admissible, resolved, initially texture-free starts per grid and seed, before stepping. Audit charge through prep, the actual prep endpoint, free-stage coverage, stage labels and per-lane exclusion. A failed lane must not censor its neighbours. Test an empty track, an interrupted one and a moving one. Distinguish loss of the lower bound from confirmed failure of the PDE.

Check global and local Hopf estimates independently by linking two regular preimages with a vacuum collar, or document why a region cannot be isolated. Verify the frozen dilation, threshold sensitivity, mutual terms and the planted 1, 2 and separated +1/−1 cases; include a trivial field. Use tosh/cake for all numerical work.

Done when a discrepancy table and receipts show invalid lanes never count, missing frames give undecided, and local labels are calibrated on both grids, **or** a documented stop identifies the first failed prerequisite and quarantines affected receipts. No change to historical marks; a new protocol needs a prospective amendment.
