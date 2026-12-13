# Can a lightlike cold edge satisfy projected solenoidal slip exactly?

## Freeze AT280

Repair the [AT278](AMT-CONE-NULL-BIRTH.md) reverse
construction by changing the symmetric solution
itself. Seek an exact planar similarity family
obeying first-index conservation, projected slip
divergence, the load budget and the [AT279 parcel
balance](AMT-CONE-PARCEL.md). Test matching order,
rest-space potential realization, optical speed,
rotational content and the cost in exterior data.
No imposed drift identification or discovery claim.

## Result · an exact local flat PP front passes the projected slip test

There is a nonzero local planar solution with a
cold null edge, exact first-index conservation,
zero projected spatial divergence of the slip and
an explicit local rest-space velocity split. The
tensor can have **any prescribed finite order of
continuous differentiability** through the edge.
It pays for this with a singular material axis,
an uncharged drift and nonzero spatially harmonic
slip on the open rest sheets. There is no rotation
in this solution. This changes the existence answer
for the local flat balances, not the positive gate
for a predictive seven-channel law.

### 1. Choose the similarity variable by the slip condition

Use the [AT278 null coordinates and normalization](AMT-CONE-NULL-BIRTH.md#1-null-slots-and-exact-construction)
`s=t−x`, `r=t+x`. Work near `s=0`, with `R=−r`
in an open interval compactly contained in `(0,∞)`.
The loaded side has s positive. Denote the
longitudinal unit spatial vector by N, so that
`u=(exp(−θ),exp θ)`, `N=(−exp(−θ),exp θ)`
in `(s,r)` components. Use an integer `P≥4` and
positive amplitude b for the constructed history.
Let

    z=b s^P R^(−Pλ),         exp(−2θ)=λ s/R,

with λ positive to be determined (not a Clebsch
potential). Then `z_s=Pz/s`, `z_r=Pλz/R`,
so `N(z)=0`. Any slip magnitude depending on z
alone has zero projected divergence: the transverse
directions are constant and `N·∇_N N=0`. This
choice adjusts the axis and load together instead
of changing an integration constant in the old K.

Set `U₁=(1/q−q)/λ` and choose the stress slots

    A=J^ss=(s/R) λ² U₁,       C=J^rr=(R/s) U₁,
    B=2−1/q−q,                J^sr=B+K,   J^rs=B−K,
    J^yy=J^zz=1/q−1,

with all other slots zero. The symmetric part
is exactly the moving PP form since `√(AC)=λU₁`
and `√(A/C)=λs/R`. Seek q and K as functions
of z. The two conservation equations, multiplying
the first by `R/λ` and the second by s, become

    λ U₁ + Pz(λ U₁′+B′−K′)=0,
     −U₁ + Pz(λ U₁′+B′+K′)=0.

Adding and subtracting determines

    2Pz(λ U₁′+B′)=(1−λ)U₁,
    2Pz K′=(1+λ)U₁.

Since `λ U₁+B=2(1−q)`, taking `1−q²` linear
in z solves these exactly with

    λ=1/(2P+1),       q=√(1−λz),        U₁=z/q,
    K=(1+λ)(1−q)/(Pλ).

For example `λ U₁′+B′=λ/q` and
`K′=(1+λ)/(2Pq)`. Thus both signs of the mixed
stress are fixed. The transverse equations vanish
by translation symmetry. Take the strip small
enough for `λz<1` and the budget below. No
small-amplitude approximation enters conservation.

### 2. Matching, proper current and optical geometry

For `s≤0` put `J=0,q=1`. On the loaded side
the nonzero slots are smooth multiples of powers
of s: A starts at `s^(P+1)`, C at `s^(P−1)`,
K and pressure at `s^P`, B at `s^(2P)`.
The C coefficient at that first power is
`b R^(1−Pλ)>0`. Thus `η+η J η` is C^(P−2)
but not C^(P−1) through the edge. No surface
term occurs in conservation. The family does
not claim one C∞ member. The material rapidity
diverges, with bath speed

    w=(R−λs)/(R+λs) → 1,       1−q=λz/(1+q) → 0.

In particular no [charged velocity bridge](AMT-CONE-DRIFT.md)
with finite constant applies. Directly the
[AT279 current](AMT-CONE-PARCEL.md) has

    j^s=λ√(s z/R),          j^r=√(R z/s).

Its divergence is `√(z/(sR))` times
`[λ(P+1)−(1−Pλ)]/2=0`. Both components vanish
at the edge, so the zero extension is conserved.
This checks the moving rest projection without
assuming a finite axis at vacuum.

For the reciprocal metric the forward null ray
has `ds/dr=λs(1−q)/[R(1+q)]`, the backward one
has `ds/dr=λs(1+q)/[R(1−q)]`. The former tends
to zero and the latter to infinity. Thus their
bath velocities tend to +1 and −1 respectively,
and `g^{ss}=−A` vanishes exactly at the edge.
The entire tensor tends to the cold value even
though the material speed tends to light. These
are exact metric rays, not an evolution symbol.

### 3. What the lift costs

As in AT278 the longitudinal rest slip is `V=K/(2α)`
along N. There is no spatial wedge. With background
speed and rotational velocity zero in this test,
the pointwise condition is

    |V|²/[α(1−q)] = (1+λ)²(1−q)/(4 P² λ² α³) < 1.

It holds on a nonempty sufficiently small strip
for every fixed b,P. Take signed longitudinal
`L=√(1−q−|V|²/α)` along N. This realizes the
ledger exactly. The planes orthogonal to u here
integrate to the sheets z constant. In coordinates
`(R,y,transverse z-coordinate)` on each such sheet
the induced baseline metric is

    (λs/R) dR² + dy² + d(transverse z-coordinate)²,
    s=(z/b)^(1/P) R^λ.

Indeed `dr=−dR`, `ds=λs dR/R` there. The oriented
distance `ξ=−∫√(λs/R) dR` along each sheet
(fixed lower integration endpoint) has `Nξ=1`.
Consequently `h=L(z) ξ` has projected gradient
L along N, and V is spatially constant in the
sheet's Cartesian distance coordinates. The
rotational Clebsch pair can be constant. This
realizes a **local** gradient plus solenoidal
split in the given frame. V is also locally
exact: a global decomposition that requires zero
harmonic slip or decay on a complete transverse
sheet is not supplied. In particular no asserted
velocity equality turns `L+V` into w.

This is a planar reverse solution with prescribed
incoming data, not a compact finite-work pulse or
a launch from a globally unloaded slice. It checks
neither the independent free-wave postulate for
skew nor the full connection equations. The
baseline apparatus and tensor transform jointly.
The parameters describe the history, not extra
coefficients in the stress. Analytic deduction
after `3912f5b`.
