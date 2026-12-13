# Does deposited heat bias the measured core velocity?

## Freeze CP5

For [CP4](AST-CUBIC-TARGET.md) test whether a fixed nonzero heat
deposit forces a floor on the accuracy of [CT3](AST-CUBIC-TRACK.md).
Use the actual R1 heat transport, not a stationary background
subtraction. Require a center constructed from instantaneous fields,
no extra stored tracer, full signed work accounting and explicit
control of both the flux and production term. Test a translating
reference as well as standing, without assuming its preparation.
Analytic only, conditional on the material estimates.

## Result · no accuracy floor from the heat already present

Use the proposed flat η bounded C3 law at fixed positive M and τ.
Let `ρ,J` be the full bath-relative energy and flux of CT3, including
the subtraction of the background and `(m+1)` times excess label
current. Write `v` for material velocity, `Γ` its Lorentz factor,
`n=sΓ`. In this same bath frame form

    A=ρ−nχ,       F=J−nχv,       ∂t A+div F=−R.

Here `R=s u·∂χ=μ|dev B_el|²/(2τ)≥0` by [R1](SC1-RELAX.md#3-a-conserved-current-not-just-a-heat-counter).
The subtracted current is the four-vector `sχu`, not a separately
conserved energy. In particular the [thermal stress](SC1-RELAX.md#L110)
contributes `nχΓ(1,v)` to the original current, leaving exactly
`nχ(Γ−1)(1,v)`. Removing all thermal inertia or dropping the spatial
flux would give a different identity. The construction uses only the
instantaneous state. The total conserved excess is still `∫A+∫nχ`.

Write `A=ρ_f+A_m`, `F=J_f+F_m` with f the canonical scalar sector.
On the small material branch,

    A_m ≍ |δ|²+|v|²+|Z|²,       |F_m| ≤ C A_m,       R ≤ C_τ A_m.

The first is [recoverable coercivity](AST-CUBIC-HOLD.md); the
second follows from CT3's cancellation of linear velocity in the
cold flux, with the remaining thermal flux bounded by its remaining
density. The last uses `|dev B_el|≤C(|Z|+|v|²)` by the rest-frame
conversion. These are local estimates, with no bound on heat
derivatives. A stationary hot patch at rest with relaxed shape thus
contributes zero to A and F, as required.

Suppose the scalar data stay uniformly close to the moving minimizing
set at fixed charge q and reference velocity V, and `D=∫A_m` stays
uniformly small. For standing CP4 these are precisely the conditional
outputs of [its final estimate](AST-CUBIC-TARGET.md#5-match-to-the-conditional-tracking-test).
For nonzero V this is an implication only. Set `W=∫A` and
`E_*=Γ_V I(q)`. By compactness modulo translations, at any chosen
small θ, first fix radius r for the exact set and then take both
errors sufficiently small. On every slice

    |W−E_*|+|∫F−V E_*| ≤ θ E_*,       ∫outside B_r(y) A ≤ θW

for some y. No heat term independent of D appears. Use [CT3's
convex center](AST-CUBIC-TRACK.md#2-a-center-from-energy-alone)
with density A and radius r. Its unique center X lies within `2r`
of y. With `G=∇Φ(X−x)`, `H=D²Φ(X−x)`, differentiation of `∫GA=0`
now gives

    (∫H A) X′ = ∫H F + ∫G R.

The positive sign is important: loss on one side moves the center
away from that side. Cutoffs pass to the limit since `|G|≤5r`,
`0≤H≤I` and all three densities are integrable. The matrix on the
left dominates `(1−θ)W I`. Thus almost everywhere

    |X′−V| ≤ C θ + 5r C_τ D/[(1−θ)W].

Given any positive speed tolerance, choose θ first, r next, and
**only then** the allowed D. This order avoids any assumption about
the rate of decay of tails with radius. The ball of radius `3r`
contains at least `(1−θ)W−D` scalar energy. At fixed law the
standing CP4 family therefore admits arbitrarily accurate conditional
tracking without reducing the already deposited heat with the
tolerance. This measures a core of scalar and recoverable energy,
not the centroid of all supplied work. The required smooth interval
has no proven uniform duration. Analytic result after `62fee28`.
