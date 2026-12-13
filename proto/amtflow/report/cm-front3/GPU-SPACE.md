# Full-box GPU refinement · manufactured control

[PP §13.1](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1847-L1873)
starts with defect-free weak loading. Raised first-index divergence advances
mixed skew, lower cyclic closure advances spatial skew, and solenoidality
reduces their combination to the transverse wave equation.
[Raising changes only mixed signs](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L701).
For lower triples E=(01,02,03), B=(23,31,12) we therefore take
E′=−curl B, B′=curl E in ct. Reversing both signs preserves speed but
reverses propagation for the given pair. This tests the indexed reading,
leaving the [field-pair distinction](../../sources/TENSOR-INDUCTION.md)
open ([tensor guide](../../sources/wiki/tensor.md#L16)).

## Frozen before execution

[Driver](../../shatter/amt_gpu_space.py), periodic unit cube, origin included,
N=32,64,128,256 per side, dx=1/N, Δct=dx/2. Supply only the six normalized
lower entries at zero. [CUDA](../../shatter/amt_gpu.py) evolves all nodes
by centered differences and symmetric splitting in float64. Compare at
ct=1/8 and 1/4 to independent continuum formulas evaluated on every node:
for phase 2π(k·x−|k|ct), sum E=(1,−1,0) cos phase for k=(1,1,1)
and E=(0,1,1) sin phase / 2 for k=(2,−1,1); each B=−k̂×E by closure.
No projected corrections. Record extrema of GPU minus exact and signed
origin residuals. Require log₂(coarse/fine maximum absolute error) in
[1.85,2.15] for every doubling at both times and maximum absolute
[NumPy](../../shatter/amt_transverse.py) difference ≤1e−12 at both 64³
checkpoints. No speed threshold or physical inference.

## Receipt · tosh · 2026-12-13

Freeze `c6725dc141bf0a2289b72e6b32a6f7ffc000bbad`, preprint blob
`03763aebdefad695680bbf4619936bdbfe4d0572`. **Passed.** Signed extrema
are equal and opposite to displayed precision. Origin vectors below
use the six lower indices in the order above.

| N | ct | min / max | order | signed origin error × 10⁶ |
|---:|---:|---:|---:|---|
| 32 | 1/8 | −/+0.02586907 | — | 6949, −15609, −8660, −10648, −3160, 7172 |
| 64 | 1/8 | −/+0.00646357 | 2.00083 | 1737, −3966, −2229, −2680, −827, 1830 |
| 128 | 1/8 | −/+0.00161680 | 1.99919 | 434, −995, −561, −671, −209, 460 |
| 256 | 1/8 | −/+0.00040417 | 2.00009 | 109, −249, −141, −168, −52, 115 |
| 32 | 1/4 | −/+0.04626733 | — | 5903, −29084, −23181, −22610, −27330, 30738 |
| 64 | 1/4 | −/+0.01156520 | 2.00020 | 1457, −7097, −5640, −5543, −6796, 7637 |
| 128 | 1/4 | −/+0.00289161 | 1.99984 | 363, −1763, −1400, −1379, −1696, 1906 |
| 256 | 1/4 | −/+0.00072290 | 2.00000 | 91, −440, −349, −344, −424, 476 |

GTX 1080, driver 580.196.11. One PTX-warm call per grid, including
validation, context setup/teardown, upload and two downloads; excludes
preparation and scoring. One cell-step covers all three kernel launches.

| N | steps | seconds | million cell-steps/s | device state MiB |
|---:|---:|---:|---:|---:|
| 32 | 16 | 0.06542 | 8.01 | 1.5 |
| 64 | 32 | 0.08415 | 99.68 | 12 |
| 128 | 64 | 0.32010 | 419.30 | 96 |
| 256 | 128 | 3.58908 | 598.34 | 768 |

64³ same input, same 32 steps and checkpoints: NumPy 0.64674 s
(12.97 million cell-steps/s), GPU 7.69× faster here, maximum absolute
difference **0 at both times**. Host peak RSS 4,339,536 KiB including
analysis. Device state is 48 bytes/node per [allocation](../../shatter/amt_gpu.py#L46-L54).
At 256³ `nvidia-smi` sampled 911–1785 MiB total device use and 0–100%
GPU utilization (median 100%, 36 polls at requested 100 ms). Device-wide
windows can repeat and include other activity; shorter calls provided
only 1, 1 and 4 polls respectively. No kernel occupancy estimate.

```sh
tools/ilk-remote --no-merge --lane cm-gpu-space tosh -- nice -n 15 timeout 180 flock -w 60 ../amtflow-env/gpu.lock systemd-run --user --scope -p MemoryMax=7G -p CPUQuota=150% env OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 ../amtflow-env/.venv/bin/python -u proto/amtflow/shatter/amt_gpu_space.py
```
