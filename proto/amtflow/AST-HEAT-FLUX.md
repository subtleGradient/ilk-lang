# Can a finite-speed heat current carry an isolated returning pattern?

**Finite speed does not rescue dissipative delivery.** An isolated
return of the full state, even up to a shift, switches off a strictly
resistive heat current. It also switches off the reciprocal memory
force. A reversible current can evade that test: §5 gives an exact
localized circulation, but not a traveling hot spot. For the proposed
channel even local causality costs more than a sublight telegraph speed:
the heat momentum consumes part of the longitudinal sound-speed margin.

## Freeze · 2026-12-12

Before checks. Audit the pinned TeX and Lean for an actual thermal
current law, separately from energy flux, [shear relaxation](AMT-LOSS.md)
and equilibrium identities. Test a proposed covariant dissipative
heat channel against [R1](SC1-RELAX.md) and [AST-HEAT](AST-HEAT.md).
OURS except for explicitly cited statements. No physical campaign.

* Work in a conserved-label frame near homogeneous compressible rest,
  both SC-1 masses, positive absolute temperature and heat capacity.
  Include heat momentum, acceleration and the angular momentum ledger.
  Derive entropy production, longitudinal and transverse principal
  blocks. Predict that a sublight clamped telegraph speed alone does
  not suffice; test inertia loss, growing modes, a cone failure with
  positive inertia, a regular case and the saturated mechanical limit.
* Compare a strictly dissipative conducting channel to reversible
  second sound. Test exact returns under isolation, including a shift,
  against a relative entropy balance rather than assuming heat per
  label stays monotone. Seek a discriminator between nonzero transport,
  residual heat, and localization. Keep nonlinear assumptions explicit.
* Exact rational controls only; any diagnostic coefficients are not
  source data. Preserve failed tests. Do not promote a near-rest
  constraint to [admission](RELATIVITY.md).

## 1. Pinned audit

