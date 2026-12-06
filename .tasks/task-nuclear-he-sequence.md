---
id: task-nuclear-he-sequence
level: low
status: done
blocked_by: ["task-nuclear-forward-coverage"]
---

# Replay the two-electron shortcut on Li⁺ and Be²⁺ together

Follow the [registered question](../nuclear/questions/he-sequence-screen.md).
Done when a frozen recipe, one-worker result or reason for abstention, and
both reference comparisons (including misses) are recorded. Do not select
only the better ion. A screened estimate is not precision SOTA.

## Evidence

[Two-ion result](../nuclear/cases/he-sequence/result.md), sources `c8cdeb8`; `tools/ilk-remote --no-merge --lane he-sequence-quick` ran the frozen stdlib recipe on tosh. Four outputs per ion; sheet absolute errors 22.21 and 45.58 meV, PT3 1.21 and 2.44. Both thresholds evaluated theory.
