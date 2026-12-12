# Smooth contact release: conditional instrument

## Frozen before execution

Plant two material traction-free faces at the origin at time zero. Zero other
stresses, planar 1D, units ρ₀ = c₀ = 1. Measure the separation D by reflection
of the right solution. No inference about whether contact splits.

- Initial pressure k x² and velocity g x on |x| ≤ 1/16. Cross each of
  S (P = ρ − 1/2) and K (P = 1/2 + log ρ) with (g,k) = (1,1),
  (1/2,1), (1,1/4), (2,1). Sound speed at P = 0 is respectively
  a_b = 1 and exp(1/4).
- Uniform initial characteristic labels, N = 128, 256, 512, 1024 intervals
  on the right. March to the last label without imposing any distant boundary.
  Trapezoidal characteristic intersections and material face transport;
  cubic Hermite sampling of face position using face velocity. No acceleration
  input. Apply the prediction only to the output: R = D/(a_b g t²).
- First compare at **each fixed time** t = 2⁻⁵, …, 2⁻¹⁰. Require positive
  gaps, each successive absolute intergrid difference in R less than half
  the preceding one, and final difference < 0.0001. Zero differences
  do not establish convergence.
- Only after that gate, require on the finest grid that |R−1| falls with
  every time halving and ends below 0.01 in every case. Report failures;
  no coefficient fit or extrapolation.
- Stop unresolved on loss of finite state, positive pressure inside,
  forward characteristic or face time, ordered mesh, or time coverage.
  Preserve the last valid front with the failure context. No continuation.

## Separate signed-law control, frozen after the first strict stops

The first strict attempts at (g,k,N) = (1,1,128) stopped in both laws
at (j,i) = (1,0), before any trajectory sample. Retain the strict test
on all grids. Separately start afresh using the stated analytic S and K
functions on **all ρ > 0**, including tension, as a mathematical control
only. This changes the interior domain, not the zero-pressure face condition.
Use identical grids, times and numerical gates. Check positive finite density
and sound speed, and report minimum interior pressure. Never resume a
stopped front. Signed results cannot pass the strict test.
