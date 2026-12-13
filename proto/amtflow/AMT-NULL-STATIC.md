# Can the three-clock interaction hold a stationary finite-energy texture?

## Freeze AT185

In [AT181](AMT-NULL-PUMP.md) use stationary gradients
about the common exterior, all three clock rates one and
static electric and magnetic fields. Keep the topological
source in amplitude and spatial dilation identities. Seek
a pointwise weak domain excluding even large total energy
for every κ, including noncompact tails. Resolve the
common-gradient and electric terms separately; distinguish
an exclusion from failure of a virial sign. Analytic only.

## Result · no stationary texture anywhere in the tested clock domain

For every finite κ, a smooth stationary solution of
[AT181](AMT-NULL-PUMP.md) on all space with square-integrable
clock gradients relative to rest and square-integrable E,b
is uniform throughout the stated domain. This does not
require small total energy, compact support, spherical
symmetry or a weak-amplitude limit. It uses stationarity
in the common exterior rest frame, not translation
relative to that frame.

### 1. Keep both parts of the pump

Write the clocks as `t+ψ_i(x)` in the exterior bath,
with `g_i=∇ψ_i`, `Y_i=1−|g_i|²`, `m=Σ g_i/3`.
Stationary compatible gradients and uniform exterior
rates force these time derivatives. Let `G²=Σ|g_i|²`,
`X=ψ₂−ψ₁`, `Y=ψ₃−ψ₁`. The static metric-dependent
action density, subtracting its constant, is

    L=Σ[P(Y_i)−P(1)] + I + R/(1−W)

with the [AT179 square-root P](AMT-NULL-EXCEPTIONAL.md#1-derive-the-acoustic-law-from-both-characteristics).
Here W is the Maxwell energy measured by the first
clock, R the invariant and E,b the bath entries. Set

    U=Σ g_i·L_gi,     V=E·L_E,    B=b·L_b,
    N=m·Σ L_gi.

In this proof these letters denote contractions, not
additional state. Within the domain `|g_i|²<1/10`,
`W<1/16`; bounded boosts give uniform bounds on E,b.

Modulo a spacetime divergence the coupling four-form
is `−κ X F∧dφ∧dY` with `φ=t+ψ₁`: its target-space
exterior derivative agrees with that of the original
two-form coefficient. This representative has no explicit
time dependence on the stationary ansatz. Split its
static density into `T₃` from the dt in dφ, and `T₄`
from dψ₁. The former is linear in b and quadratic in
the scalar profiles; the latter is linear in E and cubic
in the scalar profiles. A common variation `δψ_i=Σψ_j/3`
leaves X,Y fixed and varies only dψ₁ in `T₄`. Its
replacement is `dψ₁+(dX+dY)/3`; the dY part vanishes
and the extra `X F∧dX∧dY` is exact by `dF=0`.
Equivalently choose the common mean clock in place
of φ in the four-form representative from the start;
its wedge with dX and dY has the same derivative.
With this latter choice the homogeneities are pointwise.
Hence
the integrated amplitude identities are

    ∫(B+T₃)=∫(V+T₄)=0,
    ∫(U+2T₃+3T₄)=∫(N+T₄)=0.

The first two vary the spatial vector potential and
electrostatic potential separately; the other two vary
all scalar profiles and their common part. These are
equations of motion: the static functional gives the
spatial Euler equations because the temporal momenta
in this representative are stationary. Equivalently
use compact spatial variations times a compact temporal
test of integral one. Eliminating the interaction gives

    ∫(U−2B−3V)=0,         ∫(N−V)=0.

The independent spatial dilation identity is

    ∫(3L−U−V−2B)=0.

This is the spatial trace of the conserved translation
stress with uniform pressure removed, tested against
position. The metric-independent term has no Hilbert
stress. Omitting its variations in the amplitude tests
would nevertheless give incorrect balances.

For noncompact data choose the scalar and electromagnetic
potentials in homogeneous H¹ with L⁶ representatives:
static closure gives curl-free E and solenoidal b, and
the Coulomb vector potential has L² gradient by Fourier
inversion. All metric-dependent efforts are L² by
smoothness and bounded states. Each topological density
is integrable by `L⁶·L²·L³` with any extra gradient
bounded, and its gradient-variable derivatives are in
L² by `L⁶·L³` or stronger. Thus multiplying the test
potentials by radius-L cutoffs (L here a length) costs
vanishing errors by the L⁶ tail times the L² effort
tail and the bounded L³ norm of the cutoff derivative.
The undifferentiated X variation multiplies an integrable
product after pairing. The stress deviation is L¹ by
quadratic vanishing, so the dilation cutoff also passes.

### 2. A positive combination independent of κ

Take minus three times the trace identity plus the
all-scalar identity after elimination minus six times
the common identity. The result is `∫Q=0` for

    Q=−9L+4U+6V+4B−6N.

**Clock part.** Put `d_i=√(1+2|g_i|²)`. Then
`P(Y_i)−P(1)=−|g_i|²/(1+d_i)` and `P_gi=−g_i/d_i`.
Consequently the pure clock contribution is

    Σ [9/(1+d_i)−4/d_i] |g_i|² + 6m·Σ g_i/d_i.

For `1≤d_i≤√1.2` the bracket is at least `1/2`
by multiplication through by the positive denominator.
The last term is at least `18|m|²−0.6√3 |m| G`
since `|1/d_i−1|≤1/10`. Completing the square gives
the lower bound `0.48 G²` for the whole clock part.

**Gauge part.** The term I gives
`3|E|²/2+|b|²/2`. Put `t₀=1−W`, `C=R/t₀²`.
By homogeneity in the field entries the quotient adds

    7R/t₀ + 8 C W + 2 E·R_E/t₀
       + 2 C E·W_E + C(4g₁−6m)·W_g₁.

The derivatives here hold the other bath entries fixed.
In particular `2 E·R_E=4(I |E|²+J²)≥−4W |E|²`
by invariant `|I|≤W`. For the remaining terms there
are two useful estimates:

* W is a positive quadratic form in E,b at fixed axis.
  Its **electric partial contraction** need not be
  positive. In the bath formula
  `W=γ²(W_bath+2(E×b)·v+T_bath[v])`, `v=−g₁`,
  the pure electric contribution is nonnegative. Thus
  `2E·W_E ≥ −4γ² |v| W_bath ≥ −3W`, using
  `γ²≤10/9`, `|v|≤1/√10` and
  `W_bath≤(1+|v|)W/(1−|v|)≤2W`.
* For an axis variation the differential of its measured
  energy in its own instantaneous rest frame is twice
  the Maxwell momentum dotted with the infinitesimal
  boost, up to sign. Its magnitude is at most `2W`
  times the rapidity norm. The latter is at most
  `γ²|δv|` by the unit hyperboloid metric. Hence
  `|(4g₁−6m)·W_g₁|≤(20/9)√10 W<8W`.

Together the possible losses proportional to C cost
at most `11 C W`; even after the `+8 C W` term the
residual `3 C W` is less than or equal to `7R/t₀`
since `W/t₀≤1/15`. The other loss is at most
`4|E|²/15`. Thus

    Q ≥ 0.48 G² + (3/2−4/15)|E|² + |b|²/2.

Its zero integral forces every gradient and field to
vanish. The sign argument never treats the topological
coupling as small. All estimates use the exact stationary
Lorentz factors, with a joint boost carrying the rest
apparatus and ansatz together. Oscillating, translating,
singular or externally supported structures and other
constitutive laws remain separate tests. Analytic
deduction after `27bd043`.
