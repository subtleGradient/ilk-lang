# Can the periodic amplifier leave a stationary texture?

## Freeze AT205

Revisit [AT185](AMT-NULL-STATIC.md) for the bounded
[AT193 interaction](AMT-NULL-PHASE.md) at `0<a≤1/4`.
Do not assume homogeneity in X or a bound on absolute
phase excursions. Test stationary finite-work profiles
in the exterior bath, including noncompact tails, full
gauge and clock reactions and exact Lorentz factors.
Identify which amplitude variations remain legitimate
and whether a size-independent exclusion survives.
Analytic only.

## Result · the bounded periodic pump cannot hold a stationary remnant

In the [AT193 domain](AMT-NULL-PHASE.md) every smooth
stationary finite-work profile on all space with the
uniform exterior rates is trivial in gradients and
field. The argument works for arbitrary total work
and arbitrarily many phase windings on the real lift.
It uses neither dilation nor variation of the physical
phase X. In fact the sufficient amplitude range extends
through `a=1/2` for square-integrable profiles.

### 1. Vary the unbroken difference and both gauge potentials

Write `φ_i=t+ψ_i`, `g_i=∇ψ_i` in the exterior bath.
The rates are forced by stationary gradients and
compatibility. Put

    u=(ψ_φ+ψ_σ)/2,    Y=ψ_σ−ψ_φ,    X=ψ_χ−u,
    z=∇Y,    L=Σ[P(1−|g_i|²)−P(1)]+I+R/(1−W).

The static interaction is the coefficient of
`−f(X) F∧(dt+du)∧dY` in laboratory volume, since
the extra dY wedges to zero. Denote the dt contribution
by T_b and the du contribution by T_E. They are linear
in b and E respectively, both linear in z at fixed u,X,
and `|T_b|≤a |b| |z|`. In particular the temporal
momenta of this representative are stationary.

Set `V=E·L_E`, `B=b·L_b`, `Z=z·L_z` holding u,X
fixed in the last derivative. Testing the electrostatic
potential, spatial vector potential and Y separately
gives

    ∫(V+T_E)=∫(B+T_b)=∫(Z+T_E+T_b)=0.

Thus `∫(V−B−Z−2T_b)=0`. The electric interaction
cancels exactly. Varying X by its own amplitude would
instead introduce `X f′(X)` with no uniform bound.

These identities are also valid for noncompact tails.
For `a≤1/4` the [work bound](AMT-NULL-PHASE.md#2-bound-the-metric-dependent-work-even-with-large-common-boosts)
gives square integrability of gradients and fields;
assume it directly for larger a. Closure gives the
potentials as in [AT185](AMT-NULL-STATIC.md#1-keep-both-parts-of-the-pump).
Use L⁶ representatives of the test potentials and Y;
subtracting a constant from the Y test does not vary X.
Every varied effort is L² since f is bounded and the
other factors are bounded with at least one L² factor.
Cutoff errors vanish by Hölder with the L³ cutoff
gradient and L⁶,L² tails. No bound on the undifferentiated
X or its support enters.

### 2. Exact positive sign

Let `H²=|E|²+|b|²`, `t₀=1−W`, `C=R/t₀²`.
Stationarity gives `|g_i|²<1/10`. The negative clock
gradient derivative is `p(g)=g/√(1+2|g|²)` and its
Jacobian has smallest eigenvalue above `1.2^(−3/2)`.
Consequently the pure clock part of −Z is

    z·[p(g_σ)−p(g_φ)]/2 ≥ 0.38 |z|².

The exact field contraction is

    V−B=(1+2I/t₀) H²+C(E·W_E−b·W_b).

The J derivative cancels by equal bidegrees. At fixed
axis `W≤2 W_lab=H²` by the [AT185 boost bound](AMT-NULL-STATIC.md#2-a-positive-combination-independent-of-κ).
Its positive quadratic matrix has norm at most one,
so the absolute partial difference is at most `2H²`.
The remaining contribution to Z is `−C z·W_gφ/2`.
The corresponding axis variation has velocity norm
at most `|z|/2≤1/√10` since the actual velocity is
`−g_φ`. The hyperboloid differential bound of AT185
gives `|z·W_gφ|/2≤2W (10/9)/√10 ≤ H²`.
Using `C≤1/225`, `|I|≤W<1/16` yields

    V−B−Z−2T_b ≥ 0.85 H² + 0.38 |z|² − 2a H |z|.

This is strictly positive off zero even for `a=1/2`,
since `0.85·0.38>1/4`. Therefore the fields and z
vanish. With F zero every remaining scalar equation
reduces to `div p(g_i)=0`. Test each by its own
potential with the same cutoff argument to conclude
`g_i=0`. Only spatially uniform phase offsets remain.

This exclusion uses the coupled gauge and clock
equations on the rest slice carried under joint boosts.
It does not exclude motion relative to the exterior,
internal oscillations, nontrivial defects or departure
from the regular domain. Analytic deduction after
`8837cbd`.
