---
id: task-shatter-closure
level: low
status: pending
blocked_by: ["task-shatter-paper", "task-shatter-ledger"]
---

# Does the simulated fluid implement the four shatter axioms?

For A and B map A1–A4 to actual equations in [core1d.py](../proto/amtflow/shatter/core1d.py) and [planar2d.py](../proto/amtflow/shatter/planar2d.py). Derive the wall-speed condition from enthalpy for monotone barotropes; check the sound cone, wall mass and stress, and whether De is necessary for the pressure cut-off. Include a uniform translation across the B threshold and a rarefaction with the breaking test disabled. Audit the units/locality of L10 before activating it. See [REVIEW-ASTRA.md](../proto/amtflow/REVIEW-ASTRA.md).

Done when a short note gives a compatible closure or the precise conflicting assumptions, labels each base as implementing or relaxing each axiom, and states which one-factor comparison could distinguish De-triggered opening from pressure clipping. Paper first; classify controls as probes. No changing the existing evidence labels or thresholds.
