# Can a conserved string fluid supply the hoop stress?

**Yes for support, no for birth from flux-free rest in this class.**
The bivector alone cannot carry a boost along itself. With a material
current on its sheets there is a causal example: the material carries
the angular momentum and the strings supply tension. The result is a
whole family of stationary Alfvén flows, including compact ones. Even
its energy minimum at given cross helicity does not pick a shape.
The very transport law that keeps the strings intact prevents smooth
creation of the first flux.

## H1 freeze · 2026-12-12

Attack the [finite swirl countercontrol](AST-SWIRL.md) in flat
spacetime. Compare a simple timelike two-current alone with a
material current locked to its sheets. Test the normalized proper
energy `e=(s²+n²)/2` (material density s, string density n), including
the neutral limit. Derive pressures, the boost ambiguity, lab charges,
energy cost at fixed transported density, local characteristics for
arbitrary directions and flux accessibility. Test an isolated smooth
azimuthal family, opposite flow and opposite flux separately, missing
flux and detuned tension, and distinguish local wave speeds from
stability. Require a regular neutral formulation. No singular
continuation, supplied loop as discovery, or inference of global
stability. Exact local checks, no dynamics campaign.

## Which conservation law?

**OURS**, flat spacetime, signature −+++, `c=1`. This is the elastic
string-fluid reading of ideal relativistic magnetohydrodynamics with a
stiff fluid. No electromagnetic identification is needed. There is line
tension and a compressible population on the sheets, no permanent
transverse shear reference metric. This is not an independent wave
two-form as in [LAW-HELICITY](LAW-HELICITY.md).

