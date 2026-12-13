# Which material directions must approach a flat PP support edge?

## Freeze AT274

Use [AT273](AMT-CONE-DETERMINANT.md) on interior
support contacts independent of launch. Treat both
time directions, all causal types of supporting
normal and arbitrary pressure tails. Test whether
local boundedness of boosts alone excludes a cold
exterior and what a compact pulse would require
at null and timelike fronts. Analytic only.

## Result · only lightlike material limits tangent to the edge can pay

In an open spacetime domain use the locally
integrable [flat PP deviation current](AMT-CONE-TRACE.md#1-hypotheses-and-the-mixed-slot-cancellation)
with first-index conservation. Let K be the closed
relative support of `ρ dx dt`. Suppose a C² function
f has a local maximum on K at an interior spacetime
point P of the domain, `P∈K`, with nonzero
`df(P)=(a,z)`. Then:

* `|a|≤|z|`. No timelike normal is possible.
* Some essential limiting material velocity n from
  loaded points approaching P satisfies
  `|n|=1`, `a+z·n=0` and
  `∂²f(P)[(1,n),(1,n)]≤0`.

Consequently **locally bounded material boosts alone**
exclude a nonempty open cold patch adjacent to any
load on a connected domain. No q margin is needed.
This strengthens [AT3](AMT-EMPTY-BALL.md) for open
patches; the [AT272 positive-measure result](AMT-CONE-COLD-SET.md)
has separate regularity requirements.

### 1. Rule out a timelike contact in either direction

If the normal is timelike, put P at the origin
and reverse time if needed so `f_t<0`. The level
is a graph `t=G(x)` with `G(0)=0`, `|∇G|≤b<1`
in a small neighborhood. Support lies above it.
At time `−h`, for small h positive, a closed
ball of radius `R>h` with `bR<h` lies strictly
in the open cold set, even with a small time
collar. On this ball the [AT273 launch test](AMT-CONE-DETERMINANT.md)
applies: cut a scalar test off in the earlier cold
collar to obtain the zero-extension identity there.
No separate vanishing of the skew is required.
Equivalently S extended by zero across that slice
has zero double divergence locally since S was
already zero in the collar. Time reflection preserves
the symmetric form with reflected spatial velocity
and the same q. The open inner light cone includes
the origin, contradicting support.

### 2. Quantitative selection at a non-timelike normal

Subtract the maximum value and penalize by
`g=f−f(P)−δ|X−P|²` with δ positive and X inertial
spacetime coordinates. Use a small fixed ball
where `dg≠0`. On K the layer `−s<g≤0` lies
within `√(s/δ)` of P and has positive μ mass
`M(s)` for `μ=ρ+p` and every sufficiently small s.
The [smoothed ramp identity](AMT-CONE-QUANTILE.md#1-change-the-mass-used-to-order-the-layers)
works with a spatial or temporal level coordinate
since dg is nonzero. Cut off in the empty active
collar of the ball. In particular

    ∫_layer S(dg,dg) ≤ C_δ s M(s),
    ∫_layer S:∂²g ≤ 0.

The second sign follows from the nonnegative
level term in the ramp identity for almost every
s, then by continuity of the volume term. Since
`tr S≤3μ` in Euclidean components and
`|dg−df(P)|≤C_δ√s` on this layer, positivity
also bounds the μ-weighted mean of `S(df(P),df(P))/μ`
by `C′_δ s`. Exactly,

    S(df(P),df(P))/μ
      = (a+z·w)² + (1−|w|²)(|z|²−a²)/(1+q).

For a spacelike normal this forces both the mean
squared normal mismatch and the mean `γ⁻²` to be
`O_δ(s)`. For a null normal the unit direction
`n=−a z/|z|²` is unique and
`|w−n|²≤2(1−n·w)`. The mean squared velocity
distance is then `O_δ(√s)` by Cauchy–Schwarz.
These means use μ, not a count of grid cells.

For either type pass along a sequence of layers
to a weak probability limit of `(w,q)` on the
compact closed unit ball times `[0,1]`. Its support
consists of unit tangent velocities by the preceding
estimates. At those velocities `S/μ` extends
continuously to `(1,n)⊗(1,n)` independently of q.
The second sign therefore gives at least one
limiting n with `∂²f(P)[(1,n),(1,n)]≤4δ`.
Such directions are essential cluster values:
every neighborhood receives positive loaded measure
arbitrarily close to P. This cluster set is closed,
so sending δ to zero proves the claimed sign.

### 3. Consequences and limits

If the connected domain contains both an open
cold set and support, choose a cold point near
their relative boundary so its nearest support
point is closer than the domain boundary. The
negative squared distance from the cold point
has a nonzero supporting differential there.
The unit limiting velocity contradicts any local
boost bound. This needs no regular front.

For a regular side written `f=n₀·x−Vt−h` with
unit spatial n₀ and support on `f≤0`, a limiting
material direction must have normal component V
and tangential magnitude `√(1−V²)`. At `|V|=1`
it must be exactly `V n₀`. At a stationary side
the required limiting motion is purely tangential
at light speed. These are limiting requirements
on the material axis, not an imposed velocity
at vacuum or a demonstrated PP rotational mode.
Normals, null tangents and the sign on tangents
transform with the whole apparatus; the coordinate
rates use a fixed test ball and bath. The result
neither constructs such a singular pulse nor
excludes all unbounded boosts. Analytic deduction
after `3b0216c`.
