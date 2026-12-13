# Small releases: free scalar radiation and decay of mechanical energy

**Analytic freeze · 2026-12-12 · `048b5b8b88be0f12615259b820fbbe75b15ced22`.**
OURS. Take the **sine** law of [C3](AST-CUBIC.md), both material masses,
α = 1/137, fixed positive proper τ, [R1](SC1-RELAX.md) and the strict
[Q1 potential](AST-CHARGE.md). Work on bath slices of flat `η=(−+++)`,
`c=1`, on R³ after switch-off, without boundary work. Test strong
energy scattering, escape of mechanical energy to arbitrarily low
frequencies, and residual heat. This is a conditional PDE result, not
[physical admission](../../.tasks/task-shatter-relativity.md) or a campaign.

**Yes, conditionally.** No extra high gradients, initial spatial moments
or absolute time integral of the L² scalar force are needed. Neutral
preparation need not mean zero charge at release or at infinity. The
small parameter here is **total excess energy above the bath**, not
distance to a binding orbit.

## Hypotheses and balances

Use the variables and bounded compensator of [Cubic loss](AST-CUBIC-LOSS.md):
`n=sΓ`, `δ=s−1`, `a=n−1`, `j=T_material^{0i}`, `Z=dev L`,
`X=(a,j,Z)`, `Λ=|D|/⟨D⟩`, `d²=‖Z‖₂²+‖Λ(a,j)‖₂²`. Assume a global
compatible intact smooth solution, localized enough for the balances,
on the near-rest branch with, uniformly for `t≥0`,

    ‖(δ,v,Z)‖_{W^{1,∞}_x} + ‖∇Z‖₃ + ‖χ‖∞ ≤ ε,    χ≥0.

Take ε sufficiently small for the law, inside the C3 acoustic domain.
These are continuation assumptions. Smoothness includes finite scalar
Strichartz norms on compact time intervals (alternatively use the
local strong energy solution class). No small scalar sup norm is assumed.

Write `M` for scalar mass, `w=m+1`, E for canonical scalar energy and

    H = sin(φ)δ³/3 + sin(ψ)δ⁴/4,    A = (cos(φ)δ³/3, cos(ψ)δ⁴/4),
    B = E + ∫[T_material^{00} − (m+1/2) − w a],    0≤B≪ε².

The rest pressure increment is `sH_s−H`. The material divergence
`−A·∂^νU` cancels the scalar divergence, so B is constant. The positive
gap `M²−3g²/(16λ)>0`, Sobolev and C3's bounded coefficients give

    ‖(U,U_t)‖_{H¹×L²}² + ‖X‖₂² + h(t) ≲ B,    h=∫nχ,
    B−E−h ≍ ‖X‖₂² ≍ ‖(δ,v,Z)‖₂²,               h′=∫R≥0.

