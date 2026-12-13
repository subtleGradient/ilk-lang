# G1 · can small, compact incoming fields break hyperbolicity at rest?

**Yes.** In the unstrained, relaxed material, arbitrary vacuum Maxwell
waves solve G1 exactly without moving the labels. The waves still
change the material **tangent**. A smooth incoming shell can start
arbitrarily weak everywhere, pass C2, carry no net momentum or charge,
and drive a mechanical characteristic to zero in finite time. At that
threshold the compatible first-order symbol has a Jordan block. At
the formal focus the mechanical squared speeds are negative. The
magnetic part cannot produce an earlier superluminal mode in this
example. Both masses give the same verdict.

This is a prepared, phase-coherent negative control. It uses a nonzero
independent incoming field, not spontaneous production from zero field.
All energy and integrated charges below are relative to the uniform
material background.

## Freeze F1 · 2026-12-12

Constructed negative control only. Use [G1](LAW-GRADIENT.md),
`s=1`, undeformed static labels, relaxed memory and no heat,
`α=1/137,r=1/2`, both masses. Test the exact source-free Maxwell
restriction at zero increment, including all material forces and
the **second** variation. At focus set `B=0` and take E proportional
to the double curl of a radial bump autocorrelation times a constant
axis, normalized to `E_z(0)=1/10`. Evolve backwards in three dimensions.

Require compact smooth finite excess energy, zero charges, total
momentum and angular momentum, uniform incoming decay and an explicit
[C2](LAW-G1-CONE.md) entry bound. Check whether a magnetic superluminal
mode can preempt electric loss; try a spectral bound using the positive
autocorrelation transform. Distinguish C2 loss, strong hyperbolicity
loss and the formal post-exit signs. Check the constrained pencil
independently and give a counter-control with smaller amplitude.
Quantify concentration and launch costs, including conserved norms
that prevent this failure. No fitted cutoff, time stepping through an
exit, baseline or campaign.

## Why arbitrary Maxwell data work, and what can fail

Use the [G1 action and currents](LAW-GRADIENT.md) in flat normalized
units. Set `ψ^A=x^A`, `u=(1,0,0,0)`, `γ=I`, `χ=0` everywhere. Then
`D=0`, `D_Ψ=0`, and the memory derivative restricted to unimodular
variations vanishes. The density cost has a quadratic minimum and
the shape trace is stationary there. Thus `∂ℒ/∂Ψ` receives **zero**
interaction contribution identically, including under differentiation
in space and time: no gradient of `Q=(E²−rB²)/α` survives. Frame
derivatives are multiplied by D. The memory and heat rates vanish.
The excitation is `H=gF`, `g=α/2`; the exact remaining equations are

    div E = div B = 0,     E_t = −curl B,     B_t = curl E.

These signs use `F_0i=E_i`, `F_ij=ε_ijk B_k`. Compatible initial
gradients and both Gauss constraints propagate. Total stress is the
constant material tensor plus the symmetric free Maxwell tensor:
excess energy `g(E²+B²)/2`, energy flux and momentum `−g E×B`.
Both tensors have zero divergence separately. This is an exact
invariant *restriction of the equations*, not a promise that every
state on it has a well-posed neighbourhood.

The mixed Hessian vanishes, but `D_ΨΨ` does not. Set `a=1−Q`,
`w₀=m+1`, `k₀=1+4α/3`. On the [Gauss-reduced symbol](LAW-G1-CONE.md)
for unit direction n, frequency t and physical label variations,
the two blocks are

    material:  w₀ t² I − a [α I + (1+α/3) nnᵀ],
    field:     g (t²−1) I₂.

Indeed `s D_s=0` and `M=W I=w₀ I` there, so the time inertia is
unchanged, not multiplied by a. The electric longitudinal constraint
has no material source. Spatially varying background fields affect
lower orders only. Thus the exact causal, strongly hyperbolic physical
range on this restriction is

    0 < a ≤ w₀/k₀,     c_T²=a α/w₀,     c_L²=a k₀/w₀ .

At positive a the physical elastic modes are separated from the
algebraic R1 transport modes. At `a=0` consider a compatible
longitudinal variation with gradient h and label rate v. Its principal
equations become `h_t=∂n v`, `w₀ v_t=0`: a nonzero nilpotent block,
not just a slow sound wave. Memory and heat have no principal forcing
from this block, and potential gauge directions have already been
removed. For `a<0` both mechanical polarizations have imaginary
frequencies proportional to wavenumber. Smoothness of the particular
Maxwell formula cannot cure this transverse-to-the-restriction failure.

## Compact data and the exact backward construction

