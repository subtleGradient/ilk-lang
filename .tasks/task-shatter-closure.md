---
id: task-shatter-closure
level: low
status: done
blocked_by: ["task-shatter-paper", "task-shatter-ledger"]
---

# Does the simulated fluid implement the four shatter axioms?

For A and B map A1–A4 to actual equations in [core1d.py](../proto/amtflow/shatter/core1d.py) and [planar2d.py](../proto/amtflow/shatter/planar2d.py). Derive the wall-speed condition from enthalpy for monotone barotropes; check the sound cone, wall mass and stress, and whether De is necessary for the pressure cut-off. Include a uniform translation across the B threshold and a rarefaction with the breaking test disabled. Audit the units/locality of L10 before activating it. See [REVIEW-ASTRA.md](../proto/amtflow/REVIEW-ASTRA.md).

Done when a short note gives a compatible closure or the precise conflicting assumptions, labels each base as implementing or relaxing each axiom, and states which one-factor comparison could distinguish De-triggered opening from pressure clipping. Paper first; classify controls as probes. No changing the existing evidence labels or thresholds.

## Evidence

2026-12-12, UNRATIFIED: [SHATTER-CLOSURE.md](../proto/amtflow/SHATTER-CLOSURE.md).
- **Wall speed:** the review's derivation holds. With P_c = ½ρc² and any finite compressibility, u_wall > c strictly. A4, the normalisation and a compressible law cannot all hold.
- **The options** N, S, C and V are all PROPOSED; the code takes C. Proposal R removes B's preferred frame.
- **Per-axiom table** for A and B: both relax A4. Under `cut = any` A2 is relaxed, and A3 is relaxed in 2D.
- **The one-factor comparison** is `cut` (any/broken), now implemented. Probes 1 and 2 are in audit2d; probe 3 is probe2d.
- **L10's formula** is dimensionally wrong (ρcΓ/R⁴ is pressure per length). Withdrawn; L10 stays off.
