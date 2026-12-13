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

## Results against freeze `2065052`

**Widening the comparison cone fails. Feeding the proposed metric back
does not generally preserve coincident fronts.** These are local principal
symbol falsifiers for OURS, not [relativistic admission](RELATIVITY.md).
We use η coordinates, material rest, identity labels unless stated,
`t=det(Ψη⁻¹Ψᵀ)`, `F₀ᵢ=Eᵢ`, `F₁₂=B_z`, and compare to the proposed
g-null wave normal. No physical clock law, relaxation, full source
exchange, reachable domain or signal-support proof is inferred. Both
sectors vary in the same action; holding u external is a control only.

### S1 · unchanged dynamics

For I-A and I-B, propagation along x, potential y, either `B_z` or `E_y`
equal to `±1/100`, the temporal determinant has **one distinct root on
each side** in the frozen open intervals (exact Sturm, endpoints removed).
For `c=0`, write `w` for the material inertia and `α=1/137`. The restricted
diagonals are `w(v²−1)+O(ε²)` and `α(v²−1)`; mixing is `−2αε` (magnetic)
or `−2αvε` (electric). Thus for every fixed finite `c₂` the determinant
at `1+c₂ε²` starts with `−4α²ε²`, including for `c₂=10⁶`.

**Frozen odd-cone determinant claim false.** At `1+βε` its leading
coefficient is `4α(wβ²−α)`. For narrowing with `ε=−1/100`, `β=1`
gives positive determinant and negative material diagonal; `β=1/100`
gives negative determinant. Either supplies a negative direction.

### S2 · metric inside the action

Write `r=√(1−D)`. With **external fixed** u, constant `r=5/4`, `Ω=1`,
`β=0`, the positive root at r has multiplicity three. With **label-derived**
u, `Ψu=0` kills the disformal inverse correction in h, leaving material
action `−r e_c(h_η)`. Even constant D therefore gives multiplicity **two**
at r and **one at 1**: a gap in η units, not a common front. With variable
r, the longitudinal diagonal becomes

    (rw + 2r′e)(v²−1) − 4(r″e + r′w),    e=e_c(I).

Here primes denote t derivatives at 1. **`D′=1, D″=0` fails even at
zero field:** positive constant and positive v² coefficient mean no
real longitudinal speed. A positive diagonal at r alone misses this.

For `β=c=0`, at `v=r` the two rows of `X/ε` are

    B_z: −2rκ′ + κD′/r  − q r²
    E_y: −2κ′  − κD′/r² + q r,     q=κ(1/r−r).

Drop q for external u. The slope matrix has determinant `4κ/r`, but
the dynamic map is **affine**, not linear: the moving rest frame adds
mixing even for constant coefficients. With `D′=0` cancellation requires
opposite κ slopes. With both slopes free these two rows alone allow
`κ′=0, D′=r²(1−r²)`; coincidence still requires a separate condition
on the material diagonal involving D″.
Conformal factors cancel exactly from the Maxwell term, not from
`√−g F_g²` (weight `Ω⁻⁴`) or the material action.

**B3 not established.** The unrestricted trace argument does not prove
injectivity on the projected waves. For fixed null k and transverse
`δF=k∧a`, `k_μ k_ν T_cross^{μν}=0` for every background because
`k·δF=0` and `k²=0`. This nonconformal test direction need not arise
from a particular constitutive law. No general metric exclusion follows.

**B4 fails in the transverse sector.** Isolate `D=0, Ω=1, β=1`.
Write `s=w−e>0`, `μ` for the shear modulus. There is no mixing at
zero field, but varying the material action twice adds `s v²` to the
transverse field diagonal. Its squared speed is `α/(α+s)`, not 1.
The frozen three-dimensional kernel is therefore wrong. For parallel
`F₀ₓ=b` the null speed is `√(1+b²)−b k_x` (the draft used the opposite
sign). The material diagonal is `w(v²−1)/√(1+b²)` for constant κ;
at `b=3/4` the forward direction is negative and the reverse positive.

For transverse backgrounds the exact slopes of X at 1 are
`−2κ′−s` (magnetic) and `−2κ′−(w−2μ−s)` (electric). On this slice the
material term to quadratic field order adds `½ S E_rest,y²`, with
`S=2∂e_c/∂h_yy−e_c`, `S(0)=s`, `∂ζ S=w−2μ` for longitudinal amplitude ζ.
The first electric prediction during recovery omitted the boost of the
wave magnetic field: `E_rest,y=E_y−v a_y+vζ(B_z+a_y)+…`. It predicted
`−415/411` for I-A instead of `−419/822`; the missing term contributes
`+s`. The check extracts the derivative by exact polynomial interpolation
after clearing the metric denominator, not a small-step quotient.

### S3 · normalization versus speed

**Reflection without bulk delay** holds for a stationary sharp step,
linear probes about zero field and no surface sources. At uniform label
stretch λ the transverse pencil is `αλ⁶(v²−1)`; changing λ changes
impedance, not the root. Matching tangential E and H gives the frozen
amplitudes and balances flux `κ₁(1−r²)=κ₂τ²`. A change in the ratio
of magnetic to electric coefficients changes speed. Neither observation
by itself identifies a unique microscopic law.

All six regression checks passed on tosh (37.582 s), including the
counterexamples above. Replay from the repository root:

```sh
tools/ilk-remote --lane amt-split-resume --no-merge tosh -- nice -n 15 ilk-python proto/amtflow/shatter/ast_split_check.py
```
