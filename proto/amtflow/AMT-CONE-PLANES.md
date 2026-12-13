# What flux can cross a moving null plane?

## Freeze AT143

Use the [AT142](AMT-CONE-NULL.md) spacetime limit under
the finite momentum remainder assumption. Test a smoothed
positive part of `n·x−t−h` with a large spacetime cutoff.
Resolve angular atoms parallel to n, the initial mixed-slot
pairing, and the recovery of finite-time support from compact
traces. Distinguish energy support from a hyperbolic evolution
law. Analytic only.

## Result · an exact half-space sum rule at every orientation

For the [AT142](AMT-CONE-NULL.md) class with a finite
initial momentum remainder j, write `n` for any unit spatial
vector, `u=n·x−t` and `ℓ=(−1,n)` for its null covector.
Then the pushforward of the nonnegative spacetime measure
`S(ℓ,ℓ) dx dt` by u has density

    H_n(h) = ∫_{n·x>h} (dρ₀−n·dj)

with respect to dh. In particular **every** one of these
open half-space integrals is nonnegative. If ρ₀ and j are
supported on a compact set K, the entire energy at every
later time is supported in the closed t-neighbourhood of
the convex hull of K. There is no assumed support cone
or compactness of the future skew field in this statement.

### 1. Test the whole future at once

Take a smooth nonnegative compact test f on the real line
and define

    F(u)=∫ (u−h)₊ f(h) dh.

Thus F is convex, zero far to the left, at most linearly
growing, with bounded derivative and `F″=f`. Use a smooth
nonnegative spacetime cutoff χ equal to one on the unit
ball, zero beyond radius two and radially nonincreasing.
Take the [launch gradient test](AMT-CONE-LAUNCH.md#1-boundary-condition-and-estimate)
of `χ_L F(u)`, `χ_L=χ(t/L,x/L)`. The initial contribution
tends to

    ∫ F′(n·x) (dρ₀−n·dj).

The gradient falling on χ costs a bounded function supported
on an escaping annulus, so the finite launch measures suffice
without a first moment. A solenoidal initial subtraction
is made before removing the cutoff.

The bulk Hessian gives `χ_L f(u) S(ℓ,ℓ)` and two error
terms. The main term increases to its full integral by
positivity. In [scaled variables](AMT-CONE-NULL.md#1-retain-the-vertex-in-the-limit)
`X=(s,y)`, `U=n·y−s`, the errors integrated against S_L
are the contractions with

    L⁻¹ F(LU) ∂²χ(X),      2 F′(LU) ℓ⊗∂χ(X).

The first tends uniformly on the annulus to
`U₊ (∫f) ∂²χ`, which vanishes on all limiting rays.
For the second, merely asserting pointwise convergence
of `F′(LU)` would not justify the limit at a possible
angular atom at n. Instead fix a small positive δ.
On `U≤−δ` this term vanishes for sufficiently large L.
On the remaining closed annular region `U≥−δ`, matrix
Cauchy–Schwarz bounds the integral in absolute value
by a fixed constant times

    [∫_{annulus, U≥−δ} S_L(ℓ,ℓ)]^(1/2)
    [∫_{annulus} tr_E S_L]^(1/2).

Both measures are positive. The second factor is bounded,
and the limsup of the squared first factor is bounded by
the limiting measure of the closed region. Send δ to zero.
The only surviving direction on `U≥0` is ω=n, where
`ℓ·(1,ω)=0`. Thus even an atom contributes zero.

This proves the identity by Fubini on the initial slice.
The density is locally bounded, and its right continuity
in h upgrades almost-everywhere nonnegativity to every h.
Left limits give the closed half-space version as well.
No pointwise trace of S on an exceptional null plane
has been presumed.

### 2. Recover a support bound

If both launch measures are supported on K, take
`h_K(n)=max_{x∈K} n·x`. For `h>h_K(n)` the right side
vanishes. Hence `S(ℓ,ℓ)=0` almost everywhere on
`n·x>t+h_K(n)`. For the [flat PP stress](AMT-CONE-TRACE.md#1-hypotheses-and-the-mixed-slot-cancellation)
this contraction is

    (e+p) (−u_material⁰+n·u_material,sp)².

A future timelike material vector cannot annihilate this
null covector, even though a sequence of boosts may make
the factor arbitrarily small. Thus ρ is zero there.
Take a countable dense set of directions and use continuity
of the support function. The intersection of the remaining
half-spaces is exactly `conv(K)+closed_ball(t)` by convex
separation. Weak continuity of energy tests supported
strictly outside this moving set gives the result at every
trace time. If the entire initial momentum is solenoidal,
one may take K to be the initial energy support alone.

This gives a necessary outer bound for a **global** solution
under the pressure and energy hypotheses, using its future
asymptotics. It is not a proof of initial-value uniqueness,
local dependence on arbitrary changes of data, propagation
of a pure skew perturbation or retention of interior holes.
In particular [AT3](AMT-EMPTY-BALL.md) still obstructs a
loaded solution with a cold exterior under its extra local
regularity bounds. The launch slice and null covector belong
to the same inertial apparatus; joint boosts transport both.
Analytic deduction after `9ac30c0`.
