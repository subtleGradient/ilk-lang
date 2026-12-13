# What can hide in the lower time column?

**Source argument.** Binyamin uses the [weak-field double dual](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L371-L380)
to measure how strain accommodates defects. He differentiates the complete
lower tensor twice, retaining the skew part before any large-volume average.
He distinguishes [compatible unbroken strain from incompatibility at yield](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L516-L518):
as load exhausts the reserve, the reciprocal spatial diagonals diverge and
the continuous description gives way to a defect. A stencil discrepancy
alone does not establish that transition.

**Our question.** Given only a difference `ΔUᵢ₀ = wᵢ` in common coordinates,
all other lower entries unchanged, derive the difference `Y` of the two
linearized incompatibilities. In particular `ΔU₀ᵢ = 0`: symmetrizing would
change the question. Compare the resulting kernel with the fixed-face
probe only after contraction. Equal residuals need not be zero residuals.

## Continuum contraction

Use `x⁰=ct`, `η=diag(−1,1,1,1)`, `ε⁰¹²³=+1` and spatial indices
`a,b,i,j,k,r`. The baseline cancels. In [the printed contraction](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L374-L377)
the second epsilon already contains `δ=0`, so `ν,β,σ` are spatial and
`ρ=σ=r` has positive metric weight. For spatial `μ=a` the first derivative
index must then be `α=0`. With `M_ab = ∂ₐ∂₀ w_b` (derivative index first),

```text
4 Y^{ab} = ε^{a0ir} ε^{bj0r} ∂₀∂ⱼ wᵢ
         = (δ_aj δ_ib − δ_ab δ_ij) ∂₀∂ⱼ wᵢ
         = M_ab − δ_ab tr M.
```

There is no second copy with `β=0`. For example `w₂=x⁰x¹` gives
`Y^{12}=+1/4`, not `Y^{21}`. With `μ=0` instead, both derivatives are spatial:

```text
4 Y^{0b} = ε^{0jir} ε^{bk0r} ∂ⱼ∂ₖ wᵢ = ∂_b div w − ∇² w_b,
  Y^{μ0} = 0.
```

Writing `Z` for the spatial block of `Y`, `4 tr Z = −2 tr M`, hence
**`M = 4 Z − 2 I tr Z`**. All nine spatial outputs vanish iff every
mixed derivative vanishes. A single diagonal output can miss a derivative:
`M₁₁` drops out of `Y^{11}` but enters both other diagonal outputs.

On a connected spatial domain times an interval, for smooth differences
this means `∂₀w` is spatially constant, or `w(x⁰,x)=f(x)+g(x⁰)`.
Vanishing of **all sixteen** outputs additionally requires `curl curl f=0`.
It does not set `f` to zero (a static gradient suffices). Agreement at a
fixed spatial point for the entire interval makes `g` constant; agreement
also on one whole time slice then forces `w=0`. One evaluation time alone
cannot give that history statement.

## The discrete difference with fixed faces

Compare histories identical on past and present slices, with future
difference `W` only in the lower `i0` slots and zero on the outer faces.
For the [centered stencil](../shatter/amt_inc.py#L39-L53), the spatial-only
term `Y^{0b}` samples the unchanged present, and no pure time term survives.
Let `h₀=c Δt`. At every interior node `m` the same trace inversion applies to

```text
M_ab(m) = [W_b(m+e_a) − W_b(m−e_a)] / (4 h₀ h_a).
```

Thus zero response equates nodes **two steps apart** on every coordinate
line. Number the nodes `0,…,N_a−1` in each direction. Even indices connect
to face 0; odd indices connect to the far face if `N_a` is even. Any one
even node count therefore kills every component. If all counts are odd,
only triples of odd indices can survive. They are connected to each other
by two-step moves, and a common arbitrary three-vector there, zero elsewhere,
satisfies every equation. The exact nullity is **3 for all-odd counts, 0
otherwise** (at least three nodes per axis).

At a midpoint on an `a`-edge, suppose all derivatives are reconstructed
at that same event, with the along-edge mixed derivative given by

```text
M_ab(m+e_a/2) = [W_b(m+e_a) − W_b(m)] / (2 h₀ h_a).
```

For this restricted history, zero spatial output there forces this entire
row to vanish by the same inverse, whatever the transverse rows. Thus
each tested edge equates its endpoints. If every free node has a path of
tested edges to a fixed face, **nullity is zero for either parity**.
Even one family of complete face-to-face lines suffices. Without such
paths this argument only forces constancy on each connected component;
other derivative estimates might constrain it further. Do not combine
rows from different midpoints into one trace. For unrestricted histories,
other strain slots can contribute to `Z` and cancel a mixed term.

## Comparison with the recorded probe

[STEP, grid parity](../report/cm-front3/STEP.md#compatibility-and-grid-parity)
reports 3 of `3·3³=81` free directions on 5³ and 0 of `3·4³=192` on 6³,
as predicted. This is the [simultaneous sign reversal](../shatter/amt_mixed_check.py#L45-L66),
not the [earlier pair with a changed spatial block](../shatter/amt_mixed_check.py#L69-L86).
For `p_i=S^0i=A₀ᵢ`, the [lower entries](../shatter/amt_sample.py#L54-L74)
are `U₀ᵢ=0`, `Uᵢ₀=−2p_i`; reversing both signs changes the latter by
`4p_i`. The predicted peak adjacent derivative is `4|p_i|/(2h₀h_i)`,
consistent with the recorded `9.6881e−7` at `h₀=1/2`, `h_i=1`. That
number is a derivative, not the contracted residual. The comparison uses
the recorded results only; no edge implementation or physical evolution
is assumed.
