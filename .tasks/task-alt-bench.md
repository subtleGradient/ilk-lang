---
id: task-alt-bench
level: low
status: in-progress
blocked_by: ["task-alt-prereg"]
---

# Run 1: the razor bench on sine-Gordon

[ALTERNATIVES.md](../proto/amtflow/ALTERNATIVES.md) §5 item 1. A float64 1D solver; generic random starts (no kink put in); the measurements for RR3, RR4, RR5 and RR6 as reusable instruments (find structures, their charge, width, energy, speed, deceleration; the light-clock and rod test). Labelled `known-answer`. Run on idle CPU cores of cake and tosh, not gold.

Done when every razor returns the known answer within its mark at two grids and two steps, and a deliberately broken medium (a damping term added) is caught by RR1 and RR6.

## Progress (2026-12-12)

Block 0 done ([ALT-RESULTS.md](../proto/amtflow/ALT-RESULTS.md)): RR2, RR6a and RR7 are validated; RR1 is validated in part (dissipation); RR3 and RR4 in part; RR5 is not validated (the 0.6c bin is 2.3–2.7 % off on SG at the finer grids, and B2 is not caught). The A4 instrument fixes are being re-validated on seed block 1; its receipts are on tosh, which is offline.
