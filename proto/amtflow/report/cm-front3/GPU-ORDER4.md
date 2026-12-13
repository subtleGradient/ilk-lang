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
