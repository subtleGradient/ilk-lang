# Can unforced symmetric stress leave a flat sample?

[Tensor guide](wiki/tensor.md) · [Weak patch](TENSOR-WEAK-PATCH.md) · [Exact patch](TENSOR-COMPRESSION-PATCH.md)

Binyamin [charges the loads against the available pressure](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L145-L156) and [uses a continuous unit timelike frame to project the remaining compliance onto time and reciprocal spatial packing](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L164-L177). The [linear stress measures deviation from Minkowski](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L226-L235). He [balances its first-index divergence covariantly, takes a weak flat reduction and illustrates the boosted momentum in a shear-free Minkowski baseline](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L421-L449). The boost-speed identification in that example is unnecessary here. A different possible misreading is to use the [matrix inverse in the Christoffel formula](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1774-L1788) for the raised strain. We use [background raising](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L666-L677) for stress, including in the Levi-Civita test.

**Our result.** With a continuous rest axis and `C¹` tensor, one exactly unloaded event forces the entire connected open patch to be unloaded under either exact balance below. **Smooth tensor entries alone do not suffice.** An unbounded boost can hide in a vanishing stress. The example below separates these hypotheses.

## Given and derived

Given common Cartesian spacetime samples of `U` (`x⁰=ct`) and their neighbors, derive `S`, `A`, reserve `q=α_s²`, the rest line where identifiable, and the stress and derivatives. Compare only mathematical controls. No independent frame, pressure or motion history is supplied. An open-patch equation is a hypothesis on the field between samples; a finite stencil cannot certify it.

Take `A=0` throughout, constant `Pc>0`, `0<q≤1`, `η=diag(−1,1,1,1)` and the linear constitutive branch. Require **all four** unforced rows `J^ν=0` exactly, with

```text
Π = T↑↑/Pc = S↑↑−η⁻¹,     ↑↑ means raising both lower indices with η⁻¹,
J^ν = ∂μΠ^{μν} + Γ^μ_{μλ} Π^{λν} + Γ^ν_{μλ} Π^{μλ}.
```

Use either `Γ=0` (test the partial reduction as an equality) or Levi-Civita (LC) of lower `S`. In the latter case [the skew gradient vanishes on the patch](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1795-L1798) and we take [zero symmetric contortion](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1774-L1784). Both contractions act on the **whole deviation**; generally `∇ᴸᶜη≠0`.

## Factorization and a path bound

Write `s=1−q`, `r=1/q`, `D=r−q=s(1+r)`, `η(u,u)=−1`. The projector gives

```text
S↑↑ = r η⁻¹ + D u⊗u,
Π = s B,    B = r η⁻¹ + (1+r) u⊗u,    B⁻¹ = q η + (1+q) u♭⊗u♭.
```

Here `u♭=ηu`. In a constant Lorentz basis at the event `B=diag(1,r,r,r)`, so it is positive definite by congruence and invertible even at `q=1` for any finite frame. This is an ordinary matrix statement, not a change of spacetime signature. The mixed tensor `η⁻¹S` has eigenvalues `q,r,r,r`; equivalently `q=(−det S)^(−1/2)` in these coordinates. Thus `q` is `C¹` if `S` is. For `q<1` recover `u⊗u=(S↑↑−rη⁻¹)/D`. At `q=1`, `S=η` for every finite `u`: the rest line disappears and no derivative of that line is measured by the first variation there. `q=0` is outside the chart.

First suppose the projector has a `C¹` extension. Put `b^ν=∂μB^{μν}+Γ^μ_{μλ}B^{λν}+Γ^ν_{μλ}B^{μλ}`. The product rule gives, without dividing by `s`,

```text
0 = B ds + s b,                 ds = −s B⁻¹ b,
|ds| ≤ K |s|,                   K = |B⁻¹ b|.
```

Use Euclidean component norms in the fixed chart. On compact subpatches `K` is bounded: `q` stays positive, the frame projector and its first derivatives are bounded, and LC uses only `S⁻¹,∂S`. This is an estimate along a candidate solution, not a prescription for its derivatives. Along a piecewise `C¹` path `z` from `p` to `x`, Grönwall in both directions gives

```text
s(p) exp(−∫ K(z)|z′|) ≤ s(x) ≤ s(p) exp(∫ K(z)|z′|).
```

In fact the bound works up to a first zero from the loaded side whenever the path integral stays finite. The path can run in any spacetime direction because all four rows were used. A flat point propagates flatness throughout a connected open patch. No pressure floor, curl constraint, speed tie or envelope equation enters.

## Continuity of the frame suffices

The [projector passage](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L164-L172) says continuous; it need not supply a bounded frame derivative at a flat point. Here is a separate proof for `C¹` stress when the loaded rest line has a common finite limit at each flat point approached by loaded points. No choice inside an unloaded region matters.

