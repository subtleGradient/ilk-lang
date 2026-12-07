---
id: task-nuclear-gap-loop-lap2
level: low
status: pending
blocked_by: ["task-nuclear-gap-loop-lap1", "task-nuclear-calc-anchor-slater-replay", "task-nuclear-cards-alpha-gas-3b"]
---

# Gap loop, lap 2

Follow [the gap-loop rules](../nuclear/gap-loop/README.md) and the lap-1 choice in
[`lap1-proposals.md`](../nuclear/gap-loop/lap1-proposals.md). Waits for the anchor-Slater
calculator, which is the route to chart coverage (the lap should run on it, not only on
block-bond), and for the α-gas-3b worker, which is already testing T1-B1/B2 (Saito projector,
Pauli floor). Re-rank T1-A, T1-D and T1-B with those results. Apply at most two physics fixes,
each with a committed forecast for something unmeasured. The lockbox stays shut until lap 3.

Done when lap-2 ledger, fixes, holdout scores and forecasts are committed in rule order.
