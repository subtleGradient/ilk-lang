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

## Results · 2026-12-12

**Verdict: only a robust interior survives, within the ansatz.** The
ansatz is `c_FF(s)` with `c_FG = c_GG = 0`.

* **Strain.** Compression breaks a constant edge at first order in
  strain.
* **Shear.** Elastic pre-shear breaks every `c_FF(s)` at first order,
  because the shift is direction-dependent.
* **Finite field.** A `c_FF(s)` that tracks density makes electric
  backgrounds superluminal.
* **What leaves the edge alone.** Boosts (by covariance) and relaxed
  shear (by relabeling).
* **Not claimed.** Nothing is claimed about anisotropic field couplings,
  strain-dependent `c_FG` or `c_GG`, or derivative couplings.

**Run.** `tools/ilk-remote --lane amt-common --no-merge tosh -- nice -n 15 bash -c 'cd proto/amtflow/shatter && ilk-python -B law_edge_check.py'`:
**5/5 OK** in 39 s, exact.

* **Mutations.** A scratch run applied three mutations, each caught:
  the slope of need halved, relaxed shear treated as elastic, and the
  sign of the shear flipped.
* **First run.** One assertion of mine failed, not a prediction.
  Rarefaction leaves `v = 1` with multiplicity 1, not 0, because with
  `c_GG = 0` the ℓ_G polarization is always exactly luminal. E1 is about
  the ℓ_F mode; the assertion now says so.
* **Probes.** Two scratch probes on tosh came before the checks: a smoke
  test and an E2 census. The shear coefficient below was read off the
  smoke probe and then verified to second order. It is marked FOUND, not
  frozen.

### Findings

**All-direction criterion (exact on the null cone).**

* Leading order in the field: `c_FF ≥ need(k̂) = κᵀQ⁻¹κ`, for every
  rest-frame direction. Here `κ = ∂K/∂ζ′` and Q is the material's
  null-cone form.
* The edge is luminal in all directions iff need(k̂) does not depend on
  direction.
* At finite field the form also picks up c_FF's own s-dependence (E2).

**E1 · compression and rarefaction (confirmed).**

* `need_dir` equals `4α²s0³/(m − 4αs0/3)` exactly at λ ∈ {9/10, 1,
  11/10} in three directions, and
  `d ln need/ds = 3 + (4α/3)/(m − 4α/3)` exactly. That is about 3.02
  (m = ½) or 3.01 (m = 1).
* With constant `c_FF = need(1)` at `F0 = 1/10`, magnetic or electric:
  compression by λ = 11/10 gives a superluminal root; rarefaction by
  λ = 9/10 is subluminal, apart from the always-luminal ℓ_G mode.
* **This is the first-order instability of the saturation equality.**
  Any compressed region with any field makes the constant edge
  superluminal, so sound waves alone break it.

**E2 · `c_FF(s) = need(s)` (confirmed).** The double root splits at
every tested field (`F0 = 1/10, 1`), density (λ = 9/10, 11/10) and
mass:

* magnetic backgrounds are subluminal;
* **electric backgrounds are superluminal.**

A constant `c = need(s0)` is exactly luminal only at that one density.
Exact luminality on any density interval would need both `c = need` and
`c′ = 0`, but `need′ > 0`, so **no `c_FF(s)` in the ansatz achieves it**.

**E3 · elastic pre-shear (confirmed; coefficient FOUND).**

* The first-order part of need(k̂) is

      need(k̂) = need(1)·[1 + (4α/3)/(m − 4α/3)·γ_s k̂ᵀSk̂] + O(γ_s²),   S = e₁e₂ᵀ + e₂e₁ᵀ.

  Checked by symmetric differences, with a residual that falls at least
  3× when γ_s is halved.
* It is traceless, since an orthonormal triple sums to `3·need(1) + O(γ²)`.
* The shift is odd in γ_s and indefinite over k̂, so each sign of shear
  has superluminal directions at the constant edge.
* A margin of `c_FF ≥ need(1)·(1 + 2a|γ_s|)`, with
  `a = (4α/3)/(m − 4α/3)` (≈ 0.0199 or 0.0098), restores causality in
  all six tested directions at `|γ_s| = 1/100`.
* **Since `s0 = 1`, no `c_FF(s)` can absorb this shift.** It comes from
  the shear-modulus part of the null gap, `(4α/3)(1 + γ_s k̂ᵀSk̂)`.

**E4 · relaxed pre-shear (confirmed).** `need(k̂) = need(1)` exactly in
all six directions at `γ_s = 1/10`. The constant edge stays exactly
luminal (double roots at ±1, nothing beyond).

**E5 · boosts (confirmed).**

* Material moving at β = 3/5 through magnetic, electric or mixed fields:
  exact luminal double roots at ±1 along +x, −x and two oblique
  directions, with nothing beyond. **Both propagation senses** stay
  luminal.
* Compression combined with the boost keeps E1's failure.

## What survives

**Within the ansatz:** a strict interior with margin. To first order in
strain, at leading order in the field, and on isotropic memory:

    c_FF ≥ need(s)·[1 + (4α/3)/(m − 4α/3)·|γ_s|_max] + (finite-field term from c_FF′, electric sign),

where `|γ_s|_max` is the largest eigenvalue of the elastic shear.

* **Sizes.** The shear margin is small, at `a ≈ 2%` per unit shear for
  m = ½. The density dependence is not small, at `≈ 3 × δs`.
* **Cost.** A constant `c_FF` must exceed `need` at the **highest
  density** the medium reaches. A `c_FF(s)` that tracks density brings
  in E2's electric superluminality, at a size set by `c_FF′F0`.
* **The edge's distinctive prediction of no birefringence does not
  survive** robustly. Robust admissible choices are strictly inside the
  cone, so light is subluminal and birefringent in fields. This is
  consistent with Euler–Heisenberg-type signs (LAW-NONLINEAR). That is
  not evidence for EH.

**Not shown:**

* anisotropic (strain-coupled) field energies or strain-dependent
  `c_GG` and `c_FG`, any of which could restore an edge;
* derivative couplings;
* R1 heat or relaxation dynamics (elastic shear relaxes on τ);
* finite-strain closed forms;
* hyperbolicity at large strain.

**Gate unchanged.**

## Next discriminator

**Is the interior margin a fixed constant or a state function?** The
interior needs `c_FF ≥ max need`. Under R1, elastic shear relaxes, while
density does not. So the binding constraint is the **largest
compression** reachable from rest by causal SC-1 dynamics. SC1-DOMAIN
bounds its range.

The next test is to compute `need(s_max)` over that domain for both
masses. If `need` diverges first, at `s → 3m/(4α)` where the null gap
closes, no finite constant `c_FF` works, and the field energy must
depend on density.
