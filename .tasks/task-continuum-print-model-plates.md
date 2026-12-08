---
id: task-continuum-print-model-plates
level: low
status: pending
blocked_by: ["task-continuum-judge-v0"]
---

# Conventional model tables as reference plates

From `nuclear/cards/data/measured/properties-models.csv.gz` (`binding_energy_per_nucleon` rows), write plates for **BSkG3, FRDM2012, HFB-24, WS4, UNEDF1** (family `conventional-model`, outside the continuum axiom).

**Fairness.** Set `in_fit = 1` where the row flags `exp_in_fit_base`, so the judge scores those cells as seen. Do not use the `+RBF` variants: they are corrected locally on measured masses.

**Strokes.** Use each model's published parameter count when its README or the cards' `data/models/README.md` states it. Otherwise leave it as "unknown" in the JSON. **Never invent a number.**

## Evidence
