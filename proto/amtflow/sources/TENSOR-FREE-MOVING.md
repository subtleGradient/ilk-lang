# Can a reciprocal tensor travel with a changing rest direction?

Binyamin [charges translation, slip and rotation against ambient pressure](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L145-L156).
The remaining fraction `q=αs²` weights the time direction and its reciprocal
weights the orthogonal space in [his moving projector](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L158-L184).
The [shear-free Minkowski example](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L421-L435)
shows how this gives mixed symmetric momentum in a common chart; its
`q=γ⁻²` is specific to that load partition. In the [source-free argument](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L819-L843),
vanishing wave operator on stress gives the same flat wave operator
and phase speed for both strains. Splitting this linear wave equation
does **not** separately conserve each part of the [first-index total flux](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L996-L1001).

**Our test.** Given one smooth periodic tensor profile in one inertial
chart, recover its symmetric eigenvalues and rest line, then test the two
flat equations exactly. Observations are reserved for comparison. This
extends the [fixed-frame result](TENSOR-FREE-DIAGONALS.md): **yes**, even
`q` can vary, but only with a compensating change in rest direction and
skew flux. This is an algebraic existence result, not a vacuum preparation.

## Which part of the flux can skew cancel?

Use `x⁰=ct`, [η raising](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L701)
and upper components throughout. Write `U=S+A`, with

```text
S = r η⁻¹ + d u⊗u,    r=1/q,    d=r−q,    0<q≤1,    u·u=−1.
```

For `q<1`, `Sη` has the future unit timelike eigenvector `u` of eigenvalue
`q` and orthogonal triple eigenvalue `r`. At `q=1`, `S=η⁻¹` selects no line.
These are sample tests, not extra state.

Let `U=U(φ)`, `φ=k·x` with constant nonzero `k`. Since `□U=k² U″`,
a nonconstant periodic profile requires null `k` (otherwise affine and
periodic means constant). Choose it future pointing. Now every entry
solves the wave equation. Denote first-index contraction by `i_k` and
put `F=i_k S`. Balance is exactly

```text
F + i_k A = J                   (constant vector)
k·J = k·F = d a² = C,           a=−k·u>0.
```

The second contraction kills skew. Thus touching `q=1` even once forces
`S=η⁻¹` throughout for finite timelike rest directions. Otherwise `C>0`
and `a=√(C/d)`; fixed `a` forces fixed `q`. Even for skew outside the
profile ansatz, double divergence gives `(d a²)″=0` and periodicity
restores the same scalar restriction.

For unrestricted skew this scalar condition is **sufficient** too.
Choose a constant future null `l` with `k·l=−1` and any constant `J`
with `k·J=C`. Then `B=J−F` is orthogonal to `k`, and
`A=B∧l` works: `i_k(B∧l)=(k·B)l−(k·l)B=B`. One may add any periodic
skew profile annihilated by `i_k`. This construction tests solvability;
it is not a prescription to rebuild skew during evolution.

## A closed skew example and a stronger restriction

Resolve `u=a l+b k+w` with `w` orthogonal to both null vectors. Normalization
gives `b=(1+|w|²)/(2a)`. With `z=√d w` and `C>0`, direct substitution gives

```text
F = r k − d a u = −C l + H k − √C z,
H = (r+q−|z|²)/2.
```

For example take `k=(1,1,0,0)`, `l=(1,−1,0,0)/2`, `w=0`,
`q=q₀+ε cos φ` strictly inside `(0,1)` with `ε≠0`. Fix `C>0`,
use the `a,b` above and set

```text
H₀ = (1/q₀+q₀)/2,    A = (H₀−H) k∧l.
```

Then `i_k A=(H₀−H)k`, so `J=−C l+H₀ k` exactly. Lowering both indices,
cyclic closure holds because wedging the derivative with the phase
covector repeats `k`. Yet `∂μ A^{μν}=−H′ k^ν` is not identically zero.

In fact closure alone requires `z` constant: `k♭∧A′_lower=0` implies
`A′=k∧p` for some vector `p` (expand in a basis containing `k`), so
`i_k A′` is parallel to `k`. Conversely constant `z` permits the same
closed construction with any constant `H₀`. If instead **separate spatial
skew divergence** vanishes, `i_k A′` has only a time component and is
orthogonal to nonzero null `k`, hence vanishes. Now `F` is constant,
fixing both `z` and `H`, so `q+1/q` is constant. Strict monotonicity on
`(0,1]` fixes `q`, then `a,w,b` and all of `S`. This last conclusion
needs no closure. [PP §13.1](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1848-L1873)
uses both extra conditions in its defect-free weak-load transverse argument;
the example fails that stronger test.

## What the example buys

The boost to rest is along `x`, preserving the unit time–space area
`k∧l`. Thus the [rest slip entries](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L190-L203)
and [pressure budget](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L145-L156)
require `(H−H₀)² ≤ α³(1−q)`. For fixed `α>0` and interior `q₀`,
small enough nonzero `ε` passes uniformly: the left side tends to zero
and the right to a positive constant. That checks only a necessary cost.
The slip points along the propagation axis, not a demonstrated solenoidal
[transverse field](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1848-L1854).
Neither the full load equality with compatible kinematics nor the
[source-free premise](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L838-L843)
has been derived. The rigidity proof concerns one phase; it does not
classify sums of waves with different directions.
