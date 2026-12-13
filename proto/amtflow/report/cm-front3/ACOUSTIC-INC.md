# Acoustic gradient: independent cubic contraction

**Pre-run freeze.** Synthetic local Taylor coefficients only. Following the
[tensor guide](../../sources/wiki/tensor.md), start with the
[Euclidean longitudinal gradient](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L100-L107).
With ambient reserve one and no shear, longitudinal motion spends squared
speed. The [projector](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L145-L177)
then gives different weights along and across the normalized moving frame.
The [boost and flat divergence](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L421-L449)
make momentum cubic even though the spatial load starts at second order.
Raise both indices for divergence of [linear stress](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L226-L235)
divided by constant Pc. Feeding that raised matrix into the
[linear double-dual](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L371-L380)
would flip its mixed inputs: it takes the ordered **lower** deviation.
Test [compatible background](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L516-L518)
separately. A failed compatibility test here would not establish saturation.

## Predictions before execution

Our fixture, no envelope: x > 0, |τ| < r = √(x²+y²), τ = x⁰,
a = atan(y/x) + asin(τ/r), n = (cos a,sin a,0), m = ∂ₐn,
R = (x,y,0)·n = √(r²−τ²). Differentiating (x,y,0)·m = −τ gives
aτ = 1/R and ∇a = m/R. Thus w = −n is curl free, div w = −1/R,
and n·∇R = 1 gives 2w·∇(−aR) = 2a.

Set W = εw + ε²∇(−aR), q = 1−|W|², b = (−1,W).
Substitution of u_lower = b/√q gives
D = U−η = (1/q−1)η + (1/q²−1)bbᵀ. Thus in (0,x,y,z) order
D₀ = D₁ = 0, D₂ = I₄, D₃ = 2a I₄ with both mixed strips replaced by
−2w. The raised divergence should vanish throughout: at cubic order
the sums are 2(aτ + div w) and 2(wτ + ∇a).

Independent prediction: a and n have zero flat wave operator
(Δa = aττ = τ/R³ and |∇a|² = aτ²). Expanding the epsilon product
as a determinant leaves just the raised Hessian of the signed trace
when divergence and wave terms vanish. Thus 4 Inc through second order
is zero; cubic 4 Inc should equal 4∂^μ∂^ν a. At y = 0 differentiate
aτ = 1/R, ax = −τ/(xR), ay = 1/x along x and τ, using Δa for ayy.
Predictions for the full cubic matrices:

```text
(0,1,0)                  (3,5,0)
 0  4  0  0               3/16   5/16    0     0
 4  0 -4  0               5/16 123/400 -4/25   0
 0 -4  0  0               0    -4/25   -3/25   0
 0  0  0  0               0      0       0     0
```

Uniform control W = ε(−1,0,0): both operators zero at every tested order.
These predictions include the supplied spot checks; none enters the tensor
or derivative calculation.
