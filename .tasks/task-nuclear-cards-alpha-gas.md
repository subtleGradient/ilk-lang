---
id: task-nuclear-cards-alpha-gas
level: low
status: done
blocked_by: ["task-nuclear-cards-theory-map"]
---

# Alpha-gas 0+ Hoyle-analogue machine

Recompute V_BO(R) from Module 04; preregister n≥4 predictions; compare with measured and conventional (THSR, lattice EFT). Done when the prereg commit precedes the comparison, derived JSON is written, and
[`nuclear/theory/results/alpha-gas.md`](../nuclear/theory/results/alpha-gas.md) reports held-out metrics with the assumptions that drive error.

## Evidence

Prereg `990ec1a` (pins solver, V_BO driver and table by sha256) before any n≥4 run or lookup.
V_BO(R) from the unmodified pinned Module 04 on tosh (309 s, 591 points, 0.5–30 fm), joined to
bare Coulomb at 12.42 fm; the four NG points come back within 0.06 MeV. Upstream's Hoyle solve
zeroes the curve at 12.42 fm (0.464 MeV deeper per pair) and includes a K=2 channel forbidden
for three identical bosons (~0.9 MeV spurious binding); NG's 7.466 MeV reproduced exactly only
with that recipe. Our 12C: +0.372 ± 0.19 MeV above 3α vs measured +0.379 (calibration, nothing
fitted; anchor choice A-AG-2 moves results 0.19–1.08 MeV). Held-out: 16O consistent, 20Ne miss,
24Mg consistent (prereg rule) / miss (lowest-state rule), 28Si no measurement. Post-hoc rule
change logged as D1, both scored. Pairwise-only forces push n≥5 below threshold (A-AG-3).
Main batch 78 min on tosh.
