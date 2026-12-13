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
