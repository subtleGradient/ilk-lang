# Do the two equal-row candidates fit the pressure budget?

**Source argument.** Binyamin [separates translation, slip and rotation](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L100-L126).
After ambient depletion, [translation spends bulk capacity; slip and
rotational speed spend shear capacity](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L130-L157).
The remaining fraction `q = α_s²` sets the [reciprocal symmetric rest
diagonals](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L158-L184).
The [skew entries](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L187-L209)
encode slip and a rotational **derivative**, not both speeds. In the
[shear-free Minkowski example](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L421-L435)
translation alone exhausts the deficit, giving `q = γ⁻²` and a signed
mixed symmetric entry. Applying that special equality to a mixed sample
would silently impose its load partition.

**Result.** The second candidate at `n=10` cannot pay even for its slip.
At `n=20,30` both candidates pass this necessary test. None of the pairs
establishes two admissible evolutions. Only the [two future samples per
case](../shatter/amt_step_check.py#L25-L33) enter the calculation below;
neither the [matching residuals](../report/cm-front3/STEP.md#L9-L13) nor
independent velocity or pressure data enter the bound.

## Derive the frame, then charge the slip

For lower `U`, let `S,A` be its symmetric and skew parts, `η=diag(−1,1,1,1)`.
By [§3's projector](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L164-L177),
`S = η/q + d u_flat u_flatᵀ`, where `d=1/q−q`, `u_flat=ηu` and
`uᵀηu=−1`. Thus `ηS` has eigenvalue `q` on `u` and `1/q` on its spatial
complement. For `0<q<1` this selects one future unit timelike vector.
At `q=1` it does not. Using the [stored tensor coordinates](../shatter/amt_sample.py#L22-L51),
`p_i=S^0i`, solve `p=kβ`, `k=d/(1−|β|²)`:

```text
k = d/2 + sqrt((d/2)² + |p|²),   β = p/k,   u = (1,β)/sqrt(1−|β|²).
```

The covector `E_ν = u^μ A_μν` has rest entries `(0,A′₀ᵢ)`, so
`E² = EᵀηE = α² |v_perp|²/c²`. In general the common-frame first row
alone does not give this norm. The [pressure partition](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L149-L156)
now gives a **signed margin**, in units of the bulk capacity:

```text
R = 1 − q − E²/α³
  = (v₀² + |dh|²)/c² + |λΩ dβΩ|²/(α c²) ≥ 0.
```

Equivalently each signed rest component lies between `±sqrt(α³(1−q))`,
with the bound on the whole norm. This agrees with the [diagonal lock](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L213-L218).
Its radius form needs the [orthogonal-gradient relation](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L122-L125)
where defined. The inequality needs no radius and no division by a vanishing
gradient. Lean v6.1 [`diagonal_offdiagonal_lock_and_alpha_asymmetry`](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L911-L930)
takes positive `α` and the full scalar partition `h_alpha_s` as hypotheses;
it does not recover that partition from a matrix.

## Apply to the finite pair

Write `Q=1−2⁻ⁿ`. The first sample has `p=A=0` and its own stored `q₁<Q`.
Hence `β₁=0`, `R₁=1−q₁`. The second has `q₂=Q`, `p_x=A₀₁=a>0`,
all other mixed and skew coordinates zero. Its eigenframe boost is along
x: `E=γ(−β_x a,a,0,0)`, so `E²=a²` exactly; the rest spatial skew
vanishes. The signed slip is `v′_perp,x/c=−a/α`. The ideal fixture gives
`β_x=1/8`, `a=8(1/Q−Q)/63`, so `R₂=2⁻ⁿ−a²/α³`. The cost is quadratic
in the small deficit while the available budget is linear.

On tosh, [the checker](../shatter/amt_candidate_check.py) captured the
actual binary64 inputs, checked the eigenvector and contraction, and used
rational arithmetic for the sign of `R`. Rounded values at [CM's
`1/α≈137.036`](../../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L155-L161):

| n | First R | Second R | Second R − \|β\|² (conditional) |
|---:|---:|---:|---:|
| 10 | +1.008e−3 | −1.575e−1 | −1.731e−1 |
| 20 | +9.839e−7 | +8.027e−7 | −1.5624e−2 |
| 30 | +9.609e−10 | +9.312e−10 | −1.5625e−2 |

[PP's `1/α≈137`](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L218)
gave the same signs. Reproduce from the repository root:

```sh
tools/ilk-remote --no-merge --lane cm-candidate tosh -- nice -n 10 ilk-python proto/amtflow/shatter/amt_candidate_check.py
```

**What passes?** With zero rest spatial skew, `R≥0` suffices for existence
of a *scalar* partition if ambient depletion is free: zero rotation and
translation leave `v₀²/c²=R` in the [ambient identity](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L139-L147).
This is an existence argument, not an inferred background. It does not
establish a common ambient history or spatially consistent potentials.
If both futures had **only** ambient and slip costs at the same ambient
load, they would require equal `R`, contrary to the table.

**What remains open?** If `|dh|/c=|β|` in the sampling frame, the stronger
necessary bound is `R−|β|²≥0`; every second sample fails. [§5](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L425-L435)
does not establish this identification for nonzero slip. In its actual
`α_g=1`, shear-free example even the first samples fail `q=1−|β|²`
since `β₁=0` but `q₁<1`; the second samples have slip. Thus that example
cannot select a future here. A pointwise budget cannot settle [differential
compatibility](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L371-L380)
or whether either future satisfies the full stencil equations.
