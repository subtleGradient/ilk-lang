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

## Results · 2026-12-12

**Every central claim holds. The frozen side-claim about electric jets is
false, and that strengthens the conclusion.** A state-dependent shift
is an exact redefinition at linear order on every homogeneous background.
On backgrounds with a state gradient it mixes field and material at
principal order. The frozen characteristics then leave the light cone
wherever the field is luminal (`D=0` or `r=1`), for **every** nonzero
gradient. Where `r<1` and `D>0` they leave it above a finite gradient
bound. Gradients are free initial data, so a causal law needs `dλ=0` on
reachable states, which is the exact redefinition. Within this family
there is **no healthy causal mechanical source** of an independent G1 field.

### L0 · Linear order is pure gauge (proved)

On a homogeneous background `w₀ = −σ₀ dt` in the rest frame, a constant
covector, so `dδλ∧w₀ = d(δλ w₀)` exactly. Its electric part is `σ₀∇δλ`
and its magnetic part is zero. It is absorbed by the scalar potential
`C₀ → C₀ + σ₀δλ`. Equivalently, Gauss sets `E′_L = −σ₀∇δλ`, and
`½ε|E′_L + σ₀∇δλ|²` vanishes. **No strain-gradient energy appears and
nothing is sourced.** The linear system is G1 plus the material,
decoupled, with their own support and dispersion. This holds for any
s, memory, heat, D, r and uniform motion.

### L1 · Gradient jets mix at principal order (proved for isotropic points)

At a point with background gradient `G = σ∇_⊥λ`,

    δF̃ = dδC + R,   R = dλ₀∧δw − δλ dw₀,   δC = δA − λ₀δw.

R carries first derivatives of the displacement, the same order as
`dδC`. It is not of the form `k∧(·)`, so no redefinition removes it.
With G the only jet, `R_B = σG×ξ̇`. For `k ⊥ G` the pair
`{ξ_∥k, C along k×G}` is an exact invariant block, and

    det|_{ω=k} = k⁴[(w(1−c_L²) − νσ²G²)(ε−ν) − ν²σ²G²].

At infinite ω the block's determinant is positive while kinetic
positivity holds. Hence:

* **Luminal field (`ε=ν`):** `det = −ν²σ²G²k⁴ < 0`. A real root has `ω > k` for every `G≠0`.
  * `D=0` forces `s=1` and `Φ=0`. That state is isotropic for any heat, so this covers every unloaded point.
  * `r=1` is luminal at every D.
* **`r<1`, `D>0`:** a necessary condition is

      σ²|G_⊥|² ≤ w(1−c_L²)(ε−ν)/(εν),   with ε−ν = 2(1−r)D/α.

  This vanishes linearly as `D→0` and as `r→1`. For SC-1a at `r=½` the bound is `G² ≤ 0.39` at `s=1.1` and `≤ 2.39` at `s=1.001`, in G1 units `c = t_p = 1`.

### L2 · Free gradients close the family

At a point, `∇s` and `∇χ` (and the velocity divergence that sets `Dλ`)
are free in smooth admissible initial data. So the bound fails for steep
enough gradients at every state where λ varies. At `D=0` it fails for
any nonzero gradient. For example, if `λ_s(1,0,χ) ≠ 0`, then every
compressional disturbance crossing `s=1` with `∇s≠0` has superluminal
points. If `λ_χ ≠ 0`, every static heat spot with `∇χ≠0` (exact
solutions, [AMT-LOCALIZE L3](AMT-LOCALIZE.md#3-an-exact-static-family-isobaric-heat-spots-l3))
has them. Causality therefore needs `dλ=0` on reachable states.

### Falsified side-claim · electric jets are not absorbable

The freeze said electric jets from `Dλ₀` enter as an absorbable
`½εω²|C + Dλ₀ξ_T|²`. They do not. The electric term is a perfect square,
but the shift of C re-enters through `k×C` in the magnetic term. Exact
pencil determinants change. At `D=0` every sampled `Dλ₀ ≠ 0`
(1/1000, 1/10, 2/7) gives a root above the light cone. At `s=1.1, r=½`
the same values give none. **So a second, independent family of jets,
velocity divergence, also violates causality at luminal points.** This
reinforces L1–L2 and changes no conclusion.

### L3 · The source is real but the law is acausal

`dF̃ = −dλ∧dw` holds exactly for polynomial fields and is nonzero in the
sample, so the independent sector does acquire a second-order source
(for example a magnetic charge density `∝ ∇λ·curl w`). The source belongs
to a law that is causal only on bounded-gradient states, and it fails at
every unloaded point.

### Checks (exact)

**Polynomial identities:**
* `F − λdw = dA′ + dλ∧w` and `dF̃ = −dλ∧dw` (nonzero sample).
* L0: `dδλ∧w₀ = d(δλ w₀)`, with electric part `σ₀∇δλ` and no magnetic part.

**Full 5×5 frozen pencil from the Lagrangian symbol**, in ω with
rational coefficients, using exact cofactor determinants and Sturm counts:
* At `s = 1, 1.1, 0.9` with `G = 10⁻³, 10⁻¹` ⊥ k:
  * the invariant block decouples exactly;
  * its light-cone determinant equals the formula;
  * kinetic positivity holds.
* At `D=0`: a root above the cone for `G` ⊥ k, for oblique `G`, and for `G` along z. `G=0` has none.
* At `r=1`, `s=1.1`: a root above the cone.
* At `r=½`, `s=1.1`, with `G` bracketing the bound:
  * just below: no root above, `det(k)≠0`, all 10 roots real and distinct;
  * just above: a root above the cone.
* The bound scales as `ε−ν = 2(1−r)D/α`.
* The electric-jet falsification is as above.

**Replay.**

```sh
tools/ilk-remote --lane amt-source --no-merge cake -- nice -n 10 env \
  OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 \
  ilk-python -B proto/amtflow/shatter/law_source_shift_check.py
```

2026-12-12, cake (Apple M4), one BLAS thread. First run 4/5: the electric
side-claim failed exactly. After a one-off diagnosis (same pencil, root
counts), the test now asserts the falsification and the luminal
superluminality. **5/5 OK.**

**Scope.**
* Frozen-coefficient principal symbol: superluminal simple real roots are read as superluminal high-frequency propagation.
* The general-r bound is necessary only, holds at isotropic points, and was checked on the `k ⊥ G` ray.
* `dw₀` jets were not analyzed.
* Nonlinear well-posedness is out of scope.
