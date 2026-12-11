---
id: task-shatter-radial
level: low
status: done
blocked_by: ["task-shatter-plan"]
---

# The compressible 1D code

Extend `proto/amtflow/cavity/radial.py`: radial compressibility, the pressure laws of L8 with the void as a pressure cut-off, and the options of L1–L7 and L9–L10 as switches. Checks: the exact compressible hollow vortex from S0, Kelvin's radius and frequencies, Rayleigh's collapse, and the day's kills at v_s with the wall forced to v_s. Measure the numerical spin-down of the ideal case at each grid: that is the floor.

Done when the checks pass with receipts on tosh and cake and the cost per run is measured.

## Evidence

2026-12-11: `proto/amtflow/shatter/core1d.py` (a new file beside cavity/radial.py, which rung 0 keeps), checks `shatter/check1d.py`, receipt `shatter/receipts/check1d.json`: compressible hollow vortex, Rayleigh (0.1 %), the kill at v_s (0.005), books 3e-6, exact re-run. About 3 min per 300 turns on one core.
