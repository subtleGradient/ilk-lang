# Does strain reopen the derivative-coupling source?

2026-12-12 · **OURS** · Continues [LAW-SOURCE C3](LAW-SOURCE.md#c3--derivative-polarization-at-unloaded-rest-s4) ·
Checks: `shatter/law_source_loaded_check.py`

## Freeze

*Frozen before any check below was written or run.*

**Question.** On homogeneous strained backgrounds of SC-1 + R1 under
[G1](LAW-GRADIENT.md), at rest with `D>0` and zero field, the field
coefficients are `ε = g+2D/α` and `ν = g+2rD/α`, with `g = P_cα` and
`0≤r≤1`. Can a local derivative coupling to `W = dw` give a healthy,
causal source of the field from neutral mechanical driving?
Here `w` is any material 1-form whose linear transverse part is the
velocity. The material frame u lets the coupling split by sector:

    ℒ_c = −κ_E E·W_E + κ_B B·W_B + ½β_E W_E² − ½β_B W_B²,

with `κ_E, κ_B, β_E, β_B` arbitrary smooth functions of the material
scalars. The covariant rest form of LAW-SOURCE C3 has `κ_E = κ_B = κ`
and `β_E = β_B = β`. Here `W_E` is the electric part of W (`= ξ̈` at
linear order) and `W_B = curl ξ̇`. Material inertia is `M = eI+S` from
[SC1-CONE](SC1-CONE.md), positive definite.

**Claims to prove or falsify, scoped to linear perturbations of
homogeneous rest backgrounds:**

* **T1, necessary degeneracy.** On every such background a healthy coupling needs the electric kinetic Schur complement `S = β_E − κ_E²/ε` to vanish. If `S<0`, a `k→0` mode has negative Krein energy. If `S>0`, a `k→0` mode grows. The argument is pure kinetics at `k→0`, so it applies to each eigen-direction of M and to anisotropic backgrounds. **Corollary:** constant `(κ, β)` that are degenerate at rest (`gβ = κ²`) are non-degenerate at every `D>0`. They grow, with rate² `= m g ε α/(2Dκ²)`, which diverges as `D→0⁺`.
* **T2, does degeneracy force a redefinition?** With `S=0` the electric part is `½ε(E − λW_E)²` with `λ = κ_E/ε`. It is an exact redefinition `A′ = A − λw` iff `dλ = 0` on the reachable states. Otherwise `F − λdw = F′ + dλ∧w` with `F′ = F − d(λw)`, which leaves a real source. Prediction: around a homogeneous rest background the linear part of that source is a pure gradient (`∇λ′`), giving a longitudinal, non-radiating polarization. A transverse part first appears at second order (`∂_tλ v_⊥`).
* **T3, constant shift plus an unmatched magnetic coupling.** Take the electric sector exactly shifted with constant λ. The magnetic remainder is then

      (κ_B − λν) B′·W_B − ½γ W_B²,   c = κ_B − λν,   γ = β_B + (c² − κ_B²)/ν.

  On isotropic compressed backgrounds the transverse plane pair `(ξ, A′)` must meet two conditions:
  * it is stable, has positive kinetic energy and has front speed ≤ c for all k;
  * it does so **iff `γ ≤ 0` and `c² ≤ |γ|(ε−ν) = 2|γ|(1−r)D/α`**, with `c=0` whenever `γ=0`.

  Predicted consequences:
  * `c≠0` is impossible at `D=0` or `r=1`.
  * `γ=0` with `c≠0` gives `ω ∝ k²`, with no finite front.
  * `γ>0` gives negative kinetic energy at large k.
  * With `β_B` held at the shift value `λ²ν`, `γ = −2λc`, so the window is `0 < c/λ ≤ 2(ε−ν)`.

**Criteria.** Exact rational checks only. Use the Hermitian symbol in
`ℚ(ω)[i]`, or its determinant together with the adjugate Krein rule
validated in LAW-SOURCE. Use polynomial fields for T2. No sampling is
used as proof. A failed prediction reopens its claim.

**Scope.** Not covered: anisotropic backgrounds for T3, longitudinal and
oblique mixing beyond the curl structure, nonlinear evolution, R1
relaxation during the wave (frozen memory), and boundaries. Every
surviving coefficient function is a knob unless sourced.

## Results · 2026-12-12

**T1 and T2 hold as frozen. T3 holds: the loophole is narrowed to an
explicit window, not closed.** On homogeneous strained backgrounds a
healthy derivative coupling must be electrically degenerate. With a
constant shift, degeneracy is an exact redefinition. One residual
magnetic coupling survives transverse-plane causality only inside
`c² ≤ 2|γ|(1−r)D/α`. That needs a new positive vorticity-gradient
inertia `|γ|` and a new function `c(D)`. Both are knobs with no source;
they vanish at rest and at `r=1`. Under LAW-SOURCE's no-knob criterion
the route stays rejected. As physics it is a narrow, testable family.

### T1 · Necessary degeneracy (proved)

At `k=0` the magnetic terms drop out, and for each eigen-direction `m>0`
of the material inertia

    det K = Ω²(mε + εSΩ),     S = β_E − κ_E²/ε.

The extra root is `Ω* = −m/S`. **`S>0`:** `Ω*<0`, a mode growing at rate
`√(m/S)`. **`S<0`:** at the root `K₂₂ = εΩ* > 0` and `K₁₁K₂₂ = |K₁₂|²`,
so `tr K > 0`, while `det′(Ω*) = εSΩ*² < 0`. The adjugate rule gives
negative Krein energy: a **ghost**. Both are simple roots, so they
persist for small `k>0`. The argument uses only kinetics and the
isotropic field coefficients. It holds for anisotropic `M` and every
`D`, `r`, mass and heat, with memory frozen.

**Corollary.** LAW-SOURCE's constant `(κ, β=κ²/g)` is degenerate only at
`D=0`. For every `D>0` we have `S = κ²(ε−g)/(gε) > 0`, and the
growth rate² is `m g ε α/(2Dκ²)`. That **diverges as D→0⁺**: the
infinitesimally strained medium is violently unstable. Constant
coefficients are therefore rejected. A consistent shift must scale
with G1's `ε(D)`.

Checks: the `k=0` roots and the cubic coefficient `εS`; the Krein
energy computed directly in `ℚ(ω)[i]` (negative for `S<0`); the
negative root for `S>0`; and the exact strain formula, monotone over
`D = 10⁻², 10⁻⁴, 10⁻⁶`.

### T2 · Degeneracy forces a redefinition only for constant λ

With `S=0`, the electric part is `½ε(E−λW_E)²`, `λ=κ_E/ε`. Exactly,
`F − λdw = F′ + dλ∧w` with `F′ = F − d(λw)`, and
`d(λdw) = dλ∧dw ≠ 0` unless `dλ=0`. For constant λ the electric
sector is a field redefinition and generates nothing independent
(LAW-SOURCE C3). For a state-dependent `λ(s, Φ, χ)` the remainder
`dλ∧w` is a **real** source:

* **Linear order, around rest:** `dλ∧u♭` has electric part `∇λ′` (curl-free) and no magnetic part. It sources only a longitudinal, slaved polarization `E′_L = −∇λ′` through Gauss's law: compressions polarize locally, with no transverse radiation.
* **Second order:** `dλ∧v` has a rotational electric part `∂_tλ v` and a magnetic part `∇λ×v`. This is the first transverse source. Its health is **not** analyzed here.

`λ(state)` is a new constitutive function. PP's reading `E ∝ αv_⊥/c`
([PP 208–218](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L208))
suggests a constant, which gives no source.

Checks, exact polynomial fields:

* the identity `F − λdw = F′ + dλ∧w`, and that `F − λdw` is not closed for variable λ but closed for constant λ;
* the linear source is curl-free with zero magnetic part;
* the second-order source has both a curl and a magnetic part.

### T3 · Constant shift plus an unmatched magnetic coupling

The completed squares are exact. The electric part is `½εE′²`. The
magnetic remainder is `c B′·W_B − ½γW_B²` with `c = κ_B−λν` and
`γ = β_B + (c²−κ_B²)/ν`. At the shift value `β_B = λ²ν`, `γ = −2λc`.
For the transverse plane pair on isotropic backgrounds

    P(Ω) = (mΩ − μk² − γk²Ω)(εΩ − νk²) − c²k⁴Ω,

with:

    P(0)   = μνk⁴ > 0,
    P(Ω_m) = −c²k⁴Ω_m ≤ 0,   where Ω_m = μk²/(m−γk²),
    P(k²)  = k⁴[(m−μ)(ε−ν) + k²(|γ|(ε−ν) − c²)].

**Theorem (transverse plane, isotropic `B_el = I`, frozen memory).**
The pair is stable, has positive kinetic energy and positive Krein energy
in every mode, and has every phase speed ≤ c for every `k`, **iff**
`γ ≤ 0`, and `c² ≤ |γ|(ε−ν)` with `c = 0` when `γ = 0`. The front speed
is `√((ν + c²/|γ|)/ε)`.

* **Sufficiency.** `m>μ` and `ε≥ν`, so `P(k²) ≥ 0`. With a positive leading coefficient, both roots lie in `(0, k²]`. At the lower root `K₁₁ < 0` and `P′ < 0`; at the upper root `K₁₁ > 0` and `P′ > 0`. Since `K₁₁K₂₂ ≥ 0`, `tr K` has the sign of `K₁₁`, so both Krein energies are positive. The ω-dependent shear preserves Krein signs at null vectors.
* **Necessity.**
  * `γ>0` makes the `ξ` kinetic coefficient `m − γk²` negative at large `k`.
  * `γ=0, c≠0` gives `P(Mk²) < 0` for every `M` at large `k`, so `ω ∝ k²` and there is no finite front.
  * `γ<0, c² > |γ|(ε−ν)` gives `P(k²) < 0` at large `k`, a superluminal root.

**Consequences.**

* `ε−ν = 2(1−r)D/α`, so `c ≠ 0` is impossible at `D=0` (LAW-SOURCE's rest result) and at `r=1`.
* At the shift value, the window is `0 < c/λ ≤ 2(ε−ν)`.
* Inside the window, `curl(c W_B)` is a real **transverse** source driven by vorticity-rate gradients in strained matter. Its strength is bounded by `√(2|γ|(1−r)D/α)`.

Checks:

* the completed squares at several coefficient sets, and the identity `γ = −2λc`;
* an inside example (`m=2, μ=3/2, ε=2, ν=1, γ=−1, c=½`, `k²=1`) in the **original** sector coefficients (`κ_E=2, β_E=2, κ_B=3/2, β_B=1`): roots `3/8, 2/3`, both with positive Krein energy computed directly; the determinant is invariant under the shift;
* the identities for `P(0)`, `P(Ω_m)` and `P(k²)` at three `k`;
* outside (`c²=9/4`): superluminal at `k²=100`;
* `γ=0`: negative at `Ω = Mk²` for `M` up to 1000;
* `γ>0`: kinetic sign flips;
* `ε=ν`: superluminal at every sampled `k`.

### Verdict and what remains

| Coupling on strained backgrounds | Result |
|---|---|
| Constant `κ, β` (rest-degenerate) | **rejected**: growth rate diverging as `D→0⁺` (T1) |
| Non-degenerate electric (`S≠0`) | **rejected**: ghost or growth (T1) |
| Degenerate, constant λ, matched magnetic | exact redefinition; no independent generation |
| Degenerate, variable `λ(state)` | real longitudinal (linear) and transverse (second-order) sources; new function; health at second order open |
| Constant λ plus unmatched magnetic `(c, γ)` | **survives** transverse-plane causality iff `γ ≤ 0`, `c² ≤ 2|γ|(1−r)D/α`; two new functions; zero at rest and at `r=1` |

**Prediction if that family were adopted.** It would make three observable
claims, each a falsifier:

* Transverse field is generated by vorticity in strained matter only for `r<1`, with amplitude ≤ O(√D).
* The material acquires an extra positive inertia for velocity curl, which raises the frozen shear branch at large `k`.
* The fastest transverse front, `√((ν + c²/|γ|)/ε)`, lies between `√(ν/ε)` and c.

**Open.** Anisotropic backgrounds and oblique and longitudinal mixing for
T3; second-order health of T2; R1 relaxation during the wave; nonlinear
evolution; boundaries.

### Replay

```sh
tools/ilk-remote --lane amt-source --no-merge cake -- nice -n 10 env \
  OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 \
  ilk-python -B proto/amtflow/shatter/law_source_loaded_check.py
```

2026-12-12, cake (Apple M4), one BLAS thread: **5/5 OK on the first run**,
0.005 s. Exact rationals and polynomials; no sampling used as proof.

## Correction · 2026-12-12 · [LAW-SOURCE-SUPPORT](LAW-SOURCE-SUPPORT.md)

The T3 theorem above stands as a statement about stability, Krein
energies and real-k **phase speeds**. Its word "front speed" is
misleading. `√((ν + c²/|γ|)/ε)` is the high-k phase-speed limit, **not**
a support cone. For `γ<0` the kinetic inverse `(m − |γ|Δ)⁻¹` has a
Yukawa kernel. Compact, compatible data export acceleration instantly
to every exterior region, so no finite domain of dependence exists. For
`c≠0`, take compact original data `ξ=ξ_t=0, A′=curl(fẑ)`. Then
`ξ ~ t³`, `E′ ~ t³` and `A′ ~ t⁴` outside the support, and the original
`E ~ t` when `λ≠0`. (An earlier edition said "field at order t³" for
other data. Those data are noncompact in the original variables when
`λ≠0`; see the corrected results.)

The T3 window requires `γ<0` whenever `c≠0`, so **no member is causal**.
The verdict row for "constant λ plus unmatched magnetic `(c, γ)`" now
reads **rejected: no finite domain of dependence**. Likewise the
predicted "fastest transverse front" is void. T1, T2 and the T3 algebra
are unchanged.
