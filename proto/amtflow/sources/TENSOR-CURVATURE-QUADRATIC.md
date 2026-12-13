# Does the metric curvature bridge pay for a plane slip wave?

**Source reading.** Binyamin [charges slip quadratically and builds the
reciprocal diagonals in the comoving frame](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L145-L184).
In [defect-free weak load](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1847-L1873),
raised skew divergence and lower cyclic closure give transverse propagation.
Closure kills the alternating derivative, not the [full covariant gradient
that supplies torsion](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1774-L1798).
His [double curl is linearized](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L371-L380);
the [ordered Riemann expansion and scalar action](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1821-L1835)
do not by themselves select a nonlinear two-index equation.

**Conditional answer: no for a localized co-travelling deficit.** Continuing
the [metric bridge](TENSOR-CURVATURE-BRIDGE.md) (`ec493dc`) as `−Eᵀ/2`
gives **zero** quadratic correction from this skew wave. It cannot cancel
the linear curvature of a non-affine travelling pressure cost. This tests
one continuation and the additional hypothesis that it must vanish.

## Samples and conventions

Use one Cartesian chart, `t=x⁰=ct_physical`, `η=diag(−1,1,1,1)`.
From neighboring lower tensor samples about unloaded rest take the
symmetric and skew coefficients through two derivatives on fixed scales:

```text
S = η + ε² D I₄ + o(ε²),           A = ε F + ε² W + o(ε²)
s = t−x,    k = ds,    m = dy,    M = k∧m,    F = f(s) M.
```

Here `F` is a two-form, not the bridge's cyclic derivative. With regular
`uⁱ=O(ε)`, all charged speeds `O(εc)` and fixed `α>0`, the
[pressure expansion](TENSOR-SECOND-VARIATION.md#from-sampled-lower-tensors-to-the-first-pressure-term) gives
`D=[ε²](1−(−det S)^(−1/2)) ≥ f²/α³` by the
[slip normalization](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L187-L203).
`[ε²]` means coefficient, not twice the coefficient. Neither `D` nor
skew `W` is fitted to curvature. Observations are reserved for comparison.
With [η raising](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L701),
`F₀₂=f`, `F₁₂=−f`, `F⁰²=F¹²=−f`. Since `k²=k·m=0`, `m²=1`,
we have `dF=0`, `∂ᵢFⁱʲ=0` (all four slots), `FᵢⱼFⁱʲ=0`.

## Differentiate the implicit connection

Assume `∇S=0`, derivative slot first in `Γ^a_ij`, and lift the torsion
derivative with `S⁻¹` using the full Γ inside. Lowering with S then gives
`T_rij=∇r A_ij`. An η lift instead first differs at cubic order here.
Use [§12's split](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1774-L1798)
with `K_rij=−K_jir`, hence `2K_rij=T_rij+T_jri−T_ijr`, not a blanket
`K=T/2`. Write `Γ=εG+ε²Q+…`. Levi-Civita starts at second order.
Cycling `T⁽¹⁾_rij=∂r F_ij` and using closure gives

```text
G^a_ij = ∂i F^a_j = f′ k_i M^a_j,       M^a_l M^l_b = −k^a k_b.
T⁽²⁾_rij = ∂r W_ij − G^l_ri F_lj − G^l_rj F_il.
```

Before the two minus signs the products are respectively
`+ff′ k_r k_i k_j` and `−ff′ k_r k_i k_j` by skewness and the matrix
square above. Their `∂p` derivatives are respectively **plus and minus**
`((f′)²+ff″) k_p k_r k_i k_j`. Thus the quadratic skew source in Q
and its derivative vanish identically. Q contains just the linear
connection of `D I₄ + W`; the inverse metric correction multiplying G
would be cubic.

Independently, in [PP's curvature order](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1821-L1825),

```text
[ε²] R^a_{b i j} = ∂i Q^a_jb − ∂j Q^a_ib
                  + G^a_il G^l_jb − G^a_jl G^l_ib.
G^a_il G^l_jb = −(f′)² k_i k_j k^a k_b.
```

The last expression is symmetric in `i,j`, so the difference is zero.
Hand check: `r=p=i=0, j=1` in the torsion products gives derivatives
`−((f′)²+ff″), +((f′)²+ff″)`; `a=b=i=0, j=1` in Riemann gives
`−(f′)²` for **each** product before subtraction (`k⁰=−1`).

## Compare two necessary tests

Set `Ric_bj=R^a_{b a j}`, `E=Ric−S tr_S(Ric)/2`. Background curvature
vanishes and S has no linear variation. Thus by the [linear identity](TENSOR-CURVATURE-BRIDGE.md#two-independent-linear-calculations)
with both outputs lowered,

```text
[ε²](−Eᵀ/2) = L(D I₄ + W),       N = sym([ε²](−Eᵀ/2) − L(D I₄ + W)) = 0.
```

`L(W)` is skew. In the [second-variation test](TENSOR-SECOND-VARIATION.md#what-a-nonlinear-continuation-must-pass)
(`eb4d729`), `N` must equal `−B` with `B=Inc(D I₄)` in raised slots.
For `D=D(s)` the nonzero candidate entries are

```text
2B⁰⁰ = 2B⁰¹ = 2B¹⁰ = 2B¹¹ = 2B²² = 2B³³ = D″,    2B₀₁ = −D″.
```

Zero N passes the spatial trace-free check but fails cancellation wherever
`D″≠0`. Thus D must be affine in s, hence zero with decay at both ends,
incompatible with nonzero f. A constant positive budget on a bounded
wave is not excluded by this test. A plane profile has infinite transverse
extent; no three-dimensional compact-support moment argument is needed.

There is an independent check from [covariant stress conservation](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L421-L435).
In the [mixed-order residual](TENSOR-MIXED-ORDER.md#connection-and-residual),
`G^a_al=0` and `G^b_al F^al=0` by `k_a M^a_l=0` and transversality.
Taking another divergence kills skew W and leaves
`(∂₀²+Δ)D + □H = 0`, with `H=0` or `8C₁D/Pc` for the
[two stress branches](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L226-L246)
at fixed coefficients. For a travelling D, `□H=0` and the result is
**`2D″=0`**. Agreement is only on this necessary scalar condition;
it neither solves the full divergence nor selects the curvature extension.
Linear weak propagation alone imposes neither quadratic test.
