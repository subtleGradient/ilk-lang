# A resolved frame can still give the wrong slip margin

Binyamin charges squared transverse slip against the shear capacity
and encodes it in the **comoving** mixed skew entries. The symmetric
projector selects that frame when `q=α_s²<1`
([PP 145–203](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L145-L203)).
Motion produces symmetric mixed strain too; imposing `q=γ⁻²` here would
extend his [shear-free baseline](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L421-L435)
beyond its premises. Raising reverses mixed but preserves spatial signs,
so [zero contraction](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L701)
does not erase slip. See the [tensor guide](../../sources/wiki/tensor.md).
Below is our algebra test of a reader, not a physical trajectory.

## Frozen comparison

Give the [b93b2a6 reader](../../shatter/amt_frame_load.py#L24-L45) only
`(q,pₓ,0,0,0,e,0,0,0,b)=(½,2⁵²,0,0,0,A₀₂,0,0,0,A₁₂)` and `α=½`.
Derive the frame, charge C and signed margin M. Reserve two independent
scores for comparison in the [audit](../../shatter/amt_frame_charge_audit.py):

* Exact rational boost `β=1−3·2⁻⁵⁴(1−2⁻⁵³)` along x, generating
  `pₓ=(1/q−q)β/(1−β²)` rounded once. Evaluate C before rounding.
* From the represented entries alone solve `pₓu²+(1/q−q)u−pₓ=0`
  for positive u at 100 decimal digits. Contract the lower skew with
  `γ(1,u,0,0)`; only y survives, giving `C=8(e+ub)²/(1−u²)`,
  `M=½−C`. The two references differ by less than `1e−14`.

Require `|error| ≤ 1e−12(1+|reference|)` for both fields against both
scores per the [reader check](../../shatter/amt_frame_load_check.py#L10),
plus correct margin sign. All four pass the [skew-only reserve
bound](../../sources/TENSOR-RESERVE.md): orthogonal mixed and spatial
vectors with `e²≤b²` give zero minimum charge (infimum for true null).
This does not determine C in the symmetric frame.

## Tosh CPU results

Pairs are **C, M**, rounded for display. `a=1.25·2⁻²⁸`. The first null
case missed our anticipated sign flip; we retained it and added the
half-amplitude boundary case after seeing that result. Criteria unchanged.

| e, b | Both references | b93b2a6, known=true | d/k only |
|---|---|---|---|
| a, a | 2.083333, −1.583333 | 1.5625, −1.0625 | 2.083333, −1.583333 |
| a/2, a/2 | .520833, −.020833 | .390625, **+.109375** | .520833, −.020833 |
| 2²⁵, −2²⁵ | .75, −.25 | 1, −.5 | 1.333333, −.833333 |
| 2²⁶−2⁻²⁷, −2²⁶ | .333333, +.166667 | 1, **−.5** | 1.333333, **−.833333** |

Both decoders give `βₓ=0.9999999999999998`, absolute error below `1e−16`.
The [q reader](../../shatter/amt_frame_load.py#L34-L44) uses
`(1−speed)(1+speed)=4.4408920985006257e−16` versus `3.33066907387546907e−16`.
The [1cc3113 chart](../../shatter/amt_frame_chart.py#L39-L51) takes **d=1.5**
instead of q and returns `d/k=3.330669073875469e−16` (relative error
below `1e−15`). It supplies no charge. The last column substitutes only
that gap in the axial formula. This fixes the first two cases, but the
last numerator still uses `e+βₓb≈7.45e−9` instead of `≈3.73e−9`.

For this axis, evaluate `(e+b)−b(d/k)/(1+βₓ)` near cancellation,
using the identity `1−β=(1−β²)/(1+β)` for positive β. For general
directions, recompute uncertain projections and signs at higher precision
from the original coordinates or mark unresolved. A positive M leaves
room for other loads; it does not certify them.

Replay with the four Python files in `~/ilk-lanes/cm-frame-charge` on
tosh (Python 3.12.16, NumPy 2.5.5). Assertions pin the **observed failures**.

```sh
ulimit -v 1048576
OPENBLAS_NUM_THREADS=1 nice -n 10 ../amtflow-env/.venv/bin/python amt_frame_charge_audit.py
```