Let p be the unit z axis, A the desired central amplitude, and
`f(x)=exp(−1/(1−4|x|²))` for `|x|<1/2`, zero otherwise. This definition
is smooth, including at the support boundary. Write `φ=f*f̃` with
`f̃(x)=f(−x)`. At focus time zero prescribe

    E₀ = [3A/(2 ‖∇f‖₂²)] curl curl (p φ),        B₀=0.

Both are smooth, divergence-free and supported in the unit ball.
Integration by parts gives `∂ij φ(0)=−δij ‖∇f‖₂²/3` by radial symmetry,
so `E₀(0)=A p`. Take `A=1/10` for the failure and `A=1/20` for the
smaller control. No numerical transform or choice of phases is needed:
with `M_t h(x)` the normalized spherical mean of `h(x+tω)`, the
data to supply at time `−T` are obtained by evaluating

    E(t,x) = ∂t[t M_t E₀(x)],       B(t,x) = t M_t(curl E₀)(x).

Kirchhoff's formula solves the component wave equations with precisely
the above Maxwell initial derivatives. Equivalently the first-order
system propagates these data uniquely as free waves. E is even and B
odd in time. At `T>1` support lies in `T−1≤|x|≤T+1` by the sphere
formula, moving inward as t approaches zero. There is neither a charge
distribution nor a nonzero flux through any closed surface. The
volume integrals of E and B vanish too, by integrating `div(x_i E)`
and its magnetic counterpart. Total linear and angular momenta vanish
at focus since `B₀=0`, hence at entry by compact support and symmetric
stress. The positive finite excess energy is conserved. These are
free-field identities, independent of any material continuation.

## Uniform bounds, not a selected ray

Use Fourier inversion with `dμ=d³k/(2π)³`, `n=k/|k|`,
`P_n=I−nnᵀ`. Set

    b(k)=3A |k|² |f̂(k)|²/(2 ‖∇f‖₂²) ≥ 0,        ∫b dμ=3A/2.
    Ê=b P_n p cos(|k|t),              B̂=i b (n×p) sin(|k|t).

The zero Fourier mode vanishes. Radial b and the positive projection
give `∫b P_n dμ=A I`. For any unit d, Cauchy–Schwarz applied to
`P_n d,P_n p` gives `|d·E|≤A`. For B the angular mean of
`|n·(p×d)|` is `|p×d|/2` in three dimensions. Consequently

    |E|≤A,             |B|≤3A/4                         everywhere.

This use of a positive spectrum is why the autocorrelation matters.
For `r=1/2` even the larger control has
`k₀[1+r(3A/4)²/α] < 3/2 ≤ w₀`. **No earlier magnetic causal exit**
is possible. The smaller control has `A²/α=137/400<1` and stays in
the exact causal hyperbolic range globally. The larger one has
`Q(0,0)=137/100`, hence `a(0,0)=−37/100`. Once a subthreshold
launch is established, continuity and compact support on the finite
slab give a first time strictly before focus with `max_x Q=1`.
No assumption that this first point is at the origin is needed.

### A concrete C2 entry and the order of failures

The angular fraction of the sphere of radius T hitting the unit ball
is at most `1/(2T²)` for `T≥2`: at center distance ρ in the shell
it is `[1−(ρ−T)²]/(4ρT)`, with `ρ≥T−1`. Both a directional derivative
of E₀ and its curl have sup norm at most

    L = ∫ |k| b dμ ≤ (3A/2) ‖Δf‖₂ / ‖∇f‖₂

by Parseval and Cauchy–Schwarz. Therefore at launch

    ‖E(−T)‖∞ ≤ (A+T L)/(2T²),       ‖B(−T)‖∞ ≤ L/(2T).

For an explicit loose constant write `y=1/(1−4|x|²)`. Inside the
support `∇f=−8xy² f`, `Δf=(16y⁴−48y³+8y²)f`. The maxima
`(j/e)^j` for `y^j exp(−y)` give `|Δf|≤184`. On the annulus
`1/4≤|x|≤1/3` the gradient magnitude exceeds `2/9`; the annulus
occupies more than `1/8` of the support ball. Hence the norm ratio
is below `184·(9/2)·3=2484`. With `T=10⁶` the larger control has
`R=E²+B²<10⁻⁶` everywhere; still earlier launches are arbitrarily weak.
This large radius is a proof example, not an estimate of the minimum.

