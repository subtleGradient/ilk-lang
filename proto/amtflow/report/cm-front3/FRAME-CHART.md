# Ten tensor coordinates across both limits

[PP 145–156](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L145-L156)
charges bulk and shear against ambient reserve with different denominators.
The remaining `q = α_s² = P_static/P_c` sets the comoving diagonals
`−q,1/q,1/q,1/q`. With the [normalized timelike projector](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L164-L184),
the direction-dependent term therefore has coefficient `d = 1/q−q`.
At d=0 the symmetric tensor loses all dependence on the frame.
Reading q as the timelike margin in general would silently impose the
[shear-free Minkowski example](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L421-L435):
there `q=γ⁻²` and raised mixed strain is `β(γ⁴−1)`. See the
[tensor guide](../../sources/wiki/tensor.md). What follows is our numerical
parametrization, tested only on synthetic samples.

## Experimental interface

The [d chart](../../shatter/amt_frame_chart.py) replaces **only** plane
zero of the [q layout](../../shatter/amt_sample.py) with d. Keep raised
`p=S^0i` and lower `A₀₁,A₀₂,A₀₃,A₂₃,A₃₁,A₁₂` separately. Both layouts
are ten binary64 planes; callers must choose the module explicitly.
Their domains overlap, so shape and values cannot identify the format.
No frame or load is stored. Derive from the sample:

* `compliance`: `r=1/q=hypot(1,d/2)+d/2`, `q=1/r`,
  `1−q=d/(1+r)`. This follows from `r−1/r=d`. Form d before rounding
  away the deficit. A rounded q of one need not mean flatness.
* `frame`: writing `k=dγ²` gives `p=kβ` and `k²−dk=|p|²`.
  Hence `k=d/2+hypot(d/2,|p|)`. Return **both** `p/k` and `d/k`.
  The latter resolves `1−|β|²` even when the rounded vector has unit
  norm. Do not reconstruct γ from the rounded components. For d=0,
  nonzero p is invalid; zero p admits the flat symmetric matrix but
  selects no frame. A frame request containing such a site raises.
* `lower`: `S₀₀=−q+p·β`, `S₀ᵢ=−pᵢ`, `Sᵢⱼ=rδᵢⱼ+pᵢβⱼ`;
  add lower skew. At exact flatness the rank term is identically zero.
  Materialization can still erase the smaller sector. This is an
  inspection output, not a reversible serialization.

## Frozen comparison and results

The [check](../../shatter/amt_frame_chart_check.py) reuses the
[400-digit boost fixtures](../../shatter/amt_frame_precision.py) and
[prior 1e−8 criteria](FRAME-PRECISION.md#frozen-control). Compute d
from Decimal q and p from the Decimal symmetric mixed pair **before**
binary64 rounding. The decoder gets only the ten coordinates. Reserve
the generating q, boost and full matrix for scoring. Relative errors:
scalar q, deficit, returned margin, Euclidean β, largest absolute matrix
error divided by largest absolute truth entry. Require exact zero for
rest β. The margin score now tests the independent output, not subtraction
from rounded β. Worst errors on tosh:

| Control | N | q | Deficit | β | Margin | Matrix |
|---|---:|---:|---:|---:|---:|---:|
| Matched | 44 | 1.72e−16 | 2.22e−16 | 2.48e−16 | 1.59e−16 | 2.62e−16 |
| Mixed magnitudes | 15 | 4.79e−17 | 1.57e−16 | 8.87e−17 | 4.79e−17 | 1.88e−16 |
| Independent boost | 24 | 3.86e−17 | 2.96e−17 | 2.01e−17 | 1.07e−16 | 6.56e−17 |

* Matched: both previous directions, including speed `1e−9`, deficit
  `2⁻⁵⁴`, and q down to `1e−154`. The [old direct sweep](FRAME-PRECISION.md#matched-shear-free-sweep)
  rejected the first two and at `q=1e−17` returned an oblique β with
  relative implied margin error 10.1. The new pair passes at all three.
* Mixed: superpose `A₀₁` at the [three earlier scales](FRAME-PRECISION.md#mixed-entry-dynamic-range).
  Maximum relative stored p and A errors were `8.87e−17` and `4.53e−17`.
  Inputs were separate from inception. No recovery of information lost
  in a legacy matrix import is claimed. The first check inferred zero
  skew by differencing independently rounded Decimal products and failed
  on their tiny nonzero residue. Use the fixture's specified skew instead;
  the full boosted matrix remains the comparison. A separate two-site
  test checks all six signs and positions exactly.
* Independent: boost the rest time–x block in both directions, crossing
  `q ∈ {1−1e−60, .625, 1e−80}` with margins `{1, 1−1e−24, .75, 1e−100}`.
  These algebraic controls would expose substituting q for the margin.

**Range remains finite.** At matched `q=1e−155` both directions still
overflow p before decode and are rejected. Tests also require rejection
of invalid shapes, dtype, negative d, nonfinite data, inconsistent
flatness, underflow halving the smallest subnormal d, k overflow, and
margin underflow (`d=1e−100, pₓ=1e250`). No clipping or fallback.
The measured bounds apply to the sampled cases, not every finite input.

All four test methods passed on tosh CPU, Python 3.12.16 / NumPy 2.5.5.
PP blob `03763aebdefad695680bbf4619936bdbfe4d0572`. From
`~/ilk-lanes/cm-frame-precision` with the four linked Python files:

```sh
OPENBLAS_NUM_THREADS=1 nice -n 10 ../amtflow-env/.venv/bin/python amt_frame_chart_check.py -v
```