Indeed subtracting `nχ` leaves `sχΓ(Γ−1)` from heat; the interaction
costs `O(ε(δ²+|v|²))` against the positive cold and shear quadratic.
Thus `h→h∞` and `∫∫R≤B`. The two-endpoint compensation in
[Cubic loss](AST-CUBIC-LOSS.md#compensation-without-differentiating-a-scalar-coefficient)
now gives directly

    sup d ≲ √B,    ∫₀^∞ d² dt ≲ B,    ‖Λ(δ,v)‖₂+‖Z‖₂ ≍ d.

In that proof the flux term `|U|δ²` can be replaced by `Cδ²`,
and `f=−A·∇U` has the same bound. No charge correction, `δU` tube
or unweighted spacetime cubic estimate is required.

## Half a derivative on the force

Split δ smoothly at unit frequency into low l and high b. Then
`‖l‖₆+‖b‖₂≲d`, `‖l‖₂≲√B`, `‖∇b‖∞≲ε`. The Lipschitz ball estimate
gives `‖b‖∞≲ε^{3/5}d^{2/5}`. Suppressing bounded factors (take
`ε,d≤1`), interpolation of the **high part** gives

    ‖b‖₄ ≲ d^{7/10},    ‖b‖_{8/3} ≲ d^{17/20},    ‖b‖₁₂ ≲ d^{1/2}.

For l, interpolation gives only `‖l‖_{8/3}≲d^{3/8}`. Estimating
`l²∇b` with the gradient in L∞ would lose too much time decay.
Instead split the **source** by which amplitude dominates.

Choose a smooth homogeneous degree-zero cutoff θ on `(l,b)≠0`, equal
to one for `|b|≤|l|` and zero for `|b|≥2|l|`. Set `A₁=θA`,
`A₂=(1−θ)A`, extending both by zero at the origin. Then

    ‖A₁‖₂ ≲ ‖l‖₆³ ≲ d³,
    |A₂| ≲ |b|³,   |∇A₂| ≲ |b|² (|∇l|+|∇b|) + |b|³ |∇U|.

The cutoff derivative costs one inverse power only where the sizes
are comparable; the products extend C¹ there and at zero. This is
a decomposition of an estimate, not a change to the law. Consequently

    ‖A₂‖_{4/3} ≲ d^{21/10},
    ‖∇A₂‖_{4/3} ≲ ε ‖b‖_{8/3}² + ‖b‖₁₂³ ‖∇U‖₂
                  ≲ d^{17/10} + d^{3/2}.

The last term differentiates the cosines. Interpolating in space gives
`‖⟨D⟩^{1/2}A₂‖_{4/3}≲d^{9/5}`. Since `(9/5)(4/3)>2`,

    ‖A₁‖_{L¹_t L²_x} + ‖⟨D⟩^{1/2}A₂‖_{L^{4/3}_{t,x}} ≲ B^{3/2}+B^{9/10}.

Both norms have vanishing tails. Directly estimating `‖b‖₆³` gives
only `d^{9/5}` in L¹ time, which the compensated bound does not pay for.

## Energy scattering

Let `Ω=(M²−Δ)^{1/2}`. The equation is

    U_tt + Ω²U = g|U|²U − λ|U|⁴U − A.

For clarity, the standard 3D free Klein–Gordon estimates used here are
`‖exp(±itΩ)y‖_{L^q_t L^r_x}≲‖Ω^σ y‖₂` for
`(q,r,σ)=(4,4,1/2),(3,6,2/3),(5,10,1)`. These follow by dyadic wave
Strichartz at high frequency (kernel bound `CN³/(1+N|t|)` by angular
integration or nonstationary phase), Schrödinger decay at bounded
frequency by nondegenerate curvature, and square-function summation.
At low frequency use spatial Bernstein from the Schrödinger admissible
pair at the same q. Constants may depend on the fixed mass.

Dualizing the first estimate bounds `∫_I exp(±itΩ)A₂ dt` in L² by
`C‖Ω^{1/2}A₂‖_{L^{4/3}(I×R³)}` (equivalent multiplier norm above).
This is precisely the energy-profile increment for the forced wave,
using `U_t±iΩU`. Composing with the other free estimates and restricting
to retarded times by Christ–Kiselev (`4/3<3,5`) gives the same forcing
bound into `S=L³_tL⁶_x ∩ L⁵_tL¹⁰_x` for U. L¹L² inputs use Minkowski.
Thus on every prefix, with uniform constants,

    ‖U‖_S ≤ C(√B + B^{9/10} + B^{3/2} + ‖U‖_S³ + ‖U‖_S⁵).

Continuity closes `‖U‖_S≲√B`. Both self-interactions now lie in L¹L².
The profile increments on every tail tend to zero, hence there is a
free **linear** doublet W with

    ‖(U−W,U_t−W_t)‖_{H¹×L²}(t) → 0.

Free massive waves tend to zero in `L⁴_x,L⁶_x` and in energy on each
fixed bounded region, by smooth frequency-localized approximation,
stationary phase and energy density of such data. Thus `E→E_free(W)`
and scalar charge tends to the free charge by continuity. Scalar
energy decays **locally**, not necessarily globally.

## Why the mechanical conclusion is global

Integrability of d² alone misses mass drifting toward `k=0`. Project
the exact constant-tangent equations of [Cubic loss](AST-CUBIC-LOSS.md)
onto `|k|≤1` with projection P. Their residual fluxes F,G,J and
memory remainder N are in `L²_tL²_x`, and `f∈L²_tL^{6/5}_x`.
In particular `‖|D|⁻¹ f‖₂≲‖f‖_{6/5}` by dual Sobolev.

Restart at time T. The homogeneous part from `PX(T)` tends strongly
to zero in L² as `t→∞`: the tangent energy plus small compensator
gives `C exp(−c|k|²(t−T))` on this band, then use dominated convergence.
For the zero-data forced part Y the same frequency energy integrated
over the band gives

    ℰ(Y) ≍ ‖Y‖₂²,
    ℰ′ + c(‖∇Y‖₂²+‖Y_Z‖₂²)
        ≤ C(‖(F,G,J,N)‖₂² + ‖|D|⁻¹ f‖₂²).

Indeed flux derivatives and f pair against one derivative of Y.
N pairs with `Y_Z` in the basic energy and with a differentiated
momentum in the compensator. Young's inequality absorbs both.
The right side has arbitrarily small tail as `T→∞`, proving `PX→0`.
Along some times tending to infinity `d→0`, so also `(1−P)X→0`
along that sequence. But `B−E−h` has a limit. Coercivity forces

    ‖(δ,v,Z)‖₂ → 0,        B = E_free(W) + h∞.

The uniform Lipschitz bound also gives uniform spatial decay of these
amplitudes in time. No gradient decay or return of the label map follows.

**Heat is different.** In material coordinates `D_tχ=R/n` with
`D_t=∂t+v·∇`. Pulled back by the flow, χ increases to a limit strongly
in L¹ of initial label mass `n(0,x)dx` by monotone convergence.
This does not locate the heat in fixed spatial coordinates. For example,
if additionally `∫‖v‖_{W^{1,∞}}dt<∞`, flow maps converge uniformly
to a bi-Lipschitz map with uniformly controlled inverses; approximation
by continuous compact data then gives Eulerian L¹ convergence of χ
to the transported limit. Arbitrary small static heat profiles already
solve the resting equations. Neither removal of that mode nor global
smooth continuation has been proved.
