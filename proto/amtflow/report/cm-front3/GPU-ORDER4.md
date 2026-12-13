# Fourth-order spatial option · indexed GPU control

[PP §13.1](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1847-L1873)
starts from defect-free weak load. Raised divergence advances mixed skew;
lower cyclic closure advances spatial skew. Transversality cancels the
gradient of divergence, giving a wave equation. [PP 701](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L701)
reverses mixed signs alone on raising. Thus for lower E=(01,02,03),
B=(23,31,12) we use E′=−curl B and B′=curl E in ct. Reversing both
would pass a speed test while reversing travel ([tensor guide](../../sources/wiki/tensor.md#L20)).
Only the six prepared tensor planes and their periodic neighbors drive
the split. Exact modes and CPU outputs are comparison data.

## Frozen before execution

[Driver](../../shatter/amt_gpu.py) `evolve` and `samples`: keyword `order=4`
selects the [kernel](../../shatter/amt_gpu.cu) with derivative
`(8(f₊₁−f₋₁)−(f₊₂−f₋₂))/(12 dx)`; default 2. Our symmetric split stays
second order in time. D4 requires ≥5 nodes per axis and strictly
`|Δct|/dx < 2/(√3 M)`, where M maximizes `|sin θ (4−cos θ)/3|`
at `cos θ = 1−√6/2`. This bounds the three-axis split frequency times
step strictly below 2. D2 uses ≥3 and M=1. Three planes must fit int32.

Require the [existing check](../../shatter/amt_gpu_check.py) and
[new check](../../shatter/amt_gpu_order4_check.py) to pass. Require exact
[CPU D4](../../shatter/amt_skew_order4.py) parity on strided 5×7×9 and
17×19×23 samples at steps 8,16,17 forward and near-limit backward;
reject both CFL endpoints, excessive steps, short axes, unsupported order
and oversized indexing. On the [two-mode unit cube](GPU-SPACE.md),
N=32,64,128, same Δct=dx/4, ct=1/4, require D4 to reduce full-box
maximum absolute error and both absolute phase errors at each N.
Report signed GPU−exact extrema and arguments of numerical times
conjugate exact Fourier coefficients at positive k in A01 and A03.
Three warm calls each, median throughput without a speed gate.
Manufactured numerical checks only.

## Receipt · tosh GTX 1080 · 2026-12-13

**Passed.** Freeze `47ea97c`. First run stopped before mode comparisons:
the oversized view correctly raised the existing `ValueError`, while the
test expected `OverflowError`. `b3e8e6d` checked the actual exception
and diagnostic instead. No solver or numerical criterion changed.
Both noncubic inputs matched NumPy exactly at all checkpoints in both
directions. All rejection checks passed.

Signed extrema are opposite to displayed precision. Phase in radians
uses k=(1,1,1) then (2,−1,1). Rates are million cell-steps/s including
context, validation, upload, N split steps and download, excluding scoring.

| N | stencil | min / max | A01 phase | A03 phase | median s | rate |
|---:|---|---:|---:|---:|---:|---:|
| 32 | D2 | −/+0.05208601 | +0.01698657 | +0.07048553 | 0.06218 | 16.86 |
| 32 | D4 | −/+0.00171042 | −0.00034891 | −0.00115148 | 0.06076 | 17.26 |
| 64 | D2 | −/+0.01310270 | +0.00424907 | +0.01771000 | 0.09062 | 185.14 |
| 64 | D4 | −/+0.00046751 | −0.00011225 | −0.00067234 | 0.09160 | 183.17 |
| 128 | D2 | −/+0.00327844 | +0.00106241 | +0.00443310 | 0.42911 | 625.56 |
| 128 | D4 | −/+0.00013020 | −0.00002963 | −0.00019247 | 0.51889 | 517.33 |

At 128³ D4 reduced maximum error by 25.2× and absolute phase errors by
35.9× and 23.0× at 17.3% lower throughput. Both phase residuals changed
sign. These comparisons include time error; they do not establish
fourth-order convergence of the split.

Default D2 passed the existing seam, strided snapshot, reverse, input,
overflow and timing checks with zero CPU difference. The [full-box
regression](../../shatter/amt_gpu_space.py) reproduced the [previous
errors](GPU-SPACE.md) through 256³ and zero 64³ parity error at both times.

Run each script separately from the repository root, substituting
`amt_gpu_check.py` and `amt_gpu_space.py` for the regressions:

```sh
tools/ilk-remote --no-merge --lane cm-gpu-space tosh -- nice -n 15 timeout 180 flock -w 60 ../amtflow-env/gpu.lock systemd-run --user --scope -p MemoryMax=7G -p CPUQuota=150% env OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 ../amtflow-env/.venv/bin/python -u proto/amtflow/shatter/amt_gpu_order4_check.py
```
