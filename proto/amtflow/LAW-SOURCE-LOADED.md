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
