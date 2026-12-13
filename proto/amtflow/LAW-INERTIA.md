# Which CM speeds and moduli can a causal isotropic material share?

**No single isotropic displacement with CM's two instantaneous
Cauchy moduli can have both propagation speeds, whatever the rest
energy.** Even the prescribed material shear speed alone would
force a superluminal longitudinal front. Positive Maxwell relaxation
spectra cannot repair this by moving the speed measurement to another
frequency. But the sources also use that shear speed as a **velocity
amplitude**. A threshold is not a wave pole.

Two close alternatives below have explicit relativistic energies and
causal frozen symbols at **all regular strains**. One keeps the moduli
and reduces the material shear front. The other keeps both material
fronts and gives the quoted shear modulus a *relaxed* or *finite-band*
meaning. Neither supplies a second transverse photon mode. These are
**OURS**, not an AMT reproduction or a demonstration of localization.

## Freeze I1 · 2026-12-12

Audit [K1](LAW-COMMON.md) against the pinned CM, NG, sheet, PP,
standalone and modular Lean. Distinguish propagation, threshold
amplitude and the putative photon inertia. Do not assume either
SC-1 mass. Require the actual incremental Cauchy bulk and shear
responses, pressure and kinetic susceptibility, with the same frame
and frequency conventions. Compare a static or storage reading with
the unrelaxed reading and general positive Maxwell spectra. Check
whether finite-frequency phase speed, contact terms or prestress
can evade the front test.

* Test a mass-independent obstruction and derive sharp one-datum
  changes at a causal longitudinal front. Keep passive relaxation
  distinct from arbitrary passive resonant dynamics.
* Try a constructive relativistic solid built from the three elementary
  symmetric polynomials of the label Gram matrix, with no fitted scale.
  Require a two-sided all-direction argument, not just equality at
  rest. Test positive memory conversion if included. Count departures,
  including any Poisson, pressure, energy and speed changes.
* Check exact source identities, boost, stress versus energy Hessian,
  longitudinal/transverse projections, spectral controls and oblique
  strained jets. Rational `α=1/137` is a test value. No campaign.

## 1. What the source actually asks for

