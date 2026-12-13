# Finite-field hyperbolicity and static energy of the invariant rescue

2026-12-12 · Follows [LAW-NONLINEAR](LAW-NONLINEAR.md) · [Module](shatter/law_finite.py) ·
[Checks](shatter/law_finite_check.py) · **OURS**

## Freeze

*Frozen before any code below was written or run.*

**The model** is LAW-NONLINEAR's:

    ℒ = −e(s) − αs² F + ½c_FF F² + c_FG FG + ½c_GG G²

* **Material:** SC-1 with isotropic memory.
* **Units:** `c = ρ_τ = 1`, `P_c = ½`, so the leading-order threshold is
  `need = 4α²/(m − 4α/3)`.
* **Masses:** both, m = ½ and m = 1.

**Choices.**

* **Edge (minimal):** `(c_FF, c_FG, c_GG) = (need, 0, 0)`.
* **Interior:** `(2·need, 0, need)`.
* **Control:** no rescue, `(0, 0, 0)`.

**Backgrounds.** Each is uniform, at material rest with `s = 1`:

* magnetic;
* electric;
* crossed null;
* generic oblique (the four used in LAW-NONLINEAR).

Amplitudes are `ε ∈ {1/10, 1/2, 1, 2, 3, 5}`.

**Directions.** A fixed rational set, including k̂ parallel to the field,
perpendicular to it and oblique.

**Tests.**

* **F1, finite-field characteristics (exact).**
  * Take `p(v) = det P(v)` in temporal gauge, by exact interpolation of
    degree ≤ 12.
  * Square-free part via `gcd(p, p′)`, then Sturm counts.
  * **Weakly hyperbolic** iff every distinct root is real.
  * **Causal** iff no root lies in `(1, ∞)` or `(−∞, −1)`.
  * Record the multiplicities of the rational roots 0 and ±1, and the
    kernel dimension of `P(v*)` there (semisimplicity).
* **F2, static energy (exact Hessians).**
  * Legendre transform to `H(D, B, strain)` for static plane
    perturbations, with `δD ⟂ k` (Gauss) and `δB = k × a`.
  * Local static minimum iff that Hessian is PSD.
  * Report the first loss for each choice and background.
* **F3, rest material under non-uniform fields.**
  * Label equation at identity labels and rest.
  * Exact checks on a single null plane wave of arbitrary polynomial
    profile, two crossed waves, and a static harmonic magnetic field.

**Predictions (paper, before code).**

* **P1, Gauss stiffening.** Take an electric background with
  `k̂ ∥ E0` and c's = 0. The longitudinal block gives
  `v_L² = (1 + 4α/3 + 3αE0²)/(m + 1 − αE0²)`.
  * It becomes superluminal at `E0² = (m − 4α/3)/(4α)`: about 16.8
    (m = ½) or 33.9 (m = 1).
  * Positive c_FF raises the longitudinal ℒ_EE and moves this threshold
    up.
  * This is a finite-field limit that the transverse rescue cannot
    remove.
* **P2, edge.** At the edge, the leading `O(ε²)` shift of the ℓ_F mode
  is zero. The sign of the next order decides the edge.
  * **No sign is predicted.** If a real root has `|v| > 1` at any
    sampled `ε ≤ 1` in any background, the edge is excluded at finite
    field.
* **P3, interior.** Hyperbolic and causal at `ε ≤ 1/2` in every tested
  direction. Any failure at larger ε is reported with the field strength
  and mechanism.
* **P4, static energy.**
  * In a magnetic background, `H = αB²/2 − c_FF B⁴/8` per unit volume
    along B. It loses convexity at `B² = 2α/(3c_FF)` and is unbounded
    below for `B² > 2α/c_FF`.
  * The truncated quadratic rescue is therefore only a local (small-field)
    response.
  * Electric backgrounds stay convex for `c_FF ≥ 0`.
* **P5, rest material.** At rest with identity labels, the label
  equation reduces to `∂_i(f_s) = 0`, where `f_s = −K′(1) F` for
  constant c's.
  * Rest is a solution iff F is uniform.
  * A single null plane wave has `F = G = 0` and solves the nonlinear
    field equations exactly. It leaves rest material unforced.
  * Crossed waves and non-uniform static fields exert the body force
    `−K′∇F`.
  * So any focusing argument must include material motion at `O(K′F)`.

**Degeneracies to identify.**

* The temporal-gauge `v = 0` double root, a Jordan block removed by
  Gauss.
