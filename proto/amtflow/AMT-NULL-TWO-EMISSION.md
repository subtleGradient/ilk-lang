# Can a single disturbed rate emit through two clocks?

## Freeze AT230

Use [AT229](AMT-NULL-TWO-CONE.md) from coincident
flat slices, zero F and one compact rate profile on χ.
Separate F from G, solve the first nonzero radiative
coefficient including displacement and Gauss, and
seek a signed outgoing detector beyond the primary
acoustic support. Require a nonzero null-plane transform,
control of transverse truncation, fixed-time nonlinear
error, work order and classification of secondary sound.
Analytic only.

## Result · a two-clock emitter with only one disturbed rate

In [AT229](AMT-NULL-TWO-CONE.md), one compact smooth
rate disturbance from coincident flat slices can
send a transverse signal beyond the primary sound
cone. The emitted field is **cubic** in amplitude
and the outgoing work flux sixth order. The strong
first-order local electric response is not this
radiation. The result is a finite detector theorem,
not yet an infinite-time energy partition.

### 1. First independent field coefficient

In the common exterior rest chart take `φ=χ=0`,
`φ_t=1`, `χ_t=1+δ f`, `F=0` initially. Then K,G
and the gauge efforts vanish, satisfying both Gauss
constraints. In variables `G=d(A+h φ dχ)` the action is

    P_φ + P_χ + I(G) + N(G−h K,p).

Thus the first clock variations are zero for φ and
u for χ, with `u_tt=c² Δu`, `c=1/√3`, `u(0)=0`,
`u_t(0)=f`. The first two G coefficients vanish:
the new effort from N is cubic, and the gauge data
are zero. The first unshifted electric entry is
`h ∇u`, magnetic zero. Consequently the cubic
electric displacement contributed by N is

    P=h³ |∇u|² ∇u,

from `∂E(I²+J²)=2 I E+2J b`. Its magnetic effort
at this order is zero. Write E,b in this section
for the δ³ coefficients of G. They solve

    E_t=−curl b−P_t,      b_t=curl E,
    div E=−div P,         div b=0.

In particular simply treating P as a solenoidal
current would be wrong. The two wave sources are
`∇div P−P_tt` for E and `−curl P_t` for b, with
zero Cauchy data since `P=O(t³)` at release.

### 2. A transverse null-plane moment

