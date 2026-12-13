# Does T3's survivor have a finite domain of dependence?

2026-12-12 · **OURS** · Challenges [LAW-SOURCE-LOADED T3](LAW-SOURCE-LOADED.md#t3--constant-shift-plus-an-unmatched-magnetic-coupling) ·
Checks: `shatter/law_source_support_check.py`

## Freeze

*Frozen before any check below was written or run.*

**Concern.** T3 bounded the high-k phase speeds. That is not a support
cone. With `γ = −|γ| < 0` the transverse material kinetic operator is
`m − |γ|Δ`. Its inverse is the Yukawa kernel
`e^(−κr)/(4π|γ|r)`, `κ² = m/|γ|`. So accelerations may appear instantly
outside compact data, even at `c=0`.

**Setting.** Linear perturbations of a homogeneous isotropic rest
background with frozen memory, in shifted variables `(ξ, A′)`:

    ℒ = ½mξ̇² + ½|γ|(curl ξ̇)² − ½μ(∇ξ)²_T + ½εE′² − ½ν(curl A′)² + c curl A′·curl ξ̇,

with ξ transverse (`div ξ = 0`).

**Data.** Smooth, compactly supported, compatible physical data:
* a transverse displacement `ξ₀ = curl(f ẑ)` with radial `f ≥ 0`, `f ≢ 0`, supported in the unit ball;
* `ξ̇₀ = 0`, `A′₀ = A′₁ = 0`.

The labels stay compatible, `s` is unchanged at linear order, and Gauss
(`div εE′ = 0`) holds with zero field.

**Claims.**

* **P1, first-instant export (any c, any `|γ|>0`).** The equations give `(m−|γ|Δ)ξ_tt(0) = μΔξ₀ + c·(local terms in the field data, here 0)`. Outside the unit ball `ξ_tt(0) = μ(m/|γ|)·a·curl(u ẑ)`, where `u = e^(−κr)/r` and `a = (1/|γ|)∫₀¹ f(r) sinh(κr)/(κr) r² dr > 0`. This is nonzero wherever `x²+y² > 0`, at every distance. So no finite domain of dependence exists for these data: a solution vanishing at an exterior point for small t would need `ξ_tt(0) = 0` there.
* **P1 corollary for source observables (`c ≠ 0`).** `A′_ttt(0) = (c/ε) curl curl ξ_tt(0) = −(c κ²/ε) ξ_tt(0)` in the exterior. The field and its curl are exported at order `t³`.
* **P2, cancellations only delay (c = 0).** Data with `ξ̂₀ = 0` on the complex quadric `k·k = −κ²` make `ξ_tt(0)` compact. Example: `ξ₀ = (m−|γ|Δ)curl(φẑ)`. The same mechanism then exports at the next order (`∂_t⁴ξ`). Theorem: for `c=0` the generator `μΔ(m−|γ|Δ)⁻¹` is bounded, so solutions are entire in t. If a solution vanishes on an open exterior set for `0 ≤ t < t₀`, then `ξ̂₀` and `ξ̂₁` vanish to infinite order on the quadric. Exterior analyticity, Paley–Wiener–Schwartz and division by the irreducible quadric then give zero data. **No nonzero compact datum has a finite domain of dependence.**
* **P3, local reformulation.** In the variables `(ξ, A′)` no rewriting changes the Cauchy solution. A finite-speed model needs additional degrees of freedom, such as an independent micro-rotation with its own curvature stiffness. That is a different law with new constants.
* **Consequence.** The T3 window requires `γ<0` whenever `c≠0` (and `γ=0, c≠0` was already acausal). It therefore has **no causal member**: the loaded C3 loophole closes within T3's class. LAW-SOURCE-LOADED's "front speed" should be read as the high-k phase-speed limit, not a support cone.

**Exact checks planned** (rationals, Laurent-exponential algebra, cake,
`nice`, lane `amt-source`):

* The kinetic coefficient vanishes on `k² = −κ²`.
* `(m−|γ|Δ)(e^(−κr)/r) = 0` for `r>0`, together with its derivative and the curl formula.
* The Taylor coefficients of `a` are positive rationals, and the cancelled datum's next-order coefficient is positive.
* The exterior identity `curl curl curl(uẑ) = −κ² curl(uẑ)`.
* That the field equation's coupling places `curl curl ξ_tt` in `A′_ttt`, checked from the stated Lagrangian.

The shell (Green) identity and Paley–Wiener are classical. They are
cited with proof sketches, not machine-checked. Any failure reopens its
claim.
