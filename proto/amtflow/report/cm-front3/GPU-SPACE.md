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