Extend P by zero before release and put
`A(n,τ)=∫ P(τ+n·y,y) d³y`. For support radius L
of f the finite and asymptotic retarded integrals
at time `r+τ` and location `r n` use only
`|y|≤(L+c |τ|)/(1−c)` as in [AT182](AMT-NULL-RADIATION.md#2-a-null-plane-integral-with-a-fixed-sign-before-differentiation).
The second derivatives of the extended P are locally
Lipschitz. The retarded formula and integration by
parts on the plane (each source-space derivative
becomes `−n_i ∂τ`) give

    r E(r+τ,r n)=−Π_T A″(n,τ)/(4π)+O(1/r),
    r b(r+τ,r n)= n×A″(n,τ)/(4π)+O(1/r).

Here Π_T is perpendicular to n, and errors are
uniform for bounded τ at fixed f. We need a nonzero
transverse second derivative, not just a local
polarization.

Take `n=ẑ`. With transverse variable `X=(x,y)/L₀`
choose

    f=A₁(X) F₁(z)+A₂(X) F₂(z).

Let A₁ be a nonnegative nonzero smooth radial bump
in the unit disk, A₂ the first coordinate of X times
a smooth radial cutoff one on that disk. The F_i
are nonnegative smooth nonzero bumps supported
respectively in `|z|<1/10`, `|z−1|<1/10`.
These are two parts of a **single** χ rate profile;
there is no second forcing or field seed.

Write `u_i(t,z)=∫_{z−ct}^{z+ct} F_i(w) dw/(2c)`.
For fixed bounded τ the relevant t,z are bounded
independently of L₀: at `t=τ+z` use `|z|≤2+ct`.
In the scaled variables the solution is

    u= A₁ u₁+A₂ u₂ + O_C¹(L₀⁻²)

on this window, with derivatives in t,z,X. Indeed
the sphere formula averages the initial rate at
`(X+ct ω_T/L₀,z+ct ω_z)` times t. The linear
transverse Taylor term integrates to zero at fixed
ω_z and the remainder is bounded by the second
derivatives times `t(ct)²/(2L₀²)`, with the same
order after one differentiation. The relevant X
support is uniformly bounded for `L₀≥1`.

Write `V=A₁ u₁+A₂ u₂`. The first transverse
component of the moment is therefore

    A_x(ẑ,τ)/(h³ L₀)
       = ∫ (∂z V)² ∂X₁ V d²X dz + O(L₀⁻²),

evaluated on `t=τ+z` **after** taking fixed-time
spatial derivatives. For τ sufficiently large and
fixed, the two endpoint coordinates
`z±ct=(1±c)z±cτ` cannot both lie in `[−2,2]`
on this plane with `t≥0`: that would bound both
z and t. Thus the supports of `∂z u₁,∂z u₂`
are disjoint there. The two self terms integrate
to zero by transverse differentiation of a cube.
The term with `A₂² ∂X₁ A₁` integrates to zero by
oddness, while `∫ A₁² ∂X₁ A₂=∫ A₁²>0`. The
remaining longitudinal factor is

    ∫ (∂z u₁)² u₂ dz > 0.

Indeed when the lower endpoint lies inside the
positive part of F₁ the upper endpoint is beyond
F₂ for large τ, so u₂ contains its whole integral.
All other contributions to this factor are
nonnegative. Fix such τ, then L₀ large enough to
preserve this strict sign. The support calculation
is for fixed retarded time, not a uniform planar
approximation at arbitrary late times.

Since `A_x/h³` is zero for sufficiently negative τ
and positive somewhere, its second derivative is
positive somewhere by concavity. Choose that event
on the radiation cylinder. The leading outgoing
electric x component has sign `−sign(h³)` for the
positive cubic coefficient. The strict moment and
detector tests persist for small smooth profile
changes with bounded support. Radial three-dimensional
rates instead give radial P with zero transverse
radiation at this order.

### 3. Exact finite detector and work

Fix r sufficiently large for both signs in §2
(electric component and positive flux `−n·(E×b)`)
and `r>L+c(r+τ)` strictly. The acoustic variations
through order three vanish on an open patch there:
their equations in the transformed action have
the free acoustic principal part order by order,
with self-sources and the cubic variation of N
supported within the primary acoustic cone. Terms
involving G₃ in the mechanical reaction cannot enter
at that order since N starts at fourth degree in F.
The gradient of K's constituent clocks is therefore
unperturbed through third order on the patch.

By the [AT229 symmetric chart](AMT-NULL-TWO-CONE.md#2-regular-first-order-variables)
on this fixed interval, take smooth compact data
and differentiate the solution four times in δ
with one Sobolev derivative to spare per differentiation
and enough remaining for pointwise bounds. Equivalently
use the finite Taylor approximation with the
symmetrized difference estimate. Uniformly on the patch

    (E_actual,b_actual)=δ³ (E,b)+O_detector(|δ|⁴),
    dφ−dt, dχ−dt=O_detector(|δ|⁴).

This holds for both G and F. At the event the
relative energy and outward relative work flux are

    δ⁶ (|E|²+|b|²)/2 + O_detector(|δ|⁷),
    −δ⁶ n·(E×b) + O_detector(|δ|⁷).

Indeed subtracting the two shift currents removes
the linear clock response. In the original variables
the relative Legendre terms use rate deviations
times subtracted currents and the field displacement;
in the flux they use those deviations times spatial
currents and the gauge Poynting term. The mechanical
factors here cost at least fourth order and their
currents after subtraction at least third, so the
displayed leading terms are Maxwell. Thus there is
positive outgoing work for sufficiently small
nonzero δ without prescribing a gauge drive.

This experiment and both clock axes are carried
under joint boosts. The leading far field is null;
its escape does not establish a persistent depletion,
species or even the absence of later energy return.
The second mechanical label and modified field
assignment remain costs. Analytic deduction after
`eaeabd2`.
