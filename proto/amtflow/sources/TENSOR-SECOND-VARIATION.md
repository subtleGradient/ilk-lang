# Can a localized slip wave pay its quadratic pressure cost?

**Binyamin’s argument.** [PP §2](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L145-L156)
charges the square of slip against shear capacity. The remaining static
fraction sets [reciprocal rest diagonals, while slip enters the skew pairs
linearly](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L164-L203).
In [defect-free weak vacuum](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1848-L1873)
skew divergence couples slip to rotation; cyclic closure supplies the
rotation derivative, so solenoidal slip obeys a wave equation. He calls
the [unbroken background compatible and distinguishes saturation and
yield](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L516-L518).
The trap is to infer that the [weak-field linearized double curl](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L371-L380)
therefore vanishes through **second** order in wave amplitude. That last
step is our test hypothesis. Second derivatives in spacetime do not
specify second-order accuracy in amplitude.

**Conditional result.** Under that extension the leading deficit is spatially
harmonic on each intact slice. A regular deficit localized against cold
rest must therefore vanish, contradicting a nonzero first-order slip
charged by PP. This excludes the combination of premises, not the weak
wave. With a same-order nonlinear correction the calculation instead
determines the symmetric residual that correction must supply.

## From sampled lower tensors to the first pressure term

Use a single Cartesian chart, `x⁰=ct`, `η=diag(−1,1,1,1)`. Given a
smooth family of neighboring spacetime samples `U=S+A` about `U=η`,
take symmetric and skew parts by transpose. Recover `q=α_s²` on the
positive branch from `det S=−q⁻²` ([PP §3.1](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L180-L185)).
Derive the following coefficients from those samples; no independent
pressure or frame history is input. Reserve observations for comparison.

Assume fixed `α>0`, all charged speeds divided by `c` of order `ε` or
smaller, `A=εa+O(ε²)`, and a regular frame `uⁱ=O(ε)` about rest.
Take expansions through two spacetime derivatives on fixed scales.
By the [load partition](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L145-L156)
and [slip normalization](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L187-L203),

```text
1−q = ε² d + o(ε²),       d ≥ Σᵢ a₀ᵢ² / α³.
```

Indeed a small boost changes an already first-order skew tensor only
at second order, so `a₀ᵢ` also gives the rest slip coefficient times
`−α`. Other squared costs cannot cancel it. No conversion of vorticity
to material speed is needed. See [wave load](TENSOR-WAVE-LOAD.md) for
the distinction between a charged slip and an uncompacted oscillation.

From the [projector and normalization](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L164-L176),
with `n=(−1,0,0,0)` the limiting lower velocity,

```text
S = q⁻¹ η + (q⁻¹−q) u⊗u
  = η + ε² d (η + 2 n⊗n) + o(ε²)
  = η + ε² d I₄ + o(ε²).
```

The boost multiplies a coefficient already quadratic: `S₀ᵢ=O(ε³)`.
This is not differentiation in a different comoving chart at each point.
At exact cold rest `S=η` alone selects no frame; the regular small-frame
limit is an assumption. A loaded background or singular scaling requires
a different expansion.

## Symmetric projection of the printed operator

Write `L` for [PP’s contraction including its 1/4](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L371-L377)
on the perturbation. Swapping the two epsilon factors, commuting partials
and using symmetric `η` gives `L(Hᵀ)=L(H)ᵀ`. Hence even an unknown
second-order skew response cannot cancel the symmetric coefficient
`B=L(d I₄)`. For the diagonal input the strain indices coincide, as do
the contracted final indices. For `00` each spatial derivative square
occurs twice; for `0i` the two permutations each reverse sign between
epsilons. For `ij` the spatial derivative terms cancel by exchanging
the temporal index between the strain and final slots (opposite metric
signs). Two time derivative terms survive for each `ii`. Thus

```text
2 B⁰⁰ = Δd,       2 B⁰ⁱ = −∂₀∂ᵢd,       2 Bⁱʲ = δᵢⱼ ∂₀²d.
```

Requiring `Inc(U)=o(ε²)` gives `B=0`. Locally on a connected spatial
patch times an interval this means `d=h(x)+b x⁰`, `Δh=0`, `b` constant.
On all space with decay to zero, or a bounded region with zero boundary
values, the harmonic maximum principle forces `d=0` at each time.
On a periodic box only a spatial constant survives, affine in time;
varying slip alone need not imply varying total cost. Nonzero boundary
data or an excised core invalidate the zero-boundary argument.

## What a nonlinear continuation must pass

On a fixed length scale `ℓ` (time measured in length), the retained
symmetric signal scales as `ε²/ℓ²`. Products of first skew derivatives
or skew times its second derivative can have that same scale. In
contrast `(∂S)²` starts at `O(ε⁴/ℓ²)`. [PP §12 maps rotational gradients
to torsion](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1802-L1807)
and [includes connection products in curvature](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1821-L1835).
That motivates checking quadratic terms; the displayed scalar contraction
does not by itself specify a symmetric compatibility correction.

**Next discriminating test.** For a proposed source-based intact law
with this linearization, put all corrections on the left and extract
their symmetric `ε²` coefficient `N` independently on the same weak wave.
Compare it with `−B` above. In particular the spatial trace-free part
must vanish, `N⁰⁰=−Δd/2`, and `N⁰ⁱ=∂₀∂ᵢd/2`. For compact support or
vanishing integrated normal flux of `∇d`, `∫N⁰⁰ d³x=0`; a nonzero
one-sign correction fails. For compact support, twice integrating by
parts also gives

```text
∫ |x|² N⁰⁰ d³x = −3 ∫ d d³x ≤ −(3/α³) ∫ Σᵢ a₀ᵢ² d³x.
```

Thus even a correction of the right order needs the right sign and
magnitude of its second moment. If only the linear weak law is given,
the slip bound and computed linear residual survive, but harmonicity
does not follow. These are necessary checks, not an evolution rule or
evidence of yield. [Tensor reading guide](wiki/tensor.md).
