# Can a luminal material front share a density-dependent light normalization?

2026-12-12 · Cross-lane: [LAW-INERTIA](LAW-INERTIA.md) I-A/I-B × [LAW-NONLINEAR](LAW-NONLINEAR.md)/[LAW-EDGE](LAW-EDGE.md) ·
[Module](shatter/law_coincident.py) · [Checks](shatter/law_coincident_check.py) · **OURS**

## Freeze

*Frozen before any code below was written or run.*

**The material** is LAW-INERTIA's finite-strain I-A or I-B solid:

    e_c = A det h + B tr h + C I₂(h),   A = w/2 − 5μ/6,  B = μ/6,  C = μ/3,
    I-A: μ = α, w = 1 + 4α/3;    I-B: μ = α/(1 − b), w = 1/(1 − b),  b = 4α/3.

It has frozen identity memory. Its longitudinal null-cone form is
**exactly zero at every regular strain**: `M − Q = 0` along `P n`
(LAW-INERTIA §5).

**The field.** A local, Lorentz-invariant, parity-even action

    f(t, F, G²),   t = s² = det h,   f = −κ(t)F + ½c_FF(t)F² + ½c_GG(t)G² + …,

with `κ > 0`, so the two-form is luminal at zero background. A
"density-dependent normalization" means `κ_t ≠ 0`.

**Claim to test (paper).**

1. **Linear on the null cone.** On the null cone, in the material rest
   frame, `t = t0(1 + 2w_L − |w_⊥|²)` exactly (LAW-EDGE), with
   `w = P⁻¹ζ′`. So in the longitudinal amplitude:
   * material entry `D_m = 0 + 4t0² ∂²_t f|bg`;
   * mixing `X = 2t0 ∂_t ∂_ℓ f = −2t0 κ_t ℓ_F + O(F0²)`;
   * field entry `D_f = c_FF ℓ_F² + c_GG ℓ_G² = O(F0²)`.
2. **First obstruction (universal in the class).**
   `∂²_t f|bg = −κ_tt F0 + O(F0²)`, so
   `D_m D_f − X² ≤ O(F0³) − 4t0²κ_t²ℓ_F² < 0` for small enough
   nonzero background. Then `P(1)` has a negative direction and a real
   superluminal characteristic. This holds for **every** smooth f.
   * It also holds for null backgrounds (`F0 = G0 = 0`, `ℓ_F ≠ 0`)
     and for a parity-odd axion `θ(t)G`, whose mixing `θ_t ℓ_G` cannot
     cancel `κ_t ℓ_F` for every polarization.
   * **Rest therefore has no causal two-sided neighbourhood** unless
     `κ_t(t0) = 0`.
3. **Second obstruction.** If `κ_t(t0) = 0` but `κ_tt ≠ 0`, then
   `D_m = −4t0²κ_tt F0 + O(F0²)` has **opposite signs** in electric
   (`F0 < 0`) and magnetic (`F0 > 0`) backgrounds. One of them has a
   superluminal material longitudinal mode, even with no mixing.
   * Over an interval of densities, obstruction 2 forces `κ_t ≡ 0`.
4. **The split loophole.** Use material-frame coefficients
   `½I(t)E′² − ½K(t)B′²`, or coaxial tensors ε and ν.
   * The rest-frame light speed is `K/I`. Luminality of both
     polarizations in all directions forces `ε = ν = κI` in the coaxial
     case (proved here).
   * For general linear constitutive tensors, vanishing birefringence
     with the light cone of η forces Maxwell form up to scale and axion.
     That is cited (Lämmerzahl & Hehl 2004), not re-derived.
   * So over a density neighbourhood the split collapses to claim 2.
     At a single density, LAW-SLOPE's mixing `I′E0` and `K′B0` must
     both vanish.
5. **Escapes.**
   * **(a)** `κ` independent of t. The field is then decoupled at
     linear order, and further conditions apply at `O(F0²)` on
     `c_FF(t)` and `c_GG(t)`.
   * **(b)** κ depends only on variables that are stationary to first
     order under the longitudinal null mode: for example retained heat
     per label, or memory, which are advected.
   * **(c)** A positive longitudinal null gap, i.e. not I-A/I-B. That
     is the SC-1 situation, where the LAW-NONLINEAR cone applies.
   * **(d)** Non-local, derivative or constraint couplings, which are
     not tested.

**Exact checks.**

* **X1.** For I-A and I-B, the zero-field longitudinal null entry is 0
  at identity, compression λ = 11/10, and shear `γ_s = 1/10`. The
  transverse entry is positive.
* **X2.** `κ = αt` (CM-like, affine) with c-sets including zero and
  large positive values. In magnetic, electric and crossed-null
  backgrounds at small ε, the `{ζ_L, a}` block of `P(1)` has negative
  determinant. A Sturm census shows a root above 1 in a sample.
  * The obstruction is asymptotic: for each c-set there is an ε below
    which it holds, set by the analytic size ratio. The check reports
    any window at larger ε where large c's restore causality. This is
    **not** a fit.
* **X3.** `κ = α(1 + k₂(t−1)²/2)`, constant c's: at `t0 = 1` the sign of
  `D_m` flips between electric and magnetic, and one is not PSD.
* **X4.** Axion `θ(t)G` added to X2: still not PSD.
* **X5.** Escape (a): constant κ and c's ≥ 0. `P(1)` is PSD and the
  census has no root beyond ±1, at identity, compressed and sheared
  backgrounds, for both I-A and I-B.
* **X6.** The coaxial split algebra for ε and ν.

**Verdict rule.** If X1–X4 hold, the claim stands as a universal
obstruction for local, smooth, invariant actions with frozen memory:
I-A and I-B cannot share any density-dependent field normalization with
a luminal two-form. The listed escapes stay open and are labelled with
their costs. No coefficient fitting.
