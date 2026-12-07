---
id: task-nuclear-gap-loop-lap2
level: low
status: done
blocked_by: ["task-nuclear-gap-loop-lap1", "task-nuclear-calc-anchor-slater-scale"]
---

# Gap loop, lap 2

Follow [the gap-loop rules](../nuclear/gap-loop/README.md) and the lap-1 choice in
[`lap1-proposals.md`](../nuclear/gap-loop/lap1-proposals.md). Waits for the anchor-Slater
calculator, which is the route to chart coverage (the lap should run on it, not only on
block-bond), and for the α-gas-3b worker, which is already testing T1-B1/B2 (Saito projector,
Pauli floor). Re-rank T1-A, T1-D and T1-B with those results. Apply at most two physics fixes,
each with a committed forecast for something unmeasured. The lockbox stays shut until lap 3.

Done when lap-2 ledger, fixes, holdout scores and forecasts are committed in rule order.

## Evidence

- [Dev ledger and ranking](../nuclear/gap-loop/lap2-ledger.md) `7587a5b`;
  [preregistration](../nuclear/gap-loop/lap2-prereg.md) `43b5ccb`. One
  extension of ours, zero adjustable numbers, in the [versioned Slater
  driver](../nuclear/theory/machines/lap2_stress_v1.py) `914c97d`; the
  frozen calculator retains SHA-256 `01519bc9…`.
- [⁴²Si charge rms forecast, 2.72823 fm](../nuclear/gap-loop/lap2-forecast.md)
  `9a84de5`; [dev before/after and fixed-state diagnosis](../nuclear/gap-loop/lap2-dev.md)
  `073e760`. The original four-body tangent gives more pn attraction under
  this bounded continuation even at the old widths.
- Truth-free holdout predictions `4bc0896`; [single lap-end score](../nuclear/gap-loop/lap2-holdout.md)
  `a179df4`. Holdout binding RMS 245.88 → 487.56 MeV; \(S_{2p}\) RMS
  15.01 → 24.83 MeV; the sole dimensionless shape error also grew. Stop.
  Lockbox sealed. No chart-wide extrapolation authorized by this result.
- `tools/ilk-remote HOST --lane lap2-HOST --detach -- ilk-python -B
  nuclear/theory/machines/lap2_stress_v1.py SPLIT HOST OUTPUT`: 81
  minimizations over cake and tosh, all numerical gates passed. Dev/holdout
  walls 105.65/49.50 s on cake, 326.87/81.06 s on tosh; maximum worker RSS
  164.72/131.57 MiB respectively. Fetched four shards and cleaned both lanes.
  The [score receipt](../nuclear/theory/results/lap2-holdout-score.json)
  records their hashes and the reference data. RMS recomputed from this
  receipt without another truth join.
