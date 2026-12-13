# A two-sided causal domain for the frozen SC-1 acoustic block

**OURS · analytic candidate, pending independent check.** Use the primary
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
`z=0`. For the opposite bound use `|z|≤|a|`, `‖B‖≤T`. Then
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
