# Does one cold slice suffice? Independent cone check

**Source reading.** Binyamin uses a [unit timelike direction and its
spatial projector](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L164-L184)
to put the remaining reserve `q=α_s²` and its reciprocal on the rest
diagonals. The [rotational charge carries a squared length ratio](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L213-L218):
at the [vortex centerline](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1267-L1271)
the rotational speed can vanish while the curl survives. So `q=1` alone
does **not** mean cold. On the [linear branch](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L225-L235)
he subtracts the flat baseline and [balances the first-index divergence
of the total raised stress](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L421-L425).
Identifying skew strain with plastic distortion makes its [covariant
gradient the torsion](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1774-L1798).
The [lower cyclic equation in defect-free weak vacuum](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1848-L1859)
relates the change of rotation to spatial slip derivatives; it does not
zero that whole gradient. See the [tensor guide](wiki/tensor.md).

**Our conditional answer: yes.** Given a `C¹` history of `U` up to an
open initial patch `U=η`, derive the flux below from the samples and
their first derivatives. On the specified simultaneous hypotheses the
history must stay cold locally above that patch. The comparison here is
mathematical only. Neither an independent evolution rule nor a physical
signal speed follows.

## Check of the correction

Work on a small compact cylinder about an interior base point, in one
Cartesian chart `t=x⁰` (length units), `η=diag(−1,1,1,1)`. Split `U=S+A`
by transpose. Use the projector form, `0<q=1/√(−det S)≤1`, `ρ=1/q`,
`d=1−q`. Extend the [background raising convention](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L669-L673)
to the linear stress with constant stiffness divided out:

```text
M = η⁻¹(S−η)η⁻¹,      Π^ab = M^ab + A^ab,      E = d + Σ_{a<b} A_ab².
```