Center a fixed inertial chart at such a point, at rest with the limiting line. Then `B→I` from the loaded side. Write `f=tr_E Π≥0` (ordinary coordinate trace) and `F(R)=∫_{|x|<R} f d⁴x` on Euclidean coordinate balls. For all sufficiently small radii and all unit normals `n`, `nᵀΠn ≥ a f` with any fixed `1/5<a<1/4`, since the loaded ratio tends uniformly to `1/4` and both sides vanish at flat points. Also `|∂μΠ^{μ·}|≤C f` by balance: the connection is locally bounded and the positive semidefinite matrix norm is bounded by its trace. For partial balance take `C=0`.

Apply the ordinary divergence theorem to `Π^{μν}x_ν` with the Euclidean test covector `x_ν=δ_{νλ}x^λ`:

```text
a R F′(R) ≤ R ∫_{|x|=R} nᵀΠn dσ
           = F(R) + ∫_{|x|<R} x·div_partial Π d⁴x ≤ (1+C R) F(R).
```

Hence `R^(−1/a) exp(−CR/a) F(R)` is nonincreasing with radius. As `Π(0)=0` and `Π` is `C¹`, `F(R)=O(R⁵)`; the weighted quantity starts at zero since `1/a<5`. It is nonnegative, so vanishes. Every flat point has a flat neighborhood. The flat set is also relatively closed, proving the claim. In particular, the special tie `q=γ⁻²` would force the boost to rest as `q→1`, even without control of its derivatives.

## Why smooth entries alone are different

An algebraic and differential control **outside the continuous-frame premise**: use a cylindrical annulus around `R=1`, `R=√(x²+y²)` in dimensionless coordinates, with `eφ=(−y,x,0)/R`. On `R≤1` take `S=η`. On `R>1` specify a test tensor by the factorization above with

```text
s = exp(−1/(R−1)),      q=1−s,      u=(√(1+w²), w eφ),
w² = R N s′/(D M),      w>0,        s′=ds/dR,
partial: N=r²,                       M=1,
LC:      N=r²+r(r−1)/2−qs/2,         M=1−qs.
```

These are two different stress controls. To check them, `u·∂s=0`, `∂μu^μ=0`, and the spatial part of `(u·∂)u` is `−w² e_R/R` with zero time part. Partial divergence is purely radial, `r²s′−D w²/R`. For LC, `Γ^μ_{μλ}=r ∂λs` adds `r(r−1)s′` radially. For the other contraction use a **constant** boost to rest at the event, leaving the radial direction fixed. With `k_m=∂*_m s`, `V_mi=∂*_m u*ⁱ`, the lower derivatives in that basis are

```text
∂*_m S*₀₀=k_m,   ∂*_m S*ᵢⱼ=r² k_m δᵢⱼ,   ∂*_m S*₀ᵢ=−D V_mi.
```

Here `k₀=Σᵢ V_ii=0`, `k_space=s′ e_R`, `V_0i=−(w²/R)(e_R)ᵢ`. Contracting Christoffels against `Π*=diag(s,r−1,r−1,r−1)` gives zero time part and radial part `qsD w²/R−q[s+(r−1)r²]s′/2`. Thus in each case `J` has just the radial component `N s′−D M w²/R=0`. The boost back leaves it radial.

As `R↓1`, `w²=R N/[(1+r)M(R−1)²]` diverges, but every term of `Π` extends by zero with all derivatives: `s` beats every power of `R−1`, and `(R−1)w` extends smoothly to a positive one-sided limit. Hence the stress and lower tensor are smooth, LC is regular, and balance holds also on the interface. The recovered frame has **no** continuous finite extension. On the loaded side `K=|ds|/s=1/(R−1)²`, so the radial Grönwall integral diverges. Restrict either example to `R>1` and it also exhibits a nonconstant loaded patch with smooth frame.

## Comparison and limits

- The [exact first-jet example](TENSOR-COMPRESSION-PATCH.md#what-does-the-envelope-add) allows compression at nonzero load. The [exact patch rigidity proof](TENSOR-COMPRESSION-PATCH.md#from-pointwise-constraints-to-rigidity) adds a common gradient velocity and [envelope continuity](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L466-L478) to get constancy even away from rest. Here stress alone excludes **crossing zero** under the frame premise. It does not force constancy on a loaded patch or determine a hidden velocity on a flat one.
- The [weak patch](TENSOR-WEAK-PATCH.md#scope-relative-to-the-exact-patch) tests leading compression on two clocks. Its [cubic acoustic example](TENSOR-WEAK-PATCH.md#checkable-compressive-patch-through-cubic-order) has positive leading squared speed and fails the next order. A family tending to zero load is different from a member with an exact zero; truncated balance cannot supply the homogeneous inequality above.
- Flat means `U=η` at an event, not zero curvature, a comoving sample with depleted reserve, or zero skew only on a slice. The result does not cover forcing, exchange with skew, a jump or singular front, the [hyperelastic extension](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L235-L246), or a boundary outside the open patch without additional control. It is a consistency test, not a launch law or physical observation.
