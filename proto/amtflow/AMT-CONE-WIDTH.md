# How long can compact flat PP support fit in a moving tube?

## Freeze AT275

Use [AT274](AMT-CONE-TANGENCY.md) on a finite
slab with compact spatial support, allowing singular
boosts. Check support slices versus energy traces,
directional convexity, squared enclosing radius,
translation at arbitrary fixed speed, thin endpoint
sets and the status of equality. Distinguish support
width from an energy-fraction detector. Analytic only.

## Result · a finite tube deadline even for singular boosts

Let K be the closed spacetime support of deviation
energy for the [flat PP current](AMT-CONE-TRACE.md)
on an open time interval times all of space. Assume
the current locally integrable and conserved, and
K uniformly spatially bounded on compact subintervals.
Unless empty, its sections K_t are nonempty compact
sets moving at Hausdorff speed at most one.
If the **entire** support stays within radius R
of a straight line of bath speed `v<1`, its duration
is at most

    2R/(1−v).

This is a length-of-time constraint on support,
not a bound on the fraction of energy in a tube.
There is no boost, pressure-tail or global future
hypothesis. The width comparison itself also has
a direct stress proof independent of the limiting
direction argument.

### 1. Which section?

If a closed ball on an interior slice misses K,
compactness gives an open cold collar. As in
[AT274 §1](AMT-CONE-TANGENCY.md#1-rule-out-a-timelike-contact-in-either-direction)
use the [AT273 domain result](AMT-CONE-DETERMINANT.md)
in either direction. A support event on another
slice cannot be farther from K_t than the elapsed
time: otherwise take such a ball about its spatial
position with radius strictly between that elapsed
time and the distance. This works also for empty
K_t. Interchange the slices to obtain the Hausdorff
bound and nonemptiness throughout.

Energy tested against compact spatial functions
has a continuous representative by first-index
conservation and integrable flux. Positivity gives
nonnegative measure traces by approximation from
ordinary times. Their supports lie in K_t; equality
is not needed or inferred from a vanishing energy
trace alone. A closed moving tube containing the
energy almost everywhere in spacetime contains K,
so no exceptional slice can evade the deadline.

### 2. A convexity inequality between two sections

Take a fixed vector V of length `v≤1`, center
`c(t)=c₀+Vt`, `α=(1−v)²`, and set

    R_V(t)=max_{x∈K_t}|x−c(t)|.

Then `R_V(t)²−α t²` is convex. Also
`max_{x∈K_t} n·x` is convex for each direction n.
For the first statement let

    f=|x−c(t)|²−α t²−L(t)

where L is the affine chord of `R_V²−α t²`
on `[a,b]`. It suffices to exclude positive f on
K between the endpoints. Write `m=S⁰ⁱ`,
`τ=tr_sp S−ρ=3p−e`. The exact contraction is

    S:∂² f /2 = τ + 2vρ − 2 V·m ≥ (1−v/3)τ.

Indeed `|m|²≤ρ(ρ+τ/3)` implies `|m|≤ρ+τ/6`.
The lower bound is strictly positive on load.
For any η positive test the scalar identity with
`(f−η)₊³`, cutting off spatially beyond support
on the compact slab and temporally in endpoint
collars where the test vanishes on support by
continuity. The normal term is nonnegative and
the curvature term strictly positive wherever
loaded and active. Thus `f≤η` on K and send
η to zero. For the directional assertion use
`f=n·x−L(t)` with the corresponding chord. The
curvature vanishes but the constant nonzero
covector has strictly positive S contraction at
every loaded point. These arguments avoid any
regularity or uniqueness of a maximizing position.

In particular for `a<t<b`,

    R_V(t)² + α(t−a)(b−t)
        ≤ [(b−t)R_V(a)²+(t−a)R_V(b)²]/(b−a).

At the midpoint this proves the stated deadline,
even from the two endpoint bounds alone. With
different endpoint bounds one can optimize the
intermediate time: for `v<1`,
`(1−v)(b−a)≤R_V(a)+R_V(b)` by dividing by
`(t−a)(b−t)` and minimizing (take a limit at
zero radii). For `v>1` the Hausdorff speed instead
gives `(v−1)(b−a)≤R_V(a)+R_V(b)` by the triangle
inequality. At light speed this argument gives
no finite deadline.

### 3. Equality and interpretation

Equality for two equal positive endpoint bounds
and `v<1` forces zero midpoint radius and equality
in the chord throughout by convexity. At such
a midpoint the support section is a singleton.
An absolutely continuous nonzero energy trace
there excludes equality. Spacetime integrability
alone does not say every trace has a density.
A single null trajectory parallel to V (any
direction at rest) through the midpoint saturates
the geometric bound. It is **not** an admissible
locally integrable loaded PP history. No sharpness
claim for actual solutions follows.

For a stationary tube this is at most one diameter
of light travel time. A localized core leaking
even a very small tail outside the tube is a
different question; use [residence estimates](AMT-CONE-RESIDENCE.md)
under their own hypotheses. R and V describe
the tube in the specified inertial apparatus;
changing the physical drift is not a coordinate
boost. Analytic deduction after `b2d9cdd`.
