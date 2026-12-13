# Can a flux-independent mechanical subtraction preserve exceptional sound?

## Freeze AT235

Use [AT232's reduction](AMT-NULL-TWO-STEEP.md). Test
the covariant mechanical subtraction dictated by exact
zero-displacement decoupling. Check uniqueness within
the clock-wedge class, the loaded cone and cubic
emission under the new law, then perturb the conserved
longitudinal displacement at constant rates. Require
a quantitative test of genuine nonlinearity, including
the uniform-rate degeneracy. No artificial damping or
shock continuation. Analytic only.

## Result · exact zero-flux repair, failure under arbitrarily weak bias

There is a unique normalized subtraction depending on
the squared clock wedge that restores the two original
longitudinal pressure equations at zero displacement.
It keeps the loaded cone and leading detached emission.
But at **every sufficiently small nonzero longitudinal
displacement** the differential acoustic branch at
unit rates is genuinely nonlinear, already at first
order in the wave amplitude. Thus this repair depends
on which flux sector was used to derive it.

### 1. Integrate the stationary electric work

Use `n(E)=E⁴/[4(1−E²/2)]` and define locally

    e(x)+n′(e(x))=x,
    V(x)=(e(x)−x)²/2+n(e(x)).

Here the argument is **h times** the signed wedge
of [AT232](AMT-NULL-TWO-STEEP.md#1-exact-zero-flux-mechanics).
The inverse is odd, V even analytic, with

    V′=x−e,   V″=n″/(1+n″),   V‴=n‴/(1+n″)³,
    V(x)=x⁴/4+O(x⁶),

where derivatives of n are evaluated at e. In the
[AT229 action](AMT-NULL-TWO-CONE.md) subtract OURS

    V(h √(2 I(K))),         K=p∧r.

The square root is notation for the analytic function
of its square; no cusp or signed choice is introduced.
In the p frame K is purely electric, and in a
longitudinal chart `2I(K)=J²` exactly. At zero D
the action at stationary E therefore reduces to the
two pressure terms alone. Conversely if the residual
function of J leaves both reduced Euler equations
unchanged its second derivative must vanish, by a
plane variation with `δJ≠0` and `δ²J=0`. The affine
ambiguity is removed by evenness and normalization
at zero. This is uniqueness in the stated class,
not uniqueness among all exceptional systems.

### 2. Recheck the actual response

The scalar currents acquire the negative gradient
derivatives of this subtraction and the Hilbert stress
its negative metric variation with the same convention
as AT229. The gauge efforts and Gauss equations are
unchanged. Translation and both shifts remain exact
symmetries. To bound the new Hessian use the first
clock frame and `j=√(2I(K))`, `L_c²=|δp|²+|δr|²`
in Euclidean component norms. At the base event
the magnetic K slot is zero, `j≤1.21`,
`|δK|≤1.6 L_c`, `|δ²K|≤L_c²`. Hence at j nonzero

    |δj|≤1.6 L_c,      |δ²j|≤L_c²+2.56 L_c²/j.

The latter follows by differentiating the electric
square minus magnetic square and removing the radial
electric component. Since `|h j|<0.01`, `0≤V″≤1`
and `|V′(h j)|≤|h|j` by convexity of n. Thus the
absolute Hessian correction is at most
`(2.56+1.21+2.56) h² L_c² ≤ 7h² L_c²`, including
j zero by continuity. It fits the separate kinetic
and spatial margins in AT229 and costs at most
`21h² Z²` in [the plane test](AMT-NULL-TWO-CONE.md#3-uniform-estimate-at-the-loaded-light-boundary)
there. The positive clock margin remains above 0.92,
with the gauge and null terms unchanged. This is a
test of the modified action, not a claim resolved
by the old proof alone.

The subtraction is quartic at coincident rest and
does not depend on G. It changes neither the first
sound variation nor the cubic gauge source of
[AT230](AMT-NULL-TWO-EMISSION.md). The new cubic
clock source is confined to the primary sound support
at coefficient order, so the signed finite detector
and its `O_T(|δ|⁴)` field error persist under the new
symmetric chart. This does not require longitudinal
steepening to generate light.

### 3. Keep a constant nonzero displacement

For fixed longitudinal D the reduced action uses
`L−D E`, not L alone. Completing the square in E
gives, in addition to the two pressures,

    V(D+h J)−V(h J)−D h J−D²/2.

The last linear wedge term has no bulk variation
in the plane. At constant unit rates and zero spatial
gradients `E=e(D)`, so the state is loaded but strictly
in the causal chart for small D. The wedge stiffness
and its derivative there are

    A=h² V″(D)>0,      B=h³ V‴(D)=6h³ D+O(h³ D³).

The longitudinal pencil of AT232 has at this state
diagonal `(3λ²−1) Id` plus `A (−1,1)⊗(−1,1)`.
The common outgoing speed remains c; the differential
speed `λ=√((1−2A)/3)` is simple for D nonzero.
Normalize its gradient direction to `u=(−1,1)`,
rate direction `−λ u`, with `w=g₂` the simple
curve parameter. Differentiate the null eigenvalue
condition along this direction. At fixed λ the
numerator is the third variation of the reduced
action on that plane vector. The two identical
pressure contributions cancel by opposite signs.
J is affine along the plane line and `δJ=2`, so
the numerator is `8 B`. The λ derivative of the
pencil contracted with u twice is `12 λ`. Thus

    λ′(0)=−2 h³ V‴(D)/(3λ) ≠ 0.

All quantities use the exact nonzero displacement,
not an expansion divided by the closing speed gap.
E varies along this curve with derivative
`2h/(1+n″(e(D)))`, hence the actual optical load
also varies at first order for D nonzero.

For fixed D take a small smooth simple bump `w=ε f`.
The same characteristic map as [AT232](AMT-NULL-TWO-STEEP.md#3-observable-breakdown)
gives

    1/T_break = ε max[−λ′(0) f′] + O_D(ε²)

for positive ε and a profile with positive maximum
in this expression. The error is bounded by
`ε² sup |λ″| ‖f f′‖∞` on the regular simple curve.
The interval of that curve can shrink as D tends
to zero. This is a prepared infinite planar load,
not the compact zero-field launch. Exactly D zero
has the restored independent clocks instead.
All observers transform the entire apparatus and
the longitudinal flux sector together. No weak
continuation or physical admission follows. Analytic
deduction after `a106f97`.
