---
id: task-nuclear-calc-trinucleon-ff-locv
level: low
status: pending
blocked_by: []
---

# Re-test the trinucleon form factor on the V3.4 LOCV A=3 wavefunctions

Binyamin will post a `run_ax_z3` export of the LOCV-healed ³H/³He states (−8.287 / −7.419 MeV)
on [#111](https://github.com/lilalittle/asymmetric-tensor/issues/111). Once it lands, preregister
and run the same frozen operator, rows and stop rule as [the first test](../nuclear/theory/results/trinucleon-ff-prereg.md),
committed before scoring. Our operator already uses intrinsic CM-subtracted coordinates, so no
Tassie–Barker factor applies (explained on #111).

Done when the prereg and results are committed in order and posted on #111. Waits on the upstream
export; poll #111, don't block other work.
