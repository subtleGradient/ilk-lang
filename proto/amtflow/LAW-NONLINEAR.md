# Can an invariant nonlinear field energy rescue the shared αs² modulus in every background?

2026-12-12 · Follows [LAW-SLOPE](LAW-SLOPE.md) · [Module](shatter/law_nonlinear.py) ·
[Checks](shatter/law_nonlinear_check.py) · **OURS**

## Freeze

*Frozen before any code below was written or run.*

**The model** extends LAW-SLOPE's realization of the [common-state repair](LAW-COMMON.md):

    ℒ = −e(s) + f(F, G; s),
    f = −K(s) F + ½c_FF F² + c_FG F G + ½c_GG G²,   K = αs²,
    F = F_μν F^μν/4 = (B² − E²)/2,   G = E·B.

* **Material:** SC-1 with isotropic memory, so `e = ms + s²/2 + αs²Φ`.
* **Coefficients:** constant c's.
* **Signature and units:** `−+++`, with `c = ρ_τ = n₀ = 1` and
  `P_c = ½`, so the energy-density unit is `ρ_τc² = 2P_c`.
* **Invariance:** f depends only on invariants, so the field part does
  not depend on frame. The material enters only through `s` in K.

**Backgrounds.** Each is a constant field at material rest with `s = 1`:

* magnetic;
* electric;
* crossed null (`E0 ⟂ B0`, `|E0| = |B0|`);
* a generic oblique background with both invariants nonzero.

**Perturbations.** All six amplitudes of a plane wave in a rational unit
direction k̂ (three displacements and three spatial potentials, in
temporal gauge). Include directions with `k̂·E0 ≠ 0`, where Gauss
couples dilatation to the longitudinal potential. For gauge checks, add
a₀ as a seventh amplitude.

**Prediction to test (paper, before code).**

* **Mixing is rank one.** The only material–field coupling is
  `−K′ δs ℓ_F`, with `δs = k·ζ` and `ℓ_F = B0·δb − E0·δe`.
* **At null speed,** the Maxwell quadratic form vanishes on transverse
  polarizations.
* **The Schur complement.** Eliminate the longitudinal displacement
  (gap `A − C = m − 4α/3`) and the longitudinal potential (Gauss,
  `O(1)` self term). The transverse quadratic form at leading order is
  then

      S = (c_FF − K′²/(A−C)) ℓ_F² + 2c_FG ℓ_F ℓ_G + c_GG ℓ_G²,
      ℓ_G = E0·δb + B0·δe.

* **Surjectivity.** In each listed background, `(ℓ_F, ℓ_G)` covers all
  of ℝ² over directions and polarizations.
* **The bound.** The predicted sharp all-direction null bound at leading
  order is the matrix inequality

      [[c_FF − K′²/(A−C), c_FG], [c_FG, c_GG]] ⪰ 0.

  It is the same for every background, so the predicted outcome is
  compatibility, not incompatible inequalities.
* **Canonical units.** For `K′ = 2α` and `K = α`:
  `c̃_FF ≥ 4/(m − 4α/3)` per `ρ_τc²`. That is `2/(m − 4α/3)` per `P_c`.
  LAW-SLOPE's review wrote "per P_c" for the larger number; test that
  normalization.

**Tests.**

* **N1, structure.**
  * Gauge null vector; temporal-gauge determinant zero at v = 0.
  * SC-1 material block at zero field.
  * The material–field block has rank ≤ 1 with its material image ∥ k̂.
  * The longitudinal-potential coupling appears exactly when `k̂·E0 ≠ 0`.
* **N2, threshold switching.**
  * At background amplitude `10⁻⁴`, `P(1)` (temporal gauge) is PSD at
    `c_FF = need × 101/100` and not PSD at `× 99/100`, in a direction
    with `ℓ_F ≠ 0`.
  * Same for every background type and both masses.
  * `c_GG < 0` fails; `c_FG² > (c_FF − need)c_GG` fails.
* **N3, sufficiency per direction (exact).**
  * Write `P(v) = v²M + vJ + C`, with M the kinetic matrix, J the part
    linear in v, and C the part independent of v.
  * If `P(1) ⪰ 0` and `2M + J ≻ 0`, no real characteristic has `v > 1`.
    The same holds for v < −1 using `2M − J`.
  * Certify this for all tested directions and backgrounds with c's
    strictly inside the cone.
  * Hyperbolicity (all roots real) is **not** claimed.
