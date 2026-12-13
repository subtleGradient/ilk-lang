# How much clock contrast does a finite-work rigid core require?

## Freeze AT209

Combine [AT206](AMT-NULL-PHASE-DRIFT.md) and the
transverse structure of [AT208](AMT-NULL-PHASE-EDGE.md).
Use the exact integrated exchange with divergence-free
b and curl-free pulled electric field to price only
clock differences in a spatial norm. Seek a quantitative
necessary cost at every strictly sublight drift, including
sound, without a quiet half-space or a high derivative
bound. Do not constrain phase levels or require small
total energy. Analytic only.

## Result · an all-speed necessary contrast, including exact sound

Let `V<1` be the rigid speed relative to the exterior,
`D=1−V²`, `d=1−3V²`. Use the [AT206 chart](AMT-NULL-PHASE-DRIFT.md)
and its `G,H,h`. Let

    N²=|∇X|²+|∇Y|²,      Λ=C_S ‖ |f′(X)| N ‖₃,
    X=ψ_χ−(ψ_σ+ψ_φ)/2,     Y=ψ_σ−ψ_φ,

where `‖u‖₆≤C_S ‖∇u‖₂` on three-space. Every nontrivial
smooth finite-work rigid profile in the periodic comparison
with `h≤min(1/4096,√D/128)` must satisfy

    Λ ≥ √D / 8.

This is not a threshold for existence. It rules out
even long-tailed sonic profiles below a scale-sensitive
cost, without estimating any derivative of the stored
gradients. At fixed gradient size the norm without the
phase multiplier grows linearly under spatial dilation.
Since `|f′|≤|κ|`, the same necessary bound holds with
`C_S |κ| ‖N‖₃` on the left.

### 1. Price the exchange without a longitudinal clock norm in the energy

Set `W²=Σ|g_i⊥|²`, `S=W²+|d|Σ|g_i∥|²` relative to
the drift direction (arbitrary at rest). The two terms
in the stationary interaction of AT206 have magnitudes
of the contractions `f b·∇Y` and `f e·(∇u×∇Y)`,
where `u=(ψ_σ+ψ_φ)/2`. Use `b=curl A`, `e=∇Φ`
with homogeneous H¹ potentials in L⁶ and Coulomb gauge,
so `‖∇A‖₂=‖b‖₂`, `‖∇Φ‖₂=‖e‖₂`. These potentials
exist by closure and Fourier inversion, solely as
integral tests on a rigid profile.

Integrating by parts moves the derivative onto f:

    |∫ T_b| ≤ ∫ |A| |f′| |∇X×∇Y|,
    |∫ T_e| ≤ ∫ |Φ| |f′| |∇u| |∇X×∇Y|.

Indeed curl of a gradient and divergence of a cross
product of gradients vanish. The cutoff errors vanish
by the L⁶ potential and L² effort tails with a bounded
L³ cutoff derivative; f is bounded. No term involving
an unbounded phase primitive remains. The two contrast
rows in clock-index space are orthogonal of squared
lengths `3/2,2`, so

    |∇X×∇Y| ≤ |∂∥ X| |∇⊥Y| + |∇⊥X| |∇Y|
             ≤ √2 N W.

By Hölder and `|∇u|≤h`, this gives

    2 |∫(T_e−T_b)| ≤ 4 Λ ‖H‖₂ ‖W‖₂.

The transverse factor is essential at d zero. Pointwise
estimation before integration by parts would instead
require control of `∂∥Y` there.

### 2. A single metric estimate on both sides

Use `Q=F_w+2(P−B)` with [AT206's notation](AMT-NULL-PHASE-DRIFT.md#1-identities-and-uniform-control).
By the gauge amplitude identities and spatial dilation,
`∫Q=−2∫(T_e−T_b)`. Take `w∥=−2` and both transverse
weights `b₀=−2` for `d≥0`, `b₀=0` for `d<0`. The
exact quadratic part is

    S + |e⊥|² + D |b⊥|² + (b₀+3)(|e∥|²+|b∥|²).

The scalar parallel coefficient is `−(1+b₀)d=|d|`.
In contrast to AT206, no lower bound on |d| is
needed because the interaction has already been
estimated with W alone.

For each clock use the [exact sonic pressure formula](AMT-NULL-DRIFT.md#3-keep-the-sonic-degeneracy-in-the-exact-pressure)
`−Δ_i/D_i` with `Δ_i=|g_i⊥|²+d |g_i∥|²`.
The quoted bounds `|1/D_i−1/2|≤3h` and
`|∇(1/D_i)|≤3` apply. The trace weight has magnitude
at most six, the coefficient contracting the clock
derivative has norm at most `2h`, and its contraction
with `∂Δ_i` costs at most four times the corresponding
summand of S. Thus the exact clock error costs at most
`(18+12+6) h S`. In particular there is no pure
longitudinal error to absorb at sound.

For the overlap quotient the same AT186 bounds give
`4H⁴,20H³,64H⁶` for its value, field derivative and
axis-gradient derivative respectively. The combined
field coefficient in Q has norm at most `6H`
(weights `2−w_j` and `−2−Σw+w_j`). The cost is
at most `24H⁴+120H⁴+128h H⁶≤256H⁴`. Hence

    Q ≥ (1−36h) S + (D−256h²) H²
      ≥ (S+D H²)/2.

Combining with §1 and `W²≤S` excludes any nonzero
integral of `S+D H²` when `Λ<√D/8` (the estimates
even allow a larger sufficient margin). At exact
sound compatibility makes any remaining longitudinal
gradient independent of the transverse coordinates;
square integrability sets it to zero.

The work and norms refer to the same exterior bath
under joint boosts. Neither the smallness neighborhood
nor the lower bound is uniform at light. This is a
necessary test on a rigid remnant, not on the
[amplified time-dependent pulse](AMT-NULL-PHASE-RELEASE.md).
Analytic deduction after `f92fed5`.
