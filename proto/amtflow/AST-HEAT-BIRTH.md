# Can mechanical work leave a reversible heat vortex?

## Freeze · 2026-12-12

Analytic discriminator only, **OURS**. Fix the [flux completion](AST-HEAT-FLUX.md)
§§2–5, including its source audit, flat η (`−+++`, light speed one),
field-free R1 with finite positive shear mobility, either mass, constant
positive β and zero resistance. Start homogeneous, relaxed, q zero;
distinguish positive-temperature interior rest from the cold domain edge.
No [physical admission](RELATIVITY.md) or campaign.

* Test exact full-state capture of §5 on intact full space, same far rest,
  finite disturbance, no incoming material or entropy. Allow mechanical
  torque and work with force orthogonal to u, no explicit thermal drive.
  Compare a sealed moving boundary and an open controller. Check signed
  entropy, energy and angular momentum; reject a proof based on spin alone.
* Test whether the linear zero-curl constraint survives the exact rate.
  Check a smooth mechanical onset, a drive-free constraint and the
  lowest nonlinear drift; distinguish instantaneous canonical curl,
  deposited current and an isolated endpoint. Test stationary localized
  potential flow by an integral identity with explicit boundary terms.
* Exact identities or expansion coefficients of smooth solutions only.
  A loophole must state its inputs and what it actually constructs.
  Keep exported wakes, changed topology and changes of law separate.

## Verdict · after freeze `18518a5`, flux law `7518e2d`

**No exact isolated birth at the original background.** The vortex stores
no excess lab energy there, but has an entropy **deficit**. Mechanical
work alone cannot leave that as the entire final state. This is not a
Kelvin theorem: a smooth mechanical pulse can write transverse canonical
momentum at second order in the interior thermal tangent. Its other
products matter. No claim of a nonlinear evolution domain follows.

### 1. Endpoint test, including the controller

