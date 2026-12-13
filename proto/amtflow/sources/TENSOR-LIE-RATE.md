# Which change of the tensor recovers transverse frame shear?

In [PP §7](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L846-L868)
Binyamin asks how the ordered lower tensor transforms under a generator.
Alongside the derivative along the generator, **each covariant slot**
contributes a term containing the generator's gradient. Uniform translation
removes both terms. Vanishing of the whole expression is a symmetry
condition. Neither simplification holds for an arbitrary varying flow.
The same three terms and the zero-Jacobian hypothesis of
`lie_derivative_translation_bridge` are explicit in the
[v6.1 draft](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L2169-L2198)
and the [modular v5.9 library](../../../repos/asymmetric-tensor/AsymmetricTensor/FieldCalculus.lean#L895-L924).

**Our comparison.** In [CM's spin calculation](../../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L396-L408)
the symmetric velocity gradient is a deformation rate. Given neighboring
tensor samples, take the generator to follow the *recovered frame*, and
compare two ways to read that frame's transverse rate. This choice is
ours. It neither proves that the frame carries the material nor turns
the symmetry test into an evolution law. [Lecture 1's shortening](../../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L169-L188)
and eventual sliding stay outside the calculation.

## Three terms instead of one

Use one Minkowski chart, `x⁰=ct`, and the [projector](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L164-L177).
Symmetrize `U` to get `S`. On `0<q<1` recover `q` and the timelike
axis `u=γ(1,W)` from [the ten coordinates](../report/cm-front3/TENSOR.md).
Use `X=u/u⁰=(1,W)` for coordinate time in length units. This is a
choice of clock, not the unit four-velocity. Symmetrization commutes with
the Lie derivative: the two slot terms exchange on transposition. Thus
even a varying skew part contributes nothing to the symmetric answer.

With `Gᵢⱼ=∂ⱼWᵢ`, `D=(G+Gᵀ)/2`, `L=∂₀+W·∇`, write

```text
P = S_spatial = r I + B W Wᵀ,     r=1/q,    B=(r−q)γ²,
R = (q/2) sym(£_X U)_spatial
  = (q/2) (L P + Gᵀ P + P G).
```

`∂ᵢX⁰=0` explains why only spatial slots occur here. `L P/2` alone is
the [along-frame packing rate](TENSOR-AXIAL-RATE.md), which missed the
transverse contrast. For spatial unit vectors `e,f` perpendicular to
`W` at the event, contract **after** differentiating in the fixed chart.
Both legs annihilate `W`, so the derivative of `B W Wᵀ` drops out.
The slot terms reduce to `2r D` on this plane. Consequently

```text
eᵀ R f = eᵀ D f − ½ L(log q) e·f.
```

For an orthonormal pair the off-diagonal term agrees exactly, as does
the normal difference `eᵀR e−fᵀR f`. The plane mean need not agree.
At loaded rest `W=0` every spatial plane works. At `q=1` the tensor
does not select a frame and this reader stops.

On the [drift fixture](TENSOR-AXIAL-RATE.md#a-normal-difference-independent-of-every-time-rate)
the `xx−yy` contrast is `p` rather than zero. Subtracting `η` before
transport would give `(1−q)p`: although `η` is constant, its Lie
derivative has spatial block `2D`. The full-tensor result contains the
same gradient of the recovered frame as the comparison. **Agreement is
an identity, not independent evidence for a material velocity.** A
finite-difference comparison instead tests resolution and arithmetic;
centered differences do not obey the exact product rule.

## Beyond the transverse plane

A useful cross-check is to normalize before taking the derivative:
`q S=η+(1−q²) u_lower⊗u_lower`. For any two spacetime vectors `Y,Z`
orthogonal to `u` at the event, the Lie derivative of the dyad with
its scalar coefficient vanishes **on that pair**: every product term
retains at least one factor of `u_lower`. Thus

```text
(£_X(q S))(Y,Z) = (£_X η)(Y,Z).
```

For spatial vectors `a,b` the lifts `Y=(W·a,a)`, `Z=(W·b,b)` are
orthogonal to `u` but generally not simultaneous in the sampling chart.
Half the right side is

```text
aᵀ D b + ½ [(W·a)(∂₀W·b) + (W·b)(∂₀W·a)].
```

Their induced inner product is `a·b−(W·a)(W·b)`. A longitudinal reading
therefore needs the time derivatives and the basis normalization. Simply
calling the transverse formula a three-dimensional strain measurement
loses both. This calculation is pointwise: it supplies no material reference
configuration, displacement history, force law or slip source.
