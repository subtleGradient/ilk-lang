# The Neural Engine: nothing we run maps onto it

Measured 2026-12-11 on **cake** (M4 mini). Gold's Neural Engine is off limits and was not touched.

The engine multiplies fp16 matrices and runs convolutions in fp16. Three candidates, in order of how matrix-shaped they are:

| candidate | shape | measured | verdict |
|---|---|---|---|
| the spectral solvers' transforms as DFT matrix products (`F[N,N] @ X[N, N²]` per axis), the only matrix-shaped work in the 3D codes | matmul | [npu_probe.py](npu_probe.py), real Core ML program, fp16, `CPU_AND_NE`, N = 64: **0.84 ms per axis** (a 3D transform is three: 2.5 ms; the GPU's FFT is 0.5–2 ms); error **2.0e-3 of the peak coefficient, 1.7e-4 of it on the small-scale half of the spectrum**; with the CPU-only fp16 path 0.95 ms and the same error | **does not map**: the specs' tolerance is 1e-5 relative (rhs) and the small scales are what the runs measure; and it is not faster than MPS's FFT. Splitting each operand into hi + lo fp16 parts (three products) does not help: Core ML returns fp16, so each product is rounded to 5e-4 before the parts are added |
| the same, emulated (inputs rounded to fp16, accumulation in float32: the best case an engine could have) | [npu_verdict.py](npu_verdict.py) | error 5e-5 … 1e-4 of the largest coefficient for N = 16 … 128 | even the best case misses 1e-5 and swamps every mode below 1e-4 of the peak |
| the 1D shell code's differences, as a convolution with [−1, 1] | stencil | emulated fp16: error 1.3e-1 of the largest difference, for a field varying 1e-3 per cell | **does not map**: a difference of nearly equal fp16 numbers keeps no digits. The rest of the shell code is division, square root, logarithm and a tridiagonal sweep, none of which are matrix or convolution work |

So the Neural Engine stays idle by design, and the idle picture says so honestly: its counters need root (powermetrics), which we do not take; no process of ours opens it. What would make it useful is a kernel that is a large batched matrix product whose result may carry 1e-3: a learned surrogate for the razor scorer of [COLLIDER-PLAN](../COLLIDER-PLAN.md) §5, or a classifier over stored runs. Neither exists yet; if one does, the Core ML tier of mayaz.ilk ([impl/ane](../../mayaz.ilk/impl/ane/README.md)) is the pattern to copy.
