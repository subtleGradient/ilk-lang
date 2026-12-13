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

## Results · 2026-12-12

**The concern is correct. T3 has no causal member, and the loaded C3
loophole closes within T3's class.** A positive inertia on velocity curl
(`γ<0`) makes the transverse material response nonlocal. Compact,
compatible data export acceleration instantly to every exterior region.
For `c≠0` the source observables are exported as well. The T3 window
needed `γ<0` whenever `c≠0`, and `γ=0, c≠0` was already acausal.

### P1 · First-instant export (proved; any c, any `|γ|>0`)

The Euler–Lagrange equations of the frozen Lagrangian (integration by
parts checked exactly) are:

    (m − |γ|Δ) ξ_tt = μΔξ + c curl curl A′_t        (div ξ = 0),
    ε A′_tt = −ν curl curl A′ + c curl curl ξ_t.

For the frozen data, `A′_t(0) = 0` and `ξ_tt(0) = G μΔξ₀`, with
`G = (m − |γ|Δ)⁻¹`. Write `Δ = (m − (m−|γ|Δ))/|γ|`. Then
`GΔf = (mGf − f)/|γ|`, so outside the unit ball

    ξ_tt(0) = μ(m/|γ|) curl((Gf) ẑ),      Gf = a e^(−κr)/r,
    a = (1/|γ|) ∫₀¹ f(r′) sinh(κr′)/(κr′) r′² dr′ > 0,

by the Yukawa shell identity: the sphere average of `e^(−κ|x−y|)/|x−y|` is
`e^(−κr) sinh(κr′)/(κr′r)`. With
`curl(u ẑ) = (u′/r)(y, −x, 0)` and `u′ = −(κr+1)e^(−κr)/r² < 0`, the
acceleration is **nonzero at every exterior point off the z-axis, at
every distance**. A finite domain of dependence would require
`ξ_tt(0, x) = 0` at points beyond the reach of any finite speed for small t.

**Source observable.** In the exterior, `Δu = κ²u`, so
`curl curl curl(uẑ) = −κ² curl(uẑ)` and

    A′_ttt(0) = (c/ε) curl curl ξ_tt(0) = −(cκ²/ε) ξ_tt(0) ≠ 0.

The field and `B′ = curl A′` appear everywhere at order `t³`.

### P2 · Cancellations only delay (proved for c = 0)

Data with `ξ̂₀ = 0` on the quadric `k·k = −κ²` give a compact
`ξ_tt(0)`; for example `ξ₀ = (m−|γ|Δ)curl(φẑ)`. With `L = μΔG`, though,
`L²ξ₀ = μ²ΔGΔ curl(φẑ)` has the exterior part
`μ²κ²(m/|γ|) b curl(uẑ)`, with `b > 0` for `φ ≥ 0`. So it is exported at `∂_t⁴`.

**Theorem.** In general, L is bounded (its symbol `−μk²/(m+|γ|k²)`), so
solutions are entire in t. Suppose a solution vanishes on an open set U
outside a ball containing the support, for `0 ≤ t < t₀`. Then every
`L^n ξ₀` and `L^n ξ̂₁` vanishes on U. On the exterior, `G(·)` is real
analytic (its operator annihilates it there), so each `G L^n(·)` is
compactly supported. By Paley–Wiener–Schwartz and division by the
irreducible, smooth quadric `k·k + κ²`, `ξ̂₀` and `ξ̂₁` are divisible by
every power of `k·k + κ²`. They therefore vanish on a tubular
neighbourhood of the quadric, and so identically. **No nonzero compact
transverse datum has a finite domain of dependence.**

### P3 · Reformulation and what would change it

In the variables `(ξ, A′)` the Cauchy solution is fixed by the
Lagrangian, so rewriting cannot restore support. The bounded high-k
phase speeds of LAW-SOURCE-LOADED T3 are the wave part of "wave plus
bounded nonlocal term", not a cone. A finite-speed model needs extra
local degrees of freedom. An independent micro-rotation with curvature
stiffness, for example, is a different law, with new constants and new
modes, and it would need its own source justification and its own audit.
This also applies to any coupling that leaves a spatial derivative of
velocity in the kinetic energy.

### Exact checks

* The kinetic coefficient vanishes on `k² = −κ²`, and the real-k transverse symbol is bounded by `μ/|γ|`.
* `(m−|γ|Δ)(e^(−κr)/r) = 0` exactly. This uses Laurent-exponential algebra over rationals for three κ and two `|γ|`.
* `u′ = −(1/r² + κ/r)e^(−κr)`, so every coefficient is negative. `Δu = κ²u`.
* The Taylor moments of `a` and `b` (bumps `(1−r²)^4`, `(1−r²)^6`; 30 terms) are positive rationals. Every term of the κ series is nonnegative because `f ≥ 0`.
* The polynomial identities `curl³(φẑ) = −curl(Δφ ẑ)` and `curl a·curl b − a·curl curl b = div(a × curl b)` hold exactly. The latter is the integration by parts behind the field equation.
* The first-order cancellation `L(m−|γ|Δ) = μΔ` holds, and the next order keeps its pole.

**Not machine-checked.** The shell identity and Paley–Wiener are cited
with the sketches above. The exact bumps are `C³` and `C⁵`. Every step
uses only `f ≥ 0` with `f ≢ 0` and compact support, so a `C^∞`
nonnegative bump behaves identically.

**Replay.**

```sh
tools/ilk-remote --lane amt-source --no-merge cake -- nice -n 10 env \
  OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 \
  ilk-python -B proto/amtflow/shatter/law_source_support_check.py
```

2026-12-12, cake (Apple M4), one BLAS thread: **5/5 OK, first run**.
