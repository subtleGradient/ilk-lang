# How much must the magnetic field change to restore an orthogonal chart?

## Freeze AT121

Use a smooth regular rank-failing patch of [AT119](AMT-WEDGE-STANDING.md).
Seek a positive repair cost in spatial W¹,¹ on a fixed
neighbourhood using finite magnetic line transport instead of
second derivatives. Do not require uniform derivative bounds,
nonzero field floors or bounded hidden velocities for the
comparison sequence. Include nodes, escape, multiple local
charts and the scope of implications for small-amplitude
evolution. Analytic only.

## Result · a positive first-derivative cost without a resolution cutoff

Fix a smooth divergence-free target B at a regular point
where [AT119's three restrictions](AMT-WEDGE-STANDING.md#1-intrinsic-derivative-test)
are independent. On any fixed open neighbourhood U of that
point there is a constant `c>0` such that every smooth
magnetic field b on U with a regular orthogonal representation
as specified below satisfies, in the same rest units,

    ∫_U (|b−B|+|∇b−∇B|) dx ≥ c.

This costs only **one** spatial derivative in the comparison,
even though the pointwise test uses two. No bound on b or
its derivatives across competitors, or on their potential
amplitudes, is assumed. The derivative and length units in
the norm refer to the same chosen bath coordinates throughout.

### 1. A finite line test

Use a ball compactly inside U with B nonzero, and denote its
local line flow by Φ_s, `dΦ_s/ds=B(Φ_s)`. This parameter is
not physical time. For a starting point x define

    T_s(x)=D_x Φ_s,       M_s(x)=T_s⁻¹ T_s⁻ᵀ.

On the initial normal plane restrict M_s as a bilinear form
on covectors. At zero its value and first two derivatives
are precisely `H₀,H₁,H₂` of AT119 since a transported
covector satisfies `p′=−(∇B)ᵀp`. Hence for some small
`s₀>0` the three restrictions at `0,s₀,2s₀` are independent.
Indeed subtract the first row and take the first and second
forward differences divided by `s₀,s₀²` respectively, then
pass to zero. Fix these times and write `T=2s₀`.
Choose a smaller closed start ball D of positive volume
such that the target paths through T have a common positive
distance d from the outer boundary. Independence holds
uniformly on D. By continuity it persists if the initial
normal vector b(x) is sufficiently close to B(x) and the
competitor flow matrices at the three times sufficiently
close to the target matrices. Fix a common positive tolerance
η for those perturbations by compactness, small enough also
to ensure `b(x)≠0`. This tolerance defines an open mathematical
condition on a fixed target, not a floor imposed on any data.

For an orthogonal pair the gradients at x are independent
covectors in that initial normal plane. Each is transported
by inverse transpose under the b flow, so orthogonality
at the three times would give one common annihilating
`sym(p⊗q)` for all three matrices. This contradicts the
open condition. A path starting at nonzero b cannot touch
a zero in finite parameter while it stays inside the ball,
by uniqueness for each smooth b.

The argument works for a single chart or an atlas carrying
consistent unordered gradient lines along the path. In
particular ordinary charts of the same smooth rotational
velocity `r=λ dβ` suffice: on overlaps where r is nonzero,
the β line is the r line, and orthogonality fixes the other
line in the plane. Continuity extends agreement across
zeros of r because an open zero set would force `b=0`.
This argument does not grant consistency to unrelated
chart choices giving only b on disjoint short segments.

### 2. One controlled path suffices

Let Ψ_s be the competitor flow, stopped for estimates at
its first exit from the outer ball or at T, whichever is
earlier, denoted by τ(x). For starts in D put

    e(x)=|b−B|(x)+∫₀^τ (|b−B|+|∇b−∇B|)(Ψ_s x) ds.

Every competitor is divergence free as a spatial wedge
(or assume this explicitly on U). Before exit each fixed-s
map on surviving starts is injective and volume preserving.
Consequently

    ∫_D e(x) dx ≤ (1+T) ‖b−B‖_{W¹,¹(U)}.

This uses the indicator of **survival** at s, not the
volume of points after stopping. No assumption about a
common existence time outside U is made.

Let `L= sup |∇B|`, `K=sup |∇²B|` on the outer ball.
Gronwall compares trajectories through τ:

    sup |Ψ_s x−Φ_s x| ≤ exp(LT) e(x).

For `exp(LT)e(x)<d` the competitor therefore reaches T
without exit. The integrated difference of derivative
coefficients along those paths is at most

    δ=(1+K T exp(LT)) e(x).

Variation of constants for the two matrix equations gives
`sup |DΨ_s−DΦ_s|≤δ exp(LT+δ)` in operator norm: use the
target propagator bound `exp(L(s−r))` and competitor bound
`exp(Lr+δ)` at intermediate r. This does not replace
`∇b` by a uniform norm.

Choose `e₀>0` so at `e=e₀` the three quantities
`exp(LT)e, e, δ exp(LT+δ)` are strictly below `d,η,η`
respectively. No start can have `e(x)≤e₀` by §1. Integration
therefore proves the claim with `c=e₀ |D|/(1+T)`.

### 3. Consequence for a leading wave

For any fixed nonzero magnetic phase of [AT119](AMT-WEDGE-STANDING.md),
an orthogonal velocity lift of `b_ε` would also lift
`b_ε/ε` by dividing λ by ε. Thus

    ‖b_ε−ε B‖_{W¹,¹(U)} ≥ c |ε|.

In particular returning a remainder little-o of the wave
amplitude in this norm cannot restore the radius chart.
The same holds on bounded U for H¹ control by Hölder.
No L²-only gap, second-derivative lower bound, or theorem
for arbitrary weak charts is asserted. The proof compares
spatial data on a common rest slice transformed with the
observer, not particles or signals following magnetic lines.
Analytic deduction after `4b2445e`.