At `D=0` the [C2 signs](shatter/g1_cone.py) reduce to constant and
affine inequalities in `E²,B²` (test the spatial numerator, not the
ratio). All three vertices of `R≤10⁻⁶` pass for both masses. On
`R=10⁻³` the light margin is negative at both endpoints of that
line segment, hence throughout; yet `Q≤137/1000` there. Since
`Q=1` requires `R≥α>10⁻³`, C2 loses certification strictly before
the actual mechanical exit. This comparison uses the exact Maxwell
restriction and the exact tangent, not a solver stepping through a
failed gate. Stop a C2-only evolution at its first unsupported sign.
Even with the exact tangent, the formal focus is a contradiction
witness, **not** admissible post-exit evolution.

## What controls the cost?

Scale both fields by replacing `(t,x)` with `(t/ℓ,x/ℓ)`, `ℓ>0`;
the central amplitude is unchanged. The G1 rest restriction has no
active relaxation scale. At fixed ℓ the physical launch radius and
lead time are `ℓ T`, shell thickness `2ℓ`. Shell volume grows as
`8πℓ³(T²+1/3)`. The `1/T` amplitude order cannot be improved for this
family at fixed nonzero energy by support volume alone. Conversely
the excess energy is exactly `ℓ³ g ‖E₀‖₂²/2`, independent of T,
bounded above by `ℓ³ g A² (4π/3)/2`. Small ℓ makes energy arbitrarily
small too. With fixed lead time one may shrink ℓ and increase T in
inverse proportion, keeping the initial support inside a fixed ball
at the cost of finer spatial scales. At fixed ℓ even any fixed finite
set of spatial derivatives can be made pointwise small initially by
increasing T (apply the same sphere estimate to each derivative).
These trades use freely prepared waves in an unbounded continuum,
not a claim about available bandwidth, actuator cost or probability.

**A global norm can prevent this.** For arbitrary source-free data
on this restriction each Fourier mode conserves `|Ê|²+|B̂|²`.
Thus `I=∫√(|Ê|²+|B̂|²) dμ` bounds the joint pointwise norm for
all time. A sufficient strict barrier is

    I² < α min(1, (w₀/k₀−1)/r) .

It controls both electric softening and magnetic stiffening. An
inhomogeneous `H^σ` norm of the pair with `σ>3/2` controls I by
the finite factor `[∫(1+|k|²)^−σ dμ]^(1/2)` with these conventions.
Energy plus a fixed Fourier bandwidth likewise controls I, though
strict band limitation and strict compact support cannot both hold
for nonzero data. These are sufficient global smallness conditions,
not local laws for mixed states.

The homogeneous `Ḣ^σ` size scales as `ℓ^(3/2−σ)` at fixed A and is
conserved: subcritical derivative counts `0≤σ<3/2` do not block
concentration. Even the **endpoint** `H^(3/2)` alone need not suffice.
Average N copies of the same positive-spectrum pulse with scales
`ℓ_j=2^(−j)`, `j=1…N`, common center, axis and focus. The central
amplitude, both uniform spectral bounds and compact support persist.
For scales `u≤v`, the absolute `Ḣ^(3/2)` inner product at focus is at
most `C(u/v)³`: substitute `k′=v k`, bound one Fourier profile by
its supremum and integrate `|k′|³ |Ê₀(k′)|` for the other. The
geometric sum gives squared norm `O(1/N)` after averaging, with the
L² part also vanishing. This includes the incoming slice by mode
conservation. A small scale-invariant Fourier L¹ bound does not have
that loophole. The endpoint argument is analytic, not a multiscale run.

## Verification · freeze `833ed40`

```sh
tools/ilk-remote --lane amt-gradient --no-merge cake -- nice -n 15 python3 -B -O proto/amtflow/shatter/g1_focus_check.py -v
```

2026-12-12, cake, [exact checks](shatter/g1_focus_check.py), **4/4
first run**. Relative derivatives of the compact bump, projector
normalization and standing-wave signs including energy flux, entry
and gate inequalities, and the [independent 3D action](shatter/g1_cone_check.py)
after Gauss reduction on an oblique direction. The latter covers
crossed fields, both amplitudes and exact threshold
`E=(11,4,0)/137`. The compact solution, decay, first-exit and norm
claims are proofs; no pulse was discretized or propagated numerically.

**Next discriminator:** if the intended admissible starts exclude
such focusing, identify the physical global spectral or preparation
constraint and test whether it propagates once material strain and
field exchange are nonzero. A pointwise launch cap alone cannot do it.

**Draft for Binyamin (unsent):** In our gradient-coupled variant a
free transverse wave leaves the material exactly at rest but changes
its stiffness. A charge-free incoming shell can focus until the
mechanical symbol degenerates. Is there a constraint on the permitted
transverse data, or should the resting material already respond to
their spatial variation?
