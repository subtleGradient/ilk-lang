# Can a dynamically widening common cone cure the coincident split?

2026-12-12 · Tom's strain idea, tested against [AST-ONSET](AST-ONSET.md) and
[LAW-COINCIDENT](LAW-COINCIDENT.md) · [Module](shatter/ast_split.py) ·
[Checks](shatter/ast_split_check.py) · **OURS**. The pinned-source metric
audit belongs to another lane and is not repeated here.

## Freeze

*Frozen before any code below was written or run.*

**The setting** is LAW-COINCIDENT's: a `det/tr/I₂` solid with an
exactly luminal longitudinal front, and an invariant field
`−κ(t)F + ½c F²`. At v = 1 the saturated subspace N = {w_L, a_⊥}
carries:

* diagonals `O(ε²)`, where ε is the background field amplitude;
* mixing `X = −2t0κ_t ℓ_F = O(ε)`, odd under field reversal.

**Two readings of the idea.**

* **(A) Comparison cone only.** The dynamics are unchanged, and only
  the cone `c₊(state)` that characteristics are compared against moves.
* **(B) Common metric fed into both principal parts.** One smooth,
  observer-independent, state-dependent metric `g` replaces η in the
  material and field actions (`√−g`, `h_g = Ψg⁻¹Ψᵀ`, `F_g`). It is built
  from existing data: label density t, material velocity u, and the
  material-frame field `E_μ = F_μν u^ν`. Candidates:
  * conformal `Ω²(t)η`;
  * disformal `η + D(t)u⊗u` (isotropic widening or narrowing);
  * oriented `η + β(u⊗E + E⊗u)` (preferred orientation, odd in the
    field).

**Predictions (paper).**

* **A1.** The coincident pair splits at first order in opposite
  directions: `v² = 1 ± kε + O(ε²)`. By AST-ONSET item 2 no smooth
  `c₊` can follow it.
  * An isotropic cone built from field invariants is even in ε, so its
    first-order shift is zero, and `c₊ − 1 = O(ε²) < kε` for small ε.
  * An oriented cone is odd. It widens one propagation sense and narrows
    the other.
  * Choosing `c₊` after seeing the fastest root is excluded (AST-ONSET).
* **B1 · conformal.** Maxwell's action is conformally invariant in four
  dimensions, so `Ω(t)` drops out of the field action **exactly** and
  cannot change X. The cone is unchanged.
* **B2 · disformal, D(t).** In the material frame,
  `g = diag(−A, 1, 1, 1)` with `A = 1 − D`. The field becomes
  `½(κ/√A)E² − ½κ√A B²`. The cone speed is √A, so both fronts stay
  luminal with respect to g when D is frozen.
  * **Mixing:** electric backgrounds carry `(κ/√A)_t`; magnetic ones
    carry `(κ√A)_t`.
  * Cancelling both needs `κ_t = A_t = 0`. **The linear map
    `(κ_t, D_t) → (X_mag, X_elec)` has rank 2.**
  * Feeding `D(t)` into the material may also move its front off the
    common cone (`D_m ≠ 0` at zero field). If so, that is the gap
    escape, not a common cone.
* **B3 · general metric (paper).** Feeding any `g(state)` adds mixing
  `κ T^EM_μν(F0, δF)·∂_w g^μν`. That cannot reproduce the trace term
  `κ_t F0:δF` for all backgrounds and polarizations:
  * T^EM is traceless, so a conformal `∂g` gives zero;
  * for null F0, `T^EM ∝ k⊗k`, so it vanishes only for `∂g ∝ g`.

  So a non-conformal `∂_w g` adds an **independent** mixing. It also
  creates the obstruction on its own when `κ_t = 0`, unless the
  material leaves the cone.
* **B4 · oriented metric (β).**
  * At rest `T^{0i} = 0`, so there is no `O(1)` material–field mixing.
  * At `O(ε)` it moves only the longitudinal (Gauss) channel, not
    `a_⊥`, so it cannot cancel X.
  * It also makes the field's own cone odd in E (as in A1).
* **Smallest escape** (unchanged from LAW-COINCIDENT): `κ_t = 0` with a
  frozen or conformal metric, or a positive material gap paid for by
  `c_FF ≥ need`.

**Exact checks.**

* **S1.** In LAW-COINCIDENT's model (κ = αt, small B0 or E0, both signs
  of ε), Sturm counts near 1 show one root in `(1, 1+δ)` and one in
  `(1−δ, 1)`.
  * The `N`-block determinant at `v = c₊ = 1 + c₂ε²` is negative for
    small ε and every rational `c₂`, including `10⁶`.
  * At `c₊ = 1 + βε` it is negative for the sign of ε with
    `βε < 0` (narrowing).
* **S2.** A jet model with the fed metric
  `g = η + D(t)u⊗u + β(u⊗E + E⊗u)` and `Ω(t)²` conformal factor:
  * the material `√−g e_c(h_g)` and the field `√−g[−κF_g + ½cF_g²]`;
  * u is derived from the labels and normalized by η;
  * the frozen background uses `D0 = −9/16`, so the cone speed is
    `5/4`, a **widened** cone.

  It checks:
  * both fronts are luminal with respect to g at zero field for frozen
    D, Ω and β;
  * Ω_t leaves X unchanged;
  * X is linear in `(κ_t, D_t)`, and the 2×2 map over (magnetic,
    electric) has nonzero determinant;
  * β leaves the `a_⊥` mixing at `O(ε)` unchanged;
  * whether `D_t ≠ 0` moves the material front at zero field, reported
    as found.
* **S3.** The correction to LAW-COINCIDENT below.

**Correction to LAW-COINCIDENT (owned here).** Its next discriminator
("does light slow under adiabatic compression?") does **not** diagnose
a scalar normalization κ(t).

* κ multiplies `E²` and `B²` equally. A uniform compressed region keeps
  speed c, while the impedance `Z ∝ 1/κ` changes.
* The signature of κ(t) is **reflection without delay**: at normal
  incidence on a density step, `r = (κ₁ − κ₂)/(κ₁ + κ₂)`, with unchanged
  transit time.
* A speed change needs a split or disformal metric (`K/I ≠ 1`), and B2
  addresses that.
* Check: the 1D Fresnel amplitudes for `ε = ν = κ`, by exact matching.