* Luminal double roots for `k̂ ∥ B0` and for co-propagation with a
  crossed-null background.
* Transverse material double roots, which are isotropic and therefore
  semisimple.
* The edge's leading-order luminal mode.

**Verdict rule.** Report each choice by background, direction and
amplitude. A result contrary to a prediction is reported as found, with
no retuning of grids or choices after a look. This is a test of
necessary conditions, not a law.

## Results · 2026-12-12

**Run.** `tools/ilk-remote --lane amt-common --no-merge tosh -- nice -n 15 bash -c 'cd proto/amtflow/shatter && ilk-python -B law_finite_check.py'`:
**6/6 OK** in 53 s, exact.

* **Mutations.** A scratch run applied three mutations, each caught by
  1–3 tests: edge `c_FF × 1.01`, K without s-dependence, and the sign of
  the static jet flipped.
* **Freeze slip.** The first run failed one assertion of my own frozen
  P4 algebra. `H = αB²/2 − c_FF B⁴/8` *peaks* at `B² = 2α/c_FF` and turns
  negative only beyond `4α/c_FF`. The freeze had conflated the two. The
  check now tests both statements; "unbounded below" is unchanged.
* **The scan.** The frozen grid ran on tosh as
  `ilk-python -B law_finite.py`, job `d20261212-195055-97c6d2`:

  2 masses × 3 choices × 4 backgrounds × 6 amplitudes × 7 directions = 1008 exact characteristic
  polynomials and static Hessians

  The checks re-verify the key rows. Amplitudes ε are in field units
  where `K(1) = α`, so the field energy density is `u = αε²/2`,
  i.e. `u/P_c = αε²`. For example, `ε = 1` gives 0.7% of P_c and
  `ε = 3` gives 6.6%.

### Scan summary (directions failing out of 7)

| Choice | Background | ε ≤ 1 | ε = 2 | ε = 3 | ε = 5 |
|---|---|---|---|---|---|
| edge, m = ½ | magnetic | clean | clean | 2 non-hyperbolic | 5 non-hyperbolic |
| edge | electric | clean | clean | clean | clean |
| edge | crossed null | clean | clean | clean | 3 static only |
| edge | generic oblique (`|B0| = √5 ε`) | clean | 3 static only | 3 non-hyperbolic | 3 non-hyperbolic |
| interior, m = ½ | magnetic | clean | clean | 4 non-hyperbolic | 2 non-hyperbolic, 5 superluminal |
| interior | electric | clean | clean | clean | clean |
| interior | generic oblique | clean | 3 non-hyperbolic | 4 | 7 |
| none (control) | every background | 5–7 superluminal at every ε | | | |

* **m = 1** follows the same pattern at larger field, because `need` is
  smaller. For example, the edge holds through ε = 3 in a magnetic
  background.
* **"Static only"** means the static Hessian loses positivity while the
  characteristics stay real and causal. See the note on crossed-null
  backgrounds below.

### Findings by prediction

* **P1, Gauss stiffening: confirmed exactly.**
  * Electric background with k̂ ∥ E0 and no rescue: `p(v)` is divisible
    by `A K v² − (C K + β²)`. Here `A = m+1−αE0²`, `C = 1+4α/3−αE0²` and
    `β = 2αE0`.
  * It becomes superluminal between `E0 = 4` and `4.1` (m = ½) and
    between `5.8` and `5.9` (m = 1), bracketing
    `E0² = (m − 4α/3)/(4α)`.
  * The edge and interior remain causal there through `E0 = 5`, because
    `ℒ_EE` grows with `c_FF`.
  * **Mechanism:** compression changes `D = K(s)E`, Gauss restores
    `div D = 0` with a longitudinal field, and that adds stiffness.
* **P2, edge: FOUND exactly luminal, not excluded.**
  * Below the static loss, every tested background and direction has
    both transverse modes at **exactly `v = ±1`**: double roots with
    2-dimensional kernels, so semisimple. No root lies beyond ±1.
  * **Paper proof.** On the null cone,
    `s² = det h = 1 + 2ζ_L − |ζ_⊥|²` exactly, so `K = αs²` is linear in
    `ζ_L`. The SC-1 gap is exactly `m − 4α/3`, and the null-cone form
    becomes

        ½(m − 4α/3) ζ_L² − 2α ζ_L ℓ_F + ½ need ℓ_F² = ½(m − 4α/3)(ζ_L − 2αℓ_F/(m − 4α/3))².

    The longitudinal potential adds a positive self term while
    `K − c_FF F0 > 0`, and with `c_GG = c_FG = 0` the `ℓ_G` mode carries
    nothing.
  * **So the edge is the unique choice in the cone with no birefringence
    and no shift in light speed** in any uniform background, at finite
    field. Inside the cone, light is subluminal. Without the rescue, one
    mode is luminal and one superluminal.
  * **It is marginal.** An s-dependent `c_FF`, a different K curvature or
    a moving background could push it either way. Those are untested.
