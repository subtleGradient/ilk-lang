# Seed 41: signed split prediction

[PP §13.1](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1847-L1874)
keeps compression in symmetric diagonals. In a defect-free vacuum under
weak macro and dynamic loads, raised skew divergence drives transverse
slip from rotation; lower cyclic closure supplies the reverse coupling.
Substitution for divergence-free slip gives waves at c. [Raising changes
only mixed signs](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L701):
reversing both couplings would preserve speed but change the signed samples.
Following the [indexed reading](../../sources/wiki/tensor.md), we use lower
planes e = (01,02,03), b = (23,31,12), e′ = −curl b and b′ = curl e.
Stationary longitudinal mismatch and the split are our numerical choices.
This is a synthetic regression, not a physical prediction.

## Frozen before running

The [predictor](../../shatter/amt_peak_split.py) uses only frame zero of
the SHA-256 checked [recording and lift](PEAK-SPACE.md) (`4f64a7d`).
Keep the equal ±24 split on each alternating axis, no projection. Use the
[stencil symbols](PEAK-BUDGET.md) (`bbdeaf8`) for D6 n=96 and D4 n=144
on period 48. Advance 960 steps of Δct=.05; fold aliases after propagation
for comparison on common 48³ nodes at steps 0,16,…,960.

For each of the 49³ signed modes let J = i q̂ ×, x = Δct |q|,
r = √(1−x²/4). On transverse components J² = I. Multiplying the half-b,
full-e, half-b shears gives equal diagonals 1−x²/2 and off-diagonals
−xJ, xr²J. Thus at step k the diagonals become cos(kθ) and the off-diagonals
−sin(kθ)J/r, r sin(kθ)J, θ = 2 asin(x/2). Leave parallel and zero
modes fixed. Check step one against three explicit component updates,
relative L² of the spectral increment < 1e−12.

Compare exact-time stencil against Fourier limit (space), split against
exact-time stencil (time), split against Fourier limit (combined).
The limit uses q = 2πm/48. Require **each** maximum signed six-plane
L² difference divided by the reference norm over 61 saves < 1%, and
each absolute relative concentration error < 1% at (42,20,37), step
672 (ct=33.6). Concentration divides the site sum of squares by its
own simultaneous common-grid mean. No later archive or GPU samples enter.
