# Can an unforced load border an unloaded region?

[PP §2](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L145-L156)
subtracts motion and shear costs from the available reserve. In
[§3](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L164-L177)
the remaining fraction `q` weights the rest time direction, and `1/q`
weights the three perpendicular directions. Subtracting the flat metric
in the [linear stress law](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L225-L235)
therefore makes **all four** symmetric rest stress deviations nonnegative.
In [§5](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L421-L425)
Binyamin conserves the full stress with a connection, using partial
divergence in a weak flat limit. Vanishing torsion by itself does not
remove the Levi-Civita terms. Nor does this argument require the
[separate skew equation](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1848-L1859)
used for the transverse wave.

**Our test.** Given full tensor samples in a common inertial chart,
derive the symmetric stress and test a weighted balance across space
and time. No measured loading, material velocities or later observations
set the result. We test two *exact* mathematical continuations of a
balance, not the accuracy of a weak approximation or physical formation.

**Result.** Within either continuation below, a connected unforced open
spacetime domain containing an open unloaded region has `q=1` throughout,
provided the local boost and inverse reserve stay bounded. This applies
even if skew divergence cancels symmetric divergence. A single rest
sample requires additional regularity. Neither statement determines
the skew history.

## Positive symmetric stress, with the mixed signs retained

Write `Π=T/P_c=H+A` with both indices [raised by η](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L668-L673),
`H=S−η⁻¹` symmetric, `A` skew, and `P_c` constant. Work in `x⁰=ct`
units with `0<q≤1`, `δ=1−q`. In the rest frame

```text
H_rest = δ diag(1,1/q,1/q,1/q),     H = Λ H_rest Λᵀ.
```

The last expression is a congruence, not a similarity. For any real
test covector `z`, `zᵀH z ≥ 0`. On each compact ball assume `q≥q₀>0`
and boost rapidity at loaded points bounded by `b`. A boost has extreme
singular values `exp(±b_actual)`, so as Euclidean quadratic forms

```text
e^(−2b) δ I ≤ H ≤ e^(2b) δ I / q₀.
```

No axis is chosen at `q=1`. The essential condition is a uniform lower
bound `nᵀH n ≥ κ tr H` over Euclidean unit covectors, for some `κ>0`;
`q₀ exp(−4b)/4` suffices. All lengths, balls and traces here define
coordinate **test functions**, not a new spacetime metric or signal cone.

## Which divergence?

Use the following common form, with `Z=ρΠ`, `B=ρH` and `ρ>0`:

```text
∂μ Z^μν = F^ν,       |F| ≤ C tr B     locally.
```

- Exact partial conservation: `ρ=1`, `F=0`.
- Exact Levi-Civita conservation: use the [inverse of lower S](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1774-L1788)
  in `Γ̃`, not the raised stress. For `S` continuously differentiable
  and nondegenerate, `ρ=√(−det S)=1/q`. The trace
  `Γ̃^μ_μλ=∂λ log ρ` absorbs the entire first connection term, including
  its action on skew stress. Then `F^ν=−Γ̃^ν_μλ B^μλ` because the lower
  connection slots are symmetric. Bounded coefficients and positivity
  of `B` give the bound (take the root sum of squared operator norms of
  the four coefficient matrices).

In particular the estimate does not require differentiating a frame
field through rest. For [full contortion](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1795-L1798)
the extra terms are `−K^μ_μλ Z^λν − K^ν_μλ Z^μλ`. Neither is discarded
here: the estimate would have to be established anew. An applied drive
or a residual of a truncated approximation also needs its own bound.

## A radial balance and a finite-shell prediction

Let `y=x−x_*`, `r=|y|`, `n=y/r`, `M(R)=∫_{r<R} tr B`. Test the
divergence with `y` inside the ball. The product rule gives

```text
R ∫_{r=R} nᵀB n = M(R) + ∫_{r<R} y·F .
```

Skew contributes neither to the trace nor to the normal quadratic
form. For locally integrable entries and distributional divergence the
same statement holds for almost every radius: approximate the indicator
by smooth radial cutoffs and use radial integration. `M` is absolutely
continuous. If an additional integrable residual `f` is added to `F`,

```text
κ R M′(R) ≤ (1+C R) M(R) + R ∫_{r<R} |f|.
```

Thus for `0<a<R` in the domain, let `D(R)=(R/a)^(1/κ) exp(C(R−a)/κ)`.
The measured shell growth must satisfy

```text
M(R)/D(R) ≤ M(a) + (1/κ) ∫_a^R [∫_{r<s} |f|] / D(s) ds .
```

This is a one-sided bound, not a prescription for a force. When `f=0`
and `M(a)=0`, all larger concentric balls compactly contained in the
domain have zero mass. Propagate along overlapping balls on a path:
the compact path has positive distance from the domain boundary, so
finitely many such enlargements suffice. Positivity gives `q=1` almost
everywhere, pointwise for continuous samples. This extends the earlier
[one-profile obstruction](TENSOR-FREE-MOVING.md#which-part-of-the-flux-can-skew-cancel)
without assuming periodicity, a wave equation or a fixed rest direction.

## When does one cold event suffice?

Suppose `δ(x_*)=0`, `δ=O(r^α)` for some `α>0`, and `B/δ` tends to a
single positive definite matrix `B₀` through loaded points. This last
condition holds on the [shear-free speed tie](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L425-L430)
as `|W|²=δ→0`. For an independent frame it is an additional condition.
Make a constant change `y'=L y`, `L=B₀^(−1/2)`, transforming
`Z'=L Z Lᵀ`, `F'=L F`. The divergence equation is preserved and the
local bound still has a finite constant. Now `B'/δ→I`, so on a small
enough ball choose `1/κ < 4+α`. In these coordinates `M(a)=O(a^(4+α))`.
With `f=0`, holding `R` fixed and sending `a→0` in the bound gives
`M(R)=0`. The open-region result then applies. This does not divide by
the load at the cold event or assume a Taylor series there.

## What the recording can test

For the partial case take `w=(1−r²/R²)⁴` inside the ball and zero outside.
Testing against `y w` gives a compact integral using entries alone:

```text
∫ [ w tr H − 8(1−r²/R²)³ yᵀH y / R² ] = −∫ w y·J,    J^ν=∂μΠ^μν.
```

Both integrals are over the ball. Keep the two positive contributions
and their signed difference. A vanishing moment does not establish all
four divergence equations. Discrete zeros do not establish an open zero
set. A drive supported on a boundary cannot be ignored in a ball that
crosses it. In particular a single recorded initial slice is not an
open spacetime region, and the argument does not license continuation
through yield, a singular boost, or the source's nonlinear stress branch.

The [recording test](../report/cm-front3/COLD-BALL.md) retains a
nonmonotone residual even for a constant boost. Compare the
[independent surface estimate](TENSOR-COLD-BALL-CHECK.md), the
[unbounded-boost example](TENSOR-COLD-STRESS.md#why-smooth-entries-alone-are-different)
and the [torsion terms](TENSOR-COLD-TORSION.md) before transferring
this test to another domain.
