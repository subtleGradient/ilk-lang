# Which signs follow from the skew tensor?

**Binyamin’s argument.** In the [comoving decomposition](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L158-L177)
and [lower matrix](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L190-L209),
transverse slip occupies time–space entries and Clebsch rotation occupies spatial planes.
In [§13.1](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1848-L1873)
he keeps compression in the symmetric sector. In defect-free vacuum with
`ΔP_macro + P_dyn ≪ P_c`, he uses raised skew divergence for transverse
momentum and lower cyclic closure for the change of rotation. Differentiating
momentum and substituting induction leaves a wave at `c` for solenoidal slip.
The distinction is **which entries are raised before differentiation**.
Using `A^0i` inside lower closure would reverse just its time–space contribution.

**Our check.** Given neighboring tensor samples in one Cartesian frame,
take `A = (Û − Ûᵀ)/2`. Derive the spatial and temporal derivative relations
from those two differential premises. Compare with the printed field equations
and Lean only afterward. No field is independent state. This is a sign check,
not a prescription for differentiating separately comoving frames.

## Components before field names

Use `x⁰ = ct`, `∂₀ = ∂t/c`, `e_i = A₀ᵢ`, `b = (A₂₃,A₃₁,A₁₂)`,
so `Aᵢⱼ = εᵢⱼₖ b_k` with `ε₁₂₃ = +1`. [Minkowski raising](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L699-L702)
gives `A^0i = −e_i`, `A^ji = Aⱼᵢ`. For example:

```text
0 = ∂μ A^μ1 = −∂₀e₁ − ∂₂b₃ + ∂₃b₂
0 = ∂₀A₂₃ + ∂₂A₃₀ + ∂₃A₀₂ = ∂₀b₁ − ∂₂e₃ + ∂₃e₂.
```

Cyclic relabeling gives **`∂₀e = −curl b`, `∂₀b = +curl e`**.
The purely spatial cycle gives `div b = 0`. The divergence premise has
free index `i` spatial; `div e = 0` is not another one of those three
equations. It follows here from solenoidal slip with constant scaling.

## Where the printed pair differs

Write `V = v_perp`, `W = (Ω₂₃,Ω₃₁,Ω₁₂)`. The [spatial exterior derivative
and ordered Jacobians](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L103-L121)
give `(dV)ᵢⱼ = ∂ᵢVⱼ − ∂ⱼVᵢ` in that order. In [§3](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L164-L177)
lowercase `ωᵢⱼ = −Ωᵢⱼ`: the plus coefficient of `ω` is a minus on the
Clebsch wedge. Thus `e = −α V/c`, `b = −α t_p W`, i.e. **both** are
negatives of the [named E and B](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L701).
Hold `α,c,t_p` constant and nonzero across this comparison and use the
matrix identification throughout the patch. Direct substitution yields

```text
∂t Vᵢ/c² = t_p ∂ⱼΩⱼᵢ = −t_p (curl W)ᵢ
t_p ∂t Ωᵢⱼ = ∂ᵢVⱼ − ∂ⱼVᵢ = +(dV)ᵢⱼ.
```

The [printed induction](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1854-L1867)
instead has `−dV`. Momentum alone leaves the slot of `div Ω` implicit.
With the same `d`, the [printed identity](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1869-L1872)
`div dV = grad div V − ΔV` selects `∂ⱼ(dV)ᵢⱼ`, hence `∂ⱼΩᵢⱼ`
for that contraction, the opposite slot to the one above. Reading it as
`∂ⱼΩⱼᵢ` would match momentum alone but negate the printed identity.
The [projected-slip product rule](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1907-L1916)
also retains the outside minus and puts the scalar differential first.

Thus the printed pair translates to `∂₀e = +curl b`, `∂₀b = −curl e`.
Both pairs give `∂₀²e = −curl curl e = Δe` for smooth solenoidal `e`.
The second derivative loses the distinction. Even without a curl convention,
the `012` cycle gives `t_p ∂t Ω₁₂ = +∂₁V₂ − ∂₂V₁`; reversing the names
of axial components cannot change this ordered-plane test.

## What the formal statements check

- v6.1 [`u_comoving`, `wedge_covec`, `U_covariant`](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L638-L666)
  use `u₀ = −1` and **subtract** the ordered wedge in the definition,
  despite the plus in its docstring. With spatial gradients this agrees
  with the explicit [`U_hat`](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L846-L865).
- [`metric_divergence` and `DynamicClebschFields.conservation`](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L1170-L1207)
  differentiate the supplied entries in the first slot, with no internal
  raising. The witness supplies full `U_hat` conservation, not separate
  raised skew divergence and lower closure.
- v6.1 [`transverse_wave_propagation`](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L4694-L4712)
  and [modular `WavesForces`](../../../repos/asymmetric-tensor/AsymmetricTensor/Applications/WavesForces.lean#L69-L75)
  take `h_wave : (1 / c^2) • v_perp_accel = v_perp_laplace` and
  rescale using positive `c`. [v4.6](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v4.6.lean#L2579-L2582)
  and [v6.0](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.0.lean#L4618-L4621)
  have the same premise. v6.1 [`measurement_torque_wedge_expansion`](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L4794-L4805)
  expands an already negated derivative given Leibniz and cosine-chain
  hypotheses. Neither result selects the first-order signs.

**Open question at the [source pin](README.md#editions-and-navigation).**
Does §13.1 intend the §3 lower matrix unchanged, or a different relative
identification of slip and spatial rotation? In particular `−dV` follows
for `ω`, not `Ω`, from the lower cycle. The checked passages do not license
that substitution for the printed capital symbol. The [Condensed Faraday
entry](../../../repos/asymmetric-tensor/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L4146-L4150)
instead differentiates `A_μ = c u_μ`, a different object. Searches for
induction, Bianchi, wedge and wave declarations across the vendored TeX,
Lean, [coverage notes](../../../repos/asymmetric-tensor/docs/equation-coverage.md#L398-L401)
and local source notes did not identify a clarification choosing between
the readings. No sign correction or extension beyond the stated regime is inferred.

For [the tensor wiki](wiki/tensor.md): read [the earlier one-plane check](../AMT-CHANNELS.md#c1--first-order-orientation)
alongside [Translate state](TRANSLATE-STATE.md#L99-L106) and [Front slip](FRONT-SLIP.md#L33).
The latter two report the printed equations; their wording “gives” should
not be taken as an independent component derivation.
