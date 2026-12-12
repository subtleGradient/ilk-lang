---
id: task-shatter-axi
level: low
status: pending
blocked_by: ["task-shatter-radial", "task-shatter-closure", "task-shatter-planar-audit"]
---

# The axisymmetric compressible solver

(ρ, z) finite volume on a stretched grid, with poloidal flow, swirl, density, his Maxwell stress, the breaking field and the pressure cut-off, from the solver worker's attack-5 design. Checks: Hicks's ring speed and the floor at two grids; Rayleigh collapse of a spinless bubble; a large ring reproduces the 1D line.

Done when the checks pass on tosh and the cost per run is measured.
