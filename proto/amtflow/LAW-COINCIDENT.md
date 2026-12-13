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

## Results · 2026-12-12

**Verdict: a universal obstruction within the class, with three viable
escapes.** The class is local, smooth, Lorentz-invariant field actions
`f(t, F, G²)`, with or without a parity-odd axion θ(t)G, coupled to the
frozen-memory `det/tr/I₂` solids.

* **The obstruction.** These solids cannot share **any**
  density-dependent field normalization (`κ_t ≠ 0`) with a luminal
  two-form. Weak fields always give a real superluminal characteristic,
  whatever the nonlinear field energy. A curvature `κ_tt` adds a second,
  independent failure of opposite sign in electric and magnetic
  backgrounds.
* **No anisotropy loophole.** A material-frame optical split collapses
  back to the invariant case as soon as light must remain luminal,
  proved here for coaxial tensors.

**Run.** `tools/ilk-remote --lane amt-common --no-merge tosh -- nice -n 15 bash -c 'cd proto/amtflow/shatter && ilk-python -B law_coincident_check.py'`:
**7/7 OK** in 13 s, exact.

**Disclosures from the first run.** It had 5/7. Both failures were
check design, not the claim:

* **Exploratory window.** My "huge" c-set had a huge `t`-slope, which
  *adds* to the mixing, so no window opened. That window was never a
  frozen prediction. The check now reports both kinds of c-set; see X2.
* **Inadmissible escape parameters.** The X5 escape test used
  `c_FF = 1` with `F0 = 3/200`, which gives `f_F = −κ + c_FF F0 > 0`.
  Pure nonlinear electrodynamics is then inadmissible on its own:
  * the longitudinal-potential entry is `κ − c_FF F0 < 0`;
  * the field block is exactly decoupled from the material;
  * the material block is PSD.

  The check asserts that diagnosis and tests the escape with admissible
  c's of order α. This changed a test parameter after a look. The frozen
  claim, that the escape works for admissible actions, is unchanged.

**Mutations.** A scratch run caught two of three: `t`-slopes dropped
and `t`-curvature dropped. The third, changing A by 1/100, was **not a
real mutation**. Per LAW-INERTIA §5,
`M − Q = 2C|v×p₁|² + 2AΣ[(v×p₁)·p_i]²` vanishes for v ∥ p₁ **for any**
A, B, C. The luminal longitudinal front is structural for the whole
`det/tr/I₂` family, not tuned to I-A or I-B. That widens the scope of
the obstruction.

### What was established

* **X1 · luminal material front (exact).** For I-A and I-B, at
  identity, compression λ = 11/10 and shear `γ_s = 1/10`, in three
  directions:
  * the longitudinal null entry (`ζ′ = P0 k̂`) is exactly 0;
  * a transverse label direction is positive.
* **X2 · first obstruction.** With κ = αt and c-sets {0, 1, 10⁶ with
  t-slope and t-curvature}:
  * `D_m D_f − X² < 0` and `P(1)` is not PSD for magnetic, electric and
    crossed-null backgrounds at ε = 10⁻⁶. The asymptotic regime holds for
    every set.
  * At ε = 10⁻³ it also fails for every set except the 10⁶ set, which
    is not asserted there.
  * A Sturm census at ε = 1/10 (`c = 1`) has a real root beyond ±1.
  * **Window report.** Curvature without slope (`c = (10⁶, 0, 10⁶)`)
    gives `det > 0` at ε = 1/10 but `< 0` at ε = 10⁻⁶. A large t-slope
    gives `< 0` at both.
  * **So large nonlinear coefficients can at most open a causal window
    at finite field. They cannot cover the weak-field neighbourhood of
    rest.**
* **X3 · second obstruction (exact).** With `κ_t = 0` and `κ_tt = 4α`
  at `t0 = 1`, the longitudinal null entry is exactly `∓4κ_tt·e²/2`:
  * negative in the magnetic background (`F0 = +e²/2`);
  * positive in the electric one.

  `P(1)` fails in the magnetic case. This is a superluminal
  *material* front with no mixing.
* **X4 · axion.** `θ_t ∈ {±α, 5α}` added to `κ = αt`: `P(1)` fails along
  `+x` or `−x` in every background. `θ_t ℓ_G` cannot cancel `κ_t ℓ_F` for
  every polarization.
