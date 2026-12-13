# Which tensor samples give the signed axial strain?

[Onset](wiki/onset.md) · [Tensor](wiki/tensor.md)

**Premises and order.** With the [unperturbed modulus ratio](../../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L157-L166),
Binyamin starts [Lecture 1](../../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L169-L181)
with shortening along z and Poisson expansion across it. The principal
difference survives removal of the mean. Turning the axes exposes the
largest tangential traction at 45°; it does not turn material. In
[step 2](../../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L182-L188)
the offset fronts move oppositely, so the two edges drive a roll. He
uses the velocity curl and its transport, then circulation around a loop.

**Our recovery question.** Given only ordered tensor samples in a known
chart, can we infer that initial signed deformation, then check neighboring
motion for both curl terms? The first observable remains unresolved.
Keep the loading example as a premise of the argument, not a recipe for
tensor entries. Reserve observed slip, roll-up and onset for comparison
after freezing predictions.

## Pointwise test (our deduction)

Write `q = α_s²`. [PP's ledger and projector](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L145-L177)
charge squared speeds against the ambient reserve. Symmetrize the sample:
`S = (U + Uᵀ)/2`. In its identified comoving orthonormal frame,
`S₀₀ = −q`, `Sᵢⱼ = δᵢⱼ/q`. [PP's Cauchy extraction](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L713-L726)
therefore gives three copies of `(1/q − 1)/2` for `0 < q ≤ 1`.
Their difference is zero. CM needs `εxx − εzz = (1+ν)ε₀` and
`tr ε = (2ν−1)ε₀ < 0` for `ε₀ > 0` at its baseline. Even the trace
has the opposite sign under depletion. Rotating an isotropic block
cannot help; the skew part has zero normal projection on every axis.
The [bounded Almansi alternative](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L744)
is also isotropic. No reciprocal extraction at `q = 0`.

**Changing observer.** In a common Minkowski chart the same projector
gives `Sᵢⱼ = δᵢⱼ/q + (1/q − q)uᵢuⱼ`, with `uᵢ` spatial components of
the normalized four-velocity. For any spatial unit vector `n`,
`nᵀ(S−I)n = 1/q−1 + (1/q−q)(n·u)² ≥ 0`. Thus even applying the
half-difference definition in that chart cannot give axial shortening.
[PP §5](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L421-L449)
illustrates directional flux already in shear-free translation
(`α_g=1`, `q=γ⁻²`); its weak-field expansion is unnecessary for this sign test.

**Stress.** [PP §4](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L225-L232)
gives `T = P_c(U−η)`, hence symmetric spatial stress `2P_c ε` for
that extraction. [§5's flux](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L442-L449)
also displays `−τⁱʲ`. Neither licenses calling a convective normal
difference CM's material loading. [CM step 1](../../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L177-L181)
resolves **half** the stress difference for `τmax` and the **full**
strain difference for engineering `γmax`. These are distinct quantities.

## What derivatives add

- **Displacement.** [Condensed, linearized geometry](../../../repos/asymmetric-tensor/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L4120-L4129)
  explicitly gives `ε = sym ∇d`, writing displacement `d` as `u`,
  and `g = I + 2ε`. This can represent CM's signed pattern; identifying
  that spatial metric with PP's projector block returns the sign obstruction.
  [CM's finite formula](../../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L764-L768)
  includes a quadratic subtraction. [PP's spatial compatibility and defect discussion](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L720-L731)
  tests second derivatives of a supplied strain. Both constant axial
  strain and constant isotropic packing pass; compatibility cannot select
  between them. Differentiate in one chart, not independently boosted frames.
- **Velocity.** [CM's spin argument](../../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L404-L408)
  associates `sym ∇u` with exterior metric deformation, explicitly as
  `ε̇` for **velocity** `u`. Even if material velocity is recoverable
  across neighboring samples, this gives inverse time, not dimensionless
  shortening. [PP 191](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L190-L193)
  names a transverse displacement rate, not the axial displacement.
- **Constitutive scope.** [CM's Maxwell equation](../../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L826-L831)
  relates stress and its derivative to strain rate, taking an elastic
  approximation on the short lobe timescale. [Author reply #117 §1](https://github.com/lilalittle/asymmetric-tensor/issues/117#issuecomment-7656022835)
  rejects symmetric Maxwell shear for the steady irrotational exterior:
  symmetric rate can persist with zero rotational stress. Neither regime
  identifies Lecture 1's initial compression with a PP flux.

## Search boundary and next check

Searched the six local TeX files and Lean tree for uniaxial/Tresca,
Poisson ratio, Cauchy strain, displacement gradient and strain rate;
followed the passages above. [Nuclear Geometry 405–408](../../../repos/asymmetric-tensor/Nuclear%20Geometry/Nuclear%20Geometry.tex#L405-L408)
uses a longitudinal modulus including `4μ_s/3`; keep Lecture 1's own
ratio here. Lean v6.1 [cauchy_strain and saint_venant_inc](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L1900-L1919)
define operations on supplied fields. [cauchy_strain_spatial_diagonal](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L1921-L1942)
checks slot `(1,1)` with `α_s ≠ 0` and **assumed**
`q = 1 − P_dyn_local/P_c`, not the full ledger. Checked the latest
100 GitHub issue comments by creation for uniaxial, Tresca, axial strain,
displacement gradient and Cauchy strain; read #117 above and [#22 §2](https://github.com/lilalittle/asymmetric-tensor/issues/22#issuecomment-6217338351)
on action versus stored load. No explicit axial recovery identified in
this bounded reading.

**Next check:** trace the velocity in CM 404–408 back to Lecture 1:
which tensor-derived material motion, reference configuration and
transport rule would let successive samples recover `εzz` and `εxx`
separately? Require a source for the initial strain and frame before
integrating any rate. Do not add a displacement state or infer it from
the desired slip plane.
