---
id: task-nuclear-calc-mirror-timing
level: low
status: pending
blocked_by: []
---

# Time the mirror-displacement kernel before funding a solve

[Synthesis §3](../log/2026/12/2026-12-07-astrapair-gan-working-calculators/FINAL.md).
¹³C/¹³N first. Load `temp.py` definitions through line 2476 without `main()`, build the
species-exchanged packets, and time diagonal and off-diagonal tiles on cake or tosh. This tests
the draft kernel, not V3.4. Stop as unresolved if the full refined run would swap or exceed four
wall-hours per pair. Comparator to beat later: interpolation MAE 13.866 keV on the same pairs.

Done when a timing receipt (host, tiles, s/tile, memory, projected total) and a go/no-go are
recorded. No binding-energy comparison in this task.
