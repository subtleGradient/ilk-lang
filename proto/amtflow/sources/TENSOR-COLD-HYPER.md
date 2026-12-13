# Does changing the stress branch remove the rest constraint?

In [PP §4](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L225-L246)
Binyamin scales the deviation from the flat baseline by `Pc`. Near
saturation he adds a correction: the departure of the **full** squared
contraction from four multiplies `U` itself. The contraction raises both
slots with [the background metric](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L669-L673),
so mixed skew contributes negatively. [Lean v6.1 `hyperelastic_stress`](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L970-L978)
uses this same [`contract2`](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L623-L627)
with a supplied real coefficient. Small absolute correction near rest
does not imply small correction **relative to the deviation**.

Our question is conditional: what if the displayed extension is kept
all the way down to rest with fixed `Pc>0` and fixed `C₁`? Derive all
entries and stress tests from common-chart spacetime tensors, and
compare to algebraic controls only. This does not fix a coefficient,
assign a switching load or justify the extension in weak vacuum.

## Raw stress can lose positivity

Use the [projector](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L164-L177),
`0<q≤1`, `d=1−q`, `h=2C₁/Pc`. In the following formulas `M` is the
twice-raised symmetric deviation and `A` the skew with indices as shown.
In matrix expressions `A` is raised. By orthogonality,

```text
I = A_ab A^ab,                    Δ = I₂−4 = d(1+q)(3−q²)/q² + I,
H = M + hΔ(η⁻¹+M),                Π = T↑↑/Pc = H + (1+hΔ) A.
```

