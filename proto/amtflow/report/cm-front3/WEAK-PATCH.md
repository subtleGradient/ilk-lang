# Smooth potential patch: exact local control

Binyamin starts with a [spatial exact one-form](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L100-L107).
Without ambient depletion, shear or rotation, its squared speed consumes
[reserve in the comoving projector](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L145-L177).
In a common chart the [boost](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L421-L449)
therefore gives cubic momentum even though the rest matrix is diagonal.
He balances the divergence of [stress relative to flat space](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L226-L235)
and [assumes envelope continuity](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L466-L478)
to simplify spatial momentum. Substituting that assumption for the time
row would miss a factor of two. See the [tensor guide](../../sources/wiki/tensor.md).

## Frozen predictions

Our mathematical fixture gives the normalized potential gradient
W = εw + ε²v, q = 1 − |W|² > 0, zero skew, x⁰ = ct and smooth bounded
jets. Both spatial Jacobians are symmetric; both τ derivatives are free.
Use linear stress only, no added viscous term. From lower tensor samples
S and their first derivatives form R = T/Pc by subtracting η and raising
both indices with η. No independently evolving field or physical comparison.

Put A = w·w, B = 2w·v, M = 2Aw, D = div(Aw), dot = ∂τ.
The projector gives R⁰⁰ = q⁻² − q⁻¹, R⁰ⁱ = (q⁻² − 1)Wᵢ,
Rⁱʲ = (q⁻¹ − 1)δᵢⱼ + (q⁻² − 1)WᵢWⱼ. Thus through cubic the
diagonal is ε²A + ε³B, mixed entries ε³M and spatial cross terms zero.
Differentiate on the first index. Separately normalize the envelope as
E = ∂₀|W|² + div(|W|²W). Orders zero and one vanish throughout.

| ∂₀ | order | time row | three spatial rows | E |
|---|---:|---|---|---|
| ∂τ | 2 | Ȧ | ∇A | Ȧ |
| ∂τ | 3 | Ḃ + 2D | ∇B + Ṁ | Ḃ + D |
| ε∂τ | 2 | 0 | ∇A | 0 |
| ε∂τ | 3 | Ȧ + 2D | ∇B | Ȧ + D |

In particular Ḃ includes 2w·v̇. Joint balance through cubic requires
D = 0 on either scale, hence Ḃ = 0 acoustically or Ȧ = 0 slowly.
At w = v = 0 even nonzero derivatives give no first-jet balance constraint.

Use [Levi-Civita of nondegenerate S](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1774-L1788)
with zero contortion, **inverse S** in Christoffels, no stationary reduction.
For LC minus flat, both Γ and R start at order two. With S₂ = A I,
the trace term Γᵃ_ab Rᵇν gives A(∂₀A, ∇A) at fourth order and
Γν_ab Rᵃᵇ gives A(∂₀A, −∇A), using only unscaled derivatives.
Thus acoustic correction starts at (2AȦ, 0) at order four; slow
correction vanishes there. At fifth order the diagonal cross terms
give the same spatial cancellation. The lower mixed S₃₀ᵢ = −Mᵢ
contributes A div M to the time row; the two terms with mixed R₃
cancel there. Spatially the mixed terms sum to 2ȦM − AṀ on the
acoustic scale. Hence the fifth coefficients are

- acoustic: (2∂τ(AB) + 2AD, 2ȦM − AṀ);
- slow: (2AȦ + 2AD, 0).

These are first possible corrections on unrestricted jets, not claims
that a balanced solution realizes them. Compare against a separate
lower-projector series on signed oblique jets and rest.

## Comparison receipt

Prediction blob `f41e3de833ad7a5309fda188af8145a68fa9e90a`.
The [checker](../../shatter/amt_weak_patch_check.py) expands the lower
dyad and projector in integer polynomials modulo ε⁶, differentiates
before raising and checks twice the connection correction to avoid
fractions. Replacing inverse S by η **only inside ΓR** costs order six.

```sh
tools/ilk-remote tosh --lane cm-weak-patch --no-merge -- nice -n 10 prlimit --as=268435456 --cpu=10 python3 -I proto/amtflow/shatter/amt_weak_patch_check.py
```

PASS, six cases, ledger unchanged. Entries below are cubic (time, x, y, z; E)
and the fourth/fifth LC minus flat time coefficients.

| w | acoustic | slow | acoustic Δ | slow Δ |
|---|---|---|---|---|
| (1,−2,3) | (−82,112,−80,240; −54) | (−34,−16,36,52; −6) | (616,−1424) | (0,−168) |
| (−2,3,−1) | (390,224,−186,32; 230) | (298,52,−26,−68; 138) | (−616,7936) | (0,3864) |
| rest | all zero | all zero | (0,0) | (0,0) |
