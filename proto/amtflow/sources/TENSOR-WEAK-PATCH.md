# Can stress alone support leading compression in a smooth weak patch?

[Tensor guide](wiki/tensor.md) · [Exact patch test at `9644a82`](TENSOR-COMPRESSION-PATCH.md) · [Transport identification](TENSOR-TRANSPORT.md)

Binyamin's [longitudinal motion is a spatial gradient](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L100-L107), so zero curl does not by itself forbid compression. He [charges squared velocities against the ambient reserve and assembles symmetric strain with a timelike projector](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L145-L177). When the longitudinal speed also sets the [shear-free boost](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L421-L449), the [linear stress deviation](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L226-L235) has quadratic diagonal entries, cubic momentum and quartic convective flux. He [assumes envelope continuity to cancel a term in spatial transport](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L466-L478). Using that reduced acceleration equation here would silently add the very premise under test.

**Result without the envelope.** Slow transport excludes leading compression through cubic stress balance. Acoustic balance through cubic order **allows** it locally; dropping the cubic correction to speed squared would miss this. But the curl of the **quartic** acoustic momentum row excludes that example and forces the leading gradient field to be constant for a regular stress-conserving family. The distinction is how accurately the family satisfies stress.

## Given and derived

Given common-frame tensor samples and neighboring spacetime samples, recover the symmetric part, reserve, boost and their derivatives where identifiable. Derive the stress coefficients first. Reserve the [earlier exact test](TENSOR-COMPRESSION-PATCH.md#what-does-the-envelope-add) and the local example below for comparison. The potentials here certify gradient identities; none is extra medium state.

Take `x⁰=ct`, fixed `Pc`, unit ambient reserve, zero shear velocities and zero skew throughout an open spacetime patch. Identify the dimensionless boost `W` with the longitudinal spatial gradient as in the [patch chart](TENSOR-COMPRESSION-PATCH.md#given-patch-and-signed-rows). No forcing. On a fixed open set in `(τ,x)` assume

```text
W = ε w + ε² v + O(ε³),       curl w = curl v = 0,
s = |W|² = ε² d + ε³ d₃ + O(ε⁴),     d=|w|²,   d₃=2w·v,
q = 1−s,    r=1/q,    b=r²−1.
```

Use smooth coefficients and locally uniform bounds on the remainder **and its first derivatives** in these variables. Differentiate identities of the smooth limiting coefficients, not estimates for discarded terms. Vanishing through order `k` means stress divergence `o(εᵏ)` locally uniformly; exact balance suffices. In [η-raised components](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L666-L677), with `Π=T/Pc`,

```text
Π⁰⁰ = b−r+1 = ε² d + ε³ d₃ + O(ε⁴),
Π⁰ⁱ = Πⁱ⁰ = b Wᵢ = 2ε³ d wᵢ + 2ε⁴(d vᵢ+d₃ wᵢ) + O(ε⁵),
Πⁱʲ = (r−1)δᵢⱼ + b Wᵢ Wⱼ,
r−1 = ε² d + ε³ d₃ + O(ε⁴),     b W⊗W = 2ε⁴ d w⊗w + O(ε⁵).
```

Use `J^ν=∂μΠ^{μν}` first. The same coefficients through cubic order apply to [Levi-Civita of lower `S`](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1774-L1788) on the stated zero symmetric contortion branch: [skew and its gradient vanish](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1795-L1798), `S−η=O(ε²)`, `Γ=O(ε²)` and both `ΓΠ` contractions are `O(ε⁴)`. For the acoustic quartic test below, the quadratic equations further improve this count.

## Slow transport: `∂₀=ε∂τ`

The spatial and temporal rows through cubic order give

```text
J_space = ε² ∇d + ε³ ∇d₃ + O(ε⁴),
J⁰      = ε³ [∂τ d + 2 div(d w)] + O(ε⁴).
```

Thus `d` and `d₃` are spatially uniform. On a local product neighborhood with `d>0`, `θ=div w=−(∂τ d)/(2d)` depends only on time. Since `w` is a gradient, `Δw=∇θ`. The Euclidean Bochner identity now gives

```text
0 = Δd/2 = |∇w|² + w·∇θ = |∇w|².
```

Hence `w` is spatially constant, `θ=0` and `∂τ d=0`. Where a whole spatial slice has `d=0`, `w` already vanishes there; no division at rest is needed. These rows fix the leading speed, not the time dependence of its direction. The factor two came from the stress flux, not a density continuity law.

## Acoustic clock: `∂₀=∂τ`

At order two, `∇d=0` and `∂τ d=0`. For constant `d>0`, order three gives

```text
∂τ d₃ + 2d θ = 0,      ∇d₃ + 2d ∂τ w = 0.
```

Write `m=−d₃/(2d)`. Then `m_τ=θ`, `w_τ=∇m`, `w·∇m=0` and `w_ττ=∇θ=Δw`. Constant length gives `|w_τ|²=|∇w|²` by differentiating twice in time and space. This equality does **not** force either side to vanish. The time derivative of `d₃` can balance a spatially varying divergence.

### Checkable compressive patch through cubic order

Let `n(α)=(cos α,sin α,0)`, with prime denoting `d/dα`. Near `τ=1/4`, `x=(−1,−1/4,0)`, choose the smooth root near zero of

```text
n′(α)·x + τ = 0,       L=−n(α)·x > 0.
```

The left side has α derivative `L`, so `∇α=−n′/L`, `α_τ=−1/L`. Put `φ=n(α)·x+τα`, `w=∇φ=n`, `v=∇(−αφ)`. Then `d=1`, `w·∇α=0`, `d₃=−2α` and `m=α`. Directly `w_τ=−n′/L=∇m` and `div w=−1/L=m_τ`. At the stated point `α=0`, `L=1`: the temporal cubic terms are `+2,−2` and the spatial terms `+2e_y,−2e_y`. Both rows cancel with `θ=−1` on the spot and `θ<0` throughout the neighborhood.

## Does the acoustic example extend one more order?

For a family satisfying stress through order four, take circulation of the spatial row around arbitrary fixed small loops. This drops the entire isotropic gradient `∇(r−1)`, including its unknown quartic coefficient. On this clock `d` is constant, so `∂S=O(ε³)` and the LC corrections are now `O(ε⁵)`. The cubic terms cancel. Dividing the remaining circulation by `2d ε⁴` and passing to the limit gives zero circulation for

```text
∂τ(v−2m w) + div(w⊗w)
  = ∂τ v − 2m ∇m − θ w.
```

Here `(w·∇)w=∇d/2=0` and `m_τ=θ`. The first two terms on the right are gradients. The necessary condition is therefore `∇θ × w = 0`. This argument uses only the stated first-derivative bounds on the remainder. In the example `∇θ=(−n+τ∇α)/L²`, so `∇θ × w=τ e_z/L³`, equal to `e_z/4` at the check point. It fails this next test.

**Rigidity of the leading coefficient.** Let `K=∇w` (symmetric), `k=|K|²/d`. By Bochner, `w·∇θ=−|K|²`. The new parallelism and the cubic identities imply

```text
w_ττ = ∇θ = −k w,      |w_τ|² = k d.
```

Differentiating the squared rate gives `k_τ=0` since `w·w_τ=0`. Taking curl of `∇θ=−k w` and then a time derivative gives `∇k × w=∇k × w_τ=0`. Wherever `k>0`, `w` and `w_τ` are nonzero and orthogonal; hence `∇k=0` on that open set.

Now `D=w·∇` obeys `Dw=0`. Differentiating spatially gives `DK=−K²`. On the supposed positive set, `tr(K²)=kd` is constant, so

```text
0 = D² tr(K²) = 6 tr(K⁴).
```

For real symmetric `K` this forces `K=0`, a contradiction. Thus `w` is spatially constant and `w_τ=0` as well. If `d=0` the leading field is identically zero and these divisions do not determine the next field.

## Scope relative to the exact patch

[The earlier stress-only jet](TENSOR-COMPRESSION-PATCH.md#what-does-the-envelope-add) permits compression at a point. [Its exact rigidity proof](TENSOR-COMPRESSION-PATCH.md#from-pointwise-constraints-to-rigidity) adds the envelope on an open region. Here spatial and temporal differentiability of **coefficient identities on a patch** supplies new constraints without that premise. They exclude an `ε div w` compression term for a regular stress-conserving family on either clock, not higher-order compression or all nonconstant exact patches. In particular, a cubic acoustic truncation alone cannot use the quartic obstruction.

The estimates need a common neighborhood and controlled derivatives in the chosen variables. Small amplitude alone does not cover shrinking layers, fast oscillatory remainders, mixed clocks or derivatives growing as inverse powers of `ε`. The argument selects neither a physical clock nor a continuation outside the assumed shear-free linear branch.
