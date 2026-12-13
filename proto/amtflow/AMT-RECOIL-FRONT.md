# Can a supercritical recoil packet have causal support in both directions?

## Freeze AT149

After [AT148](AMT-RECOIL-CRITICAL.md), test the full range
of constant nonnegative hyperelastic coefficients with a
moving [AT145](AMT-CONE-EDGE.md) cap. Complete the mixed
square for all temporal slopes up to a prescribed speed.
Seek a two-end support inequality, identify which direction
of propagation is excluded, and test compact Maxwell support
independently of any assumption of reversibility for the
full evolution. Analytic only.

## Result · every supercritical packet pays a superlight support cost

For `h>1` let `c_*=√((1+h)/(h−1))>1`. On every
compact slab `[t₀,t₁]` of the [AT5 coefficient equations](AMT-HYPER-PULSE.md)
define the directional edge

    R_n(t)=sup {n·x : D(t,x)>0 or b(t,x)≠0}

for a unit spatial n, with empty supremum minus infinity.
Then at all interior times

    R_n(t) ≤ max { R_n(t₀)−c_*(t−t₀),
                   R_n(t₁)−c_*(t₁−t) }.

Hence no nonzero compact packet of these entries has
two-sided unit-speed support propagation. With **forward**
unit-speed propagation alone its support must retreat at
least at speed `c_*` in every direction while it survives.
This result concerns edges of the specified coefficient
entries, not a theorem that every material signal or every
unobserved degree of freedom has that speed.

### 1. A positive normal contraction through a whole range of slopes

Use [AT148](AMT-RECOIL-CRITICAL.md) with the same first skew
and quadratic load, smooth and supported in a common ball
on this slab. The auxiliary tensor after Maxwell addition
has entries

    H=β D+|e|²,    m=−σ e×b,    P=(D+|b|²)I−e⊗e−b⊗b,
    β=(1−h)/(1+h),    σ=±1,    |e|²≤aD,    a=α³<1.

Use `ξ=(−s,n)` for any signed real slope s. Its contraction
with this tensor is exactly

    N=(1+βs²)D+(s²−1)(n·e)²+|b_⊥+σs(n×e)|².

Here `b_⊥=b−(n·b)n`. In particular for `|s|≤v` and
`1+β v²>0` when β is negative,

    N ≥ δ D + |b_⊥+σs(n×e)|²,
    δ=min(1−a,1+min(β,0)v²)>0.

For `s²≤1` the D coefficient after the slip bound is
at least `1−a+(β+a)s²`, so the two endpoints suffice.
The temporal entry may have either sign but `|H|≤(1+a)D`.
No lower bound on the full magnetic norm was introduced.

### 2. An interior edge cannot rise above the two endpoint cones

Let g be smooth in time, `|g′|≤v`, and strictly above
the directional edges at both endpoints. Set `f=n·x−g(t)`.
The positive part of f over the occupied set is separated
from both time ends if the inequalities hold on endpoint
collars. First assume these collars. Use `(f₊)^k` as a
test, with spatial cutoff outside the common support ball
and time cutoff inside the empty collars of the cap.
As in [AT146](AMT-CONE-HOLE.md#2-a-cap-wholly-inside-the-launch-patch)
the nonzero Hessian contraction on the occupied set is

    k f^(k−2) [(k−1)N−f g″ H].

For an integer k at least three sufficiently large relative
to `sup f₊`, `sup |g″|` and δ this is nonnegative and
forces D and the magnetic square in §1 to vanish wherever
f is positive. Hence e and `b_⊥` vanish there. Since
`div b=0`, `∂n(n·b)=0` there as well. Each positive
half-line along n reaches the exterior, so b vanishes.

There is an endpoint subtlety: smoothness does not ensure
empty time collars above a vanishing slice. The boundary
terms must be checked directly. Integrate the double
divergence on the closed slab against this same spatially
cut-off test without a time cutoff. The endpoint pairings
involve H, `H_t` and m only (integrate the mixed term
once in space). Where the test or its derivatives are
nonzero, D,e,b vanish on the endpoint slice; `D_t=0`
also holds if the slab endpoints are interior to the
smooth nonnegative history, or D is a sum of squares
of smooth velocities vanishing there. Consequently all
boundary terms vanish. We require this endpoint condition;
an arbitrary one-sided nonnegative scalar with a nonzero
initial rate at its zero was not needed here. The
[independent review](AMT-RECOIL-FRONT-REVIEW.md#which-branch-survives)
also checks that the boundary sign suffices for `β≤0`.
The zero-rate condition is automatic
on every closed subinterval of an open smooth history.

Take g approaching the maximum of the two lines in the
claimed estimate with v in place of `c_*`. Smooth the
maximum from above by convolution with an even compact
probability kernel and add a positive constant tending
to zero. This preserves the slope bound and makes the
endpoint inequalities strict. Empty endpoint radii can
first be replaced by arbitrary finite upper bounds. Pass
to the limit in the support inequality, then take v up
to `c_*`. For `0≤h≤1` all finite v are allowed; taking
v arbitrarily large recovers the entire short-slab
exclusion by one argument.

### 3. Directionality and what is actually ruled out

If forward propagation from **each** intermediate slice
gives `R_n(t₁)≤R_n(t)+(t₁−t)`, the second branch of
the maximum is strictly below `R_n(t)` whenever the latter
is finite. Thus only the first branch can apply. Adding
the backward unit-speed bound makes that branch impossible
too. A single loose light envelope from launch does not
imply these intermediate bounds.

Independently, a nonzero free Maxwell pair has two-sided
unit-speed propagation by its wave equations, so its own
directional edges cannot retreat faster than one. If the
tested combined support obeys the forward bound and its
initial edge coincides with that of the free pair in even
one direction, the two requirements contradict each other
immediately. If there is initial slack w between these
edges, the interval is at most `w/(c_*−1)` by the same
comparison. A load halo can matter. A pure load with
zero first skew need not be reversible on the evidence
of forward containment alone: an inward superlight
spherical wave illustrates retreat but alone violates the
integrated temporal balance. The [review's balanced control](AMT-RECOIL-FRONT-REVIEW.md)
uses two shells to keep that balance while the combined
outer radius retreats.

These are necessary balance tests in the inertial bath,
with the entire packet, launch and detector transformed
under a joint boost. They do not identify support of an
independent higher-order skew or prove that all solutions
of a larger system have a reversible initial-value map.
Analytic deduction after `0bbbf53`.
