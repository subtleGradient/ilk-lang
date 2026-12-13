# Independent check: a positive combined flux with unrestricted rotation

**Source reading.** Binyamin uses a [timelike axis and its spatial
projector](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L164-L184)
to put the remaining reserve `q=α_s²` and its reciprocal on the rest
diagonals. His [load relation](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L213-L218)
charges squared rest slip directly but multiplies squared rotation by a
length ratio squared. At a [vortex centerline](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1267-L1271)
the radius can vanish while curl persists. Inferring zero skew from
`q=1` would erase precisely that case.

On the [linear branch](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L225-L235)
he subtracts the flat baseline to form stress, then [conserves the whole
raised stress in its first slot](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L421-L425).
Identifying the grid with the medium makes the [covariant skew gradient
source torsion](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1774-L1798);
only a special contortion lets one add half the torsion to Levi-Civita.
The [lower cyclic equation](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1848-L1859)
enters his weak, defect-free transverse argument. Its contracted control
below is our additional hypothesis on a mixed history. See the
[tensor guide](wiki/tensor.md).

**Verdict.** The combination works. For rapidities at most `B`, any fixed
`0 < β ≤ δ exp(−2B)/4` suffices near flatness. A boosted rotation below
shows why the boost dependence matters. Given common-chart spacetime
tensor samples, derive the split, reserve, flux and derivative tests
from those samples and neighbors. The examples are algebraic checks;
observations stay outside the derivation.

## A bound without taking a limit

Use `η=diag(−1,1,1,1)`, `x⁰=ct`, `0<q≤1`, `d=1−q`, `ρ=√(−det S)=1/q`.
Extend [background raising](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L668-L673)
to the stress. In matrix products `M` is the twice-raised `S−η` and `A`
the twice-raised skew. Set

```text
a² = Σ_{i<j} A_ij²   (all six pairs in the common chart),    E = d + a²,
V = η A,       Q = A η Aᵀ,       I = A_ij A^ij   (all ordered pairs),
Pθ = M + A + (1−θ) η I/4 + θ Q − (k+θ) M V,
L = −η,        P = P₁ + β (P₁−P₀) L .
```

Here `k=1/2` or `1` as below. **Only the difference** is right-multiplied
by the constant chart matrix `L`. Thus the linear skew stays skew and
the scalar term becomes `+β I Id/4` in Euclidean matrix notation.

Assume a rest chart with `M_* = diag(d,d/q,d/q,d/q)` and
`|e|² ≤ (1−δ)d`, `0<δ≤1`, where `e_i=(A_*)_0i` uses lower rest entries.
The load relation gives this with `δ=1−α³` when applicable for fixed
`0<α<1`. Write `R` for the sum of squares of all six independent rest
entries. Require a boost of rapidity at most `B` also at `q=1, A≠0`
to a chart with `e=0`; a limiting chart suffices. This is an existence
condition, not recovery of a unique axis from `S=η`.

Put `K=exp(2B)`. Let `Λ` carry raised rest tensors to the common chart
by congruence. For a Euclidean unit covector `n` put `z=Λᵀn`,
`w=ΛᵀLn`. Then `1/K ≤ |z|² ≤ K`, `|w|² ≤ K` and `a² ≤ K R`:
the two largest singular values of a boost are `exp(B_actual),1`,
whose product bounds its action on two-forms. The [signed contraction](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L701)
gives `I/4 = R/2 − |e|² ≥ R/2 − d`.

Write `A_*ᵀ z = (s,y)` using the raised rest matrix. With `H=M+Q`,

```text
s² ≤ (1−δ)d |z|²,
h := nᵀH n = zᵀM_* z − s² + |y|² ≥ δ d |z|² + |y|²,
|A_*ᵀ z|² ≤ h/δ,                     |A_*ᵀ w|² ≤ R |w|² .
```

The last inequality follows by rotating the Euclidean basis so `w` is
along one axis: one row uses at most the six-pair sum. Since `Q` also
transforms by congruence, `|nᵀQ L n| ≤ √(h K R/δ)`. Young's inequality
now gives

```text
nᵀ(H + β Q L + β I Id/4)n
  ≥ h/2 − β d + (β/2)(1 − β K/δ) R
  ≥ δ d/(4K) + 3β R/8 .
```

For `q≥1/2`, `‖M‖≤2K d`, `‖V‖≤a` in Euclidean operator norm. The
omitted products `−(k+1) M V − β M V L` cost at most `6K d a`.
For example, `a ≤ δ/(48K²)` therefore gives

```text
β E/(4K) Id ≤ sym P ≤ 3K E Id .
```

