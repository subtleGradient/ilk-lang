# Can a free wave step advance the whole tensor?

Binyamin applies one Minkowski wave operator to symmetric and skew
strain. In [PP §6.5](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L819-L843)
he calls the symmetric derivation linearized and, **in source-free vacuum**,
uses `□T=0` to infer `□U=0`, hence a common phase speed. That is not
permission to treat each entry as independent. In [PP §3](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L164-L184)
one remaining pressure fraction sets both rest diagonals, and
[the budget](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L140-L156)
charges even transverse motion against it. A common rest frame is a
kinematic restriction, not evidence for the vacuum premise. Nor does
turning off an external drive establish it. In v6.1
[`unified_wave_propagation`](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L2146-L2158)
assumes additivity and the vanishing full operator to obtain a vanishing
sum; it does not construct a history.

**Our test.** Given tensor history in one inertial chart, derive candidate
future samples and check their constraints. Keep observations for later
comparison. The free equation supplies a conditional predictor, **not a
general mixed update**. Below we test the exact simultaneous equations;
a quadratic failure does not invalidate a first-order approximation.

## What propagates

Write `s=ct`, `□=Δ−∂ss`. Given `U` and a rate recovered from history,
`U_ss=ΔU` fixes the acceleration. For example, a centered candidate is
`U⁺=2U−U⁻+h²Δ_grid U` for spacing `h` in `s`. Expand dependent entries
from each sample first. Two arbitrary snapshots do not give an exact
continuum rate. Unlike the [first-slip test](TENSOR-FIRST-SLIP.md), grant
even exact Cauchy data here.

Take [PP’s flat first-index balance](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L996-L1001)
as a separate condition, with [constant η raising](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L701).
For `D^ν=∂μ U^{μν}`, commutation gives `□D=0`. Thus require **both**
`D=0` and `D_s^ν=ΔU^{0ν}+∂i U_s^{iν}=0` initially, with periodic or
compatible boundary data. The same argument applies to constant-coefficient
skew divergence and cyclic closure where [§13.1’s defect-free weak-load
conditions](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1848-L1873)
apply. This continuum proof does not cover inconsistent discrete stencils,
or the covariant terms tested in [first mixed order](TENSOR-MIXED-ORDER.md)
and [the slab calculation](TENSOR-MIXED-SLAB.md).

## Exact restriction in a common rest frame

Suppose throughout a smooth patch `S=diag(−q,r,r,r)`, `q=αs²>0`,
`r=1/q` as in [PP §3.1](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L180-L184).
Taking symmetric parts gives `□q=□r=0`. But

```text
□(1/q) = −□q/q² + 2(|∇q|²−q_s²)/q³.
```

So the gradient must be null or zero. A one-way `q(x−s)` passes this
test. Total balance gives a stronger one, even allowing skew cancellation:

```text
0 = ∂ν D^ν = −q_ss + Δr       (double divergence kills skew)
            = Δ(r−q).         (free temporal diagonal)
```

On a connected periodic box `r−q` is spatially constant, hence so is
`q` by strict monotonicity. The null condition then gives `q_s=0`.
Even locally the one-way example needs `(1/q−q)''=0`. If separate
spatial skew divergence holds, `D^i=0` already gives `∂i r=0`.

Do not differentiate a succession of instantaneously diagonalized
samples this way. [The projector formula](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L164-L176)
gives `S=rη+(r−q)u⊗u`; varying `u` contributes derivatives. In a common
lab chart test `η⁻¹S` for a timelike eigenline of eigenvalue `q` and
spatial triple `1/q` on its orthogonal complement. At `S=η` the frame
is undetermined. The periodic proof does not exclude moving-frame modes.

## Exact failure of the slip bound under free continuation

By [the rest entries](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L190-L203)
and [the pressure partition](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L145-L156),
`|A₀ᵢ|²` summed over space cannot exceed `α³(1−q)` for positive `α`.
Other costs only tighten this. Choose constant `0<q<1` and let
`a²=α³(1−q)/2`. On a periodic line take smooth, initially disjoint
bumps `f(x−s), g(x+s)` of peak `a` moving toward one another. Set only
these independent lower skew entries:

```text
A₀₂ = f+g,     A₁₂ = −f+g.
```

Every entry solves the free equation. Both `−∂s A₀₂+∂x A₁₂` and
`∂s A₁₂−∂x A₀₂` vanish, so total and separate divergence, closure and
their rates vanish throughout. The reciprocal pair stays exact. During
disjoint history the slip bound has slack. At coincident peaks the
spatial skew cancels and the slip alone costs `4a²/α³=2(1−q)`.
The unique rest line for `q<1` rules out a frame change as a repair.
This disproves propagation of a **necessary inequality** from these
checks, not existence of a fully budgeted vacuum preparation: the
[rotational cost](TENSOR-WAVE-LOAD.md) is not certified by a wedge sample.

**Next executable diagnostic (synthetic only).** On 16 periodic sites
with `Δs=Δx`, put unit profiles at sites 4 and 12 moving inward, in
units of `a`. Supply the preceding slice at 3 and 13. Apply the centered
three-point recurrence to each entry. Compare against exact integer
shifts: at step 4, site 8, expect `(A₀₂,A₁₂)/a=(2,0)` and normalized
slip margin `1−Σᵢ A₀ᵢ²/[α³(1−q)]=−1` despite zero reciprocal error.
Stop there; rebuilding pressure from the overlap would change the free
diagonal equation.