* **X5 · decoupled escape (a).** Constant κ with admissible constant c's,
  in a mixed `E0`, `B0` background, at identity, compressed and sheared
  states, for I-A and I-B:
  * `P(1)` is PSD and the census has nothing beyond ±1;
  * the luminal material front coexists with luminal light.
* **X6 · split.**
  * For `ε = ν = κI`, there are two luminal polarizations along every
    axis and an oblique direction (`rank N(1) = 1`).
  * Coaxial unequal pairs, including `ε = ν ≠ κI`, lose one along some
    axis.
  * **Paper:** along axis a the two speeds² are `ν_c/ε_b` and
    `ν_b/ε_c`. All six equal to 1 force every component equal.
  * The general constitutive-tensor case is cited (Lämmerzahl & Hehl,
    Phys. Rev. D 70, 105022 (2004)), not re-derived.
  * **Consequence:** luminality over a density neighbourhood forces
    `I(t) = K(t)`, which is X2 again. At a single density, LAW-SLOPE's
    mixings `I′E0` and `K′B0` must both vanish.

### Why it is universal in the class (paper)

On the null cone `t = t0(1 + 2w_L − |w_⊥|²)` **exactly** (LAW-EDGE).
So for any smooth `f(t, F, G²)` the longitudinal `{w_L, a}` block at
v = 1 is

    D_m = 4t0² ∂²_t f|bg = −4t0² κ_tt F0 + O(F0²),
    X   = −2t0 κ_t ℓ_F + O(F0²),
    D_f = f_FF ℓ_F² + f_GG ℓ_G² + O(F0³) = O(F0²).

The material contributes **nothing** to `D_m`, because its front is
exactly luminal. Therefore `D_m D_f − X² ≤ O(F0³) − 4t0²κ_t²ℓ_F²`,
which is negative for small nonzero backgrounds.

* **Null backgrounds** are included: there `F0 = G0 = 0` but `ℓ_F ≠ 0`.
* **Cubic T-odd terms** could make `D_f = O(F0)` but cannot help,
  since `D_m` has no `O(1)` part.
* **Two-sided requirement.** Requiring `D_m ≥ 0` in both electric and
  magnetic backgrounds gives `κ_tt = 0` (X3). Over a density interval,
  `κ` must be constant.
* **Pencil argument.** By positive kinetics, a negative direction of
  `P(1)` gives a real characteristic above 1.

**Contrast with SC-1.** SC-1 has a positive gap `m − 4α/3`, so
`D_m = O(1)` and the LAW-NONLINEAR cone (`c_FF ≥ need`) can pay the
mixing. Here the gap is zero and nothing can.

### Escapes, with costs

| Escape | What it keeps | Cost |
|---|---|---|
| **(a) constant κ** (verified X5) | both luminal fronts; I-A/I-B unchanged | loses CM's loaded field normalization (`μ ∝ q`, light retardation via density). At `O(F0²)`, `c_FF(t)` and `c_GG(t)` need their own conditions. The window report shows t-curvature can matter there. Not derived here. |
| **(b) κ of an advected scalar** (heat per label, frozen memory, label-attached data; paper) | density dependence replaced by state dependence that is stationary under the longitudinal null mode | the light normalization no longer tracks compression; a new constitutive input (for example κ(χ)) with its own transport. Not checked here. |
| **(c) positive longitudinal gap** (SC-1-type) | density-dependent κ with `c_FF ≥ need` (LAW-NONLINEAR, LAW-EDGE) | gives up I-A/I-B's luminal material front. LAW-INERTIA's speed and moduli trade-offs return. |
| (d) non-local, derivative or constraint couplings | — | untested |

**Not claimed.** Uniqueness beyond this class; anything about R1-relaxing
memory, whose relaxation rates are algebraic and do not change the null
symbol; non-smooth κ; global solutions.

**Gate unchanged.**

## Next discriminator

**Cross-lane fork:** the luminal material front (I-A/I-B) and a
density-tracking light normalization are mutually exclusive in local
invariant theories. Choose one.

* **Keep I-A/I-B:** light normalization cannot depend on density at
  linear order. CM's `c_local = α_s c` then has to come from something
  stationary under compression waves. The observable is light's speed in
  a *compressed but unheated* region, which this branch predicts is
  exactly c.
* **Keep density-tracking light:** the material needs a positive null
  gap, and with it SC-1-type speeds.

A single measurement separates them: compress the medium adiabatically
and quickly, and check whether light slows.
