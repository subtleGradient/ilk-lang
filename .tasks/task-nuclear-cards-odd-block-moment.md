---
id: task-nuclear-cards-odd-block-moment
level: low
status: done
blocked_by: ["task-nuclear-cards-theory-map"]
---

# Odd-block moment machine (#5): odd-A magnetic moments

Done when the prereg commit precedes the comparison, derived JSON is written with per-value
`in_fit`/`unc_calibrated`, and the results file reports metrics against measured and conventional
comparators with the assumptions that drive error.

## Evidence (documented failure)

Prereg `b4ae6d0`. 646 scored odd-A ground states: model rms 1.93 μ_N vs free Schmidt 1.42 and
quenched Schmidt 0.92; closer than free Schmidt on 39%. J=l+½ partly helps (67% closer than
free), J=l−½ wrong in direction (0%). Sign right 68% vs 88%. The hub g_l = Z/A rule, fixed by
NG on 7Li/7Be only, is falsified chart-wide. Zero fitted parameters; per-value in_fit/unc_calibrated.
