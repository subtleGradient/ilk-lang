---
id: task-nuclear-calc-anchor-slater-prereg
level: low
status: pending
blocked_by: ["task-nuclear-calc-anchor-slater-replay"]
---

# Preregister heavy closed-shell anchors (binding, radius, symmetry energy)

Run the Astra debate (`tools/gan`, effort xhigh, because this reopens chart-wide claims) on the
choice of targets (candidates: ⁴⁸Ca, ⁶⁸Ni, ⁷⁸Ni, ⁹⁰Zr, ¹⁰⁰Sn, ¹³²Sn, ¹⁴⁶Gd, ²⁰⁸Pb). Cover the
observables (B, r_ch, S₂ₙ for neighbours), the comparators (refit liquid drop, plus a
published Skyrme/Gogny/relativistic mean-field table from `nuclear/cards/data/`), the tolerances
and a cost budget. Freeze the calculator hash. Then run the scoring in a separate commit, after
the prereg commit.

Done when prereg and results are committed in that order with the debate's FINAL/DISSENT, and the
verdict says whether this route earns a chart-wide follow-up.
