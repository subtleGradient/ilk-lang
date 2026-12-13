# Can isolated PP energy peaks evade every fixed detector?

## Freeze AT138

Assume [AT137](AMT-CONE-LAUNCH.md) for paths from one
launch center. Use only symmetric double divergence for
short-time continuity estimates; allow unrestricted skew.
Test uniform late-time energy in balls of fixed radius
centered anywhere inside a strictly sublight expanding
cone. Address exceptional time slices, subsequence tracking
with finite total acceleration, solenoidal initial momentum,
and limits on pointwise conclusions. Analytic only.

## Result · even sporadic fixed-size concentrations disappear uniformly

With the [AT137 assumptions](AMT-CONE-LAUNCH.md#1-boundary-condition-and-estimate)
at one fixed launch center O, for each fixed `R>0` and
`0≤v<1` the energy measures satisfy

    lim_{t→∞} sup_{|x−O|≤vt} ρ_t(B_R(x)) = 0.

Here the measures are the continuous weak traces described
below. Neither persistence along a prescribed trajectory
nor a minimum duration for a peak is assumed. The conclusion
also holds if one subtracts a distributionally solenoidal
initial momentum from the launch trace before checking its
incoming bound. In particular a purely solenoidal initial
momentum need not be absolutely integrable.

### 1. A peak costs spacetime energy even when the skew is large

Fix a spatial test ψ, between zero and one, one on the
closed radius R ball about x and supported within 2R.
Use a fixed rescaled smooth profile. Define

    A(t)=∫ψ ρ,    B(t)=∫∇ψ·m,    C(t)=∫∇²ψ:S_sp.

The [symmetric double divergence](AMT-EMPTY-BALL.md#1-eliminate-the-skew-without-discarding-its-equations-of-motion)
gives `(A′−2B)′=−C` distributionally. Thus A has a
locally absolutely continuous representative since B,C
are locally integrable in time. This does not require
separate bounds on `J⁰ⁱ,Jⁱ⁰` in terms of ρ. For arbitrary
smooth compact ψ the same construction gives positive
linear functionals at every interior time: linearity,
positivity for nonnegative tests and the bound `E‖ψ‖∞`
hold almost everywhere and extend by continuity for each
test or linear relation. These functionals define finite
positive measures `ρ_t` by extension to continuous tests
vanishing at infinity. They agree with the original slices
almost everywhere by a countable determining family.

On `[t−R,t+R]` write A as an affine function plus

    2∫ₜ^s B(τ)dτ − ∫ₜ^s (s−τ) C(τ)dτ

at time s. The affine part averages to A(t). The rest is
bounded by `2∫|B|+R∫|C|` on that interval. Since
`|m|≤ρ+p/2`, `‖S_sp‖op≤ρ+p`, this yields

    ρ_t(B_R(x)) ≤ (C₀/R) ∫_{t−R}^{t+R} ∫_{B_{2R}(x)} (ρ+p).

The estimate works even when the trace at t is singular.
A fast change in the skew energy flux cannot independently
make this spacetime cost vanish.

### 2. A single path captures a subsequence of any escaping peaks

Suppose the limit fails. Pick times `t_j→∞` and centers
`x_j` with energy at least a fixed h positive. By compactness
pass to a subsequence whose mean velocities
`w_j=(x_j−O)/t_j` converge to w, `|w|≤v`. Extract further
so that `|w_j−w|≤2^(−j)` and `t_j≥2t_{j−1}`, with
`t₁>4R`. Join the points linearly starting from O at time
zero. The segment velocities satisfy, for j at least two,

    |u_j−w| ≤ 2|w_j−w|+|w_{j−1}−w|.

Consequently `Σ |u_{j+1}−u_j|<∞`. By starting the
subsequence sufficiently far out and relabeling, all
velocities have magnitude at most `v′=(1+v)/2`, including
the first segment from O. Extend that first line to negative
times and convolve the path in time with an even nonnegative
smooth unit-mass kernel supported in `[-R,R]`. The resulting
c still starts at O, has speed at most v′, and has total
acceleration bounded by the sum of the velocity jumps.
Its distance from the polygonal path is at most R.

For `|s−t_j|≤R`, `|c(s)−x_j|≤2R`. The disjoint windows
in §1 therefore each contribute at least `Rh/C₀` to
the residence of `ρ+p` inside the **same** moving radius
4R tube. This contradicts [AT137](AMT-CONE-LAUNCH.md).
The choice of path is a proof device, not a prediction
algorithm or an imposed force.

### 3. Which initial current matters?

Every initial momentum pairing in the [launch proof](AMT-CONE-LAUNCH.md#2-a-cutoff-that-does-not-charge-outward-momentum)
is against a compact spatial gradient. Thus a locally
finite vector measure with zero distributional divergence
may be subtracted before the cutoff limit; smooth testing
extends to the C¹ gradients there by approximation. Only
the remainder needs finite incoming radial variation. In
particular on a flat common inertial rest slice with purely
solenoidal PP electric slot and zero symmetric momentum,
the skew momentum is a constant multiple of that slot
and its entire pairing vanishes. A varying material boost
does not in general retain that property.

The result bounds positive deviation energy in a fixed
volume, not pointwise field amplitude, wedge strength
without a speed cost, the energy of a ball growing with
t, or concentrations moving asymptotically at light speed.
It uses the same relativistic current and detector convention
as AT136–137, with no assumptions about Galilean transport.
Analytic deduction after `b4f42ea`.
