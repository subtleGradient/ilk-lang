# Does the compression jet pass spatial compatibility?

**Source premise.** Binyamin takes the [longitudinal part to be a spatial
gradient](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L100-L107).
In the [shear-free Minkowski example](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L425-L449)
its speed sets the scalar load. The [projector](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L164-L184)
then gives a directional spatial term in the common frame even though
the rest diagonals are isotropic. His [weak-field double dual](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L371-L380)
differentiates the ordered lower strain twice. He [distinguishes compatible
background from yielded defect](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L516-L518).
An affine velocity need not give affine strain; a failed compatibility
test of one profile is neither evidence of yield nor rejection of its first jet.

**Our result.** Given only the [compression tensor value and first spatial
derivatives at `62cc058`](TENSOR-FIRST-SLIP.md#minimal-discriminating-control-a-transverse-drift-through-compression),
derive the spatial constraint and compare two prolongations. **The affine
velocity fails; the same first data admit a smooth longitudinal extension
passing linear Inc.** This tests neither continuity nor simultaneous
evolution. No onset observations enter. See [tensor](wiki/tensor.md) and
[onset](wiki/onset.md) for the distinctions.

## Which row is already fixed by a spatial slice?

Take `A = 0` throughout the patch, Cartesian `x⁰ = ct`, `ε⁰¹²³ = +1`.
Write `Pᵢⱼ = Sᵢⱼ`. In the [printed contraction](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L374-L377)
both free zeros exclude time from both derivative slots. Contracting
`ε⁰ᵃⁱʳ ε⁰ᵇʲʳ = δₐᵦ δᵢⱼ − δₐⱼ δᵢᵦ` gives

```text
C ≡ 4 Inc⁰⁰ = Δ tr P − ∂ᵢ∂ⱼ Pᵢⱼ .
```

No choice of time derivatives repairs nonzero `C`. The other components
generally contain time derivatives: for example `4 Inc⁰ⁱ` includes
`∂₀(∂ⱼPᵢⱼ − ∂ᵢ tr P)` in addition to the spatial derivatives of the
mixed column. `Incⁱʲ` includes `δᵢⱼ ∂₀² tr P − ∂₀² Pᵢⱼ`. Thus setting
all their spatial pieces separately to zero is not required by a slice.

## All longitudinal second jets at the fixture

Use the [shear-free chart](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L425-L444)
through **second spatial order**: `w = ∇φ = dh/c`, `s = |w|²`,
`q = 1−s`, `r = 1/q`, `b = r²−1`, `P = r I + b w⊗w`. At the origin
`w = g e_z`, `0 < |g| ≪ 1`, `Hᵢⱼ = ∂ⱼwᵢ = p δᵢₓδⱼₓ`, `p < 0`.
These are fixture coordinates recoverable as `r = Pᵧᵧ`, `g = S⁰ᶻ/b`,
`p = ∂ₓS⁰ˣ/b`, not additional medium state. Let `Tᵢⱼₖ = ∂ⱼ∂ₖwᵢ`
be arbitrary fully symmetric third derivatives of `φ`. Every such `T`
is locally realizable by a cubic Taylor polynomial.

Here `∇s = 0`. With `Dᵢⱼ = p² δᵢₓδⱼₓ + g T_zij` the Hessians are

```text
∂ᵢ∂ⱼ s = 2 Dᵢⱼ,     ∂ᵢ∂ⱼ r = 2 r² Dᵢⱼ,     ∂ᵢ∂ⱼ b = 4 r³ Dᵢⱼ.
```

The constant-coefficient part of the directional term cancels:
`Δs − ∂ᵢ∂ⱼ(wᵢwⱼ) = tr(H²) − (tr H)² = 0`. Indeed both derivatives
contain `2 w·∇ div w` by potential symmetry, and `H` has rank one.
Since `∇b = 0`, only derivatives of the coefficient remain there:

```text
C = 2 Δr + g² (∂ₓ² + ∂ᵧ²)b
  = 4 r³ [p² + g(T_zxx + T_zyy) + g(1−g²) T_zzz].
```

Thus one scalar condition cuts the ten potential coefficients to nine
at the point. For **affine** `w = (px,0,g)`, `Inc⁰⁰ = r³ p² > 0`.
Even replacing `px` by `f(x)` with the same value and slope cannot
help: `T_xxx` drops out. Holding `w_z` constant throughout the patch
already precludes cancellation. But taking **`T_zxx = −p²/g`** with
its permutations and all other entries zero makes `D = 0`. The cubic
term is `−p² x² z/(2g)` in `φ`; it changes both `w_z` and `w_x`
at second order, preserving the entire first tensor jet.

## A patch witness, and its limit

For nonzero `g,p` a smooth local completion of that Taylor choice is

```text
φ = (g²/p) [sqrt((px/g)² + (1 + pz/g)²) − 1].
```

Near the origin it has the stated gradient and Hessian, `|∇φ|² = g²`
identically, and rank-one Hessian (a radial distance in the `xz` plane,
away from its center). Thus `r,b` are constant and `C = 0` on the patch.
Even the full **linear Inc alone** vanishes for the time-independent
extension: `S₀₀ = b−r` is constant, `S₀ᵢ = −b ∂ᵢφ` is a gradient,
and the spatial double curl of `b ∂ᵢφ ∂ⱼφ` vanishes. In the latter
contraction the third derivatives die by symmetry and the remaining
products are two-by-two Hessian minors, all zero. This is local; the
distance center is excluded. At `g = 0` this construction and the
fixture inversion fail; no finite `T` cancels `p²` there for `p ≠ 0`.

The static witness **fails** [total partial divergence](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L996-L1001):
`∂ᵢSⁱ⁰ = bp ≠ 0` at the origin while `∂₀S⁰⁰ = 0`.
Spatial prolongation leaves the [first-derivative balance test](TENSOR-FIRST-SLIP.md#the-first-derivative-in-the-mixed-equation)
unchanged. It does not supply compatible time rates or demonstrate skew production.

## Load and order checks

* The [load partition](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L149-L156)
  must hold on a neighborhood to differentiate it twice. With just the
  same value and first derivatives, write instead `P = Q I + B w⊗w`,
  `Q = α_s⁻²`, `B = (Q−1/Q)/(1−s)` by the [projector](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L164-L176).
  Then `C = 2 ΔQ + g²(∂ₓ² + ∂ᵧ²)B` at this point. A scalar Hessian
  unspecified by the load premise cannot be inferred from `∇Q = 0`.
  The witness needs no independent scalar adjustment.
* The formulas above evaluate the **linear operator** on the unexpanded
  chart. At fixed length scale `L`, let `g = O(ε)`, `p = O(ε/L)`,
  `T = O(ε/L²)` with nonzero fixed drift coefficient. Then
  `Inc⁰⁰ = p² + g Σᵢ T_zii + O(ε⁴/L²)`. The affine obstruction and
  its cancellation already occur at quadratic order. The [directional
  flux starts at fourth order](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L437-L449);
  retaining it in this control does not include nonlinear curvature.
  Sending `g` to zero at fixed `p` is not that scaling.
