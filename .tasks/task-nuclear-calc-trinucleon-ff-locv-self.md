---
id: task-nuclear-calc-trinucleon-ff-locv-self
level: low
status: in-progress
blocked_by: []
---

# Export the LOCV A=3 states from M04 ourselves and re-run the frozen form-factor test

Binyamin said (#112) that the V3.4 LOCV ³H/³He wavefunctions (−8.287 / −7.419 MeV) are directly
exportable from M04 `run_ax_z3(cfgs_3h, …)` / `run_ax_z3(cfgs_3he, …)`. Don't wait for his
export. Extract them at `03af72a` yourself.

Use the same frozen operator, rows and stop rule as
[the first test](../nuclear/theory/results/trinucleon-ff-prereg.md), with only the wavefunction
source changed. Prereg commit, then run, then score. Our operator already uses intrinsic
CM-subtracted coordinates, so no Tassie–Barker factor applies. Check the M04 states'
translation invariance; if they carry CM motion, the prereg must say how it is removed, decided
before scoring.

Done when prereg, run and score are committed in order, and the
[parent task](task-nuclear-calc-trinucleon-ff-locv.md) is closed or marked superseded with a link.

## Status

The [protocol](../nuclear/theory/results/trinucleon-ff-locv-prereg.md) was frozen in `0fc79a9`
with a pre-output axis fix in `a7b0064`. The [export](../nuclear/theory/results/trinucleon-ff-locv-model.json)
includes the projected matrices, complex ground-state coefficients, prepared packet parameters,
and axial projection weights. M04 replays −8.286828 / −7.418541 MeV; the intrinsic shift check
passes at 4.44×10⁻¹⁶. Scoring follows this commit.
