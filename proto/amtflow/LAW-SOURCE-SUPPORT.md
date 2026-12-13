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

## Results · 2026-12-12 (corrected same day)

**Correction.** The first edition (`e4080d3`) had three defects:

* It gave the material equation as `+c curl curl A′_t`. The correct sign is **minus**.
* Its P1 data (`ξ₀ = curl(fẑ)` with `A′ = A′_t = 0`) are **not** compact in the original variables when the electric shift `λ ≠ 0`. With `A = A′ + λw` and `w_⊥ = ξ̇`, we have `E(0) = A′_t(0) + λξ_tt(0) = λξ_tt(0)`, and that is the noncompact quantity itself.
* It said "field at order t³". For those data `A′ ~ t³` but `E′ = A′_t ~ t²`.

The conclusion stands. Its proof now uses data that are compact in the
original variables (below). The frozen claims above are kept as
written; this section supersedes the P1 data choice and wording.

**Answer.** T3 has no causal member, and the loaded C3 loophole closes
within T3's class. A positive inertia on velocity curl (`γ<0`) makes the
transverse material response nonlocal. For `c≠0` and for `c=0`, compact
compatible original data export material motion, and for `c≠0` the
field, beyond every finite speed.

### Equations (sign checked exactly)

Varying the frozen Lagrangian gives the identity `δℒ − η·EL = ∂_tP⁰ + div P`.
It is checked exactly for polynomial fields, with a planted `+c` control rejected:

    (m − |γ|Δ) ξ_tt = μΔξ − c curl curl A′_t        (div ξ = 0),
    ε A′_tt = −ν curl curl A′ + c curl curl ξ_t.

Original variables: `A = A′ + λw`, `w_⊥ = ξ̇` at linear order, so
`E = A′_t + λξ_tt`.

### P1 · Export from compact original data, c ≠ 0 (proved)

**Data.** `ξ = ξ_t = 0`, `A′_t = 0`, and a compact transverse
`A′ = curl(fẑ)`, where `f ≥ 0` is a radial bump. In the original
variables, `A(0) = A′(0)` is compact, and so is `B(0)`.
`ξ_tt(0) = −c G curl curl A′_t(0) = 0`, so `E(0) = 0` and Gauss holds.
All data are compact.

**Derivatives.** `A′_tt(0) = −(ν/ε) curl curl A′(0)` is compact, so

    ξ_ttt(0) = −c G curl curl A′_tt(0) = (cν/ε) G Δ² A′(0).

The symbol identity `GΔ² = κ⁴G + local`, with `κ² = m/|γ|` and
`G = (m−|γ|Δ)⁻¹`, gives the exterior value

    ξ_ttt(0) = (cν/ε) κ⁴ a curl(u ẑ),     u = e^(−κr)/r,
    a = (1/|γ|) ∫₀¹ f sinh(κr)/(κr) r² dr > 0.

This is nonzero at every exterior point off the z-axis, at every distance.

**Orders, outside the support.**
* `ξ ~ t³`.
* `A′_ttt(0) = 0`, and `A′_tttt(0) = (c/ε) curl curl ξ_ttt(0) = −(cκ²/ε) ξ_ttt(0)`, so `A′ ~ t⁴`, `E′ = A′_t ~ t³` and `B′ ~ t⁴`.
* The original `E = E′ + λξ_tt` is exported at order **t** when `λ≠0` (via `λ t ξ_ttt(0)`), and at order `t³` when `λ=0`.

A finite domain of dependence would make all of these vanish at
exterior points for small t.

### P2 · Export from compact original data, c = 0 (proved)

**Data.** `ξ₀ = (m−|γ|Δ)curl(φẑ)` with radial `φ ≥ 0`, `ξ̇₀ = 0`,
`A′ = A′_t = 0`. Then `ξ_tt(0) = μ curl(Δφ ẑ)` is compact. So
`A(0) = 0` and `E(0) = λξ_tt(0)` are compact.