The [independent sign test](TENSOR-COLD-HYPER-CHECK.md#exact-interval-from-one-sample)
gives the exact interval `−d<hΔ<d/q` at `d>0`. At either endpoint one
or more directions vanish. At full reserve with rest rotation but no
slip, `H=2h|b|²η⁻¹` is indefinite for nonzero `h,b`. This matters
because [the source permits a centerline with those entries](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1271).
For uncorrected partial or Levi-Civita balance the [ball test](TENSOR-COLD-BALL.md)
needs a uniform margin and the right zero set. There is no such
guarantee for all near-flat rotations when `h≠0`.

## Full torsion: change the test, not the stress

Now use the [regular full-connection hypotheses](TENSOR-COLD-SLICE.md#a-positive-time-component-without-a-rotational-length-bound)
with the stress above. In particular require exact unforced
[total conservation](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L421-L425),
`C¹` tensor, bounded connection on compact sets, one fixed lift and
completion of [the gradient torsion](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1774-L1798),
and `A^al Z_arl=O(E)` locally. Here `Z` is the lower cyclic sum; the
[weak wave argument](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1848-L1859)
alone does not establish this premise for a mixed front.

Take `E=tr_Euclidean M + Σ_{a<b} A_ab²`, `ρ=1/q`, `Dρ X=ρ⁻¹∂_a(ρ X^ab)`.
Near `U=η`, `d≤E`, `M=O(E)`, `A=O(√E)`, `Δ=4d+I+O(d²)=O(E)`.
Derivatives of `Δ` are bounded by differentiating the full contraction,
without differentiating a boost through rest. Therefore `H=O(E)` and
`Dρ[(1+hΔ)A]=j+O(√E)` for `j^b=∂_a A^ab`. With the [torsion signs](TENSOR-COLD-TORSION.md#exact-terms-and-signs),
`V=η A`, `Q=A η Aᵀ`, `k=1/2` or `1`:

```text
Dρ Π     = −k j V − ∂^b I/4 + O(E) = O(√E),
Dρ H     = −j + O(√E),
Dρ(H V)  = −j V + O(E),
Dρ Q     = −j V + ∂^b I/4 + η^br A^al Z_arl/2 + O(E).
```

In the first row the terms with `H` cost `O(E)`; multiplying the
torsion-skew terms by `1+hΔ` only changes the remainder. In the third
row `H ∂V=O(E)`. Do not replace `H` by `M` there just because both
are small: the derivative of their difference need not be small.
For every **constant** `θ` this gives

```text
Pθ = Π + (1−θ)η⁻¹ I/4 + θ Q − (k+θ) H V,       Dρ Pθ = O(E),
sym Pθ = M + 4hd η⁻¹ + [h+(1−θ)/4] I η⁻¹ + θ Q + O(E^(3/2)).
```

These are proof multipliers only. Two different uses follow.

### Initially flat spatial ball

For any fixed `h<1/4`, take `θ=2+4|h|`. In an inertial basis let
`e_i=A_0i`, `b=(A_23,A_31,A_12)` be the lower skew pairs there.
The leading time entry is

```text
(1−4h)d + N + [(θ+1)/2+2h]|e|² + [(θ−1)/2−2h]|b|²,
N = M⁰⁰−d ≥ 0.
```

The two skew coefficients are at least `3/2` and `1/2` respectively.
Since `tr M=d+3d/q+2N`, this controls `E` near rest. Bounded changes
of basis taking any fixed closed family of strictly timelike normals
to time axes preserve comparability. The [compact gradient test](TENSOR-COLD-SLICE.md#a-compact-test-from-the-initial-slice)
thus applies without a bound on the medium's boost. No conclusion
about existence or uniqueness for general data follows.

### Open spacetime neighborhood of full rest

Impose in addition the locally bounded rapidity and uniform rest slip
margin `|e_rest|²≤(1−σ)d`, `σ>0`, from the [two-flux test](TENSOR-COLD-COMBINED.md).
For `−1/4<h<1/4` set `θ=1+4h`. This cancels the scalar `I` coefficient.
In rest coordinates the leading `M+4hd η⁻¹+θQ` dominates

```text
diag((1−4h)d, θσd, θσd, θσd).
```

Indeed the sole negative contribution from `Q` is the square of
the spatial covector paired with slip, with a minus sign. At any
zero of the normalized limiting form, `d/E=0`, so normalized skew is
nonzero and purely magnetic in the limiting rest basis. Since `θ>0`,
the test covector lies in the kernel of the normalized `Q`.
As in the [compactness proof](TENSOR-COLD-COMBINED.md#why-one-fixed-positive-weight-works-locally),
`(P₁−P₀)L` then contributes `I/(4E)>0` after normalization, with
`L=−η` fixed on the second slot. Choose one sufficiently small positive
weight locally. The combined symmetric part is comparable to `E Id`,
and its density divergence is `O(E)`. Thus an open fully flat patch
propagates through the connected regular unforced region.

The linear weight bound need not hold unchanged. At `h=±1/4` even
zero skew removes one leading coefficient, and the [exact endpoint
test](TENSOR-COLD-HYPER-CHECK.md#uniformity-at-small-load) gives a
negative raw direction for every `0<q<1`. Failure of this proof is
not evidence for a front. If the branch changes only near saturation,
the original linear argument already applies locally at full rest.

## What must a measured imbalance explain?

Keep the same regularity but now denote the actual covariant residual
by `F^b=∇_a Π^ab`, and write `Y^b=η^br A^al Z_arl/2`. Neither is a
prescribed force. Retaining `F` adds it to the first two divergence
rows above and adds `F V` to the third. Hence, as row vectors,

```text
Dρ Pθ = F − (k+θ) F V + θ Y + O(E),
Dρ [Pθ + β(P₁−P₀)L] = F − (k+θ) F V + θ Y + β(Y−F V)L + O(E).
```

This includes the linear case `h=0`. The [recording diagnostic](../report/cm-front3/COLD-RESIDUAL.md)
separates the two coefficients of `F` and reports twice `Y` **before**
the last time raise. The two terms can cancel. A uniform bound on both
by constant multiples of `E` still gives the homogeneous obstruction;
even an applied term with that bound cannot explain a departure. If an
open flat region really borders nonflat strain under the other combined
test premises, **no finite local bound of that kind can hold there**.
Equivalently one can retain the displayed imbalance times `ρ` as `f`
in the [finite-shell estimate](TENSOR-COLD-BALL.md#a-radial-balance-and-a-finite-shell-prediction)
with `B=sym(ρ[Pθ+β(P₁−P₀)L])`. This tests an attribution; it does
not determine a physical drive. Check convergence of the signed
numerators and the size separately. A ratio at an exact zero is
undefined, and a bounded list of discrete ratios proves no local bound.
