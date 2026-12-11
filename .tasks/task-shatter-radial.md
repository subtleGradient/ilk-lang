---
id: task-shatter-radial
level: low
status: pending
blocked_by: ["task-shatter-plan"]
---

# The compressible 1D code

Extend `proto/amtflow/cavity/radial.py`: radial compressibility, the pressure laws of L8 with the void as a pressure cut-off, and the options of L1–L7 and L9–L10 as switches. Checks: the exact compressible hollow vortex from S0, Kelvin's radius and frequencies, Rayleigh's collapse, and the day's kills at v_s with the wall forced to v_s. Measure the numerical spin-down of the ideal case at each grid: that is the floor.

Done when the checks pass with receipts on tosh and cake and the cost per run is measured.
