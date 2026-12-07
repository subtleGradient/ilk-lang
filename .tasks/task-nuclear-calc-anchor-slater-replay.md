---
id: task-nuclear-calc-anchor-slater-replay
level: low
status: in-progress
blocked_by: []
---

# Replay M05's compact anchor cores and build the heavy-anchor Slater calculator

Binyamin's [#105 reply](https://github.com/lilalittle/asymmetric-tensor/issues/105#issuecomment-7475242707)
gives a target-independent prescription for closed-shell anchors: a nonlocal Slater determinant
with direct + exchange traces using `poly[ch](Σ)` from `STEP12_BANK_B85`, V_LS, and anti-screened
Coulomb, minimizing E(b_p, b_n). See the [reply record](../nuclear/theory/upstream-replies-2026-12-07.md).
At `01ada1f`, (1) run M05 Stage 2 on cake or tosh and record its nine cores (energy, r_E, Σ̄,
R_scale, and runtime), noting which inputs are assigned per nucleus; (2) implement the spherical
Slater calculator from the published operators only. Validate it against M05's own ¹⁶O, ⁴⁰Ca and
⁵⁶Ni values (fidelity, not physics). Do not compute ⁴⁸Ca, ⁹⁰Zr, ¹³²Sn or ²⁰⁸Pb before the
prereg task freezes them.

Done when the replay table and a validated calculator (code hash, fidelity residuals, cost) are
committed, or a results file records where the prescription is underdetermined. Post any gap on
#105.
