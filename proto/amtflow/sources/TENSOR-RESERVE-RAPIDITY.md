# How much slip remains within a rapidity bound?

**Premise.** Binyamin’s [unit timelike continuum velocity](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L164-L177)
selects the rest frame where vorticity is spatial and `A₀ᵢ = −α v_perp,i/c`.
The [pressure partition](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L145-L156)
charges slip separately from translation and rotation. Its shear ceiling
is not a bound on the rapidity between observers. We **supply** `0 ≤ H < ∞`
and minimize the slip charge for one lower skew sample over future unit
time axes `u` with `arcosh(−t·u) ≤ H` relative to the recording axis `t`.

## Sharp conditional minimum

In the recording orthonormal frame let `e = (A₀₁,A₀₂,A₀₃)`, `b = (A₂₃,A₃₁,A₁₂)`,
`T = |e|²+|b|²`, `K = |e×b|`. By the [signed contraction](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L701)
`I = |b|²−|e|²` is invariant. So is `R = √(T²−4K²)` since
`R² = I²+4(e·b)² = I²+4 det A`. For fixed `α > 0` our result is

```text
h* = 0                      if K = 0
     ½ atanh(2K/T)          if K > 0 and R > 0
     ∞                      if K > 0 and R = 0
h  = min(H,h*)
L_H = min |e′|²/α³ = [T cosh(2h) − 2K sinh(2h) − I]/(2α³).
```

For `K > 0` take `n = (e×b)/K` and `u = t cosh h − n sinh h`.
The [lower-index boost](TENSOR-RESERVE.md#attainment-and-sign-check)
gives `e′ = e cosh h + (n×b) sinh h`, hence the displayed value.
For example `A₀₁ = a, A₃₁ = d` positive with other independent entries
zero give `A′₀₁ = a cosh h − d sinh h`, checking the direction.

**Why no oblique boost wins.** Follow any fixed boost direction `m`
along `t cosh r + m sinh r`. In its moving axes an additional `dr`
changes the mixed triple by `−m×b(r) dr` to first order, since
`mʲ Aⱼᵢ = −(m×b)ᵢ`. Thus `T(r) = 2|e(r)|²+I` satisfies

```text
|dT/dr| = 4 |m·(e(r)×b(r))| ≤ 2 √(T(r)²−R²).
```

For `R > 0`, `arcosh(T(r)/R)` falls at most two units per unit rapidity
until it first reaches zero. It starts at `2h*` and cannot be negative.
Thus `T(r) ≥ R cosh(2 max(h*−H,0))` throughout the ball, exactly the
value of `T′` at the proposed axis. This includes parallel triples
(`h*=0`). Zero `A` costs zero everywhere. For nonzero null `A`, `R=0`
and `T(r)>0`; integrating the logarithmic bound gives `T(r) ≥ T exp(−2H)`.
The same direction attains it: `L_H = |e|² exp(−2H)/α³ > 0`.
At `H=0` the recording charge returns; as `H→∞` the
[unrestricted infimum](TENSOR-RESERVE.md) returns.

## Regular small drift

If the actual frame lies in the ball, the [load partition](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L145-L156)
requires `q = P_static/P_c ≤ α_g² − L_H`. Suppose `e = ε e₁ + O(ε²)`,
`b = ε b₁ + O(ε²)` and `H = O(ε)` about a comoving, skew-free baseline.
The derivative bound gives `T exp(−2H) ≤ T(r) ≤ T exp(2H)`, hence
uniformly `| |e′|² − |e|² | ≤ T(exp(2H)−1)/2 = O(ε³)`. Therefore

```text
L_H = ε² |e₁|²/α³ + O(ε³).
```

This strengthens the unrestricted quadratic lower bound exactly when
`e₁×b₁ ≠ 0`, including nonzero null leading data. It adds nothing at
quadratic order to a [known regular rest-frame calculation](TENSOR-WAVE-LOAD.md#what-the-samples-determine).
A fixed positive cap need not preserve that coefficient (see the null case).
The minimizing axis supplies neither the [actual symmetric frame](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L164-L172)
nor the other loads, so the ceiling does not determine `q`.
