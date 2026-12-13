# When does the common frame survive binary64?

[PP 145–156](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L145-L156)
subtracts bulk and separately normalized shear loads from ambient reserve,
leaving `q = α_s² = P_static/P_c`. With a unit timelike direction and the
Minkowski spatial projector, [PP 164–184](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L164-L184)
puts `−q` along comoving time and `1/q` along each rest axis. Applying
those diagonals directly in the sampling frame would lose the sign of motion.
In the [shear-free Minkowski example](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L421-L435)
the same motion consumes the reserve and boosts the tensor: `q=1−|β|²`,
`p=S^0i=β(q⁻²−1)`, cubic to leading order. Lower mixed symmetric entries
are `−p`. Neither the matched boost nor the cubic approximation is a
general inverse for loaded samples. See the [tensor guide](../../sources/wiki/tensor.md).

## Frozen control

Given only binary64 tensor coordinates or independently rounded lower
matrices, derive the common tensor, frame and normalized load. Reserve
the generating boost and 400-digit Decimal reference for scoring. The
[audit](../../shatter/amt_frame_precision.py) boosts the diagonal by matrix
congruence, independently of the [codec's quadratic](../../shatter/amt_sample.py#L22-L51).
Directions `(1,0,0)` and `(-2,3,6)/7`; each row is an independent sample.
This is a numerical control, with no evolution or observational comparison.

Before execution: require relative errors ≤ `1e−8` separately for q,
`1−q`, β (Euclidean), `1−|β|²` (computed in Decimal from returned floats)
and matrix (max absolute error / largest absolute truth entry). Import
budget is the same matrix threshold in absolute units. Score nonzero
mixed p and skew A separately in the scale probes. Exceptions stop that
sample; keep any earlier scores. The threshold is an engineering target.

## Matched shear-free sweep

Selected axial relative errors. Import starts from rounded truth, not
from `lower` of an already rounded sample.

| Fixture | Direct β | Imported β | Direct margin | Imported q |
|---|---:|---:|---:|---:|
| speed 1e−4 | 5.02e−9 | 1.61e−8 | 1.00e−16 | 1.61e−16 |
| speed 1e−7 | 8.00e−4 | .0210 | 1.60e−17 | 2.14e−16 |
| speed 1e−8 | .0993 | rejected | 1.89e−17 | rejected |
| depletion 2⁻⁵³ | 2.46e−16 | .750 | 5.45e−32 | 3.33e−16 |
| q=1e−6 | 3.01e−17 | 3.01e−17 | 6.02e−11 | 3.33e−13 |
| q=1e−8 | 4.29e−17 | 4.29e−17 | 8.58e−9 | 6.67e−9 |
| q=1e−10 | 4.14e−18 | 4.14e−18 | 8.27e−8 | 7.17e−7 |
| q=1e−14 | 1.07e−16 | 1.15e−16 | .0214 | .0105 |
| q=1e−16 | rejected | rejected | unresolved | .445 |

* **Near flat:** `d=(1−q)(1+q)/q` and `β=p/k`, `k=dγ²`.
  Rounding q before computing d costs order `unit roundoff/(1−q)`
  relative accuracy in weak motion. At speed `1e−7`, direct depletion
  error was `.000799`; imported `.0214`. At `2⁻⁵⁴` depletion or speed
  `1e−9`, q rounds to one with nonzero p; direct decode rejects it.
  At exactly q=1 the projector coefficient vanishes and the symmetric
  tensor cannot select a frame.
* **Near zero:** matched entries grow as `q⁻²`, but the Minkowski trace
  is only `q+3/q`. [Import](../../shatter/amt_sample.py#L77-L99) loses
  relative precision of order `unit roundoff/q` by subtraction. At
  `q=1e−17` the axial trace failed admission. Even direct β loses the
  small timelike margin: oblique direct errors were `2.00e−8` at
  `q=1e−8`, `.110` at `1e−16` and `10.1` at `1e−17`, all returned.
  At the last point matrix error was `7.09e−17`. Both direct directions
  rejected nonfinite input at `q=1e−155` (axial p ≈ `1e310`).
  These are sampled failures, not monotone cutoffs.

## Mixed-entry dynamic range

Take the [random preparation scales](RANDOM.md#what-was-given) as
single-entry magnitudes: joint RMS `1e−7` and draw bounds `2⁻¹¹`, `1`.
Add common-frame `A₀₁` to the axial fixture, subtract it from the transpose.
This deliberately tests arithmetic only: [rest slip](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L187-L203)
would itself consume [capacity](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L149-L156).
These are neither actual random draws nor matched physical shear states.

| A | Imported p error at speed 1e−7 | Imported A error at q=1e−4 | q=1e−6 | q=1e−8 |
|---|---:|---:|---:|---:|
| 1e−7 | .000766 | .0431 | 1 | 1 |
| 2⁻¹¹ | 1 | 0 | 0 | 1 |
| 1 | 1 | 0 | 0 | 0 |

Here `1` means complete loss despite accepted import. At speed `1e−7`,
`p≈2e−21`; at `q=1e−6`, `p≈1e12`. Either sign pair can round away
the smaller sector. Direct p and A passed across the probes; direct
weak-frame error remained. All three imports passed at q=.5.

## Minimum change suggested by the failures

Keep ten independent tensor coordinates for this chart: six separate
skew entries, three raised symmetric mixed entries and one scalar.
Replace q near one with its depletion **before rounding**. For example,
store `1−q` for `q≥.5`, `−q` otherwise; evaluate d from the small
quantity directly. Never use a materialized binary64 matrix as the
authoritative round trip. For `k>0`, the codec quadratic implies
`1−|β|²=d/k`; derive the margin directly alongside the direction,
without subtracting rounded squared speeds or assuming it equals q.
Where p exceeds range, use wider exponents or scaled tensor coordinates;
where actual β components must resolve that margin, increase precision
or report unresolved. This proposal is unverified; it adds no stored
velocity and cannot restore bits already lost at import.

## Reproduce

PP blob `03763aebdefad695680bbf4619936bdbfe4d0572`; codec
`09dd8c822fcb5b6dc6d8811b72dc08e08f807c6d`. On tosh CPU, Python
3.12.16 / NumPy 2.5.5, with both Python files in `~/ilk-lanes/cm-frame-precision`:

```sh
OPENBLAS_NUM_THREADS=1 nice -n 10 ../amtflow-env/.venv/bin/python amt_frame_precision.py
```
