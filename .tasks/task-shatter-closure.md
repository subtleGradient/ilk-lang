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

2026-12-12, correction (requested): §1 is rescoped and the closure claims are narrowed throughout ([SHATTER-CLOSURE.md](../proto/amtflow/SHATTER-CLOSURE.md)).
- **Radial balance for a general u(r):** h_c = ∫_R^∞ u²/r dr = u_w² I. Bernoulli across streamlines holds only for an irrotational exterior (I = ½).
- **The wall is above c exactly when I < h_c/c²** (0.649 for K). The review's contradiction therefore holds for an irrotational, stress-free exterior, the one his texts name.
- **A co-rotating sheath can put the wall at c:** n = 0.771, or a uniform-swirl sheath out to 1.16R. It is steady in the strict 1D code for 5 turns. Added as PROPOSED option W.
- **Code assumptions:** the 1D start is irrotational and in radial balance. The 2D planted quartet is rotational with pointwise Bernoulli density, out of balance by 22 % near the wall.
- **Swirl against interface speed:** the two are now distinguished. The probe's "0.62c" is relabelled as the edge flow speed.
- **Receipt:** [wallbalance.py](../proto/amtflow/shatter/wallbalance.py), `shatter/receipts/wallbalance.json` (strict 1D, cake).
