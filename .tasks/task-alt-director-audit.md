---
id: task-alt-director-audit
level: low
status: in-progress
blocked_by: ["task-alt-director-cones", "task-alt-charge-map"]
---

# Can P4 distinguish formation, relaxation and missing observations?

Reconcile [run 3](../proto/amtflow/ALT-PREREG.md) with [director.py](../proto/amtflow/alt/director.py) and [p4gate.py](../proto/amtflow/alt/p4gate.py) before accepting an evidence table. Count admissible, resolved, initially texture-free starts per grid and seed, before stepping. Audit charge through prep, the actual prep endpoint, free-stage coverage, stage labels and per-lane exclusion. A failed lane must not censor its neighbours. Test an empty track, an interrupted one and a moving one. Distinguish loss of the lower bound from confirmed failure of the PDE.

Check global and local Hopf estimates independently by linking two regular preimages with a vacuum collar, or document why a region cannot be isolated. Verify the frozen dilation, threshold sensitivity, mutual terms and the planted 1, 2 and separated +1/−1 cases; include a trivial field. Use tosh/cake for all numerical work.

Done when a discrepancy table and receipts show invalid lanes never count, missing frames give undecided, and local labels are calibrated on both grids, **or** a documented stop identifies the first failed prerequisite and quarantines affected receipts. No change to historical marks; a new protocol needs a prospective amendment.

## Progress (2026-12-12)

The classifier is `alt/p4classify.py`: complete coverage is required, an empty or interrupted track is undecided, tracks move, and unresolved or inadmissible lanes never count. Planted tests in `alt/test_p4classify.py` all pass on tosh. In the batch: per-lane stops without repair, textures every frame including the end of prep, divergence-free local Hopf, the 2-cell dilation, a convergence-checked solve, and an exact tangent-Hessian stop (A6). The gate now requires the trivial, Q = 1, Q = 2 and ±1-pair texture calibrations; that fix-check run is in progress on tosh (CPU float64). Not yet done: the independent preimage-linking check of local Hopf, threshold sensitivity, and the count of admissible, texture-free starts per grid and seed.

## Scope cut (Tom, 2026-12-12)

No large P4 evidence runs. Deferred as lower value: the independent preimage-linking check of local Hopf, threshold sensitivity, and the admissible-start counts. Pending calibration: the float64 fix-check run on tosh (job `d20261212-131243-fd2d11`, with the trivial, Q = 1, Q = 2 and ±1-pair texture readings and `p4gate.py`) had not finished at this commit. Its result is to be recorded when fetched.
