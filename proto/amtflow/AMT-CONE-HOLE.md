# Does a cold patch protect its full inner light cone?

## Freeze AT146

Use the [AT145](AMT-CONE-EDGE.md) cap argument with temporal
boundary data in an arbitrary cold initial ball. Allow
unbounded boosts, uncontrolled skew and no outer spatial
support. Seek a finite-slab domain result for the deviation
energy with pressure bounded relative to laboratory energy.
Check the smoothed apex, strict versus limiting speed, and
whether launch momentum is required. Analytic only.

## Result · a finite-slab vacuum domain without a rapidity bound

Suppose a ball of radius R has zero initial deviation
energy and the initial momentum has zero distributional
divergence there. For the flat PP whole current, if q
is locally bounded away from zero up to launch then
energy remains zero in

    0<t<T,      |x−x₀|+t<R.

There is no hypothesis on support elsewhere, the total
energy, the subsequent lifetime beyond T, or the size of
material boosts. This is a vacuum support result, not
uniqueness for two nonzero histories. The proposed weaker
`p≤Cρ` hypothesis alone fails the normal estimate; that
extension remains open.

### 1. A timelike normal controls the Hessian error

Use [AT136 notation](AMT-CONE-RESIDENCE.md#1-statement-and-scope)
and the [AT137 initial weak identity](AMT-CONE-LAUNCH.md#1-boundary-condition-and-estimate)
only for compact tests inside the spatial ball and before T.
Use `q≥q₀>0` on each compact test support, so `p≤ρ/q₀`.
This is a hypothesis on the actual history, not a numerical
floor or a modification of the law.

For a covector `ξ=(−h,z)`, `h≥σ>1`, `|z|≤1`,
write `w=u_sp/u⁰`. The symmetric contraction obeys

    S(ξ,ξ)=(ρ+p)(h−w·z)²−p(h²−|z|²)
           ≥ e(h²−|z|²).

The last inequality follows by going to the material rest
frame: the squared time component there is at least the
timelike norm squared. Moreover `p h²` in the negative
term cannot cancel the large-boost response unless p
is comparable to ρ. For an explicit bound set
`b=(1−1/σ)²/2`. If `p≤bρ`, the first formula gives
`S(ξ,ξ)≥b h²ρ`. Otherwise `p>bρ` and `p=e/q`.
To bound e below relative to ρ in this second case
requires care: `p≤Cρ` alone does **not** bound q
away from zero when the lab density is unbounded. Under
the stated q hypothesis `e≥q₀ bρ`, so in both cases

    S(ξ,ξ) ≥ c ρ,      c=b min(σ²,q₀(σ²−1))>0.

The distinction is real. At fixed `h=σ`, `|z|=1`,
choose material velocity `w=z/σ`. Then the covector
is purely temporal in that rest frame. As q decreases
to zero `S(ξ,ξ)=e(σ²−1)` remains bounded whereas
`ρ=e+(e+p)/(σ²−1)` diverges. The ratio `p/ρ` stays
bounded. This is an algebraic countertest to the estimate,
not a solution with a propagating vacuum violation.

### 2. A cap wholly inside the launch patch

Fix any event in the claimed open region. Choose σ just
above one, `R′<R` close to R, a time `T′<T` after the
event and positive ε,δ sufficiently small that

    f=R′−√(|x−x₀|²+ε²)−σ t−δ/(T′−t)

is positive at the event. Its positive region on `0≤t<T′`
is spatially inside the initial ball and ends strictly
before T′. Its spatial gradient has length at most one
even at the center and its negative time derivative is
at least σ. On the closed nonnegative set the ordinary
Hessian of f has finite norm, say M. The test constants
ε and δ smooth the apex and close the future end; they
do not alter the physical data or propagation speed.

Use the spacetime gradient of `Φ=(f₊)^k`, extended by
zero after the cap, for an integer k at least three.
This C² scalar is admissible by approximation. At launch
the temporal pairing vanishes by zero energy, the spatial
pairing by zero momentum divergence on the ball. The
bulk integral of `S:∂²Φ` must therefore vanish. In the
positive set it is

    k f^(k−2) [(k−1) S(df,df) + f S:∂² f].

The Euclidean component matrix S is positive semidefinite,
with trace `2ρ+3p−e≤(2+3/q₀)ρ`. Thus the bracket is
at least `[(k−1)c−R′ M(2+3/q₀)]ρ`. Choose k to make
this strictly positive wherever loaded. Consequently
there is no energy in the cap. Every event of the strict
cone belongs to such an open cap, giving the result by
a countable subcover. Local weak continuity of the
energy traces follows directly by testing the first
conservation equation with compact spatial functions.
No assertion at the characteristic boundary was used.

In particular a compact initial energy support with
locally solenoidal momentum throughout its complement
gives the **actual set** enlarged by radius t, not just
its convex hull: center the initial ball at each exterior
detector and use its distance to the support. This
requires the q condition, unlike [AT143](AMT-CONE-PLANES.md),
but no global future. The statement carries the initial
slice and inertial apparatus together under boosts.

### 3. Why the initial energy trace alone is insufficient here

For the conservation equations with arbitrary skew, take
a local rest patch `e=λ t`, `q=1−λ t/P_c`, `p=e/q`
for a positive constant λ and short time, with

    J⁰ⁱ=λ x_i/3,    Jⁱ⁰=−λ x_i/3,    Jⁱʲ=p δ_ij.

Then `∂t e+∂i Jⁱ⁰=0` and `∂t J⁰ⁱ+∂j Jʲⁱ=0`.
The energy trace vanishes but the launch momentum
divergence is λ and energy appears immediately. This
control violates the PP slip identification at cold
rest. It isolates the extra trace information needed
when using only the symmetric constitutive form. For a
regular truly unloaded PP patch with zero velocity and
wedge the whole deviation trace vanishes instead.
Analytic deduction after `13fc86d`.