* **N4, Euler–Heisenberg control.**
  * With s-independent K (no mixing) and EH ratios `(c_FF, c_FG, c_GG) ∝ (8, 0, 14)`,
    the transverse `P(1)` entries for k̂ ⟂ E0 are exactly
    `c_FF E0²` and `c_GG E0²`.
  * The resulting 4:7 split must match the textbook polarization
    assignment.
* **N5, normalization.** Exact conversion of the threshold to canonical
  units, per `ρ_τc²` and per `P_c`.

**Verdict rule.**

* **Survives:** N1–N3 pass as predicted. The bound is then necessary and
  sharp at leading order for null-cone positivity in all directions.
  Certified sufficiency holds only for the tested directions, against
  real superluminal roots.
* **Rejected:** any background yields a condition outside the matrix
  inequality.
* **Not claimed:** global sufficiency, finite fields, static energy
  minimum, R1 heat, moving backgrounds or hyperbolicity.

## Results · 2026-12-12

**The prediction survives. The backgrounds impose compatible
conditions, not incompatible ones.** Magnetic, electric, crossed-null
and generic oblique backgrounds all give the same leading-order bound.
It is necessary and sharp:

    c_FF − K′²/(A−C) ≥ 0,   c_GG ≥ 0,   (c_FF − K′²/(A−C)) c_GG ≥ c_FG²,
    K′²/(A−C) = 4α²/(m − 4α/3)   (shared K = αs², at rest).

Here A is the material inertia and C its stiffness, so `A − C` is the
longitudinal gap.

**Run.** `tools/ilk-remote --lane amt-common --no-merge tosh -- nice -n 15 bash -c 'cd proto/amtflow/shatter && ilk-python -B law_nonlinear_check.py'`:
**6/6 OK** in 18 s, exact. Before the first run I found two wrong
expectations in the checks by inspection and corrected them:

* the longitudinal potential's v² term, which is `K v²`, not 0;
* a malformed range assertion.

The model and the frozen predictions were not changed.

**Mutations.** A scratch run applied four mutations, each caught by 1–4
tests:

* `K′ = α` in the threshold;
* the threshold without the `4α/3` gap;
* the sign of `δe` in `ℓ_F`;
* `c_GG` dropped from the model.

### What was established

* **N1 · Structure (exact, 4 backgrounds × 8 directions × 3 speeds × 2 masses).**
  * Gauge null vector `a_μ ∝ k_μ`, and the temporal-gauge determinant is
    zero at v = 0.
  * The material block is SC-1's: `(m+1)v² − (1+4α/3)` longitudinal and
    `(m+1)v² − α` transverse.
  * Every material–field column, including a₀, is parallel to k̂.
    So the coupling is **rank one** and goes through dilatation only.
  * The dilatation couples to the longitudinal potential exactly when
    `k̂·E0 ≠ 0`. That is Gauss's entry for oblique electric backgrounds.
    It enters the transverse Schur complement only at `O(ε³)`.
* **N2 · Threshold switching (exact signs, ε = 10⁻⁴, 11 directions).**
  * `c_FF = 1.01·need` with `c_GG = need` makes `P(1)` PSD in every
    background and both masses.
  * Each of the three violations fails in **every** background:
    `0.99·need`, `c_GG < 0`, and an oversized `c_FG`.
  * The exact transverse Schur complement matches the leading-order
    prediction, with a residual that falls at least fivefold per decade of
    ε (`10⁻³ → 10⁻⁴`). That is an order check, not a bound.
* **N3 · Certified per direction.** For c's strictly inside the cone:
  * `P(±1) ⪰ 0` and `2M ± J ≻ 0` in every tested direction and
    background. Then `P(v) − P(1) = (v−1)[(v+1)M + J] ≻ 0` for `v > 1`,
    so there is **no real characteristic with |v| > 1** in those
    directions.
  * The unrepaired shared modulus fails somewhere in every background.
* **N4 · EH control.** Use s-independent K and
  `(c_FF, c_FG, c_GG) = (8, 0, 14)ξ`, the textbook ratio for
  `ξ[(E²−B²)² + 7(E·B)²]`.
  * **Electric background:** `δe ∥ E0` gets `c_FF E0²`; `δe ⟂ E0` gets
    `c_GG E0²`.
  * **Magnetic background:** `δe ∥ B0` gets the "7" and `δe ⟂ B0` the "4".
    That matches the standard assignment.
  * Without s-dependence there is no material mixing.

### Why the backgrounds agree (paper)

The field part depends only on the invariants, so the frame does not
matter. Material enters only through `δs·(−K′)ℓ_F`, where
`ℓ_F = B0·δb − E0·δe`.

