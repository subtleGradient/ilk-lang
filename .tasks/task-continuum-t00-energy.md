---
id: task-continuum-t00-energy
level: low
status: pending
blocked_by: []
---

# The paper's T₀₀ energy as a clebsch.ilk variant

Add the energy density T₀₀ = P_c(1 − α_s²) (preprint §4.1) as an option of the `cell` column, so a fully cavitated core costs a finite P_c per unit volume (a bag constant). Requirements:
- a float64 law in `ref/spec.py`;
- c99 and Vulkan cells;
- `ilk check` passing on tosh.

Then run `loop.py` with it, at A = 1–6.

## Evidence
