# Is the luminal edge robust to strain and motion?

2026-12-12 · Follows [LAW-FINITE](LAW-FINITE.md) · [Module](shatter/law_edge.py) ·
[Checks](shatter/law_edge_check.py) · **OURS**

## Freeze

*Frozen before any code below was written or run.*

**The model** is LAW-FINITE's with one extension:

    ℒ = −e(s, Y) − αs²F + ½c_FF(s)F² + c_FG FG + ½c_GG G²

* **Material:** SC-1 with memory γ, `Y = γ⁻¹C`, `C = s^{2/3}h⁻¹`.
* **Coefficients:** only `c_FF` may depend on s. **The ansatz** is
  `c_FG = c_GG = 0`, as at the edge. No claim is made outside it.
* **Masses:** both, m = ½ and m = 1. Units `c = ρ_τ = 1`, `P_c = ½`.

**Backgrounds.** A uniform field F0 together with each of:

* **(a)** isotropic compression or rarefaction `P = λI` with `s0 = λ³`,
  and γ = I (no shape stress);
* **(b)** elastic simple shear `P = I + γ_s e₁e₂ᵀ` at `s0 = 1`, with
  γ = I;
* **(c)** the same shear fully relaxed, `γ = C0`;
* **(d)** material moving at speed β through the field, with labels
  `ψ¹ = γ_β(x − βt)`;
* **(e)** compression combined with a boost.

**Analytic criterion (paper, before code).**

* On the null cone, in the material rest frame,
  `s² = s0²(1 + 2w_L − |w_⊥|²)` exactly, with `w = P⁻¹ζ′` and k̂ null.
  So `K = αs²` stays linear in the longitudinal amplitude.
* Let κ be the null-cone gradient of K in ζ′, and Q the material's
  null-cone form, both at zero field. At leading order in F0, the
  ℓ_F-polarized mode is causal iff `c_FF ≥ need(k̂) := κᵀQ⁻¹κ`.
* **Luminal in every direction** at leading order iff
  `c_FF = need(k̂)` for every k̂, i.e. need(k̂) is direction-independent.

**Predictions.**

* **E1 · compression and rarefaction with constant `c_FF = need(1)`.**
  * `need(s0) = 4α²s0³/(m − 4αs0/3)`, which increases with s0.
  * At first order,
    `d ln need/ds = 3 + (4α/3)/(m − 4α/3) > 0` for both masses.
  * **Compression** (s0 > 1) gives a superluminal root at leading order
    for any field `F0 ≠ 0`, at first order in `s0 − 1`. **Rarefaction**
    gives subluminal light. So the constant edge is unstable under
    compression.
* **E2 · c_FF(s) = need(s).**
  * Luminal at leading order in F0 under isotropic strain, which needs
    `s0 < 3m/(4α)`.
  * At finite F0, the slope `c_FF′ ≠ 0` adds mixing `∝ c_FF′F0` and a
    gap correction. Predicted: the double root splits at finite field,
    with a sign that depends on the sign of F0. One of magnetic or
    electric is then superluminal.
  * The size and sign are measured exactly, not assumed.
* **E3 · elastic pre-shear.** The first-order change in `need(k̂)` is a
  traceless quadratic form in k̂, so it is positive in some directions
  for either sign of γ_s.
  * **Consequence:** no `c_FF(s)` keeps every direction luminal. Since
    `s0 = 1`, it cannot see the shear.
  * Causality then needs `c_FF ≥ max over k̂ of need(k̂)`: a strict
    interior with margin `O(|γ_s|)`. Its coefficient is computed
    exactly.
* **E4 · relaxed pre-shear.** By relabeling invariance this is
  physically the unsheared state, so the edge stays exactly luminal.
  This is a control.
* **E5 · boosts.** The theory is covariant. The moving material in
  background (d) is the rest material in the transformed field. So the
  edge stays exactly luminal, with `v = ±1` double roots in both
  propagation senses along x and in oblique directions.
  * Compression plus a boost (e) inherits E1's failure.

**Tests.**

* **K1.** Jets with a general background Ψ0 and memory γ. Exact `P(v)`;
  zero-field `need(k̂)`; characteristic polynomials with Sturm root
  census (`law_finite.root_report`).
* **K2.** E1: `need(s0)` against the closed form for λ ∈ {9/10, 1,
  11/10}, both masses. Root census at small F0 in the magnetic and
  electric backgrounds.
* **K3.** E2 at small and moderate F0 of both signs. Report the
  splitting.
* **K4.** E3: need(k̂) at `γ_s = ±1/100` over a direction set. Check
  that its first-order part is traceless (the sum over an orthonormal
  triple equals 3·need(1) to first order, checked by halving γ_s), and
  that it exceeds need(1) somewhere. Characteristic census at
  `c_FF = need(1)`, and at `need(1)·(1 + margin)` with the computed
  margin.
* **K5.** E4 and E5 censuses. The boost uses `β = 3/5` (so γ_β = 5/4,
  rational), along x and oblique.

**Verdict rule.** Report as found, with no retuning after a look.

* **Edge robust in this ansatz:** E1–E3 fail to break luminality.
* **Only a robust interior:**
  * any strain breaks luminality at first order;
  * any `c_FF(s)` choice is broken by shear or by finite field.