**Derivatives.** `ξ_ttt(0) = 0`, and
`ξ_tttt(0) = μ² G Δ² curl(φẑ)` has the exterior value
`μ²κ⁴ b curl(uẑ)` with `b > 0`. So the material is exported at `t⁴`,
and the original E at `t²` when `λ ≠ 0`. The field `A′` is decoupled.

**Theorem (scoped).** Take `c = 0`. Let `(ξ₀, ξ̇₀)` be nonzero and supported in a closed ball B. Let U be any nonempty open set in the **exterior of B**, `ℝ³∖B`. Then the material solution does not vanish on U for any time interval `[0, t₀)`.

*Proof.* `L = μΔG` is bounded, so solutions are entire in t, and vanishing on U forces `L^nξ₀ = L^nξ̇₀ = 0` there for all n. Inductively, each `L^nξ₀` is supported in B. Then `G L^nξ₀` is real analytic on the connected exterior of B and zero on U, so it is zero there, and so `L^{n+1}ξ₀` is supported in B. Paley–Wiener–Schwartz plus division by the irreducible quadric make `ξ̂₀` and `ξ̂₁` divisible by every power of `k·k+κ²`. So they vanish identically.

**Not covered.** The theorem does not cover U inside a bounded cavity of a support with holes. There, vanishing need not continue analytically to the exterior. For `c≠0` it is shown by the P1 counterexample family, not for all data.

### P3 · Reformulation and what would change it

In the variables `(ξ, A′)`, or in the original ones, the Cauchy solution
is fixed by the Lagrangian. Rewriting therefore cannot restore support.
The bounded high-k phase speeds of LAW-SOURCE-LOADED T3 come from "a wave
plus a bounded nonlocal term". They are not a cone. A finite-speed model
needs extra local degrees of freedom, such as an independent micro-rotation
with curvature stiffness. That is a different law with new constants
and modes. The same applies to any coupling that leaves a spatial
derivative of velocity in the kinetic energy.

### Exact checks

* **Euler–Lagrange signs:** variational identities for both fields on polynomial data. A planted `+c` material sign is rejected.
* **Fourier Taylor recursion at t=0:** in rational functions of `K=k²` over powers of `D = m+|γ|K`, with exact reduction at the pole `K = −κ²`.
  * **P1:** `ξ_tt = 0`; `ξ_ttt = (cν/ε)K²/D` has a pole; `A′` has no pole through `∂_t³` and has one at `∂_t⁴`. Original `E(0) = 0`. The original E has a pole at `∂_t` iff `λ≠0`, and for `λ=0` first at `∂_t³`. Both signs of c are checked.
  * **P2:** `ξ_tt` has no pole, `ξ_ttt = 0`, and `ξ_tttt` has a pole. Original `E(0)` is compact for both λ.
  * **Old data:** the recursion reproduces `E′ ~ t²` and the noncompact `E(0)` when `λ≠0`.
* **Symbol decompositions:** `GΔ = −1/|γ| + κ²G` and `GΔ² = κ⁴G + local`.
* **Earlier checks kept:** the Yukawa exterior solution, `u′ < 0`, positive bump moments, the curl and integration-by-parts identities, and the first-order cancellation.

**Not machine-checked.** The shell identity, Paley–Wiener, and the
non-vanishing of the bump transform on the quadric, which reduces to the
positive moments.

**Replay.**

```sh
tools/ilk-remote --lane amt-source --no-merge cake -- nice -n 10 env \
  OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 \
  ilk-python -B proto/amtflow/shatter/law_source_support_check.py
```

2026-12-12, cake (Apple M4), one BLAS thread:
* First edition, 5/5. Its sign error lay outside what it checked.
* Corrected checker, first run 7/8. The failure was my test's off-by-one in the derivative index for E (`E^(3)`, not `E^(2)`). The physics assertion was unchanged.
* Rerun: **8/8 OK**.
