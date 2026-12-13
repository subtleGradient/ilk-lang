# Independent audit of AT141 angular convergence

## Analytic freeze

Review [AT141](AMT-CONE-ANGLES.md), working blob `f705b252aa78`,
under [AT140](AMT-CONE-SHELL.md). Recompute the full Hessian
and both mixed pairings. Check that [AT139](AMT-CONE-INTERIOR.md)
pays for the transport tail, including vacuum and the time weight.
Require a unique full-mass limit for bounded continuous tests at
every canonical trace, without global skew control, pointwise decay
of the error or a subsequence assumption. Analytic only.

## Verdict · passes under the inherited hypotheses

The limit is unique for each given solution in the chosen frame.
The argument does not determine the angular profile from the total
energy. One wording qualification in §2: “precisely” describes the
direction **necessarily** missed by all these Hessians. An individual
test can have a larger kernel, for instance on a constant plateau.

### Hessian and the two currents

Put `g=∇f(y)`, `H=∇²f(y)`. Since `dy=(dx−y dt)/s`,
`dΦ=(f−y·g)dt+g·dx`. Differentiating the time coefficient gives
`−yᵀH dy`; the two first-gradient terms cancel. Thus

    s ∂²Φ = [ yᵀHy   −yᵀH ] = Uᵀ H U,    U=[−y,I₃].
            [ −Hy       H ]

For a compact temporal test η inside the future, use `η ∂νΦ` in
the [first-index law](AMT-CONE-LAUNCH.md#1-boundary-condition-and-estimate).
The η′ coefficient is M; the η coefficient uses only S by symmetry.
Testing the energy column with `η Φ` instead gives A′. Explicitly,

    M  = ∫ [ρ(f−y·g) + J⁰ⁱ g_i] dx,
    A′ = ∫ [ρ(f−y·g) + Jⁱ⁰ g_i] dx.

Only the sum replaces the mixed slots by `2m`. Local integrability
suffices since each temporal window sees a common compact spatial
support. No separate skew trace at infinity is needed.

### What pays for each tail

The [PP rest stress](AMT-CONE-RESIDENCE.md#1-statement-and-scope)
has nonnegative diagonal entries and congruence preserves positivity.
The [AT139 cutoff](AMT-CONE-INTERIOR.md#2-remove-the-outer-boundary-using-the-launch-pressure-budget)
bounds the integral of `D/l` on `l≤L` uniformly before weakening
the integrand. Monotone convergence and `l/s≤√(1+K²)` give

    Q(t)=∫_{|y|≤K} D dx,       ∫ Q(t) dt/s < ∞.

Indeed `U=UP` and `UUᵀ=I₃+yyᵀ`, so `T=USUᵀ≥0` has
`tr T≤(1+K²)D`. The squared norm of `US e₀` is at most `ρ tr T`
by rowwise Cauchy–Schwarz for S, even when ρ vanishes. Contracting
T with H and applying spatial Cauchy–Schwarz to B now give

    |M′(t)| ≤ (1+K²) ‖H‖∞,op Q(t)/s,
    |B(t)|² ≤ (1+K²) ‖g‖∞² E₀ Q(t).

Thus M has finite variation in the tail and B is square integrable
in `u=log(s/b)`. There is no extra factor of s in the variation:
`|dM/du| du=|M′(t)| dt`.

### Every trace and one measure

For `z=A/s`, the sum above gives `(e⁻ᵘ z)′=e⁻ᵘ(2B−M)` in u.
The terminal term vanishes by boundedness. On `[u,∞)` the kernel
`exp(u−v)` has integral one and squared integral `1/2`, so the
error is bounded by the remaining variation of M plus `√2` times
the remaining L² norm of B. Both vanish. This controls every u:
the locally absolutely continuous A agrees almost everywhere with
the [canonical pairing](AMT-CONE-PEAKS.md#1-a-peak-costs-spacetime-energy-even-when-the-skew-is-large),
which is continuous since freezing Φ at any nearby time costs at
most `E₀` times the uniform change of Φ. Hence they agree everywhere.

The [AT140 shell](AMT-CONE-SHELL.md#3-combine-the-three-regions)
also holds for y: for large t the shell of half-width δ/2 in r/t
maps inside the δ shell in r/s. The smooth compact test limits
therefore extend by uniform density to a positive functional on
`C₀(ℝ³)` whose representing measure vanishes off the sphere and
has mass `E₀` by a compact plateau there. Uniqueness follows on
that test class alone. For bounded continuous f, cutting off outside
`|y|≤2` costs at most `‖f‖∞` times a vanishing exterior mass.
On this ball replacing y by `(x−O)/t` moves points by at most
`2b/t`, within a common compact set for late t. This proves the
stated convergence without assuming uniform continuity at infinity.
