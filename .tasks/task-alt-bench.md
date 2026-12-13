---
id: task-alt-bench
level: low
status: pending
blocked_by: ["task-source-release", "task-alt-prereg"]
---

# Run 1: the razor bench on sine-Gordon

Only the Lorentz-covariant instrument check remains eligible. Resolve the failed boosted-width and negative controls before using RR5. No production ensembles. Validate simultaneity, proper time, energy–momentum and the physical cone per [relativistic admission](task-shatter-relativity.md).

[ALTERNATIVES.md](../proto/amtflow/ALTERNATIVES.md) §5 item 1. A float64 1D solver; generic random starts (no kink put in); the measurements for RR3, RR4, RR5 and RR6 as reusable instruments (find structures, their charge, width, energy, speed, deceleration; the light-clock and rod test). Labelled `known-answer`. Run on idle CPU cores of cake and tosh, not gold.

Done when the [frozen validation matrix](../proto/amtflow/ALT-PREREG.md) is reported per instrument, grid, step and bin, with block 1 receipts (`86cf1fd`), including missing bins, B1 drag and B2 dispersion. Record failed validation as an outcome: it blocks use of that instrument on candidates until repaired and revalidated prospectively, not publication of a negative bench report. Keep subtests distinct from composite passes.

## Progress (2026-12-12)

Block 0 done ([ALT-RESULTS.md](../proto/amtflow/ALT-RESULTS.md)): RR2, RR6a and RR7 are validated; RR1 is validated in part (dissipation); RR3 and RR4 in part; RR5 is not validated (the 0.6c bin is 2.3–2.7 % off on SG at the finer grids, and B2 is not caught). The A4 instrument fixes are being re-validated on seed block 1; its receipts are on tosh, which is offline.
