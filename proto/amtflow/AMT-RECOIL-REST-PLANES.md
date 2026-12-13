# At critical response can the cold boundary cross material rest planes?

## Freeze AT154

Set the cold hyperelastic coefficient to the endpoint h₀=1
of [AT152](AMT-RECOIL-REFLECTION.md). Use a regular moving
frame. Test every touching exterior ball, including nonsmooth
boundaries. Derive or refute support invariance under the
rest distribution, its implications for twist, integrable
slices, and finite-speed compact motion. Distinguish a
necessary support condition from evolution. Analytic only.

## Result · at the endpoint the support is saturated by rest-plane paths

Let K be the relative closed spacetime support of `(D,A)`,
not the set of strictly nonzero events. Under the
[AT152 assumptions](AMT-RECOIL-REFLECTION.md#1-bounds-needed-at-the-boundary)
with `h₀=1` and a locally Lipschitz material axis, K and
its complement are invariant under local flows tangent
to the material rest planes. In particular:

* A smooth twisting rest distribution cannot have a cold
  boundary where its twist is nonzero.
* For an integrable smooth distribution each connected
  rest leaf is either entirely in K or disjoint from K.
* Even without integrability, a compact forward support
  cone and a uniform sublight bound on the material axis
  cannot accommodate a sufficiently late occupied event
  on an unlimited future slab.

This does not assert that every point of K has positive
load, or that the characteristic boundary can actually
occur for these equations.

### 1. Every exterior ball normal is temporal in the material frame

The divergence estimates and the material reflection in
[AT152](AMT-RECOIL-REFLECTION.md#2-use-the-maxwell-energy-row-twice)
hold without dividing by `β=(1−h₀)/(1+h₀)`. At β zero
the test matrix near a cold boundary satisfies, in material
components `ξ=(τ,z)`,

    Q[ξ] ≥ |b|² τ²/4 + [(1−9a/2)D+|b|²/2] |z|²,
    ‖Q‖ ≤ C w²,      |∫ Q:∂²ψ| ≤ C ∫ w² |∂ψ|.

Thus a normal with nonzero rest-spatial part still gives
`Q[ξ]≥c w²` locally for nearby covectors. No smallness
of the time derivative of the frame is needed.

Let an open coordinate ball disjoint from K touch K at
X inside the domain. If its radial covector at X had
nonzero spatial part, take a smaller internally tangent
ball at X, centered on the same radius. Its closed ball
meets K only at X and can be kept inside the domain.
For a slight enlargement, all occupied points in the
enlargement are in the neighbourhood of X where that
radial lower bound holds: otherwise compactness would
produce a second contact. With Y the new center and L
the enlarged radius use `(L²−|x−Y|²)₊^k` as the
spacetime test. In the occupied cap `Q[x−Y]≥c w²`,
where the displacement is taken as a coordinate covector.
After removing `2k(L²−|x−Y|²)^(k−2)` the positive term
is at least `2(k−1)c w²`, the trace and gradient errors
at most `C(L²+L³)w²`. Large k contradicts contact, as
every neighbourhood of X contains an open nonzero part.
Hence the conormal annihilates all rest directions at X.

### 2. No smoothness of the support surface is required

Let V be any locally Lipschitz vector field with
`u♭(V)=0`, and x(s) a local integral curve starting in K.
In a small compact chart let `d(s)=dist(x(s),K)` using
the coordinate norm. Until the curve leaves the chart
use a nearest point y when d is small, chosen within
the domain. At positive distance the ball centered at
x(s) of radius d touches at y, so
`(x(s)−y)·V(y)=0` in coordinate components by §1.
Keeping that y as competitor at the next time gives

    D⁺ d² ≤ 2(x−y)·V(x) ≤ 2 Lip(V) d².

At d zero the upper right derivative is zero by bounded
speed. Gronwall gives invariance, and applying the same
argument to −V gives invariance of the complement and
the boundary by the local flow homeomorphisms. The result
concerns motion along a distribution in spacetime, not
physical propagation along spacelike curves.

For smooth u put `θ=u♭`. If `θ∧dθ≠0` at X, some rest
fields V,W satisfy `θ([V,W])=−dθ(V,W)≠0` there.
Their brackets together with the rest directions span
four dimensions. The local orbit is open: push W by a
small V flow, producing a transverse component to first
order, and compose that conjugated flow with three
independent rest flows. The inverse function theorem
then gives a neighbourhood in the orbit. A boundary
point cannot have such an orbit. At integrable patches,
ordinary rest flows instead connect every connected
leaf locally and hence by finite concatenation along
paths. These are alternatives for the geometry, not a
postulated foliation of a twisting medium.

### 3. A quantitative consequence of forward support alone

Suppose the domain is `t>0` on all three-space, with
`K⊂{|x|≤R+t}` in the chosen inertial bath and material
three-velocity `v=u_sp/u⁰` satisfying `|v|≤V_*<1`.
Starting from `(t,x)∈K` choose an outward unit spatial
direction n along x, arbitrary at zero. The vector field

    (dt/ds,dx/ds)=(v·n,n)

is tangent to the rest distribution. Its spatial radius
is `|x|+s` and its time lies in `[t−V_*s,t+V_*s]`.
If the path can continue to
`s>(R+t−|x|)/(1−V_*)` while its time stays positive,
it leaves the support cone, impossible. In particular an
occupied event must satisfy

    t(1−V_*) ≤ V_* (R+t−|x|).

This crude estimate alone has no large-time content for
`V_*≥1/2`. A sharper argument uses the **actual** path
time. If the path ever reaches the launch plane it must
do so at a limiting radius at most R, by the cone.
If it stays in positive time for all s it necessarily
outruns the cone by the upper time bound. A finite maximal
parameter cannot end at positive time, by local continuation
on compact sets. Hence it must approach time zero at
some `s_*≤R−|x|`, and the lower time bound requires

    |x|≤R,         t≤V_* (R−|x|).

Thus even an indefinitely available forward cone leaves
only a short shrinking region for possible support.
On a finite slab this sharpening needs enough future room
to avoid its upper boundary. No conclusion here assumes
that the solution is reversible.

These causal distances are measured in the same bath as
the prescribed forward cone. The local distribution result
is covariant: a joint boost transports the axis and K;
the coordinate balls were only test functions. A singular
axis, nonuniform approach to light speed, departure from
the closure bound or a change of the edge equations
requires a new test. Analytic deduction after `b22d264`.
