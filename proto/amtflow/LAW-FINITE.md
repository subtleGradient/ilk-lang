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
