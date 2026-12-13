# Slip floor: independent frame controls

Binyamin starts with [ambient capacity and subtracts shear against αPc](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L145-L156).
In the [unit timelike comoving frame](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L164-L177),
the [mixed row](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L187-L203)
is −α times slip divided by c. Thus its squared norm x costs x/α³ in slip alone.
The [signed contraction](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L701)
can vanish for equal nonzero mixed and spatial norms. Reading this as zero slip
would miss the [squared Pfaffian](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L2298),
which distinguishes parallel from orthogonal equal-norm triples. See the
[tensor guide](../../sources/wiki/tensor.md).

Our test gives the implementation only six synthetic lower entries and α.
We derive expectations independently by exact rational Lorentz congruence.
With spatial squared norm y, the invariant difference y−x fixes how y changes
with x. Parallel triples saturate xy ≥ Pf(A)², so neither norm can decrease
further. For nonzero null samples, successive boosts scale x by 4⁻ⁿ, but
x = y = 0 would contradict invertibility. Thus zero is limiting there and
attained for the zero tensor. No physical rest frame is inferred.

## Result · 2026-12-13

**PASS on tosh**, lane `cm-oracle`, nice +5, Python 3.12.16, NumPy 2.5.5.
Both imported blobs matched the pins below. Maximum absolute error over
70 charges: **0**. Maximum relative error over 40 positive charges: **0**.
All 30 expected zeros were exact. **0/70 attainment mismatches**: 60 attained
(including 20 zero minima), 10 limiting. This tests only the frozen controls.

The implementation at `6650e32` had a reversed **docstring** boost direction.
For a time column `γ(1,β)` and lower `A₀ᵢ`, the shrinking direction is
`−e×b`, as in the [explicit sign check](../../sources/TENSOR-RESERVE.md#attainment-and-sign-check)
and [oracle sequence](../../shatter/amt_reserve_oracle.py#L107-L115).
The reader evaluates invariants without constructing a boost. The pins
below identify the tested files before the comment correction.

## Frozen comparison

Git blobs, in command order:

- [Implementation](../../shatter/amt_reserve.py) `db3e92b590a6f6c10e68fadae4f3a7648aa65787`
- [Oracle](../../shatter/amt_reserve_oracle.py) `9fc4aa1b5226909168529de64435a6cdb7245a6a`

Seven seeds × identity and both signs of axial and oblique boosts × α in
{1/2, 1/4}. All inputs are exactly representable in binary64. Require 70
finite nonnegative charges, exact zeros, relative error ≤ 2⁻⁴⁶ for positive
references and exact Boolean attainment on every row. Compare represented
outputs to rational expectations. Run from repository root (wrapper uses nice +5):

```sh
tools/ilk-remote tosh --lane cm-oracle --no-merge -- ilk-python -B -c '
import os, sys, subprocess
from fractions import Fraction as Q
import numpy as np
sys.path.insert(0, "proto/amtflow/shatter")
import amt_reserve as impl, amt_reserve_oracle as oracle
print(sys.version, np.__version__, os.nice(0))
subprocess.run(["git", "hash-object", impl.__file__, oracle.__file__], check=True)
rows = list(oracle.compare(impl.slip_floor, np.asarray))
assert len(rows) == 70 and sum(c.attained for c, _, _ in rows) == 60
absolute, relative, failures, flags = [], [], [], []
for c, x, a in rows:
    key = (c.name, str(c.alpha))
    if not isinstance(a, np.bool_) or a != c.attained:
        flags.append((key, a, c.attained))
    if not np.isfinite(x) or x < 0:
        failures.append((key, x, c.charge))
        continue
    error = abs(Q(float(x)) - c.charge)
    absolute.append(error)
    if c.charge:
        relative.append(error / c.charge)
    if error > c.charge / 2**46:
        failures.append((key, x, c.charge))
print("rows, positive, max abs, max rel:", len(rows), len(relative), max(absolute), max(relative))
print("charge failures:", failures, "attainment mismatches:", flags)
assert not failures and not flags
'
```
