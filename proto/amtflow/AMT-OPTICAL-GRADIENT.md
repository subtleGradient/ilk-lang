# Does completing the scale gradient square preserve finite signals?

## Freeze AT23

Test [AT22](AMT-OPTICAL-CENTER.md)'s required correction from the
energy `|grad(q+|d|²/α³)|²` with unchanged canonical curl and
scale brackets, unchanged b and no gradient of π. Verify the
nodal cancellation and reaction. Use a constant nonzero loaded
equilibrium and a transverse direction. Require an actual support
test, not an inference from phase velocity alone. Compare the
incomplete mixed term and an arbitrary skew-gradient square weight.
Analytic only.

## Result · the positive square fails even on matched initial perturbations

Completing the square repairs the selected instantaneous scalar
budget. The required reciprocal variation then gives a branch
with no finite signal cone. Removing part of the square produces
unbounded high-frequency growth instead. This is a test of **one
Hamiltonian family in unchanged variables**, not of all derivative
closures.

### 1. A favorable uniform control and its reaction

In the [AT19 units](AMT-OPTICAL-WORK.md) take the constant electric
coefficient one, magnetic coefficient `q²`, scalar inertia coefficient
one, zero potential, `χ=|d|²/α³` (a load here, not heat). Consider

    H=(|d|²+q²|b|²+π²)/2 + q² L/2,
    L=|grad q|²+2 grad q·grad χ+γ |grad χ|².

The pure slip equilibrium of AT19 in the released-normalization
control is available: constant `d=d₀ ŷ`, `q=q₀=1−d₀²/α³`
strictly between zero and one, `π=b=0`. The square corresponds
to `γ=1`; the mixed term alone to zero. No adjustment of the
overall work normalization repairs the prior pressure issue.

Use variational, not partial, derivatives in the canonical pair:

    q_t=π,
    π_t=div[q² grad(q+χ)]−q(|b|²+L),
    d_t=−curl(q² b),       b_t=curl E,
    E=d−(2d/α³) div[q² grad(q+γχ)].

In particular the term in E follows by integrating the gradient
of `δχ=2d·δd/α³` by parts. It is the reaction that would be
missed by inserting the scalar correction alone. For compact
variations or periodic data the scalar and curl brackets are
skew-adjoint, giving integrated energy conservation. These
equations change the induction relation if the original slip
is identified with d rather than E. This is already an issue
for source fidelity.

On [AT22's test](AMT-OPTICAL-CENTER.md), initialize `q=1−χ`,
`π=b=0`. At the center both gradients vanish, `q_tt=0` as
required, and `Δχ=2ε² tr(SᵀS)/α³` supplies exactly the missing
term. For the completed square E=d throughout that initial slice.
The test does not claim continued ledger agreement.

### 2. Exact linear subsystem

Linearize about the finite loaded control, varying only x, with
`s=δq`, `D=δd_y`, `B=δb_z`, `l=2d₀/α³≠0`. These satisfy
both divergence constraints. In particular

    D_t=q₀² B_x,     B_t=∂x[D−l q₀² ∂xx(s+γlD)],
    s_tt=q₀² ∂xx(s+lD).

In Fourier space at wavenumber k the vector `(s,D)` satisfies
`Y_tt=−M(k)Y` with

    M=[ q₀² k²          q₀² l k²
        q₀⁴ l k⁴        q₀² k²+γ q₀⁴ l² k⁴ ],
    tr M=2q₀² k²+γ q₀⁴ l² k⁴,
    det M=q₀⁴ k⁴+(γ−1) q₀⁶ l² k⁶.

If `γ<1`, the determinant is negative for large real k. The
negative eigenvalue diverges in magnitude: order k⁴ for γ
negative, `|k|³` for zero, k² for `0<γ<1` by trace and
determinant. Exponential growth at arbitrarily short wavelength
fails a finite-derivative continuous Cauchy estimate. Equivalently
the gradient form was indefinite. For `γ≥1` the real squared
frequencies are positive at nonzero k (the discriminant is
`γ² q₀⁸ l⁴ k⁸+4 q₀⁶ l² k⁶`). This is not sufficient for causality.

### 3. Direct failure of compact support

For `γ≥1`, consider the initial column

    s(0)=−lD(0),    π(0)=B(0)=0.

This matches the pure slip ledger and its first rate under the
d identification. For `γ=1` it also has `δE_y=D` initially.
Write λ_f,λ_s for the two eigenvalues, labeled at large
complex k by

    λ_f=γ q₀⁴ l² k⁴+O(k²),     λ_s=O(k²).

Here the asymptotics are the elementary quadratic formula along
the ray `k=R exp(iπ/4)`, choosing the square root of the
discriminant asymptotic to `γ q₀⁴ l² k⁴`. The multiplier from
the initial D to D at fixed time t is

    m_t(k)=c_f cos(t√λ_f)+(1−c_f)cos(t√λ_s),
    c_f=[q₀² k²+(γ−1)q₀⁴ l² k⁴−λ_s]/(λ_f−λ_s).

This follows from D and its second derivative at zero time.
The entire matrix power series in M removes apparent branch
singularities. For `γ>1`, `c_f→(γ−1)/γ`. At `γ=1`, the
determinant gives `λ_s=O(1)` and
`c_f∼1/(q₀² l² k²)`: the fast branch is weakly excited, not
absent. Along the ray the magnitude of the fast cosine grows
as `exp(t√γ q₀²|l| R²+O(1))/2` for every fixed `t>0`.
The slow cosine is at most exponential in R. Thus the multiplier
cannot obey any bound `C(1+R)^N exp(LR)` for finite L,N.

If all compact smooth D perturbations propagated within a fixed
finite distance L by that time, the translation-invariant kernel
of this column would be supported in `[−L,L]`: approximate the
delta by smooth compact bumps and pass to the distributional
limit. The real multiplier is polynomially bounded, so this
limit exists. The Fourier transform of a compact distribution
has precisely the excluded exponential-type upper bound, by
testing against the complex exponential with a compact cutoff.
Hence **no finite signal bound** holds. Planar dependence is a
legitimate necessary test: a local finite cone in three-space
would also bound propagation from a slab. One can match the
planar divergence-free data on an arbitrarily wide transverse
plateau by cutting off a vector potential, with the scalar
perturbation fixed by the resulting electric variation.

The comparison uses a physical inertial bath slice; no finite
joint boost can turn a violation of the η slab cone into causal
propagation. This is a linearized failure at any fixed nonzero
loaded equilibrium. At `l=0` the two wave operators decouple,
so testing cold rest alone misses it. The ledger itself is not
invariant even for the matched column at `γ=1`: initially
`(s+lD)_tt=−l q₀² k² D(0)` for each Fourier mode. The support
test concerns the actual Hamiltonian dynamics, not a projection
to maintain that relation. Adding new constraints, changing the
brackets, or transforming the conjugate variables together could
change this conclusion and requires a different test. Analytic
deduction after `4153695`.
