# Seed 41 · resident full-grid replay

In [PP §13.1](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1847-L1873)
Binyamin retains compression in symmetric diagonals. In defect-free vacuum
with macro plus dynamic load far below Pc, raised skew divergence couples
transverse momentum to rotation. Lower cyclic closure gives rotation's
change, so substitution yields a wave at c for solenoidal slip.
[Raising flips only mixed signs](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L701).
Reversing both first-order signs could preserve speed but reverse travel.
We test signed lower planes in the [indexed convention](../../sources/wiki/tensor.md).
Keeping the longitudinal mismatch stationary is our numerical extension.
This is a synthetic regression, not evidence for a physical peak.

**Frozen, not run.** At `47ea97c` the [D4 checks](GPU-ORDER4.md) were
specified but their verification receipt was pending. Require committed
passing verification before dispatch. The [exact-time budget](PEAK-BUDGET.md)
does not establish a pass with split time stepping.

## Protocol

* [Driver](../../shatter/amt_peak_gpu.py): use only frame zero of
  `41-transverse.amt`, SHA-256
  `7b0c3075c2b6f98e5f4c080ef0661fd6223696c684a8367ac79c4684f256dc11`.
  Apply [equal Nyquist splitting](PEAK-SPACE.md) independently per axis,
  zero-pad the normalized series, inverse transform at 144³. Require
  relative L² below 1e−13 on original nodes at initialization. No projection,
  filtering or rescaling.
* Advance six float64 planes `(01,02,03,23,31,12)` on the periodic box
  of side 48 with [resident samples](../../shatter/amt_gpu.py), order 4,
  dx=1/3, Δct=.05, 960 steps, stride 16. One device state: 143,327,232
  bytes plus CUDA overhead. Download full frames, retain every third node
  starting at zero in each axis for scoring, discard each frame in turn.
* Compare to the unprojected Fourier limit of the same signed series at
  all 61 times ct=.8j, j=0…60. Require **both** worst relative L² over
  the six planes on 48³ nodes <1% (limit norm denominator) and
  `abs(C_gpu/C_limit − 1) < 1%` at (42,20,37), ct=33.6. C is the local
  sum of six squares divided by that frame's own common-grid mean sum.
  No phase or site adjustment. Compare separately with exact-time D4
  to distinguish the split discrepancy from spatial error.
* Report all discrepancies as fractions. `gpu_stream` sums wall time in
  generator calls, including setup, compilation, transfers, finite checks,
  host copies and teardown; it is not kernel-only time. Input hash/read,
  expansion, common-node copies and oracle/scoring are timed separately.
  Report total time and Linux peak RSS. Optional `--order 6` selects 96³,
  dx=1/2 and every second node only after separate D6 backend verification.

## Dispatch after verification

From the repository root, new tosh lane, exclusive lock, 3 GiB host
memory ceiling and one CPU quota:

```sh
tools/ilk-remote --no-merge --lane cm-peak-gpu tosh -- nice -n 15 timeout 300 flock -x -w 60 ../amtflow-env/gpu.lock systemd-run --user --scope -p MemoryMax=3G -p MemorySwapMax=0 -p CPUQuota=100% env OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 ../amtflow-env/.venv/bin/python -u proto/amtflow/shatter/amt_peak_gpu.py ../cm-front3/random02/41-transverse.amt
```
