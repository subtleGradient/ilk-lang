# Independent audit of AT285 · can incoming data preserve the edge?

## Freeze

Target: [AT285](AMT-INVERSE-COLLAR.md), Git blob
`d910f3e3ce205d2548b31ed9ea3de8be9ffc07cf`. Exact analytic check in
flat spacetime, light speed one. No simulation or physical admission.

Reconstruct both ray signs, weights, quantifiers and launch traces. Test
pure incoming data, the limiting source coefficient and mixed scalar
signs. Independently derive the general barotrope reduction and check
one-sided regularity, local vorticity transport through arbitrary vacuum
sets, interior contamination and source smallness. Allow boosts without
a vacuum limit. Reject by counterexample or false identity; mark unresolved
any step requiring stronger hypotheses than stated.

## Verdict · passes, including initially incoming motion

The outgoing estimate rules out even data with **zero outgoing component**
at launch: the incoming component would force a positive outgoing one
before the ray reaches a region where both must vanish. The argument is
local to a full spherical collar. It needs neither a global potential nor
an irrotational interior.

### Both signs and the endpoint control

Write `U=⟨B⟩`, `V=⟨c·x/r⟩`. Integrating the divergence on a shell gives
`U_t−V_r=2V/r+⟨F⟩`; the radial projection gives `V_t−U_r=⟨D_r⟩`.
Thus for `H=U+V`, `G=U−V`, both nonnegative, the geometric term in
both transports is **the same** `2V/r`. The errors have magnitude at
most `κU/r`. Put `p=1+κ/2`, `s=1−κ/2>0`. Along the indicated rays:

    r′=−1:   (r^p H)′ ≤ −s r^(p−1) G,
    r′=+1:   (r^p G)′ ≥  s r^(p−1) H.

In `|r−R|<w<R`, `0<t<T`, the first line integrated from launch kills
both components for `R<r+t<R+w`. For `0<δ<min(w/3,T/2)` the second
ray from `R−δ` ends at `(2δ,R+δ)`, with incoming foot `R+3δ`.
Its final G is zero. Integration forces initial G and the integral of
H to vanish. This includes pure incoming `G(0)=0`. The shell equations
hold weakly away from the origin; each linear characteristic coordinate
change gives absolutely continuous restrictions on almost every line
by W¹,¹ slicing. Continuity extends the first conclusion to the open
wedge **before** using the second family, and the second to all launch
radii in range. Zero U and pointwise positivity kill the full form.

The strict bound is sharp for this lemma. Take smooth nonnegative f
supported up to R and positive just inside it, `B=f(r+t)`, `c=B x/r`.
Then `H=2B`, `G=0`, `D=0`, `F=−2B/r`. This satisfies the endpoint
bound throughout the collar and keeps its initial inner edge nonempty.
It is a null, sourced example, not a conserved timelike barotrope.

### Scalar sign changes

Under `X≥0`, every zero of `φ_t` kills all of `dφ`. On a compact
coordinate segment the folded form is Lipschitz: for opposite signs
bound each endpoint by its distance to an intervening zero times a
Hessian bound. For equal signs use the original gradient estimate.
Thus closure and weighted divergence hold on the sign regions and
almost everywhere on their complement by the zero-set derivative
property. There is no sign sheet. At the support sphere of the **full**
initial gradient, `dφ=0` implies `dX=0`, including time. Smooth positive
`a(X)` gives `|F|≤B(|∂t log a|+|∇log a|)` and `D=0`, uniformly enough
for `κ=1` after shrinking. An integral in time with constant initial
potential, as in [AT283](AMT-INVERSE-EDGE.md), would generally miss the
initial spatial form here.

### General pressure and the launch boundary

Use signature `−+++` and orient the unit axis to the future. With
`d=E+P`, `T⁰⁰=E+d[(u⁰)²−1]≥E`. Hence a small-stress collar selects the
local inverse of `3P−E` (slope two), irrespective of other branches.
For `P=E+αE²+O(E³)`, the subtracted integrand in AT285 is
`3α/4+O(E)`; smooth divisibility follows by factoring E from d and
again from the vanishing numerator. Thus `h²/E→1`, `a→2`, smoothly.
On load put `n=d/h`. Then

    n′/n=1/d,                    h′/h=P′/d,
    div(nu)=[u(E)+d div u]/h,
    i_u db=−(h/d)[d (∇_u u)♭ + d_rest P].

Both brackets vanish by conservation; `d_rest` denotes projected
differentiation. For inverse pressure `P=E/(1+E)` the normalization
gives `h²=[1−(1+E)^(−2)]/2`, only a constant rescaling of
[AT284](AMT-INVERSE-KELVIN.md).

For `M` as in AT285, each tested m lies between zero and `2B²`.
On smaller boxes a Taylor step of length ℓ against a derivative gives
`|∂m|≤m/ℓ+Cℓ`. Spatially take `ℓ=√m` for small m. Near launch take
`ℓ=min(t,√m)` in time when `0<m<t`; if capped at t,
`m/t≤√m/√t`. For `m≥t` a bounded derivative suffices. Interior zeros
have zero derivative. Subtracting the estimates for the two combinations
bounds the mixed-entry derivatives by `CB` spatially and
`CB(1+t^(−1/2))` temporally. Differentiating `B` and `−M⁰ⁱ/B` on load
therefore costs at most the same bounds without B, since `|M⁰ⁱ|≤B²`.
On lines crossing vacuum the endpoint differences are bounded by the
integrated majorant up to the first and from the last zero. This proves
absolute continuity through arbitrary zero sets, including the launch
trace. No reflection or uniform boost estimate is required.

### Why interior curl cannot enter in time

On load `Z=u/u⁰` is locally C¹,¹ and `db` locally Lipschitz.
`i_Z db=0` fixes the temporal components from the spatial ones, and
Cartan's identity gives zero Lie derivative. In local flow coordinates
the pullback is constant (weak time derivative zero, then continuity).
Invertibility preserves the zero/nonzero distinction. Thus
`I=1_{db≠0}` transports with `j=nu`, even though I need not be continuous.
Its weighted initial trace on loaded collar patches is zero by transport
from the initial slice, not by continuity of the indicator.

Cutting `Ij` off at `j⁰≤ε` leaves only loaded patches on compact test
supports. The divergence error is bounded by
`C 1_{ε<j⁰<2ε}|∂j⁰|`, integrably dominated by the preceding estimates
since `j⁰=aB`. Removing the cutoff preserves conservation with zero
initial term in the collar. A smooth increasing cutoff of
`ρ−t−|x−x₀|` pairs with this future causal current with nonpositive
directional derivative. Balls of radius ρ contained initially in the
collar thus have zero shrinking-ball content. Choose ρ below the margin
of a smaller collar and `t<ρ/2`; these balls cover it. Nonzero db on
load would persist on an open patch of positive current, impossible.
On vacuum the weak derivatives of b and j vanish almost everywhere.

Finally the initial exterior makes all spatial stress derivatives zero
at R. Conservation gives `∂t T⁰⁰=0` there, so the one-sided squeeze
`0≤E≤T⁰⁰` gives `E_t=0` too. Hence `d log a=0` there and the same
source estimate applies. This excludes the stated regular launch;
it does not decide edge vorticity, weaker stress regularity, or whether
any particular exchange can sustain a solution.
