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

## Detection and handoff

The [detector](shatter/precontact.py) evolves x, u and J = x_y with
J_t = u_y, u_t = −P_y/R, ρ = R/J. Differentiating once more uses
P_t = −ρa²u_y/J at fixed label. Each step discards two nodes per side
for the nested centered derivatives. All accepted states have P > 0.
Only the polynomial for the margin M = R/ρ_b − J is queried for a
sign change; a negative trial is never a fluid state. At a zero,
M_y = 0 implies P_x = 0, and M_yy > 0 implies P_xx > 0.

On the supported cells the code checks the signs of the polynomial
control values for J_t > 0 and M_yy > 0 throughout the step, and checks
that the outer derivatives bracket the minimum. Thus the reconstructed
minimum decreases strictly. Bisect first in label for M_y = 0, then in
time for min M = 0. Read x and u_y/x_y from the same cell. Equal samples
on either side of a minimum do not pick a preferred node. Spatially
constant margin and both time coefficients instead give a scalar stop;
there is no site to hand off. The uniform last state is recoverable from
the recorded time and J: x = y + t u(y,0), u unchanged, ρ = R₀/J.

## Results

**Passed the controls frozen in `2351375`.** Run `python3 precontact.py K`
or `python3 precontact.py S` in scratch; stdout includes the source hash.
Row keys are 1/h, 1/dt and grid phase. The two refinements share one row
per phase. All 42 isolated runs returned one interior event. All 42 flat
runs stopped unresolved at 0.020000000000000018 without site or slope.

| Receipt | Finest space error / phase spread | Finest time error / phase spread |
|---|---:|---:|
| [K, tosh](shatter/receipts/precontact-K.json) | 1.45e−9 / 3.86e−10 | 5.81e−9 / 3.09e−9 |
| [S, cake](shatter/receipts/precontact-S.json) | 8.39e−10 / 3.13e−10 | 9.21e−9 / 2.49e−9 |

Example handoff on the **quarter-shifted** grid h = 1/512, dt = 1/1024:

| Law | Time | Initial label y | Position x | Incident u_x |
|---|---:|---:|---:|---:|
| K | 0.020050251588 | 0.124999999621 | 0.117481155268 | 0.975477878063 |
| S | 0.020049918577 | 0.124999999693 | 0.117481280221 | 0.975526496836 |

This checks a short, smooth, strictly convex patch with an advected
minimum, not competing minima, shocks or long-time stability. Centered
second-order Taylor stepping can amplify high-frequency modes. The sign
checks concern the reconstructed fields on the surviving stencil, not a
proof about unsampled material. The incident slope is available to a
conditional continuation; contact alone does not authorize one.
