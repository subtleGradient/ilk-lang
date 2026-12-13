# Acoustic stress through cubic order permits a nonuniform gradient

Binyamin takes [the longitudinal term `dh` to be a spatial gradient](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L100-L107)
in Euclidean space. It can have nonzero divergence. In his
[load and projector construction](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L145-L177)
the reserve weights the time axis and its reciprocal weights the spatial
projector. With unit ambient reserve and no shear, using the longitudinal
velocity also for the [boost](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L421-L449)
ties the reserve to inverse gamma squared. The [linear stress deviation](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L226-L235)
then has quadratic diagonal entries, cubic momentum and quartic convective
flux. The [envelope assumption](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L466-L478)
removes a product-rule term in spatial momentum. Reading it as temporal
stress would change the cubic coefficient and exclude the example below.

**Result of our coefficient test:** on the acoustic scale, a smooth
constant-length gradient can turn in space and time while satisfying
all four stress rows through `ε³`. Its divergence can be negative. On
the slow scale the same two orders force spatial uniformity of the
leading gradient, but leave its direction free in slow time.

## Which coefficients are tested?

Use the [tensor guide](wiki/tensor.md) and the [shear-free patch assumptions](TENSOR-COMPRESSION-PATCH.md#given-patch-and-signed-rows)
at `9644a82`. Given a smooth family of common-chart tensor samples on an
open spacetime patch, derive stress and its derivatives there; compare
the envelope only afterwards. The gradient expansion below parametrizes
the test family, not additional medium state. No forcing, observed flow,
or independent potential history is supplied.

Write `t=x⁰=ct_physical`, `∇` for the spatial gradient and `W` for the
common dimensionless longitudinal and boost velocity. Take constant `Pc`,
zero skew throughout, `s=|W|²`, `q=1−s>0`, `r=1/q`, `b=r²−1`. With
[η raising](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L669-L672)
the projector gives `Π=T/Pc`:

```text
Π⁰⁰ = b−r+1,    Π⁰ⁱ = Πⁱ⁰ = b Wᵢ,    Πⁱʲ = (r−1)δᵢⱼ + b Wᵢ Wⱼ.
```

Off rest the mixed tensor `η⁻¹S` has simple timelike eigenvalue `q`,
then `Wᵢ=Π⁰ⁱ/b`. At rest this division is unavailable. Test a smooth
spatial gradient expansion, differentiable term by term on fixed scales:

```text
W = ε w + ε² v + O(ε³),    k = |w|²,    d₃ = 2 w·v,
s = ε² k + ε³ d₃ + O(ε⁴).
```

Since `b=2s+O(s²)`, through cubic order the temporal and isotropic
spatial entries both have coefficient series `ε² k + ε³ d₃`, and the
mixed entries are `2ε³ k w`. In particular `d₃` is a tensor coefficient,
not a pressure that can be chosen independently of `v`.

Zero skew on the patch kills [the torsion source](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1795-L1798).
On the [zero symmetric contortion branch](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1774-L1788),
lower `S=η+O(ε²)` has bounded inverse and LC is `O(ε²)`. Both
[ordered connection terms in Lean v6.1 `covariant_metric_divergence`](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L4520-L4529)
multiply **the deviation** `Π=O(ε²)`. Thus LC and partial divergence
agree through cubic order without assuming a vanishing connection.

## Acoustic time: a counterexample on an open patch

With `∂t` and `∇` both order one, setting the temporal and spatial
stress coefficients to zero gives

```text
ε²:   k_t = 0,                   ∇k = 0,
ε³:   (d₃)_t + 2k div w = 0,    ∇d₃ + 2k w_t = 0.
```

Here `k` is constant on a connected patch. If zero, `w=d₃=0` and these
orders do not constrain `v`. Otherwise put `f=−d₃/(2k)`. The cubic rows
read `f_t=div w`, `∇f=w_t`. Thus `w_tt=∇ div w=Δw` by curl freedom.
Constant length gives `|w_t|²=|∇w|²` (sum of squares of spatial
derivatives), **not** that either side vanishes.

To satisfy both original rows, let `X=(x,y,z)` and choose an auxiliary
angle `λ` locally near `(t,X)=(0,(L,0,0))`, `L>0`. It labels the
gradient direction, not a Clebsch rotation term. Define

```text
n(λ) = (cos λ, sin λ, 0),      e(λ) = (−sin λ, cos λ, 0),
X·e(λ) + t = 0,                R = X·n(λ) > 0.
```

The branch through `λ=0` is smooth: the angle derivative of the implicit
equation is `−R`. Equivalently `λ=atan(y/x)+asin(t/√(x²+y²))` near
the chosen event. Differentiating gives

```text
λ_t = 1/R,       ∇λ = e/R,       n_t = e/R,
∇n = e⊗e/R,     div n = 1/R,    n·∇λ = 0.
```

The following **two spatial gradients** realize the required cubic load.
For either sign `σ=±1` let

```text
φ = X·n(λ) + t λ,          ∇φ = n + (X·e+t)∇λ = n,
w = σ ∇φ,                  v = ∇(−λ φ) = −λ n − φ e/R.
```

Then `k=1`, `d₃=−2σλ` and `f=σλ`. Direct substitution, before eliminating
the scalar, yields

```text
(d₃)_t + 2 div w = −2σ/R + 2σ/R = 0,
∇d₃ + 2 w_t      = −2σ e/R + 2σ e/R = 0.
```

In particular `σ=−1` gives `div w=−1/R` throughout the patch. Both
squared derivative norms equal `1/R²`. Along `D=w·∇`, `Dλ=0` and
`DR=σ`, so `D(div w)=−1/R²` also satisfies the gradient Riccati identity.
This is a local example away from `R=0`; take a smaller neighborhood
with bounded coefficients and sufficiently small ε for `q>0`.

As a separate check, the [dynamic-density envelope](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L466-L478)
with the same transport velocity would require `s_t+div(s W)=0`.
Its cubic residual here is `−σ/R`, not zero. Thus the example does not
contradict [rigidity with the extra premise](TENSOR-COMPRESSION-PATCH.md#from-pointwise-constraints-to-rigidity).

## Slow time: why the argument changes

Instead let the coefficients depend on time only through `τ=εt`, so
`∂t=ε∂τ`. Spatial differentiation is unchanged. At `ε²` spatial
stress gives `∇k=0`; at `ε³` it gives `∇d₃=0`, while temporal stress
first gives `k_τ+2k div w=0`. On a local product neighborhood where
`k>0`, `div w` is therefore spatially constant at each time. Since
`w` is a gradient,

```text
0 = Δk/2 = |∇w|² + w·∇ div w = |∇w|².
```

Thus `w` is spatially uniform and `k_τ=0`. A positive constant cannot
join a zero value continuously within the neighborhood; the zero
case has `w=0` directly. A spatially uniform `w=(cos τ,sin τ,0)`,
`v=0` passes these orders, illustrating why time independence does
not follow. The acoustic proof cannot use this spatial argument:
there `(d₃)_t` can vary in space, as it does above.

These are local coefficient identities only. No higher-order
solvability, exact finite-amplitude patch, or physical evolution is inferred.
