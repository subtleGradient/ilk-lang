# D6 GPU split · 96³ control

[PP §13.1](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1847-L1873)
restricts the transverse reduction to defect-free weak load. Raised skew
divergence advances the mixed entries; lower cyclic closure advances the
spatial ones. Solenoidality drops the gradient of divergence, leaving a
wave. [PP 701](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L701)
flips only mixed signs on raising. For lower E=(01,02,03), B=(23,31,12)
we take E′=−curl B, B′=curl E in ct. Reversing both signs preserves
speed but reverses travel ([tensor guide](../../sources/wiki/tensor.md#L20)).
Given six prepared tensor planes, derive updates only from periodic
neighbors. Reserve CPU samples and exact modes for comparison.

## Freeze

The [spatial budget](PEAK-BUDGET.md) at `bbdeaf8` motivates 96³.
This is a synthetic throughput and correctness check, not a seed-41
budget measurement. The [driver](../../shatter/amt_gpu.py) keeps the
second-order time split. With `order=6`, the [kernel](../../shatter/amt_gpu.cu)
uses `(45δ₁−9δ₂+δ₃)/(60 dx)` for δⱼ=fᵢ₊ⱼ−fᵢ₋ⱼ. For
q=1.5 sin θ−0.3 sin 2θ+sin(3θ)/30, q′=1−0.4(1−cos θ)³.
At cos θ=1−∛2.5, q attains its maximum M. Require
`|Δct| < 2 dx/(√3 M)` for the three-axis split.

[Check](../../shatter/amt_gpu_order6_check.py), frozen before running:

* Verify CPU CFL against the symbol to relative 2e−15. Reject both
  endpoints and 101%, accept one float inside; reject short axes (<7),
  order 8, oversized three-plane indexing and nonfinite input.
* Require exact CPU step parity and intact strided inputs at 8, 16, 17
  steps on 7×9×11 and 17×19×23, Δct/dx=0.25 and −0.99 CFL.
* Seed 641, 16³, 128 steps at 99% CFL: peak relative L² norm <8,
  reverse 128 steps to relative L² error ≤1e−11.
* [Two traveling modes](GPU-SPACE.md) at 96³, dx=1/96, Δct=dx/4,
  ct=1/4: require D4 and D6 max absolute error and both absolute
  [phase errors](GPU-ORDER4.md) <0.001 each. Report signed values and
  median of three warm calls, no speed or relative ranking gate.
* Require [D2](../../shatter/amt_gpu_check.py) and
  [D4](../../shatter/amt_gpu_order4_check.py) regressions unchanged.
