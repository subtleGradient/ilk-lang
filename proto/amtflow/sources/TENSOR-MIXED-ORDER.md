# First mixed order about unloaded rest

**Source reading.** Binyamin [charges squared speeds to the reserve](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L145-L156)
and [builds reciprocal symmetric diagonals in the moving rest frame](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L158-L184).
In [defect-free weak vacuum](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1848-L1873)
skew divergence and cyclic closure propagate solenoidal slip. Extending
that partial divergence alone to the first load correction would miss
[covariant stress conservation; the cubic momentum example assumes no shear](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L421-L435).
Below is our necessary test on spacetime tensor samples. Observations and
[CM’s uncompacted zero static change](../../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L167)
are comparisons, not assignments to the diagonals.

## Expansion in one background chart

Take smooth fixed-scale variations, `x⁰=ct`, constant `Pc`, unloaded
Minkowski rest, all charged speeds and `uⁱ` at most `O(ε)`. Use
[η raising](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L701).
Write `A=εF+ε²B+…`, `1−αs²=ε²D+…`, `J=diag(1,1,1,1)`.
From the [projector](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L164-L176),
`S=q⁻¹η+(q⁻¹−q)uu`, `q=αs²`, hence `S−η=ε²DJ+…`;
`S⁰ⁱ` starts no earlier than cubic. Read `D` from the symmetric samples,
not from the wedge alone ([load ambiguity](TENSOR-WAVE-LOAD.md)).

For the [stress deviation and its extension](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L226-L246),
with indices raised and `I=F_ab F^ab`,

```text
T̂/Pc = εF + ε²(B + DJ + Hη) + …
H = 0                                  linear stress branch
H = (2C₁/Pc)(4D + I)                   extension, fixed C₁
```

Indeed `η:J=2`, so `I₂−4=ε²(4D+I)+…`. Weak attenuation alone
does not make this smaller than the quadratic response for fixed `C₁`.

## Connection and residual

[PP §12 steps 1–3](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1774-L1798)
give `Γ=LC(S)+K` and torsion `Θ^λ_ab=∇^λ A_ab`. For a regular
flat-rest expansion `Γ=εG+…`, `LC(S)=O(ε²)` and
`2G^λ_[ab]=∂^λ F_ab`: the connection inside `∇A` corrects torsion
only at the next order. **LC first multiplies stress at cubic order**
because the zeroth stress is zero. Applying the [v6.1 divergence slots](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L4520-L4533)
to raised stress, not unsubtracted `U`, gives

```text
ε:    ∂_a F^ab = 0
ε²:   ∂_a B^ab + J^ab ∂_a D + ∂^b H + g_l F^lb + ¼ ∂^b I = 0
      g_l = G^a_al
```

All four first-order components are required. The last term follows
from `G^b_al F^al = ½(∂^b F_al)F^al`; `dF=0` kills the fully
alternating derivative, not every gradient. Under [PP’s conditional
`K^λ_(ab)=0`](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1775-L1779),
`g_l=½∂^a F_al=0`. Likewise if assuming metric compatibility with `S`,
`G^a_la=0` by compatibility at first order, so `g_l=∂^a F_al=0`.
Without either reduction only `g_l F^lb` remains to specify from the
connection. [Confined-core decay](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1812-L1817)
is a separate limit.

**Source check.** The [v6.1 flat bridge](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L4559-L4566)
assumes symmetric connection = LC, zero first metric gradients and zero
torsion. Its [Clebsch torsion definition](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L4603-L4623)
uses a [coordinate derivative](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L1167-L1176)
of the wedge, matching the [spatial identification](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1802-L1807)
for spatial derivative and spatial pair. It does not itself supply
the time-raising sign or the slip gradient in the full PP reading.
See also [momentum premises](FRONT-MOMENTUM.md) and [induction signs](TENSOR-INDUCTION.md).

## Next executable check (symbolic)

Differentiate the second row by `∂_b`; commuting partials annihilate
skew `B` exactly. Require

```text
(∂₀²+Δ)D + (−∂₀²+Δ)(H+I/4) + ∂_b(g_l F^lb) = 0.
```

Substitute `F=f(s) ds∧dy`, `s=x⁰−x`, and a candidate `D=D(s)`
in the zero-trace branch. Verify closure, divergence and `I=0`, then
expect **`2D″(s)=0`**, even with the displayed extension. A nonzero
localized co-travelling depletion fails this ansatz regardless of `B`.
This tests a proposed tensor family, not general wave existence or a
unique update.