At [the pinned revision](AMT-CHANNELS.md#source-and-assumption-ledger),
[PP 1859](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1859)
gives a Bianchi equation. Dualizing a closed two-form gives a
divergence-free bivector, **not** necessarily a simple timelike one
whose plane contains the material current. [Lean 1973–80](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L1973)
assumes winding and contour data. Neither supplies the locking condition
below; see [the moving-loop distinction](AMT-SCALE.md). In particular a
spatial Clebsch wedge from azimuthal velocity in a column points axially
after spatial dualization, not around the hoop.

Write `u²=−1`, `u·b=0`, `n²=b²`. The currents and equations are

```text
S = s u,   s>0                         ∂μ S^μ = 0
J^{μν} = u^μ b^ν − b^μ u^ν             ∂μ J^{μν} = 0
                                       ∂μ T^{μν} = 0 .
```

`n` is proper oriented-flux magnitude per transverse area. Where
nonzero, `J²=−2n²` by contraction, `J` is simple and its plane is
integrable: the divergence equation puts `[u,b]` in that plane. At
zero allow `J=0` without a director. Strictly nonzero timelike J
everywhere would already exclude neutral rest.

For `h=b/n`, boosting `(u,h)` together along h leaves `u∧h`
unchanged. With **only** J and the metric, an algebraic symmetric
stress must be boost invariant in that plane: `p_parallel=−e`.
A static circular sheet has `T⁰φ=0` in every such relabeling. It
cannot balance its curvature by spinning the labels faster. This does
not forbid transverse motion of the sheet. S breaks that redundancy:
it picks a physical velocity and transports a measurable charge.

## The constitutive price

In a comoving cell of length L and area A hold `sAL,nA` fixed.
Differentiate `e(s,n)AL` with respect to L and A. Positive compression
gives

```text
p_parallel = s e_s − e,     p_perp = s e_s + n e_n − e
τ = p_perp − p_parallel = n e_n
T = (e+p_perp) uu + p_perp η − τ hh .
```

For material speed v along a stationary hoop, boosting this block gives
`Tφφ−p_perp = γ²[(e+p_perp)v²−τ]`. Hence exact support at uniform
transverse pressure demands

```text
v² = τ/(e+p_perp) = c_bend² .
```

The last equality follows by displacing straight sheets transversely
by ξ varying only along them: momentum density `(e+p_perp) ξ̇`,
off-diagonal stress `−τ ∂parallel ξ`. One backward bending signal
stands still in the lab. Tension does **not** adjust to speed by
covariance; this is a matching condition on independent data.

To reproduce the particular constant `e=p_perp=p₀` countercontrol
without changing lab material density `N=S⁰=N₀`, require
`s=N₀√(1−v²)`, `s e_s=2p₀(1−v²)`, `n e_n=2p₀v²`.
On a differentiable branch with varying nonzero speed, `de=0`
then gives `d ln n=d ln |v|`. Normalize the two densities separately
so `N₀²=2p₀` and `n=N₀|v|`. A simple extension off that curve is

```text
e = (s²+n²)/2,     p_perp=e,     p_parallel=(s²−n²)/2
T = S S + (s²/2)η + n² uu + (n²/2)η − b b .
```

This choice, not a uniqueness claim, makes the neutral bath stiff
and removes every division by n. Projection along u of stress
conservation follows from the two current equations (contract the
J equation with b); there is no extra energy evolution to specify.

## Finite free solution and signed failures

Use lab variables `N=sγ`, velocity **v**, `B^i=J^{0i}`. Then
`b⁰=γ(v·B)`, `b_space=B/γ+b⁰v`. In particular

```text
div B = 0,                ∂t B = curl(v × B)
∂t N = −div(N v)
T⁰⁰ = [N²(1+v²) + B² + |v×B|²]/2
T⁰i = [N²v + B²v − (v·B)B]_i .
```

Choose any smooth compact solenoidal **v** with `|v|<1`, set
`N=N₀`, `B=σ N₀ v` with `σ=±1`. Both currents are stationary.
The material stress `N₀² v v + s² I/2` and string stress
`B² I/2 − B B` sum to `p₀ I`. Energy flux `N₀²v` has zero divergence.
Thus even noncircular members solve the full local equations. There is
no jump, axis singularity or external traction.

For `v=r f(r²,z) e_φ` with smooth compact f this is exactly the
[S1 finite example](AST-SWIRL.md#finite-isolated-disturbance-the-ends-matter):

```text
ΔE = ∫ N₀² v² dV,       L_z = ∫ r N₀² v_φ dV .
```

Half the excess is material energy at fixed N, half string energy.
The string momentum vanishes for this parallel flow. Reversing B
alone preserves L; reversing v alone reverses L. Neither is an AST
intrinsic spin. At fixed finite region and N₀, Cauchy–Schwarz gives
`L_z² ≤ ΔE ∫ N₀² r² dV` on this family. The total-energy bound of S1
still differs from an excess-only linear bound.

Detune an aligned hoop at fixed N: `Tφφ−Trr=N²v²−B²`.
Too little flux leaves outward curvature forcing, too much inward.
Include `−∂r Trr` for the full radial rate; detuning can also change
transverse pressure. Missing B fails even locally on a uniform-speed
annular plateau. At fixed B, merely boosting an unchanged proper
state does not retune its tension. As matched `|v|→1`, `s→0` and
`e+p_parallel→0`; the longitudinal inertia degenerates. The null
endpoint is outside this material law.

## All local wave directions

In a homogeneous material rest frame use perturbations `q=δs`,
`d=δB`, `w=δv`; here `B=b_space`. With `W=s²+B²`,
`M=W I−B Bᵀ` and `div d=0`, linearization gives

```text
∂t q = −s div w
∂t d = (B·∇)w − B div w
M ∂t w = −s ∇q − ∇(B·d) + (B·∇)d .
```

The paired derivatives conserve the integral of
`(q²+d²+wᵀMw)/2` without boundary flux. M has minimum eigenvalue
`s²>0`; the symbol is symmetric in this positive norm even at B=0.
For wavevector k, `a=B·k`, `D=a I−B kᵀ`, the acoustic matrix is
`K=s² k kᵀ + DᵀD`. Direct expansion yields

```text
W K − a² M = (W k − a B)(W k − a B)ᵀ .
```

Since `M k=W k−a B`, `K k=|k|² M k`; the other two generalized
eigenvalues are `a²/W`. Thus the six constrained modes are a light
pair and two pairs with `ω=±B·k/√W`. At perpendicular incidence the
four zero modes follow directly from the symmetric first-order system
(no division by ω). At B=0 there is ordinary stiff sound plus
stationary flux and vortical perturbations. The cones are causal,
including after a boost. This is a local principal-part test, not a
global regularity or curved-loop stability theorem.

## A conserved distance from alignment, not from a given shape

For smooth unforced solutions the current `C^μ=J^{μν} S_ν` is
conserved. Indeed `C=s b`; contracting the J equation with u gives
`div₄ b=b·(u·∂)u`. The string part of `div₄ T` projected along b
is `n²[b·(u·∂)u−div₄ b]=0`. The material part then gives
`s² b·(u·∂)u+s b·∂s=0`, proving the claim. Its lab charge density
is `N v·B`.

Subtract bath energy and chemical work:
`E_rel=∫[T⁰⁰−p₀−N₀(N−N₀)] dV`, `H=∫C⁰ dV`.
With vanishing excess boundary fluxes both are constant, and

```text
2(E_rel − σ H) = ∫ [(N−N₀)² + |N v−σ B|² + |v×B|²] dV .
```

The matched family saturates `E_rel≥|H|`. Small deficit controls
these mismatches in integrated square norm while smooth. It does not
bound displacement along the family, gradients, or leakage from a
chosen ball. At fixed nonzero H, dilating a matched profile by λ and
scaling amplitude by `λ^(−3/2)` preserves H and energy for `λ≥1`.
This comparison does not preserve every other charge or assert a
dynamical path. Even nearby distinct stationary profiles rule out
universal restoration to the original one.

## Can the experiment reach it?

For a smooth flow map X from labels a the induction equation gives
`B(t,X)=D_a X B_initial(a)/det D_a X`. This follows by differentiating
the right side along the trajectory. Equivalently `B/N` is stretched
by the velocity gradient. **Pointwise zero stays zero**, even during
arbitrary smooth mechanical driving that respects locking and current
conservation. Zero *net* flux through closed surfaces is much weaker:
the matched hoops already satisfy it. Oppositely signed patches can
cancel global H or L but cannot evade local transport from zero.

This obstruction uses locking, not just conservation: for instance
`B=f(t) curl A`, `J^{ij}=f′(t) ε^{ijk} A_k` conserves J for smooth
compact A and f starting flat at zero. It is generally outside the
locked timelike class. A supplied initial flux, extra relative current,
phase change or defect law would change the test. A singularity by
itself supplies no continuation. No defect is required to *maintain*
the smooth example; the missing step is *making* it. Under the
[ordinary-rest protocol](STORY.md), this mechanism fails that step.

## Receipt

[H1 exact checks](shatter/ast_hoop_check.py) after freeze `3f0b6f0`,
cake `amt-swirl.xx25Xpcu`, `nice -n 15 python3 ast_hoop_check_v2.py`:
**20 boost/charge controls and 9 acoustic tensors passed**. First run
stopped at the first symbol because cake's Python lacks `zip(strict=)`;
replaced it with an explicit length assertion. Controls include the
formal pure-string block (N=0, not an admissible material evolution),
opposite signs, missing and detuned flux, near-light speed, oblique
waves and neutral rest. The general identities, conserved distance
and transport obstruction are analytic. No discovery run.