Use the [exact entropy current](AST-HEAT-FLUX.md#2-one-covariant-completion-and-its-exact-balance)
and subtract background entropy per label, `J=S−ζ₀ N`. For
`∂_μ T_new^{μν}=f^ν`, `u·f=0`, the contraction giving the heat equation
is unchanged. Thus `∂·J=Q/Θ≥0` even during mechanical driving.
Assume smooth regular states, finite positive Θ, and convergent slab
integrals with outward side flux B of J (including motion of the side).
Start with `J=0`. At final rest with the same s, χ and relaxed strain,
`q⁰=0` and `J⁰=−β|q|²/(2Θ₀)`. Therefore

    B = ∫slab Q/Θ + ∫final β|q|²/(2Θ₀).

On full space with zero integrated flux at infinity, or in a closed
material vessel with `q·normal=0` on its world tube, both terms must
vanish. A moving insulating piston or twisting wall can do work but
cannot pay this bill. The result includes cold rest **if** the law is
regular there. A singular zero-temperature entropy law needs a separate
argument. By the [return classification](AST-HEAT-FLUX.md#5-reversible-escape-and-its-limit)
under its shell and caloric hypotheses this also excludes landing on
any nontrivial isolated field-free full-state return with those tails.

For compact disturbances on full space the net supplied lab energy must
also be zero (`T_new⁰⁰` unchanged), and supplied impulse zero
(`∫q_i=∫div(x_i q)=0`). Supplied angular impulse must be `∫x×q`;
for `q=curl(f_bump n)` this is `2n∫f_bump`. Opposite bumps can cancel
that test, never the quadratic deficit. Positive work followed by
extraction does not reverse entropy production.

An open heat port can export J; prescribed inflow can even import an
already circulating state. Neither is a bulk source-free construction.
In a fixed sealed volume at final uniform s and changed uniform χ,
the necessary budget instead reads
`s Vol (ζ_f−ζ₀)=∫slab Q/Θ + ∫final β|q|²/(2Θ_f)`;
net work is `s Vol (χ_f−χ₀)` for the same relaxed endpoints. On full
space a residual outgoing disturbance can carry the compensating
entropy. Local convergence with a wake escaping to infinity is not
convergence of the integrated charge. These budgets do not establish
reachability.

### 2. What zero curl really constrains

Write `p=u♭+β q♭`, `ℓ=log(Θ/Θ₀)`, `θ=∂·u`; ♭ lowers with η.
This is the canonical combination of the **linear** rate, not an
assumed variational momentum. At first order about uniform rest,

    ∂t p₁,sp = −∇ℓ₁,       p₁,sp = v₁ + β q₁.

Thus on each fixed patch with uninterrupted smooth history from rest
the spatial curl remains zero, even if mechanical forcing has curl.
The current itself can counterrotate while matter moves. A smooth
boundary signal obeying this bulk equation cannot change the invariant
there; independently specifying transverse q with v fixed can prescribe
incompatible traces. Inflow of new material or a surface source needs
its own accounting. With **no** forcing or input even the other linear
modes stay zero by the positive quadratic energy in
[the rest test](AST-HEAT-FLUX.md#3-compressible-rest-the-coupled-speed-test).
Locally the same zero-data conclusion holds nonlinearly wherever the
relative density `I⁰` is coercive: its integral cannot increase from
zero. Near regular rest this follows from the positive quadratic form
on physical variables (`wβ>1`, positive moduli and heat capacity),
modulo label and relaxed orientation degeneracies, for smooth finite
disturbances staying in that neighborhood. It does not prove existence.

At cold `χ₀=0`, even a one-sided small compact mechanical perturbation
with `χ≥0` must have `b₁=s₀χ₁≥0`; `∂t b₁=−div q₁` gives zero integral
and hence `b₁=0`. For regular additive calorimetry this forces
`p₁,sp=0`, `div v₁=0`. Generic compressive linear drives cannot simply
be launched there. This is a domain restriction, not a pressure
projection or a nonlinear incompressibility law.

**Potential endpoint check.** At stationary material rest, `div q=0`.
If `a(x)q=∇φ` for a positive weight (including constant β), then

    ∫Ω a|q|² = ∮∂Ω (φ−constant) q·n.

Insulation or vanishing cutoff term kills the current. For constant
weight on all of space, curl-free and divergence-free L² already imply
zero by Fourier decomposition away from `k=0`. The same integration
works for stationary potential material flow `a u_sp=∇φ` using
`div(s u_sp)=0` and weight `sa` on the left. It does not separate two
moving currents from one potential for their sum. Through-flow between
ports can give a nonzero boundary term; a multivalued angle on an
annulus can give a harmonic circulation, but the initial zero periods
also integrate to zero under the linear gradient rate. Neither is a
localized smooth full-space potential vortex.

### 3. Nonlinear drift: a closed first-order mechanical pulse

Projection matters. From `u·Dq=−a·q` with acceleration `a=Du`,
the **exact** spatial equation is

    Dp_i = −∂iℓ + u_i(β a·q−Dℓ) − (β/2) q_i(θ−Dℓ).

In particular transport is not Lie transport of a one-form. Expand in
amplitude ε with subscripts denoting coefficients, no factorials.
Use `v=u_sp` here, and suppress spatial indices on p. Then

    ∂t p₂ = −∇ℓ₂ − v₁·∇p₁ − v₁ ∂tℓ₁
             − (p₁−v₁)(div v₁−∂tℓ₁)/2.

Test this **without prescribing any thermal source**. At interior rest
use additive R1, `ℓ₁=C b₁`, `C>0`. Choose smooth compact spatial W,
`d_W=div W`, and a nonzero smooth time bump g supported inside `(0,T)`.
Set

    h=g d_W,      ℓ₁=∂t h,     p₁=−∇h,
    v₁=(β/C) g″ W − g ∇d_W,    q₁=(p₁−v₁)/β.

Indeed `β ∂t b₁=div v₁+Δh`. Recover r and π from the linear continuity
and shear equations from zero, and drive only with spatial force
`w ∂t v₁+∂t q₁+K∇r+div π` at first order (exact `f⁰=v·f_sp/u⁰`).
Even r and π can be reset at T: choose g with zero integral and zero
`exp(t/τ_s)` moment, e.g. `g=∂t(∂t+1/τ_s)` applied to a time bump.
Integration by parts gives both moments zero also for g″. These are
manufactured analytic controls, not discovery launches.

Inside a ball take `W=x/3+Ω×x`, constant nonzero Ω, smoothly cut off
outside. There `d_W=1`, `p₁=0`, and with `k=β/C`,

    curl p₂(T) = k(k−3) Ω ∫₀ᵀ (g″)² dt.

The gradient of unknown second-order temperature drops out. For the
[regular diagnostic](AST-HEAT-FLUX.md#exact-controls) `β=3, C=1/2`,
`k=6`, both masses, the coefficient is nonzero. Pure translation in
the constant-divergence patch with no rotational part gives zero curl;
`k=3` cancels this particular test. Because all first-order fields
reset, smooth scalar rescaling of p by a nonzero background factor
cannot erase this endpoint curl. Nor can a second-order mechanical
correction cancel it through the linear gradient rate.

This is a necessary Taylor coefficient for any smooth solution family
realizing the drive, not a nonlinear existence proof. It measures
`curl(v₂+β q₂)`, not q alone. After switch-off that coefficient stays
fixed at this order while first-order fields remain zero; if velocity
later decays in the expansion, transverse q must carry it. The pulse
uses signed temperature excursions forbidden by the cold tangent and
generates shear loss. It proves neither cold deposition nor relaxation
to a pure vortex. The decisive obstruction to the specified endpoint
is the missing entropy export, not preservation of linear curl.