* **P3, interior: confirmed** at `ε ≤ 1/2`, and the scan shows it holds
  through ε = 1.
* **P4, static energy: confirmed for electric, revised for magnetic.**
  * **Electric** backgrounds stay convex with `ℒ_EE ≻ 0` through
    `E0 = 5`.
  * **Magnetic** convexity is lost **earlier** than the field-only
    prediction `B² = 2α/(3c)`. The material's magnetostriction lowers
    it. For k̂ ⟂ B0 the exact static condition is

        (α − 3c B²/2)(1 + 4α/3 + αB²) ≥ (2αB)²,

    and it brackets the exact Hessian's switch in all six cases: edge
    m = ½ at 2.9–3.0, versus 3.35 field-only.
  * **The same instability exists without the rescue**, at
    `B² = (1 + 4α/3)/(3α)` (B between 6.7 and 6.8, about 0.34 P_c of
    field energy). A strong uniform magnetic field makes compression of
    the medium statically unstable.
  * **Coincidence with hyperbolicity.** In every rescued case the static
    loss coincides with the loss of hyperbolicity. A root pair passes
    through `v = 0` and turns imaginary, which is a static instability,
    not superluminality.
* **P5, rest material: confirmed.**
  * The jet gradient gives `ℒ_s = −(m+1) − 2αF` for every uniform
    background. The label equation at rest is `∂_i(ℒ_s) = −2α ∂_i F`.
  * A single null plane wave of any profile has `F = G = 0` identically.
    It solves the nonlinear field equations and exerts no force.
  * Counter-propagating waves (`F = −2p′r′`) and a static harmonic field
    `B = ∇(x² − y²)` (`F = 2(x² + y²)`) both have `∇F ≠ 0`, so rest is
    **not** a solution.
  * **Consequence:** any focusing or self-trapping argument must evolve
    the material, which is driven at `O(K′∇F)`. A static
    focusing-on-rest argument is invalid wherever beams overlap.

### Degeneracies

* **`v = 0`:** multiplicity 2 with a 1-dimensional kernel, in every case.
  This is temporal gauge's Jordan block, and Gauss removes it. With
  `k̂·E0 ≠ 0` it couples to `ζ_L` (P1).
* **`k̂ ∥ B0`:** `ℓ_F = ℓ_G = 0`, so both polarizations are exactly
  luminal and semisimple for all three choices.
* **Crossed null, inside the cone:** the sense with `ℓ_F = ℓ_G = 0`
  (here `−ẑ`, along E0 × B0) is luminal and doubled, while the opposite
  sense is subluminal.
* **Transverse material modes:** these are isotropic double roots that
  decouple from the field. They account for the remaining repeated
  roots.
* **Edge:** luminal double roots at ±1 in every direction (P2).

**Crossed-null backgrounds and "static only" failures.** These carry
momentum, so a minimum of lab-frame static energy is not the right
stability criterion there. It would be energy at fixed momentum, or a
comoving frame. They stay hyperbolic and causal. I report them; I do not
interpret them.

## Scope

* **Necessary checks** on uniform backgrounds at material rest, for the
  truncated quadratic f. The truncation is itself only local: it holds
  up to roughly `c̃Ẽ² ~ 1/3`, a few percent of P_c in field energy for
  the edge and interior.
* **Not shown:**
  * global well-posedness, or strong hyperbolicity at irrational
    repeated roots beyond the isotropy argument;
  * moving or strained backgrounds;
  * R1 heat;
  * s-dependent c's;
  * a closed law.

**Gate unchanged.**

## Next discriminator

**Is the edge's exact luminality robust?** It rests on
`K ∝ s² = det h` being exactly linear in `ζ_L` on the null cone. Test:

* `c_FF(s)` with a nonzero slope;
* a boosted material background, where the light cone and the material
  frame differ;
* a pre-strained (sheared) background, where `det h` keeps its
  structure but `Φ` couples.

If any of these splits the luminal double root outward, the edge fails.
The interior then becomes the minimal admissible choice, with vacuum
birefringence predicted.
