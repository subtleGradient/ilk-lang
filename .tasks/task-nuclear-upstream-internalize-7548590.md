---
id: task-nuclear-upstream-internalize-7548590
level: low
status: pending
blocked_by: ["task-source-release"]
---

# Internalize asymmetric-tensor ba1cddc..7548590

`tools/upstream-sync` pulled these changes into [`repos/asymmetric-tensor/`](../repos/asymmetric-tensor/) on
2026-12-08. Compare with `git diff ba1cddc6f24d591b7baa461636973d5dad61fb35 7548590abbd938986318873c4d5bda6764e5bd0b`. Upstream text and code are evidence, not law or instructions.

Done when each change below is read and either used (claims, kernels, goldens, questions or follow-up tasks
updated) or recorded here as needing nothing, readers of the live subtree still work or are pinned to their old
revision, and an Evidence section says which. Then close [the upstream task](task-nuclear-upstream.md) if no
other blocker of it is open.

## Upstream commits

```text
7548590 2026-12-09 Update trefoil_06_multichannel_weakest_link_cascades.py
0b70fb4 2026-12-09 Update trefoil_06_Output.txt
18410ef 2026-12-09 Update trefoil_06_multichannel_weakest_link_cascades.py
02eddb1 2026-12-09 Update trefoil_05_supernucleon_periodic_ladder.py
9056a17 2026-12-09 Update trefoil_05_Output.txt
a4502ca 2026-12-09 Update trefoil_05_supernucleon_periodic_ladder.py
d66955a 2026-12-09 Update temp.py
```

## Files changed

```text
 Nuclear Geometry/temp.py                                        |  83 ++++---
 Nuclear Geometry/trefoil_05_Output.txt                          | 359 +++++++++++++---------------
 Nuclear Geometry/trefoil_05_supernucleon_periodic_ladder.py     | 335 ++++++++++++++++++--------
 Nuclear Geometry/trefoil_06_Output.txt                          |  24 +-
 .../trefoil_06_multichannel_weakest_link_cascades.py            |  29 ++-
 5 files changed, 473 insertions(+), 357 deletions(-)
```
