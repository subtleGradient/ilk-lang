# Pre-contact: can the intact flow locate a first zero?

**Conditional instrument only.** Test the [onset challenge](OPENING-REVIEW.md#strongest-onset-test-remove-the-prescribed-jump)
under the [unloaded Euler assumptions](OPENING.md). No split, gap evolution or AMT inference.

## Frozen before execution

Use initial position y as material label. On −1 ≤ y ≤ 1 (translated
with grid phase), put z = y − 1/8, U = −3/8, A = 1/8, R₀ = 1.02 ρ_b.
Start at x = y, u = U + z with strictly positive pressure:

| Law | ρ_b | Initial density R(y) | Exact scale acceleration |
|---|---|---|---|
| K: P = 1/2 + ln ρ | exp(−1/2) | R₀/(1 − A R₀ z²) | b″ = −2A |
| S: P = ρ − 1/2 | 1/2 | R₀ exp(A z²) | b″ = −2A/b |

These are exact local smooth solutions x = 1/8 + Ut + bz, ρ = R/b,
b(0) = b′(0) = 1: substitute in R x_tt = −P_y. They provide the
prehistory analytically rather than reversing the numerical solver.
At b = 1.02 pressure first vanishes quadratically at y = 1/8. Score
(time, y, x, u_x) against (∫₁^1.02 db/v, 1/8, 1/8 + Ut, v(1.02)/1.02),
where v² = 1 − 4A(b−1) for K or 1 − 4A ln b for S (Simpson, 256 panels).
Repeat with A = 0: simultaneous contact at t = 0.02, no distinguished point.

Feed only law, sampled y,R,u and step to the detector. Centered material
derivatives, second-order time Taylor from positive states only, no
dissipation. Discard unsupported stencils; never supply the exact motion
at the boundaries. Locate first zero of R/ρ_b − x_y with a continuous
cubic Hermite spatial reconstruction and quadratic time predictor.
Require strict convexity and continuing expansion for the isolated case;
flat contact must stop **unresolved**, with time but no label, location or
slope. No picking a tied node. Stop and retain context on ambiguity,
loss of admissibility, resolution, ordering or finite arithmetic.

For each law and control, shift nodes by 0, 1/2 and 1/4 cell.
Space: h = 1/64, 1/128, 1/256, 1/512 at fixed dt = 1/1024.
Time: dt = 1/512, 1/1024, 1/2048, 1/4096 at fixed h = 1/256.

- Every isolated run must give one interior event with positive slope.
  For each phase, successive space intergrid differences in the max norm
  of the four outputs must be nonzero and shrink by factors < 0.6.
  Require the same for S in time. K is quadratic in time in the continuum;
  require all its temporal differences < 10⁻⁷ instead.
- At both finest endpoints require max absolute error and interphase spread
  < 10⁻⁶ for each output. Every uniform run must refuse a site with time
  error < 10⁻¹². Report failures without changing gates. Tolerances score
  outputs only; they never select events.
