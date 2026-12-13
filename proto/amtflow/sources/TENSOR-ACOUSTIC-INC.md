# Does the compressing acoustic patch pass compatibility?

Binyamin's [longitudinal motion](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L100-L107)
is a spatial gradient. With unit ambient reserve and no shear, the
[ledger and projector](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L145-L177)
give isotropic packing in the instantaneous rest frame. In the
[common-frame boost example](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L421-L449)
momentum first appears at cubic order in speed. He describes the
[intact background as compatible](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L516-L518).
The [weak spacetime double dual](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L371-L380)
differentiates **lower strain**, not the raised stress used for motion.
An instantaneous test of its time-time entry misses mixed derivatives.

**Our conditional result.** For the smooth acoustic family below, requiring
even the time-time entry of this operator to vanish **throughout a patch**
through cubic order, in addition to stress balance, makes the leading
velocity constant. No envelope equation is needed. Applying the linear
compatibility test through this order is our hypothesis; it is not a
general first-slip law. See [tensor guide](wiki/tensor.md) and
[the comparison of operators](TENSOR-OPERATOR-BRIDGE.md).

## From common-frame samples to the cubic residual

Given neighboring tensor samples in a smooth family about rest, use one
Cartesian chart, `t=x⁰=ct_physical`, `η=diag(−1,1,1,1)`. Derive the
symmetric part, load and mixed entries from the samples. Compare the
stress and compatibility residuals separately. No independent pressure,
velocity or potential is evolved; observations are reserved for later.

Use the [acoustic expansion](TENSOR-ACOUSTIC-CHECK.md#which-coefficients-are-tested)
with derivatives controlled through second order on a fixed open patch.
Assume zero skew and zero shear velocities, a common gradient boost
`W=εw+ε²v+O(ε³)`, `q=1−|W|²`, and
[linear stress](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L226-L235).
The order-two stress rows make `k=|w|²` constant. If `k=0`, `w=0` and
we infer nothing about the next coefficient. Otherwise define

```text
d = [ε³](1−q) = 2 w·v,       mᵢ = [ε³] U₀ᵢ = −2k wᵢ.
H = [ε³](U−η):   H₀₀=d,   H₀ᵢ=Hᵢ₀=mᵢ,   Hᵢⱼ=d δᵢⱼ.
```

[Raising with η](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L668-L672)
changes the mixed signs. Thus the cubic stress rows and spatial gradient
condition read

```text
d_t = div m,      m_t = ∇d,      curl m = 0,     hence d_tt = Δd.
```

The same rows hold for [Levi-Civita](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1774-L1788)
on the zero-contortion branch: the connection multiplies the stress
deviation, and both start at order two or later. On this family
`U−η` itself starts at order two. Terms quadratic in that deviation and
its bounded-scale derivatives cannot change the cubic double dual.

Write `C=4 Inc(H)` with both upper alternating symbols positive on
`0123`. Contracting the two spatial symbols gives

```text
C⁰⁰ = 2 Δd,
C⁰ⁱ = Cⁱ⁰ = −2 ∂ᵢd_t + ∂ᵢ div m − Δmᵢ,
Cⁱʲ = 2 δᵢⱼ d_tt − 2 δᵢⱼ div m_t + ∂ᵢmⱼ,t + ∂ⱼmᵢ,t.
```

In the spatial block the `H₀₀` Hessian contribution cancels that from
the spatial diagonals with shared time slot, whose weight is `−1`.
The mixed block's last two terms cancel by curl freedom. On stress balance,

```text
                 [  d_tt      −(∇d_t)ᵀ ]
C = 2 times      [ −∇d_t       Hessₓ d ] .
```

## A slice and an open region give different answers

If `C⁰⁰=0` throughout a local spacetime box, `d_tt=0`, so `d` is affine
in time at every position. Then `m_t=∇d` makes `m` at most quadratic in
time. Its squared length `4k³` is constant. A real vector polynomial of
constant length on an interval is constant: its highest nonconstant
coefficient would contribute a positive squared norm. Hence `m_t=0`,
`∇d=0` and `div m=d_t` is spatially constant. Curl freedom gives
`Δm=∇ div m=0`; `Δ|m|²/2=|∇m|²+m·Δm` now forces `∇m=0`.
Consequently `w` is constant and `d_t=0`. This proof cannot extrapolate
a zero on one slice to a time interval.

**Signed control.** Take the [compressing example](TENSOR-ACOUSTIC-CHECK.md#acoustic-time-a-counterexample-on-an-open-patch)
with `σ=−1`, `x>0`, `R=√(x²+y²−t²)>0` and
`a=atan(y/x)+asin(t/√(x²+y²))`. Then `w=−(cos a,sin a,0)`, `div w=−1/R`
and `d=2a`. Using `v=∇(−aR)` instead of `∇(−a(R+ta))` leaves `d` unchanged:
the difference is parallel to `∇a`, orthogonal to `w`. This equivalence
ends at the order tested. Since `a_t=1/R`, predict

| `(t,x,y)` | `C⁰⁰` | What the spatial slice misses |
|---|---:|---|
| `(0,1,0)` | `0` | `C⁰ˣ=4`, `Cˣʸ=−4` |
| `(3,5,0)` | `12/64` | Here even the time-time entry detects the failure. |

In fact `C⁰⁰=4t/R³`. Both stress orders vanish at both events. The
[independent permutation sum](../report/cm-front3/ACOUSTIC-INC.md#receipt)
matched both full matrices and the uniform control. This
diagnostic differs from the [quartic momentum circulation test](TENSOR-WEAK-PATCH.md#does-the-acoustic-example-extend-one-more-order),
which does not impose compatibility. Neither a nonzero residual nor a
failed extension of a weak family establishes yield, slip or a moving wall.
