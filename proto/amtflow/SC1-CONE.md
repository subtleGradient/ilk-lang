# A two-sided causal domain for the frozen SC-1 acoustic block

**OURS · sufficient bound, independently checked below.** Use the primary
[SC-1 tangent](SC1-TANGENT.md) and [R1 conventions](SC1-RELAX.md).
This tests every propagation direction, not just the sampled rays. It
does not check a coupled field, evolution of constraints, or continuation
beyond the smooth intact regime.

In the material rest frame let `F` be the spatial label gradient (labels
index rows), `s=det F>0`, `B=s^(2/3) F⁻¹ γ⁻¹ F⁻ᵀ`, `T=tr B=tr Y`.
`B` is positive definite and unimodular. Hold `γ,χ` fixed. For unit
direction `n` and arbitrary real polarization `a`, perturb `F` to
`F(I+t a nᵀ)`; set `z=a·n`, `d=1+tz`. At small t the density is `sd`.
The rank-one inverse gives the energy along this path exactly:

    e(t) = (m+χ)sd + s²/2 [(1−3α)d²
           + α d^(8/3)(T − 2t a·Bn/d + t² |a|² n·Bn/d²)].

Thus `Q=e″(0)` is the spatial acoustic quadratic form in the same
polarization coordinates as the inertia `M=eI+stress`:

    Q/s² = (1−3α + 20αT/9) z² − (10α/3) z a·Bn + α |a|² n·Bn
    M/s² = [(m+χ)/s + 1−3α + 4αT/3] I − α B.

At `B=I` this gives shear coefficient `α` and longitudinal `1+4α/3`
in units of `s²`. To bound the mixed term use
`|a·Bn| ≤ |a| √(T n·Bn)`. Completing the square gives

    Q/s² ≥ (1−3α−5αT/9) z²
           + α (|a| √(n·Bn) − 5|z| √T/3)².

If the first coefficient is positive this is strict for `a≠0`, including
`z=0`. For the opposite bound use `|z|≤|a|`, `‖B‖≤T` and the positive
coefficient of `z²` in Q for `0<α<1/3`. Then
`Q/s² ≤ (1−3α+59αT/9)|a|²` and
`M/s² ≥ [(m+χ)/s + 1−3α + αT/3] I`.
Hence a sufficient open domain for `0<Q<aᵀMa` is

    0 < α < 1/3,     5αT/9 < 1−3α,     (m+χ)/s > 56αT/9.

For example `α=1/137`, either mass, `χ≥0`, `1/2<s<2`, `T<5`
satisfy both inequalities (`280/1233 < 1/4`). These are proof bounds,
not a material transition or a rule for clipping states. The symmetric
generalized eigenproblem has a complete acoustic basis with squared
speeds strictly between zero and one. Nothing here makes this set invariant.

## Verification contract before executable checks

Independently differentiate the original metric energy for time and
space variations. Require exact equality of both forms at rest, at
anisotropic non-coaxial label and memory states, with retained heat,
and for both masses. Include transverse, longitudinal and oblique
directions. Reject a changed mixed coefficient and an inertia missing
deviatoric stress. Include a causal state outside the sufficient domain
and the known isotropic superluminal control. Any exact disagreement
reopens the derivation; agreement tests the algebra, not physical admission.

## Independent review and receipt · 2026-12-12

**Verdict: no defect found in the algebra. The contract is met.** These checks test the algebra, not physical admission. Instrument: [shatter/sc1_cone_check.py](shatter/sc1_cone_check.py). The freeze above is unchanged.

**Method.** The script does not use the closed forms above to produce reference values. It differentiates the original metric energy, `e(h) = (m+χ)s + s²/2 + αs²(tr(γ⁻¹s^(2/3)h⁻¹) − 3)/2` with `h = ψηψᵀ`, as exact power series in `t` (Fractions, order 2):

* **Time path** `ψ₀ = tPv`: the inertia is `vᵀMv = −e″(0)`, because `L = −e`. At `ψ₀ = 0` there are no mixed time-space second derivatives.
* **Space path** `P → P(I + t a nᵀ)`: `Q = e″(0)`.

Here `P` is this note's `F`, the spatial label gradient. It is R1's `P`, and R1 writes `F = P⁻¹`. The overloaded `F` is a reading hazard, not an error. The jets in [sc1_relax_check.State](shatter/sc1_relax_check.py) give a second, separately written cross-check.

| Contract item | Result |
|---|---|
| Inertia from time variation equals `s²{[(m+χ)/s + 1−3α + 4αT/3]I − αB}` = `eI + stress` (R1 `S = bI − μ dev B`) | exact, all 108 states. The R1 `PᵀWP` and `eI + T_ij` agree |
| Spatial `e″(0)` equals the frozen `Q` for longitudinal, transverse and oblique `a` on four rational unit directions | exact, all states |
| States covered | rest; anisotropic non-coaxial labels `U`, `UᵀU`; three memories (one diagonal-times-shear, non-coaxial with labels); `s = 1/8, 1, 125/64`; `χ = 0, 1/7`; `m = ½, 1` |
| Closed-form `e(t)` at **finite** `t` (where `d` is a rational cube) against the direct metric energy | exact, more than 100 points |
| Planted controls: mixed coefficient `3` instead of `10/3`; inertia `(e+b)I` without the deviator | both rejected |
| Every proof inequality at every sample: `det B = 1`, `T ≥ 3`, `(a·Bn)² ≤ |a|²T n·Bn`, `n·Bn ≤ T`, the lower and upper `Q` bounds, the lower `M` bound, the square-completion identity | all hold |
| Inside the sufficient domain: `0 < A(n) < M` exactly by Sylvester minors on sampled rays | all in-domain samples |
| Example clause `56α·5/9 = 280/1233 < 1/4` | exact |
| Causal state outside the domain: isotropic `s = 8` (1a and 1b), and anisotropic `T ≈ 19.77` at `s = 27/8` | causal on every sampled ray |
| Known superluminal isotropic control: `s = 64` (1a), `s = 125` (1b), beyond `3m/(4α)` | `nᵀAn = c_L² nᵀMn` with `c_L² > 1`, and `M − A` is not positive definite |

**Flags.** None of these changes the result.

1. **Implicit step.** The upper bound uses `c₁ z² ≤ c₁|a|²`, which needs `c₁ = 1−3α+20αT/9 ≥ 0`. That holds for `α < 1/3`, because `T ≥ 3`. State it. The listed `α < 1/3` is in any case implied by `5αT/9 < 1−3α` (which forces `α < 3/14`).
2. **The domain is sufficient, not necessary, and anisotropy matters.** With memory anisotropy `T ≈ 19.77`, `m = ½` and `s = 8`, the sampled ray `n = x̂` is **superluminal** (float diagnosis: `c² ≈ 1.050`). Exactly, `M − A` is not positive definite. The isotropic state at the same `s = 8` is causal (`c_L² ≈ 0.950`). So the isotropic luminal compression `3m/(4α)` does not bound anisotropic states. Whether such a `T` is reachable, or inside the tangent's source capacity, is not tested here.
3. **Scope** is as the note states: a frozen acoustic block with H-M algebraic memory, in the material rest frame, for smooth intact states. Sampled rays are used only for the Sylvester controls; the bound itself is uniform in `n`.

**Receipt.** cake (Apple M4), lane `amt-cone`, `nice -n 10`, one BLAS thread, `ilk-python -B proto/amtflow/shatter/sc1_cone_check.py`: **8/8 OK, 14.6 s**. The first run failed one control: I had wrongly expected the anisotropic `s = 8` state to be causal. That became flag 2, and the control now asserts the superluminal verdict.