[Pinned AMT `02617fb`](https://github.com/lilalittle/asymmetric-tensor/tree/02617fb634d5f106eee3da2daedf8ab296c72378).
TeX and Lean source audit, not a Lean build. Normalize speeds by c,
energies and stresses by `ρ_τ c²`, inertial density by `ρ_τ`.

* [CM 117–138](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L117)
  separates crest speed `Ω/k=1`, material oscillation amplitude
  `Ωξ₀=√α` at cavitation and drift α. [CM 167](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L167)
  uses `αρ_τ` for the photon but `ρ_τ` for closed material circulation.
  The [condensed sheet 4419–4429](../../repos/asymmetric-tensor/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L4419)
  goes from wave-speed formula to boundary amplitude. At fixed k
  and Ω the amplitude varies with launch displacement. This reading
  by itself requires no second wave.
* There **is** an independent propagation claim. [CM 142–165](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L142)
  specifies the incremental stress, `p₀=1/2`, `K=1`, `μ=α`, and
  the full Navier–Cauchy operator. [CM 1092–1095](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L1092)
  actually puts `k_L=ω/c`, `k_T=ω/v_s` in the retarded Green tensor
  with baseline density prefactor. [PP 1071](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1071)
  calls them wave speeds. Restricting `v_s` to a threshold gives
  up this pole assignment, not just a label. [NG 403–405](../../repos/asymmetric-tensor/Nuclear%20Geometry/Nuclear%20Geometry.tex#L403)
  uses the full longitudinal modulus and a different Poisson ratio.
  [NG 632](../../repos/asymmetric-tensor/Nuclear%20Geometry/Nuclear%20Geometry.tex#L632)
  also changes the shear normalization. Use CM throughout this test.
* [CM 826–831](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L826)
  and [949–962](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L949)
  give `G′=μ_s d²/(1+d²)`, `G″=μ_s d/(1+d²)`, `d=Ωτ`,
  `τ=r_e/c`. Thus `μ_s` here is the **high-frequency** shear
  modulus, not the static one. Read this as deviatoric relaxation:
  applying its displayed tensor equation literally to the total
  stress would relax the nonzero static pressure too. The test
  uses `d=Ωτ`; with `k_crit=1/r_e`, `d=k/k_crit` requires
  `Ω/k=c`, not a general dispersive shear mode.
* [Modular Model 57–58](../../repos/asymmetric-tensor/AsymmetricTensor/Model.lean#L57)
  defines `ρ_τ,P_c`. [Standalone v6.1 479–485](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L479)
  defines `v_s_shear,Pi_shear`; [the bridge 544–554](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L544)
  squares the definition and uses the pressure identity. This proves a
  capacity relation, not that a PDE has those roots. The [modular entry
  point](../../repos/asymmetric-tensor/AsymmetricTensor.lean#L8) imports
  a different library. Its [pressure-inclusive inertia](../../repos/asymmetric-tensor/AsymmetricTensor/FieldCalculus.lean#L728)
  and [PP 518–545](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L518)
  concern a yielded defect. PP's intact-flow `ρ_dyn∝v²` would be zero
  at rest if substituted as the only wave inertia. None of these
  readings fixes the intact material's total rest energy for this audit.

The [earlier material audit](CAUSAL-MATERIAL.md) already found the
missing `4μ/3` and tested selected prestresses. [SC-1 energy](SC1-ENERGY.md)
studied a particular pressure law to dilution. Here the independent
questions are which speed claims survive **any** inertia and positive
relaxation spectrum, and whether equality at the light cone can be
realized away from rest.

## 2. Local test without a mass choice

Assume a common material velocity, isotropy, symmetric local stress
energy, no independent momentum-carrying perturbation or gradient
inertia, and a positive kinetic susceptibility. `e₀` is total proper
energy density, not a bare mass per label. Boosting the isotropic
rest tensor gives

    T⁰ⁱ=(e₀+p₀) Γ² v_i,        w=e₀+p₀.

Thus the coefficient of small velocity in momentum is w (dimensionally
`(e₀+p₀)/c²`). The energy test agrees: at fixed lab label density,
proper density changes by `−v²/2`, so the first law gives
`δe=−w v²/2`. Expanding `T⁰⁰=(e+p)Γ²−p` leaves `+w v²/2`.
Comparing at fixed **proper** density would instead add `w v²`
per lab volume. A vacuum offset `e→e+C, p→p−C` cannot fix inertia.
Adding energy per conserved label can, but changes a physical input.

**Contact or “seagull” terms.** Quote K and G as *incremental Cauchy*
bulk and shear moduli at the frequency under test, with tensile stress
positive. They already include geometry. For comparison, let the
reference-volume energy use Green strain `U=(FᵀF−I)/2` and expansion

    W=W₀−p₀ tr U + K_b (tr U)²/2 + G_b |dev U|² + …

Then `σ=F W_U Fᵀ/det F`. The variations of the outer factors acting
on `−p₀ I` give

    K=K_b+p₀/3,       G=G_b−p₀,       K+4G/3=K_b+4G_b/3−p₀.

Equivalently the quadratic term in U contributes `−p₀|a|²` to the
energy Hessian on `δF=a nᵀ`, `|n|=1`. It is not an independently
adjustable longitudinal subtraction. Pure volume work `−p₀(det F−1)`
has zero rank-one curvature; its bare coefficients cancel the contact
terms. Setting `G_b=α` with this Green convention instead of the CM
Cauchy reading would give **negative** shear stiffness. The same
physical stress derivative cannot be counted again in the wave operator.

For a compatible plane wave, taking the divergence of the Cauchy
increment gives acoustic form `G |a|²+(K+G/3)(a·n)²`. Hence for
instantaneous moduli the rest fronts obey

    v_T²=G∞/w,    v_L²=(K∞+4G∞/3)/w,
    v_T²/v_L² = G∞/(K∞+4G∞/3).

This ratio eliminates **all** mass conventions. For CM's moduli it is
`α/(1+4α/3)<α`. In particular

    v_L≤1  ⇒  w≥1+4α/3  ⇒  v_T²≤α/(1+4α/3).

Setting `w=1` to keep `v_T=√α` forces `e₀=1/2` and `v_L²=1+4α/3`.
Giving the pressure a different name cannot change that ratio.
An extra independent mode coupled to this same offending *principal*
block cannot repair it if the pure displacement remains an admissible
trial direction: the light pencil is already negative there and is
positive at sufficiently large speed by positive kinetics. Constraints
removing that trial, altered principal contact terms or frequency-
dependent effective inertia need a new test. A second independent
channel traveling at c does not by itself fix the material front.

## 3. Does passive frequency dependence help?

For either incremental modulus M take a nonnegative generalized
Maxwell spectrum, allowing an equilibrium spring:

    M*(ω)=M_R+∫ iωτ/(1+iωτ) dH(τ),       M∞=M_R+∫dH,
    M_R≥0,  dH≥0,  0<τ<∞,  M∞ finite.

This includes CM shear with `M_R=0` and a single arm. It also covers
`M=K+4G/3` by adding positive measures. A relaxing branch strain obeys
`ż=ε̇−z/τ`. Its positive quadratic storage releases `z²/τ` times the
weight, no negative spring is available to offset shear. A finite
sum has the instantaneous elastic principal part and algebraic rates.
For a finite positive measure the same speed bound follows from local
energy: in each scalar wave channel, including the equilibrium spring,
`stress²≤2 M∞ U` by weighted Cauchy–Schwarz with stored energy U.
Then `|stress·v|≤√(M∞/w)(U+w v²/2)`. The limiting wave speed is
sharp: the real Laplace modulus tends to `M∞` by dominated convergence;
the outgoing half-space displacement transfer at distance x is
`exp[−x z √(w/M(z))]` for real `z>0`. A later front would require
strictly faster exponential decay of that causal transform as
`z→∞`. This is a homogeneous linear front test, not a group-speed
criterion. An instantaneous parallel dashpot has no such finite
modulus ceiling.

**Finite-frequency phase bound.** For `exp(iωt)` each normalized
arm lies on the circle `|z|²=Re z`; their convex mixture
`z=M*/M∞` lies in the disk `|z|²≤Re z`. Therefore

    Re(1/z) ≥ 1,    Re √(1/z) ≥ 1,    ω/Re k ≤ √(M∞/w)

for nonzero response on the outgoing branch `k=ω√(w/M*)`. Equality
requires `z=1`; genuine finite-frequency relaxation also attenuates.
Thus even separate choices of phase-measurement frequency cannot
restore CM's material shear pole if `K_R≥1` and `G∞=α`: causality
still requires `w≥1+4α/3`. Likewise with `w=1,K_R=1` **any**
positive instantaneous shear fails. Calling c the *relaxed* sound
speed instead does not help: a nonzero relaxation increment makes
the front strictly faster. And `v_T=1` as a material front is
impossible at positive K with a causal longitudinal front, since
`v_T²≤3/4` even at zero K.

This phase inequality is **not** a theorem for every passive device.
For example add an internal oscillator y with energy
`(ε²+ẏ²+y²−εy)/2`, positive definite. Its equation
`ÿ+y=ε/2` gives `M*=1−1/[4(1−ω²)]`, greater than the frozen 1 at
`ω=2`. This passive resonance costs independent inertia and initial
data and does not change the high-frequency front. Neither its
resonance nor a superluminal group or phase velocity supplies a
second luminal material characteristic.

## 4. Sharp forks and signed predictions

These are one-relation changes, not a fitted closest-law metric.
Write `b=4α/3`, `p₀=1/2`. Demand a luminal longitudinal front.

| Preserved at reference | Forced change | Discriminating observation |
|---|---|---|
| **I-A** `K∞=1,G∞=α` | `w=1+b`, `e₀=1/2+b`, `v_T²=α/(1+b)` | Earliest material shear is slower by the factor `1/√(1+b)`, about 0.48% in speed. Critical circulation can still be separately postulated at `√α`. |
| **I-B** `K∞=1,v_T²=α` | `w=1/(1−b)`, `e₀=w−1/2`, `G∞=α/(1−b)` | Instantaneous shear stress for a fixed small step is higher by `1/(1−b)`, about 0.98%. |
| `G∞=α,v_T²=α` | `w=1`, `K∞=1−b` | Bulk response is smaller, as implied by NG 403's speed ratio, not CM 154. |

The last row also saturates `e₀=p₀`. If the dominant energy
condition is required on both sides, it fails on small relaxed
rarefaction: `d(e−p)/d ln s=w−K_R>0` at rest. Changing K alone
is not a two-sided energy-condition repair. I-A and I-B instead
depart from the baseline kinetic coefficient in CM 149 and from
the Green tensor's `1/ρ_τ` normalization: the velocity response to
a fixed short impulse is smaller by `1/w`. They do not keep both
that coefficient and the speeds. In I-B the instantaneous incremental
Poisson ratio is NG's `(1−2α)/(2(1−α))`, below CM's
`(3−2α)/(2(3+α))`; I-A keeps CM's value. Neither predicts this
instantaneous ratio for a static test after relaxation.

Two precise reinterpretations **within I-B**:

* Keep a single CM-clock Maxwell arm of strength `G∞`. At
  `(ωτ)²=(1−b)/b`, `G′=α`, but `G″/G′=√[b/(1−b)]>0`.
  This is one storage measurement, not the quoted high-frequency
  modulus or a lossless `√α` phase pole at that frequency.
* Keep `G_R=α` with an equilibrium spring and a Maxwell arm of
  strength `G∞−α=b G∞`. Then both material fronts, pressure, bulk
  modulus and **relaxed** shear number match. A held shear retains
  the fraction `1−b` of the initial stress, whereas CM 962 relaxes
  it to zero. Neither reinterpretation preserves CM's full spectrum.

## 5. Explicit finite-strain existence check for I-A and I-B

**PROPOSED, not SC-1.** It matters that equality at the light cone
does not tip into superluminality on one strain side. Here is one
construction, with no adjustable curvature coefficients after choosing
the ansatz. Use `−+++`, three spacelike label gradients Ψ with
positive definite `h=Ψ η⁻¹ Ψᵀ`, `s=√det h`, and initially identity
natural metric γ of determinant one. Define `Y=γ^(1/2) h γ^(1/2)`
(this Y is the Gram matrix, not R1's inverse shape), and
`I₂(Y)=[(tr Y)²−tr(Y²)]/2`. For `μ=G∞` and the row's w set

    e_c = A det Y + B tr Y + C I₂(Y),
    A=w/2−5μ/6,       B=μ/6,       C=μ/3.

All coefficients are positive. In both rows `w=1+4μ/3`. Use the
covariant action `−e_c` with frozen memory. At isotropy

    e_c=A s²+3B s^(2/3)+3C s^(4/3),
    p=A s²−B s^(2/3)+C s^(4/3),     G=2B s^(2/3)+2C s^(4/3).

These follow by dilation and simple shear. At unity `e₀=w−1/2`,
`p₀=1/2`, `s p_s=1`, `G=μ`. In this three-term basis the reference
pressure, inertia and shear fix the three coefficients. No constant
offset or hidden dilute mass has been added. Unlike CM loaded scaling,
`K−2p=(2μ/9)s^(2/3)(1−s^(2/3))`, **negative** on compression,
positive on expansion. The initial slope `dG/d ln s=10μ/9` is
smaller than `2μ` from pressure tracking at rest. The dilute branch
has negative pressure and divergent energy per label; this is not
a model of free release, a vacuum boundary or stable matter.

**All regular frozen strains.** Work in material rest axes, with
`P=γ^(1/2) Ψ_sp` and columns `p_i`. Choose the first axis along any
unit direction n. M and Q are the time inertia and spatial stiffness
on the *same* natural label amplitude v. Each elementary symmetric
polynomial is the sum of squared minors of the weighted label
gradients, with negative sign for minors containing the time column
(Cauchy–Binet with the Minkowski metric). The time variation inserts
v in a new column; the spatial variation replaces `p₁` by v in
each affected minor. The time sum therefore includes the entire
spatial sum. Explicitly,

    Q[v] ≥ 2B |v|²,
    (M−Q)[v] = 2C |v×p₁|² + 2A Σ_i [(v×p₁)·p_i]² ≥ 0.

There is no mixed time–space term at rest. Thus `0<Q≤M` in
**every** direction, with equality precisely for v parallel to
`P n`, the longitudinal displacement. The symmetric eigenproblem
has a complete basis, uniformly on compact regular sets. Joint
boosts preserve this causal cone. No nonlinear stability or shock
continuation theorem follows. Each positive minor sector also has
`|S_i|≤e_c` in the principal axes: each monomial in the squared
singular values enters a principal stress with either sign once.

**Optional passive realization.** Use a fraction f of this energy
with evolving γ and the remainder with a fixed reference metric.
Take `f=1` for full Maxwell relaxation or `f=b` for I-B's equilibrium
spring interpretation. The quoted reference moduli assume matched
metrics. A weighted sum preserves the minor bounds, since the same
physical longitudinal displacement maps to v parallel to each
sector's own `P n`. Add `sχ` for retained heat. In physical coordinates
it increases M by `sχ I` without changing Q, so hot fronts slow.

For the relaxing sector write `R=dev[B Y+C(tr(Y)Y−Y²)]` and
`U=γ^(−1/2) γ̇ γ^(−1/2)` in the natural orthonormal frame. One
proper-time choice with CM's τ is

    U=−2R/(μτ),          s χ̇=2f tr(R²)/(μτ).

Trace-free U preserves the determinant; internal metric work is
`f R:U`, exactly canceled by heat. Use the symmetric stress from
the frozen metric derivative and the three spatial momentum
projections as in [R1's balance](SC1-RELAX.md#3-a-conserved-current-not-just-a-heat-counter).
The energy projection then vanishes. These rates are algebraic,
so on compatible gradients the extra transport roots at zero are
separated from the positive-speed elastic block. At rest set
`γ=I+2Z`, displacement strain ε. Then
`R=−μ(dev ε−Z)` to first order, `τ Ż=dev ε−Z`, and the shear
increment is `2μ[(1−f) dev ε+f(dev ε−Z)]`. The bulk increment
is unaffected. This establishes the claimed spectrum without a
second velocity or an extra time scale. It costs a constitutive
choice of finite-strain metric energy and rate, retained heat and,
for the partial branch, permanent reference shear. A physical
photon, capacity transition and measured clock are not derived.

## Checks and next discriminator

```sh
tools/ilk-remote --lane amt-inertia --no-merge cake -- nice -n 15 python3 -B -O proto/amtflow/shatter/law_inertia_check.py -v
```

2026-12-12 · freeze `3ef6395` · cake · [exact checks](shatter/law_inertia_check.py).
First run 4/5 groups: a missing Python name for the half exponent in
the boost check. Replaced it by the exact fraction; **5/5 OK**.
Eight source blobs, boost at fixed lab label density, contact stress,
direct stress versus action Hessian, non-coaxial compressed/sheared
Gram matrices, oblique directions, heat and single/multi-arm controls.
The continuum-spectrum and arbitrary-direction results are proofs.

**Next discriminator:** at one reference state independently determine
the momentum per small boost, instantaneous shear step, retained shear
and both leading fronts. The dimensionless ratio `v_T²/v_L²` already
distinguishes I-A and I-B without measuring a dilute mass. A separate
threshold measurement tests whether cavitation tracks the front or
the material velocity amplitude.

**Draft for Binyamin (unsent):** CM uses `v_s` for both a boundary
velocity amplitude and a pole in the Green tensor. Which is intended
as the material signal speed? With the displayed Cauchy law and
Maxwell storage modulus, even arbitrary positive relaxation spectra
leave the shear front below `√α c` if the longitudinal front is causal.
Should `μ_s` be an instantaneous, relaxed or finite-frequency modulus?
