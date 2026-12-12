---
id: task-shatter-planar
level: low
status: stale
blocked_by: ["task-shatter-radial"]
---

# The 2D planar compressible solver

Pressure-cutoff design retired by the [strict audit](task-shatter-strict.md). Retain as historical instrument notes only.

The medium of the 1D code on a plane: finite volume, positive density next to a void, the pressure cut-off, his Maxwell stress, the breaking field. Checks: a single hollow vortex reproduces the 1D line; a hollow dipole moves at its known speed; the numerical floor at two grids; the round trip of the replayable check.

Done when the checks pass on tosh and the cost per run is measured.