**At null speed:**

* The Maxwell quadratic form and the background-weighted pieces
  `F0·δF_quad` and `G0·δG_quad` all vanish on transverse polarizations.
* What remains is the rank-two form in `(ℓ_F, ℓ_G)`.
* Eliminating the longitudinal displacement subtracts `K′²ℓ_F²/(A−C)`.

**Covering all of ℝ².** In each tested background type, `(ℓ_F, ℓ_G)`
covers ℝ² as direction and polarization vary:

* electric or magnetic: `k̂ ⟂` the field;
* crossed null: counter-propagating;
* generic oblique: covered as well.

So any one of these backgrounds already imposes the full matrix
condition, and no background adds more.

**Exception.** A crossed-null background with co-propagating waves gives
`ℓ_F = ℓ_G = 0`. Those waves travel at exactly c at this order (the
`(0, 0, −1)` direction is in the tested set).

### Normalization and size review

* **Canonical units.** The canonical field is `Ã = √K A`, so `c̃ = c/K²`
  and the threshold is

      c̃_FF ≥ 4/(m − 4α/3) per ρ_τc² = 2/(m − 4α/3) per P_c
           ≈ 8.16 or 4.04 per ρ_τc²,   4.08 or 2.02 per P_c.

* **Correction to the [LAW-SLOPE review](LAW-SLOPE.md#leading-order-nonlinear-response-that-removes-the-obstruction-this-mode-only).**
  Its "≈ 8.1 or 4.0 per P_c" is per `ρ_τc² = 2P_c`. Per `P_c` the
  values are half that. I have not edited that file; the parent should
  correct it.
* **Speed shift.** In the polarization `δe ∥ E0`, the speed shift is
  `−Δv² ≈ (c̃_FF − c̃_need)Ẽ0²`.

**Conditional size comparison.** This is arithmetic, not evidence. It
uses three identifications:

1. P_c from [PP 275](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L275):
   `P_c = c⁷/(4πħG²) ≈ 3.7·10¹¹² Pa`.
2. The A sector at canonical normalization is the Maxwell field, with
   energy density `½Ẽ²`.
3. QED's Euler–Heisenberg coefficient applies:
   `ξ = 2α²ħ³/(45 m_e⁴ c⁵) ≈ 1.67·10⁻³⁰ Pa⁻¹`.

**Result.** The threshold is about `1.1·10⁻¹¹²` or `5.5·10⁻¹¹³ Pa⁻¹`.
EH's `c_FF = 8ξ ≈ 1.3·10⁻²⁹ Pa⁻¹` exceeds it by about **10⁸³**. EH also
has `c_GG = 14ξ > 0` and `c_FG = 0`, so it lies inside the cone.

**What this changes in the LAW-SLOPE review.** That review's "size fixed
relative to P_c, not an observed or sourced value" stands for sourcing.
In magnitude, the required nonlinearity is **Planck-suppressed**: it is
needed only at field energy densities approaching `P_c`. Under these
identifications, QED's own vacuum nonlinearity would exceed it by a
wide margin.

* QED's nonlinearity has been observed only indirectly so far, as
  light-by-light scattering in heavy-ion collisions.
* Direct laboratory vacuum birefringence has not been detected (PVLAS
  limits).
* None of identifications 1–3 is established for AMT.

The same arithmetic shows that the slope obstruction **itself** is only
`|Δv²| ~ Ẽ²/P_c` at the field strengths at which it bites.

## Necessary vs sufficient

| Claim | Status |
|---|---|
| Matrix inequality, for null-cone positivity at leading order in all directions and all four backgrounds | **necessary**: analytic, with exact switching on samples |
| Strictly inside the cone: no real root with `|v| > 1` | **certified** for 11 directions × 4 backgrounds × 2 masses at ε = 10⁻⁴; leading-order argument for all directions |
| Hyperbolicity (all roots real), finite fields, static energy minimum, moving backgrounds, R1 heat, s-dependent c's | **not tested** |
| A closed law | **no**: this adds one sourceless function `f(F, G)` (three leading coefficients) |

**Gate unchanged.**

## Next discriminator

**Hyperbolicity at finite field.** The certified test excludes real
superluminal roots only. Complex roots of the gyroscopic pencil would
break well-posedness instead. Compute the discriminant of the
`ζ_L`–transverse block at finite ε along the cone's edge, where
`c_FF = need` and `c_GG → 0`. Then check the static energy of a uniform
background with the rescue term. That is the smallest test that could
still exclude the invariant rescue.
