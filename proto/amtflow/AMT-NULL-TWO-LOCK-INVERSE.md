# Which norm controls actual locked state on a single visible rate slice?

## Freeze AT260

Test a whole-slice stability estimate for the locked
law from F, signed temporal stress and first rates.
Use [AT259](AMT-NULL-TWO-LOCK-HIDDEN.md) to test
necessity of the extra low-frequency field measurement.
Track the Gauss projection, potential source terms
and sufficient spatial smallness. Separate uniqueness
from forward stability and specify which field slots
actually need inverse derivatives. Analytic only.

## Result · a two-sided energy-distance estimate on the image

Only the **longitudinal electric** value and rate
need the additional inverse-derivative measurement,
besides the signed energy rate. In particular a
separate stored phase is unnecessary on this weak
whole-slice class. The observation topology, not
just the list of recorded entries, matters.

### 1. Observables and neighborhood

Use [AT250](AMT-NULL-TWO-LOCK.md) in mass units
and the original F. Set

    V=(p−dt,r−dt,F,z),        z=χ−φ,
    ρ=T⁰⁰−T⁰⁰_rest,           E=E_F,
    Π=∇Δ⁻¹ div,               E_L=Π E.

Π is the orthogonal spatial longitudinal projection.
For two smooth compatible histories take δ as their
difference on the same bath slice and define

    N=‖δF‖₂+‖δρ‖₂+‖δρ_t‖_Ḣ⁻¹
       +‖δE_L‖_Ḣ⁻¹+‖δE_L,t‖_Ḣ⁻¹.

Assume V in L² and, on each history,

    ‖V‖∞+‖V‖₃+‖∇V‖₃≤d

for sufficiently small d depending on the nonzero
h and the regular chart. Then

    C⁻¹ ‖δV‖₂ ≤ N ≤ C ‖δV‖₂.

The L² distance here is equivalent to the square
root of the relative convex Hamiltonian distance
in canonical variables on a sufficiently small
chart, by [AT229](AMT-NULL-TWO-CONE.md), the positive
lock potential and bounded local coordinate inverses.
The extra L³ assumption compared with AT241 is
substantive: it pays for undifferentiated products
in negative norm. No bound on the actual support
radius is required.

### 2. Exact divergence identities and their linear parts

Write `u=p₀−1`, `v=r₀−1`, `g=p_sp`, `l=r_sp`.
The energy and total flux are **unsubtracted** except
for the rest constant. Their expansions are

    ρ=3(u+v)+R₀,           T^{i0}=−(g+l)_i+R_i.

Indeed the linear clock flux follows from the
pressure stress; the G stress and potential have
no linear part and the overlap has higher order.
All R vanish to second order in V. The exact
energy conservation law gives

    ρ_t=div(g+l)−div R_sp.

Similarly the actual displacement has expansion

    D=E−h(l−g)+R_D.

This is the electric slot of G plus the nonlinear
effort, with the lower-entry convention of AT229.
Gauss, compatibility and propagation of Gauss give

    E_L=h∇z−Π R_D,
    ∂t E_L=h∇(v−u)−Π ∂t R_D.

Thus measuring the transverse field rates is not
needed for this inverse. No elliptic projection
appears in the evolution; the identities concern
the measurement of compatible slices.

### 3. Bound the source terms before inverting

All undifferentiated remainders have L² differences
at most `C d ‖δV‖₂` by Taylor, and their differences
in `Ḣ⁻¹` obey the same bound by `L³·L²⊂L^(6/5)`
and dual Sobolev. In particular this controls R_D
at the low frequencies needed for z.

For its time derivative use the exact regular
first-order system, including `z_t=v−u`, to write

    V_t=Σ A_j(V)∂j V+S(V),        S(0)=0.

Here the source includes the two signed restoring
terms transformed by the regular time inverse.
Consequently `∂t R_D=Σ C_j(V)∂j V+B(V)` with
`C_j(0)=0`, `B=O(|V|²)` smooth. The B difference
has the same negative-norm bound just proved.
For each differentiated product use

    ∂j[C_j(V₁) δV] − [∂j C_j(V₁)] δV
        + [C_j(V₁)−C_j(V₂)] ∂j V₂.

The first term costs `d sup‖C_j′‖ ‖δV‖₂` in the
negative norm; the other two each cost at most
`C_S d sup‖C_j′‖ ‖δV‖₂` by dual Sobolev. This
establishes the same estimate for `δ∂t R_D`
without assuming a derivative bound on the difference.

### 4. Diagonalize by sums and differences

By Plancherel `‖∇f‖_Ḣ⁻¹=‖f‖₂` and
`‖div w‖_Ḣ⁻¹=‖w‖₂` for a curl-free L² vector.
Drop the remainders in §2 temporarily. The five
terms of N then measure exactly the sum

    ‖δF‖₂ + 3‖δ(u+v)‖₂ + ‖δ(g+l)‖₂
       + |h| ‖δz‖₂ + |h| ‖δ(v−u)‖₂.

The missing spatial difference is
`δ(l−g)=(δE_L+Π δR_D)/h`, so its L² norm costs
at most `(‖δF‖₂+C d ‖δV‖₂)/|h|`. Combining
the exact identities gives
`‖δV‖₂≤C_h N+C′_h d ‖δV‖₂`. Choose the chart
with `C′_h d<1/2`; the opposite inequality follows
directly from the same estimates. These arguments
also show finiteness of the homogeneous norms by
comparison with rest. No infrared regularization
has been used.

The [AT259 quarter-cycle pair](AMT-NULL-TWO-LOCK-HIDDEN.md)
satisfies these smallness assumptions for large L:
the physical L³ size is `O(L^(−1/2))` and spatial
derivatives are smaller. Removing the field-value
negative norm from N loses uniform control there.
At release the opposite rate profiles instead have
identical ρ, zero flux, zero F and z, so omitting
the electric rate also fails. The relative signs
are not a choice of gauge. The measurement is tied
to the same jointly boosted bath and hypersurface.
This proves equivalence on the image, not a local
tensor evolution law, admissibility of arbitrary
records, or a general well-posedness theorem in
the measured norm. Analytic deduction after `48f712c`.