At [02617fb](https://github.com/lilalittle/asymmetric-tensor/tree/02617fb634d5f106eee3da2daedf8ab296c72378)
I find the following distinct claims in the TeX and Lean:

* [Preprint 533–544](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L533)
  (`03763ae`) gives a perfect part plus transverse trace-free shear.
  Contracting with u leaves no spatial energy current in that frame.
  “Israel-Stewart” there qualifies **shear** in a relaxation limit.
  The [Noether discussion 997–1010](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L997)
  separately assigns antisymmetric torque to a spin divergence. Neither
  passage evolves heat relative to a specified conserved label current.
* [CM 949–962](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L949)
  (`47f8eb0`) evolves stress and gives storage and loss moduli.
  [Lean v6.1 theorem 184](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L3739)
  (`34f36f4`), despite the name `cattaneo_maxwell_fourier_crossover`,
  **assumes** the two moduli and proves their difference and equality
  at effective Deborah number one. There is no thermal current in
  its arguments. The shear clock does not fix a heat clock.
* [Sheet 1541–1590](../../repos/asymmetric-tensor/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L1541)
  (`6ad25ed`) uses the first law and `ρ+P=Tσ` to discuss a temperature
  floor and cavity entropy; [FutureTargets 366ff](../../repos/asymmetric-tensor/AsymmetricTensor/FutureTargets.lean#L366)
  (`e035002`) treats the thermal and entropy scales. A freely varying
  conserved density generally adds a chemical term to that Euler
  relation. The [sheet 4358–4361](../../repos/asymmetric-tensor/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L4358)
  really does invoke `∂t U=D∇²U`, applied to geometric strain. Taken
  literally for positive D this is parabolic, with instantaneous tails;
  it supplies neither a causal energy-current equation nor a reciprocal
  heat balance for the material.

I found no closed second-sound or heat-conduction system there. A frame
with zero energy flux could still have label diffusion; that would
require its own law. Everything below is **our discriminator**, not a
parameter identification or a deduction that the source forbids flux.

## 2. One covariant completion and its exact balance

Flat `−+++`, light speed one. Keep `N=s u`, `∂·N=0`, `D=u·∂`,
`Δ=η+uu`, `a=Du`. Choose the label frame, no independent spin, and
a spacelike heat current q with `u·q=0` (not the spatial four-velocity).
Add to the [total η stress](AST-HEAT.md#2-reciprocal-work-not-a-passive-optical-display)

    T_new = T_total + u⊗q + q⊗u,             ∂_μ T_new^{μν}=0.

Use all three new momentum equations. Energy flux q in material rest
also contributes momentum q. Indeed the divergence of orbital angular
momentum `x^α T^{μβ}−x^β T^{μα}` is `T^{αβ}−T^{βα}`. Adding only
`q⊗u` would require compensating spin divergence, already in the boost
components. No such new spin law is assumed. With integrable excesses,
first moments and vanishing boundary torques, a shift b per exact
period requires `b×P=0` for conserved total momentum P, and the boost
charges give `b E=P period` for consistently rest-subtracted energy E.
The latter uses the symmetric stress, not chemical-subtracted energy
with an unchanged momentum.

Keep specific entropy `ζ(χ)` increasing and the positive-denominator
branch `d=s−U>0` of the [reciprocal law](AST-HEAT.md). Contracting
the new balance with u gives, **instead of** the old heat rate,

    d Dχ = Q − ∂·q − a·q,        Q=tr(A L)=2 tr(A²)/(μ τ_s)≥0,
    Θ=d/(s ζ′),                   ∂·(s ζ u)=(Q−∂·q−a·q)/Θ.

Here `τ_s` is the shear time; keep `L=γ⁻¹Dγ=2A/(μτ_s)`.
The four-divergence already contains one acceleration term relative
to the projected spatial divergence. Θ is the conjugate temperature
for this choice of entropy and energy exchange, not independently
prescribed calorimetry. In a field it need not equal `1/ζ′`.

Take smooth β positive and resistance R nonnegative. An Israel–Stewart
type **choice**, with no additional cross terms, is

    S = s ζ u + q/Θ − (β/2Θ) q² u,
    β Δ Dq + a + Δ∂ log Θ + (Θ/2) q ∂·[(β/Θ)u] = −R q.

The projection acts on the differentiated vector or raised gradient.
Contract the second line with q and apply the product rule:

    ∂·S = (Q + R q²)/Θ.                                      (1)

The last term on the left of the rate cancels derivatives of the
entropy correction, including expansion. Dropping it only works to
quadratic order about uniform rest. At constant background, `R>0`
corresponds to conductivity `κ_h=1/(RΘ)` and relaxation time
`τ_q=β/R`; hence `β=τ_q/(κ_h Θ)`. `R=0` at fixed β removes drag,
not inertia. A damped wave sometimes called second sound still has
positive production; the distinction here is **resistance**, not the
name of the wave.

These identities are conditional on smooth solutions in the regular
domain. Flux can cool a parcel. Neither `χ≥0` nor positivity of d
is proved invariant. For a two-sided tangent use an interior thermal
state, not the boundary `χ=0`. In particular the gradient of Θ can
differentiate the field; the advected-heat principal symbol cannot
be imported at nonzero field.

## 3. Compressible rest: the coupled speed test

Linearize at homogeneous rest, relaxed memory, `F=q=0`, proper density
s, enthalpy density `w=e+p`, temperature `Θ>0`. Background coefficients
below are constant. Write `r=δs/s`, `b=sΘ δζ`, velocity v and deviatoric
momentum stress π. For a general equilibrium energy `e(s,ζ)` take
`p=s e_s−e`, `Θ=e_ζ/s`, so the same mixed derivative appears twice:

    δp=K r + H b,              δ log Θ=H r + C b,
    K=s p_s|ζ,   H=s Θ_s|ζ / Θ,   C=Θ_ζ|s /(s Θ²)=1/(s c_v Θ).

Here `c_v=∂χ/∂Θ|s` for additive heat, or specific heat at fixed
density in general. Require `K,C>0`, `KC>H²`. For the actual additive
[R1 energy](SC1-RELAX.md) at rest,

    w=(m₀+χ)s+s²,     K=s²,     H=0,     μ=αs²,   α=1/137.

Nonzero H is a comparison equation of state only. The linear equations
in the material sector are

    r_t=−div v,              b_t=−div q,
    w v_t + q_t + ∇(K r + H b) + div π = 0,
    v_t + β q_t + ∇(H r + C b) = −R q,
    π_t + 2μ dev sym ∇v = −π/τ_s.

The Maxwell perturbation decouples at zero field. The sign of π is
for momentum flux. The last line is the linearized R1 strain rate
with relaxation, not an additional second shear stress. Multiplication
by the conjugate variables gives the quadratic availability

    2ℰ = K r² + 2H r b + C b² + w|v|² + 2v·q + β|q|² + |π|²/(2μ),
    ∂tℰ + div[δp v + (δ log Θ) q + π v] = −R|q|² − |π|²/(2μτ_s).

In particular the time matrix on each velocity-current pair is
`M=[[w,1],[1,β]]`. Positive inertia requires `wβ>1`, or
`w τ_q>κ_h Θ`. The homogeneous zero-momentum mode satisfies
`(β−1/w) q_t=−R q`: below threshold it **grows** for positive R,
including the acceleration-coupled instantaneous limit β zero.
At equality the time matrix is singular. This is a rest stability
test, not a finite-energy homogeneous packet on full space; the
positive simple growth root in each polarization persists for small
nonzero wave numbers by continuity.

For the principal part let `z=speed²`. Eliminating r,b and π at
nonzero speed gives `det(B−z M)=0` with

    longitudinal B = [[L,H],[H,C]],     L=K+4μ/3,
    transverse   B = [[μ,0],[0,0]],     z_T=μ/(w−1/β).

The frozen longitudinal modulus agrees with [SC1-CONE](SC1-CONE.md).
The energy identity symmetrizes the first-order system, including the
zero modes, when M and the thermodynamic Hessian are positive.
Consequently all rest-frame material speeds are at most one iff
`M−B≥0` in both blocks. The longitudinal condition implies the
transverse one here (`L>μ` and `KC>H²` make the difference positive).
Explicitly,

    w≥L,        β≥C,        (w−L)(β−C)≥(1−H)².                (2)

For strict interior speeds take strict inequalities. In additive R1,
`β≥C+1/(w−L)` for `w>L`. No finite β works at mechanical saturation
`w=L`: a nonzero coupling to heat momentum pushes a mode outside the
cone. A different equation of state would need precisely `H=1` there.
Holding v fixed externally instead gives `β b_tt+R b_t=C ∇²b`,
which misses the entire last inequality. Positive entropy production
alone guarantees neither positive inertia nor a causal cone.

### Exact controls

[Rational rest-block check](shatter/ast_heat_flux_check.py), freeze
`def1ded`, ran nice 15 on tosh, lane `amt-split-resume`. For `s=1`,
`χ=1/4`, both masses, the full five-variable longitudinal and
three-variable transverse determinants match the reductions including
zero factors (six distinct rational speed samples, degree at most
five; H zero and 1/5 longitudinally). The following **diagnostic**
values use `H=0`, `R=1`; all have `C/β<1`.

| β | C | exact result for `m₀=1/2`, then `1` |
|---|---|---|
| 3 | 1/2 | determinant margin in (2) `2797/3288`, `6907/3288` |
| 1 | 1/2 | positive inertia but margins `−2071/3288`, `−1249/3288` |
| 1/3 | 1/6 | homogeneous growth rates `21/5`, `9` |
| `1/w` | `1/(2w)` | singular for each mass |

All predicted controls passed. A negative margin with M positive
gives a generalized eigenvalue above one by the Rayleigh quotient.
These tests do not establish a nonlinear causal domain.

## 4. What an isolated return forbids

Fix a homogeneous background, temperature `Θ₀>0`, chemical potential
`λ₀=w₀/s₀−Θ₀ζ₀` and lab time direction. Form the relative current

    I^μ = T_new^{μ0} − Θ₀ S^μ − λ₀ N^μ + p₀ δ^μ₀,
    ∂·I = −(Θ₀/Θ)(Q+R q²).

It vanishes at background. Its material density starts at ℰ to
quadratic order there: the stress contributes `2v·q` and the entropy
flux subtracts one `v·q`. No global coercivity is needed for the
return test. Assume full-state return after a finite period up to a
spatial shift, integrable endpoint `I⁰`, and vanishing integrated
cutoff flux at infinity. This avoids subtracting two infinite absolute
entropies. Integration over the slab cancels the translated endpoints.
Thus (1) requires `Q=R q²=0` throughout. This argument also works for
any nonnegative total production, but only excludes currents outside
its zero set. A returning silhouette, exported entropy or a bath
does not supply these hypotheses.

With strictly positive resistance, `q=0`, `A=0`, `Dγ=Dχ=0`, and
the flux equation imposes the extra equilibrium condition

    Δ∂ log Θ = −a.

Thus the old [zero-production restrictions](AST-HEAT-RETURN.md#1-what-a-return-switches-off)
apply wherever their other assumptions hold. In particular a regular
field-free R1 return with the [kinematic shell hypotheses](SC1-RECURRENCE.md)
has resting velocity, relaxed strain and uniform density. At rest
the new condition forces uniform Θ and, on a strictly monotone
caloric branch, uniform χ. **Even the old static localized heat
remainder disappears.** In a field Θ can depend on optical work and
`A=0` need not mean isotropic strain. Do not infer uniform χ there.
Nor does zero q alone exclude advected energy in a moving medium.

## 5. Reversible escape and its limit

Take `R=0` identically, regular constant β, uniform equilibrium with
`u=(1,0)`, `F=0`, and a smooth compact, time-independent solenoidal
spatial q. This solves the **nonlinear equations specified here**:
`div q=0`, the only extra momentum density is static, there is no
extra spatial stress at rest, and the projected rate and entropy
production vanish. Amplitude may be arbitrarily small. For example
`q=curl(f n)` for constant unit n and a smooth compact bump f gives
`∫q=0`, `∫x×q=2n∫f` by parts. The excess availability is
`β|q|²/2`. This is genuine localized returning circulation in this
closure, with no net flux through a closed surface or change in stored
heat. It needs a free transverse current; an irrotational thermal
potential would exclude it. Additional quadratic stresses in another
reversible theory could change the solution.

**Nonlinear field-free classification.** In fact this is the only
kind of residual current in this completion. Keep the isolated return
of §4, full-space far rest with q tending to zero and χ tending to
a constant, the squared-velocity shell bound and regularity of
[SC1-RECURRENCE](SC1-RECURRENCE.md), finite positive R1 shear mobility,
`F=0` and `R=0`. Equation (1) still gives `A=0`, hence `Y=I` and
`Dγ=0`. Differentiating `γ=s^(2/3)h⁻¹` now gives zero shear rate
independently of `Dχ`. The [kinematic divergence](SC1-RECURRENCE.md#3-a-second-divergence-excludes-both-expansion-and-rotation)
therefore still forces `u=(1,0)`. **Replace** the final momentum
step of that proof. At rest the exact balances are

    ∂t s=0,      ∂t q=−∇(s²/2),      s ∂t χ=−div q.

The second right side is static. At any fixed point the values of q
at integer periods are bounded, being samples of the initial profile
at spatial translates. Linear growth is impossible, so s is uniform
and q static. The same argument applied to χ gives `div q=0` and
static χ. The flux law then forces uniform Θ (β is a state function),
hence uniform χ on a strictly monotone caloric branch. For nonzero
shift even q vanishes by its spatial tail. Thus this reversible escape
permits circulation but no recurrent delivery into storage. A model
with a separate carrier stress or nondissipative shear need not obey
the three reduced balances and kinematics used here.

**Linear cross-check.** Keep finite R1 shear
relaxation and finite quadratic energy on full space. An exact return
up to translation forces `π=0` by the energy identity, even at zero R.
Then `dev sym ∇v=0` gives `v=0` by the injective Fourier symbol at
nonzero spatial frequency and spatial L². Hence r is static. For
additive R1, momentum gives `q_t=−K∇r`; bounded L² for all periods
forces `∇r=0`. The thermal rate then gives `∇b=0`, and `div q=0`.
Only the static transverse current survives; a nonzero shift excludes
even that by spatial L². Thus allowing reversible second sound does
not by itself give a returning compressive pulse.