The upper bound uses `‖Q‖≤a²`, `|I|/4≤a²/2`. No ratio `a²/d` occurs.
These thresholds specify a proof neighborhood, not modifications to a
sample.

## Compactness and a falsification test

Equivalently, along `U→η`, `E>0`, take limits of `d/E`, `A/√E`, the
bounded boosts and unit `n`. The products `M V/E` vanish. A zero of
the limiting `h/E` forces **`d/E→0`**, hence `e/√E→0`. The normalized
rotation survives (`lim R/E ≥ 1/K`), and the limiting `Q/E` is positive
semidefinite with `n` in its kernel. Thus the `Q L` contraction vanishes
there by symmetry, while `I/(4E) ≥ 1/(2K)` in the limit. Positivity
persists on a neighborhood of this compact zero set; on its complement
the leading form has a positive minimum and the correction is bounded.
This validates the small-constant argument without assuming `Q L` is
positive everywhere.

In fact take `d=0`, only rest `A_*^12=f≠0` and its skew mate, and boost
along axis 1 so `A^02=f sinh B`, `A^12=f cosh B`. With `s=sinh B`,
`c=cosh B`, `D=c²+s²`, the `01` block of `sym P/f²` is

```text
[ s² + βD/2      sc       ]
[    sc        c² − βD/2  ] ,      determinant = (βD/2)(1−βD/2).
```

At `βD≥2` strict positivity fails however small `f` is. Thus no single
positive `β` works for all rapidities with this multiplier. This tests
the matrix inequality, not existence of a vortex history.

## Full divergence and the ball

Use unforced conservation with constant `P_c`, `C¹` tensors with locally
bounded derivatives and bounded connection on the [regular affine
branch](TENSOR-AFFINE-DOMAIN.md). In the [v6.1 first-slot convention](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L4520-L4533)
the contortion trace is `k T^a_al` (`k=1/2` for half torsion, `1` for
metric compatibility, where the opposite trace vanishes). For either
derivative lift `η⁻¹` or `S⁻¹` the difference from `η⁻¹` is `O(d)`.
Write `Dρ X = ρ⁻¹∂_a(ρ X^ab)`, `j^b=∂_a A^ab`, `Z_arl` the cyclic
sum of `∂_a A_rl`. Require `A^al Z_arl=O(E)` locally.

Checking the [torsion signs](TENSOR-COLD-TORSION.md#exact-terms-and-signs)
with the [larger size estimate](TENSOR-COLD-SLICE.md#a-positive-time-component-without-a-rotational-length-bound):
the Levi-Civita trace enters `ρ`; connection products on `M` cost `O(d)`.
The torsion trace is `j_l+O(d+a)` and `T^b_al A^al/2 = ∂^b I/4 + O(E)`
by expanding both lower slots. Hence, with `(j V)^b=j^l V_l^b`,

```text
Dρ(M+A) = −k j V − ∂^b I/4 + O(E) = O(√E),
Dρ(M V) = −j V + O(E),
Dρ Q    = −j V + ∂^b I/4 + η^br A^al Z_arl/2 + O(E).
```

Indeed `Dρ M = −j + O(√E)` by the first row and bounded `∂ log ρ`;
`M ∂V=O(d)`. The third row follows by contracting the cyclic sum.
Consequently `Dρ Pθ = θ η^br A^al Z_arl/2 + O(E)` for `θ=0,1`.
Right multiplication commutes with this **partial density divergence**,
so `|Dρ P|≤C E`. A varying frame or pointwise choice of `β` inside the
derivative would require new terms. There is no estimate `P=O(E)` on
the skew part.

On a Euclidean spacetime ball centered at `p` let `m(r)=∫_{B_r} ρ E`.
Test with `x−p=r n` on its boundary. Both trace and radial contraction
discard skew, so with `c₀=β/(4K)`,

```text
c₀ r m′(r) ≤ r ∫_{∂B_r} ρ nᵀP n
            = ∫_{B_r} ρ [tr P + (x−p)·Dρ P] ≤ (12K + C r) m(r).
```

Integrating from any **positive** radius `r₀` bounds growth by
`(r/r₀)^(12K/c₀) exp(C(r−r₀)/c₀)`. Thus a ball of zero mass stays
zero on enlargement within the neighborhood, forcing `U=η` by
continuity. At a boundary point of an open flat patch continuity gives
a near-flat neighborhood; enlarge a ball from inside the patch across
that point. This propagates flatness throughout a connected unforced
domain where the hypotheses hold locally near flatness. A single zero
event, a sampled slice, or `q=1` alone is not the open-ball premise.
