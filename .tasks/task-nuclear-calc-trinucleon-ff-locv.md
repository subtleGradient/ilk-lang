---
id: task-nuclear-calc-trinucleon-ff-locv
level: low
status: done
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

## Evidence

The [self-export retest](task-nuclear-calc-trinucleon-ff-locv-self.md) superseded the wait for
an upstream export and completed the calculation. See the
[preregistration](../nuclear/theory/results/trinucleon-ff-locv-prereg.md) (`0fc79a9`, pre-output
fix `a7b0064`), export (`0156457`), and
[results](../nuclear/theory/results/trinucleon-ff-locv.md) (`eb016f5`). The
[#111 summary for Binyamin](../nuclear/theory/results/trinucleon-ff-locv.md#for-binyamin) is queued
for the orchestrator's digest.
