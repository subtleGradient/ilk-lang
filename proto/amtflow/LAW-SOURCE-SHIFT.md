# Can a state-dependent shift F − λ dw source G1 causally?

2026-12-12 · **OURS** · Closes [LAW-SOURCE-LOADED T2](LAW-SOURCE-LOADED.md#t2--degeneracy-forces-a-redefinition-only-for-constant-λ) ·
Checks: `shatter/law_source_shift_check.py`

## Freeze

*Frozen before any check below was written or run.*

**Law under test.** `ℒ = ℒ_SC1+R1 + G1_u(F − λ dw)`. G1's quadratic form,
in the material frame u, is evaluated on `F̃ = F − λdw`, with `F = dA`,
`w = σu♭`, and `λ, σ` smooth functions of the material scalars
`(s, Φ, χ)`. This is the degenerate (S=0), magnetically matched family
of T1/T2. Constant λ is an exact redefinition. The question is whether
a non-constant λ gives a healthy, causal source.

**Identities used.** `F̃ = dA′ + dλ∧w` with `A′ = A − λw`, and
`dF̃ = −dλ∧dw`. Linearize about a background at a point, with δ marking
first-order perturbations of the state and with the variable
`δC = δA − λ₀δw` (a derivative-dependent redefinition). This gives
`δF̃ = dδC + R` with `R = dλ₀∧δw − δλ dw₀`. The change of variables is
unimodular on the symbol, so the characteristic determinant is the same
in `(δA, ξ)` and `(δC, ξ)`.

**Claims.**

* **L0, linear order on homogeneous backgrounds.** Take any s, memory, heat, D and r, at rest or in uniform motion. There `dλ₀ = 0` and `dw₀ = 0`, so `R = 0` and `δF̃ = dδC`: the coupling is an exact redefinition. In `A′` variables the leftover `dδλ∧w₀ = d(δλ w₀)` is an exact pure-gauge shift of the scalar potential. After Gauss reduction the longitudinal term `σ₀∇δλ` costs **zero** energy: no spatial strain-gradient energy appears and nothing is sourced. Support and dispersion are those of G1 and the material separately.
* **L1, gradient jets.** Take a point with isotropic elastic state (`B_el = I`), any s and χ, frozen memory, and w the enthalpy. Let the only nonzero background jet be the comoving gradient `G = σ∇_⊥λ`, with zero velocity gradient and zero `dw₀`. Then `R = σ dλ₀∧δu` is purely magnetic, `R_B = σ G×ξ̇`. For `k ⊥ G`, `{longitudinal ξ, transverse C along k×G}` is an invariant block. At the light cone

      det = k⁴[(w(1−c_L²) − νσ²G²)(ε−ν) − ν²σ²G²].

  * A frozen characteristic is causal only if `σ²G² ≤ w(1−c_L²)(ε−ν)/(εν)`.
  * Where the field is luminal (`ε=ν`, that is `D=0` or `r=1`), **every** `G≠0` gives a superluminal characteristic.
  * `D=0` means `s=1, Φ=0`, which is isotropic for every heat χ.
  * Electric jets from `Dλ₀` enter as `½εω²|C + Dλ₀ξ_T|²` and are absorbable; they are not the obstruction.
* **L2, free gradients.** The gradients of `s` and `χ` are free initial data. So any λ that is non-constant somewhere in the reachable state space admits smooth admissible data whose frozen symbol is superluminal. In particular, if `λ_s` or `λ_χ` is nonzero at `(s=1, Φ=0)`, any compressional disturbance crossing `s=1` with `∇s≠0`, or any heat spot with `∇χ≠0` at `s=1`, has superluminal points. Conclusion: a causal T2 needs `dλ = 0` on reachable states, which is the exact redefinition. **No healthy causal source.**
* **L3, the source itself.** `dF̃ = −dλ∧dw ≠ 0` for sample fields, for example magnetic charge density `∝ ∇λ·curl w`. The second-order generation is real but belongs to an acausal law.

**Exact checks planned** (rationals; cake, `nice`, lane `amt-source`):

* Polynomial identities: `F − λdw = dA′ + dλ∧w`, `dF̃ = −dλ∧dw`, and the L0 exactness `dδλ∧w₀ = d(δλ w₀)` with constant `w₀`.
* The full 5×5 frozen pencil from the Lagrangian symbol: ξ (3) and transverse C (2), with `k = kx̂` and general G.
  * The invariant block and its light-cone determinant.
  * Sturm counts of roots `ω > k`: at least one at `ε=ν` for every sampled `G≠0`; above the bound; none below it on that ray, with all roots real.
  * Material kinetic positivity, using SC-1a numbers at `s=1` and at a compressed state.
* The Gauss-reduced longitudinal energy is zero at L0.

**Scope.** Frozen-coefficient principal symbol only. A superluminal real
characteristic is taken to mean superluminal propagation of
high-frequency data, as for hyperbolic pencils with simple real roots.
Isotropic points only for the general-r bound. Jets in `dw₀` and in the
velocity gradient are not needed for the conclusion and are not
analyzed. Nonlinear well-posedness is not addressed.
