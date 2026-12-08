---
id: task-nuclear-gap-loop-lap1
level: low
status: done
blocked_by: []
---

# Gap loop, lap 1: ledger, hypotheses, smallest fixes

Follow [the gap-loop rules](../nuclear/gap-loop/README.md). From `nuclear/cards/data/measured/comparison.csv`
and the calculator results, build the dev-only gap ledger: for each observable class, our gap
next to the best conventional gap on the same cards. Rank three or four gap clusters by size and
coherence. Propose a cause for each, a numerical-only fix first, then the smallest physics fix,
priced. Apply only numerical fixes in lap 1 (e.g. M05 box size). Draft physics fixes as labelled
theory changes for review. Score holdout and a second observable in a separate later commit.

Done when the lap-1 ledger, hypotheses and fixes are committed in that order with holdout scores,
and the next lap's choice is written down.

## Evidence

- Dev ledger (gaps before): [lap1-ledger.md](../nuclear/gap-loop/lap1-ledger.md), commit `8434053`.
- Clusters, hypotheses, numerical fixes, dev after: [lap1.md](../nuclear/gap-loop/lap1.md), and theory-change drafts in [lap1-proposals.md](../nuclear/gap-loop/lap1-proposals.md), commit `d9599a0`.
- Holdout (random split only; lockbox not opened), second observable and lap-2 choice: [lap1-holdout.md](../nuclear/gap-loop/lap1-holdout.md), in the commit that closes this task.
