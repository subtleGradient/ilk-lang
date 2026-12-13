# Independent AT34 audit: heat left after exact shape return

## Analytic freeze

Check [AT34](AMT-MEMORY-HEAT.md), working blob `d54438769e63`,
against [R1](SC1-RELAX.md) and the [AT33 reader](AMT-MEMORY-RADIAL.md).
Use exact identities and small-data existence, no numerical tolerances.

1. Shoot directly for relaxed shape. Reject perturbative cancellation,
   an irregular center, exterior tails or loss of timelike access.
2. Check strict production against zero drive, local mechanical power,
   integrated work and two distinct profiles at equal cost.
3. Test the free equations including heat gradients and both endpoints
   of the drive. Compare the full quiet record with the actual energy.
4. Derive the forced right response and a tensor discriminator. Distinguish
   matching a spatial load from matching a prescribed four-force. Flag
   extra reader or evolution assumptions. This is not a campaign or
   [relativistic admission](../../.tasks/task-shatter-relativity.md).

## Verdict · passes for the stated mechanical reader

### Return without using stress as a shooting variable

Write `ρ=r²`, `B=1+gu+hv`, `A=B+gz+hw`, so the speed is `r B_t`.
The inverse body metric has radial entry `Γ² A²` and transverse
entry `B²`: in the inverse motion the radial label gradient has
time component `−r B_t/A` and spatial magnitude `1/A`. Thus
`sΓAB²=1`, which also verifies label conservation. For positive
stretches define

    d = log(C_r/C_t) = 2 log(Γ A/B),     x = log(γ_r/γ_t),
    Δ = exp[2(d−x)/3] − exp[−(d−x)/3].

The subscripts here denote principal entries. Unit determinants
fix both matrices from their ratios. Subtracting their natural
metric log rates and squaring the deviator in [R1 §2](SC1-RELAX.md#2-state-and-algebraic-rates)
gives, at fixed label,

    τ Γ ∂t x = Δ,       ∂t χ = μ Δ²/(3τ Γ s).

For `X=x(T)` the cold derivative is
`δX=2(K_g δz+K_h δw)`, where
`K_j=∫₀ᵀ exp[(t−T)/τ] j(t) dt/τ`. Indeed the first variation of Γ
vanishes and the relaxation contributes `−δx`. At return the flux
excess is `α(Φ−2Δ/3)` with `d=0`; its derivative in X is `2α/3`.
This reproduces AT34's positive sign and rules out a nearby second
zero. Directly solving `X=0` works since `K_h>0` for a nontrivial h.

Smooth ODE dependence on `(ρ,u,z,v,w)` and compactness of `[0,b²]`
give a uniform implicit branch `w=W` through zero. Its linearization
is `−K_g z/K_h`. On `[a,b]`, integrating inward from zero gives
`v=−K_g u/K_h+O(ε²)` in smooth norms of any fixed order; uniqueness
gives the exterior zero collar. In particular `v(a)=O(ε²)`, not
necessarily zero. Inside, `W(ρ,0,0,v)` vanishes on **both** axes
`ρ=0` and `v=0` (isotropic history and null history respectively).
Smooth division gives `ρ v J(ρ,v)`. Hence `2 dv/dρ=v J` has bounded
growth on the finite interval for small data. This solves the exact
equation, not just its linearization.

At every time `d,x=O(ρ)` smoothly there. The anisotropic part of
γ multiplies the radial projector by a smooth multiple of ρ, so its
Cartesian entries extend smoothly too; `χ=O(ρ²)`. The map multiplies
the label vector by B. Uniform smallness gives `A,B>0`, `|r B_t|<1`,
and a smooth inverse matching the identity outside. No instantaneous
communication is used to evolve the material.

### Energy and the idle interval

If the final heat vanished at a label, continuity and positivity of
the coefficient of `Δ²` would force `Δ≡0`, hence `x≡0` from cold
rest and `d≡0`. At an interior positive maximum of g, however,
`d=2 log(1+g ε r f′/B)` is nonzero wherever `ε f′≠0`. This gives
strict heat on an open set. Zero amplitude gives the identity
throughout by uniqueness.

On the final idle interval `d=0`; uniqueness backwards from `X=0`
gives zero x throughout it. The initial idle interval is cold by
forward uniqueness. On either interval the stationary fields satisfy

    T = diag(m+1/2+χ, 1/2, 1/2, 1/2),    ∂μ T^{μν}=0.

Only a time derivative acts on the varying energy entry. Equivalently
the divergence of the thermal current is `Q u^ν+sχ Du^ν=0` there.
Both rates vanish and the final state extends freely indefinitely.

During motion define `G^ν=∂μ T^{μν}`. The [R1 product rule](SC1-RELAX.md#3-a-conserved-current-not-just-a-heat-counter)
gives `u·G=Q−sDχ=0`, i.e. `G⁰=V·G_spatial` for bath velocity V.
The idle and exterior checks make G compact. Integrating the energy
balance after subtracting the uniform cold background yields

    ∫ dt d³x V·G_spatial = 4π ∫₀ᵇ r² χ(T,r) dr.

The final Jacobian is one; no extra Γ or density factor remains.
Net impulse also vanishes by the momentum endpoints. Each continuous
work curve from zero to a positive value covers their common smaller
interval. Choose an interior work there. With nested balls and the
outer first pulse beyond the inner ball, the outer slope test above
still distinguishes the profiles at that work. Matching signed work
does not match its spatial distribution.

### Quiet record and probe

On the [longitudinal branch](AMT-MEMORY-RADIAL.md#4-what-the-tensor-records)
the skew slots vanish, the axis is material and `q=1−|V|²`. Thus
`U=η` throughout both quiet regions, including every derivative in
their interiors, despite unequal local `T⁰⁰`. Neither a heat-sensitive
reader nor a record spanning the preparations is covered.

At probe onset the first boost variation of rest momentum is
`δT⁰ⁱ=(e δᵢⱼ+Sᵢⱼ)δVⱼ`; variations of rest energy and stress alone
give zero momentum. Since `div S=0`, the common right spatial load F
requires `a=F/(m+1+χ)`. For elapsed bath time t on a smooth right
branch, the [covariant symmetric entry](AMT-FRAME-RECOVERY.md#1--exact-inverse-and-image-test)
is `−1/q+(1/q−q)/q=−1+|a|²t²+O(t³)`. Its right curvature is
strictly smaller at the heated outer point. With zero probe both
states can stay quiet.

The four-forces agree at onset. Afterwards purely mechanical loading
requires power `V·F=t |F(0+)|²/(m+1+χ)+O(t²)` for smooth right loads,
so the common prescription is spatial force in the specified bath,
not identical four-force histories. A joint boost carries that bath
and the comparison events along. These are necessary right derivatives
for R1, not an existence theorem for the forced evolution or evidence
that AMT requires pressureless heat.
