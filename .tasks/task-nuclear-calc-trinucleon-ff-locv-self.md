---
id: task-nuclear-calc-trinucleon-ff-locv-self
level: low
status: done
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

## Evidence

- The [protocol and commands](../nuclear/theory/results/trinucleon-ff-locv-prereg.md) were frozen
  in `0fc79a9`, with a pre-output axis fix in `a7b0064`.
- The [model export](../nuclear/theory/results/trinucleon-ff-locv-model.json) was committed in
  `0156457` before scoring. It includes the projected matrices, complex ground-state coefficients,
  prepared packet parameters and axial projection weights. M04 replays −8.286828 / −7.418541 MeV;
  the intrinsic shift check passes at 4.44×10⁻¹⁶.
- The [score and analysis](../nuclear/theory/results/trinucleon-ff-locv.md) were committed in
  `eb016f5`. Both isotopes pass C1–C3; medians are 12.062% / 5.343% versus Argonne's 2.873% /
  4.508%. The ⁴He transfer is earned; practical promotion is not.
- Both completed runs used `tools/ilk-remote tosh --lane ff-locv`: 1.21 s wall / 166.5 MiB
  peak RSS for export; 0.393 s wall / 74,292 KiB peak RSS for scoring. The ff-locv lanes on
  tosh and cake were removed.
- [For Binyamin](../nuclear/theory/results/trinucleon-ff-locv.md#for-binyamin) is ready for the
  orchestrator's digest.