Assume bounded rest boosts and bounded `Γ` with either [affine completion
and either derivative lift](TENSOR-AFFINE-DOMAIN.md#choose-a-lift-and-a-completion-separately).
Shrink near `U=η` so `q≥1/2`. Rest `M=diag(d,d/q,d/q,d/q)` and congruence
give `μ d Id ≤ M ≤ Λ d Id` in Euclidean forms with uniform `μ>0`.
All first partials of `S,A,ρ` are bounded; no derivative of a rest frame
is taken. In the [torsion calculation's notation](TENSOR-COLD-TORSION.md#exact-terms-and-signs)
let

```text
T^b_al = H^br ∇_r A_al,       H = η⁻¹ or S⁻¹,      τ_l = T^a_al,
j^b = ∂_a A^ab,              V_l^b = η_lh A^hb,    I = A_al A^al,
Q^ab = A^al η^br A_rl,       Z_arl = ∂_a A_rl + ∂_r A_la + ∂_l A_ar.
```

Use [v6.1 `covariant_metric_divergence`](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L4520-L4533)
on `Π`, imposing zero **covariant** divergence. For `K=Γ−LC(S)`,
`K^a_al=k τ_l`: half torsion gives `k=1/2`, metric compatibility gives
`k=1` since `K^a_la=0`. Removing the Levi-Civita trace with `ρ` leaves

```text
R^b = ρ⁻¹ ∂_a(ρ Π^ab)
    = −Γ^b_al M^al − k τ_l Π^lb − ½ T^b_al A^al
    = −k j^l V_l^b − ¼ ∂^b I + O(E).
```

Indeed `H−η⁻¹=O(d)` and both connection slots in `∇A−∂A` cost `O(|A|)`.
Thus `τ_l−j_l=O(d+|A|)` and the error in replacing `T` by the raised
partial has the same bound. In the last line each such error multiplies
`A`. Crucially, `R=O(d+|A|)` by the **exact** line, so the product rule
gives `j^l+∂_a M^al=O(d+|A|)`. Consequently

```text
ρ⁻¹ ∂_a(ρ M^al V_l^b) = −j^l V_l^b + O(E),
∂_a Q^ab = −j^l V_l^b + ¼ ∂^b I + ½ η^br A^al Z_arl.
```

For the second identity the first and third terms of the contracted
cyclic sum coincide; the middle one is `−∂_r I/2`. Hence choosing `θ=2`
in the [corrected flux](TENSOR-COLD-TORSION.md#a-corrected-flux-at-finite-amplitude)
gives

```text
P^ab = Π^ab − η^ab I/4 + 2 Q^ab − (k+2) M^al V_l^b,
F^b := ∂_a(ρ P^ab) = ρ [η^br A^al Z_arl + O(E)].
```

Differentiating `ρ` on the quadratic corrections costs `O(E)`. Assume
`|A^al Z_arl|≤C E` (contracted vector norm), including `Z=0`, throughout
the cylinder. Then `|F|≤L ρ E`. This uses neither separate skew
conservation nor `|A|²=O(d)`.

## Which normals work?

Put `B=sym P`, `W=2Q−η⁻¹ I/4`. In the **chart**, let `e_i=A_0i`,
`b=(A_23,A_31,A_12)`. The [mixed-index sign](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L701)
gives `Q⁰⁰=|e|²`, `I=2(|b|²−|e|²)` and
`W⁰⁰=(3|e|²+|b|²)/2`. Shrink once so `(k+2)‖MV‖≤μ d/2` by smallness
of `A`. Thus `P⁰⁰≥min(μ,1) E/2` and `‖B‖_F≤C_B E`; the latter uses
`sym A=0`. The full `P` need not be `O(E)`.

In fact for `n=(1,p)`, `|p|≤v<1`, boost the **test covector** to
`(√(1−|p|²),0)`. If `D_v` bounds the inverse boost on two-forms in
the six-component norm (finite by compactness), then

```text
W(n,n) ≥ (1−v²) |A|²/(2 D_v²),
B(n,n) ≥ λ_v E,       λ_v = min(μ/2, (1−v²)/(2 D_v²)).
```

This is pointwise algebra; the boost does not differentiate the samples.
Full Euclidean positivity would be false: at `d=0` with only `A_12=f`
and its skew mate, `P³³=−f²/2`. A radial ball argument cannot simply
replace `d` by `E`.

## Compact test up to the base

Take the cylinder `[0,R]×B̄_R(0)` inside the bounds above, with cold base.
Fix `0<v<1`, `0<ε<R`, and set

```text
h(x) = v √(|x|²+ε²),    T = v R,    s = T−t−h(x),
φ = (s_+)^m,            n = (1,∇h),  m an integer ≥ 3.
```

Here `|∇h|≤v` and `‖D²h‖_F≤H₀=√3 v/ε`, extending the spatial Hessian
by a zero time row and column. The test is `C²`, supported away from the
sides and top, compact **relative to the closed half-space**. It need
not vanish on the base. Integrate the ordinary divergence of
`ρ P^ab ∂_b φ` over the cylinder, using the outward base conormal `−dt`:

```text
∫ [ρ B : D²φ + F·∂φ] dt dx = −∫_{t=0} ρ P^0b ∂_b φ dx = 0.
```

The full base row vanishes because `U=η` there. The ordinary Hessian
kills every skew term, including the skew part of `MV`. No covariant
Hessian or second derivative of `U` enters. On `s>0`,
`∂φ=−m s^(m−1)n` and `D²φ=m(m−1)s^(m−2) nnᵀ−m s^(m−1) D²h`;
both derivatives vanish on `s≤0`. The integrand is therefore at least

```text
m s^(m−2) ρ E [(m−1)λ_v − T(C_B H₀ + L √(1+v²))]      on s>0.
```

Choose `m` **after** `v,ε` so the bracket is strictly positive. The
identity and continuity force `E=0`, hence `U=η`, throughout `s>0`.
Every point `t≥0`, `t+|x|<R` lies in such a region: first take `v<1`
close enough to one, then `ε` small enough. This is a union of exact
zeros, not a uniform bound as the rounding disappears or the tilt
becomes null. The radius depends on the history and the local bounds.

## Attempt to break continuation

The [noncyclic turn-on](TENSOR-COLD-TORSION.md#exact-control-without-cyclic-closure)
still fails the enlarged hypothesis: `E∼3f²/2`, but the contracted
defect has time entry of magnitude `2|ff′|` with `f′/f` unbounded.

A sharper control for the **stated subsystem** is `S=η`,
`ξ=t+x¹−R`, `ℓ=dξ`, `w=dx²`, `N=ℓ∧w`, `A=f(ξ)N`, with `f` smooth,
small, zero for `ξ≤0` and positive just beyond. Here `Z=j=I=0` since
`ℓ` is null and orthogonal to `w`. For either lift `T^b_al=f′ ℓ^b N_al`:
half torsion annihilates the covariant-slot corrections by `ℓ^p N_pl=0`;
the metric completion `K^p_ra=f′ ℓ_r N^p_a` gives cancellation between
the two slots by skew symmetry. Both have `τ=0` and `T^b_al A^al=0`,
so total conservation holds. The base ball is cold but the history turns
on across its incoming null plane, where `P(ℓ,ℓ)=0`. This rules out
continuation across arbitrary null patches or from a lone cold point.
The example does **not** impose the full rest load partition: nonzero
null skew has nonzero slip in every timelike frame at `d=0`. It checks
the scope of the estimate, not the physical realizability of that front.
