# Independent audit of AT138: isolated peaks

## Analytic freeze

Check [AT138](AMT-CONE-PEAKS.md) against [AT137](AMT-CONE-LAUNCH.md).
Test uniqueness at exceptional times, signs and radius scaling of the
two-sided time estimate, and capture by one admissible path even for
centers with no prescribed motion. Check cancellation of a locally
finite solenoidal launch measure before removing the spatial cutoff.
Reject any reliance on a future skew bound, an attained supremum or
an absolutely convergent pairing at infinity. Analytic only.

## Verdict · pass for the continuous measure traces

Reviewed blob `7b421e4` after freeze `ef536af`. The uniform limit follows
for each fixed radius and strict speed margin. The essential distinction
is between a peak in a trace and a value assigned on a null time set.

### Trace and temporal cost

With light speed one, test the [symmetric identity](AMT-EMPTY-BALL.md#1-eliminate-the-skew-without-discarding-its-equations-of-motion)
by `η(t)ψ(x)` in the interior. In AT138 notation this gives

    ∫ (η″ A + 2η′ B + η C) dt = 0.

Thus `D=A′−2B` is a constant plus a primitive of `−C`, and
`A′=D+2B` is locally integrable. Each A has a unique locally absolutely
continuous version. For each finite linear relation its continuous
defect vanishes almost everywhere, hence everywhere. The same argument
with inequalities preserves positivity and the norm bound E. At each
time, density and Riesz representation now give a positive measure.
Uniform approximation using E gives continuity against every C₀ test;
a countable dense family identifies the original slices off one null
set. This is weak-* continuity on C₀, not continuity of ball masses.
Arbitrary reassignment of slices at integer times would evade a claim
about raw representatives but cannot change these traces.

For `t>R`, average over `I=[t−R,t+R]`. Integrating D on both sides
of t cancels its unknown value at t and gives exactly

    mean_I A − A(t)
      = ∫_I sign(s−t)(1−|s−t|/R) B(s) ds
        − ∫_I (R−|s−t|)² C(s)/(4R) ds.

In particular no derivative of B at the peak is needed. Let G and H
bound the gradient norm and Hessian operator norm of the unit profile.
The [PP identities](AMT-CONE-RESIDENCE.md#1-statement-and-scope) give
`|m|≤ρ+p/2` by squaring, and `S_sp≥0` with trace `3p+ρ−e`.
Hence the mean, mixed and stress terms together cost at most
`(1/2+G+3H/4)/R` times the cylinder integral of `ρ+p`. The cutoff
dominates even the closed ball, including any singular boundary mass.

### One detector suffices

Choose h strictly between zero and the positive limsup; approximate
suprema suffice. After compactness extract with `t₁>4R`, successive
times at least doubling and `|w_j−w|≤δ 2^(−j)`, `δ=(1−v)/2`.
For `a=t_{j−1}/t_j≤1/2`, the segment velocity is
`u_j=(w_j−a w_{j−1})/(1−a)`. Thus for `j≥2` its error from w is
at most `4δ 2^(−j)`, while `u₁=w₁`. This proves both the speed
margin and summability of jumps by the triangle inequality.

Extend the first segment backwards. Its affine form near zero and the
kernel's zero first moment preserve O exactly. The polygon's second
distributional derivative consists of the velocity jumps as atoms;
unit positive convolution cannot increase their total variation or
the speed bound. Smoothing costs at most R in position, travel within
each window another R. Thus the radius 4R tube contains all radius 2R
cylinders. Their disjoint time intervals each cost at least `Rh/C₀`,
contradicting the finite AT137 budget for this single smooth path.

### Solenoidal launch term

Write `j₀=k+z` with locally finite measures and `div z=0`. At each
finite cutoff the [launch test](AMT-CONE-LAUNCH.md#2-a-cutoff-that-does-not-charge-outward-momentum)
has a compact C¹ scalar potential on the initial slice. Mollify it
with supports in a common compact set. Uniform gradient convergence
against the finite variation there gives `∫∇Φ_n(0)·dz=0`, including
the cutoff derivative. Only `(n₀·k)⁻` needs a global budget. This
changes neither the full conservation law nor the energy trace.

The [curl tail](AMT-CONE-LAUNCH-REVIEW.md#tail-check) tests the order
of operations: both radial signs can have infinite mass, yet every
compact gradient pairing vanishes. In the [common rest frame](AMT-CHANNELS.md#force-energy-and-moving-faces)
the launch slot is `J⁰ⁱ=+P_c α V_i`, so constant scaling preserves
solenoidality. This gives no boosted-slice guarantee, existence result,
pointwise decay or uniform estimate up to light speed.
