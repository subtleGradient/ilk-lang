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

## Prediction and receipt

**Both pass.** All maxima were at step 960 (ct=48). The signed field
errors partially cancel at that endpoint, whereas the two concentration
shifts reinforce at the mark. Errors below are percentages, with the
sign retained for `C / C_ref − 1`.

| Grid | Comparison | Max L² | Mark L² | Mark C shift |
|---|---|---:|---:|---:|
| D6 96 | Space | 0.279113 | 0.195478 | −0.092196 |
| | Time | 0.261618 | 0.183378 | −0.043685 |
| | Combined | 0.248493 | 0.174258 | −0.135841 |
| D4 144 | Space | 0.677566 | 0.474425 | −0.154219 |
| | Time | 0.261456 | 0.183264 | −0.045088 |
| | Combined | 0.496485 | 0.347705 | −0.199238 |

At the mark the Fourier limit gives C = 3.152275171107. The exact-time
stencils give 3.149368895436 and 3.147413751045 respectively, consistent
with the earlier rounded budget. Split predictions in lower-plane order:

```text
D6 96   C 3.147993080850336
 1.715145568607519e-07  7.229508378639004e-08  3.8976257349375687e-07
-5.227743772099059e-09 -2.1282379058398107e-08 -4.290709856667869e-08
D4 144  C 3.145994650434978
 1.7094779369703818e-07  7.240426405903479e-08  3.8987014452087495e-07
-5.608400821235396e-09 -2.1061031907890378e-08 -4.2670708219021066e-08
```

One-step relative increment residuals: D6 3.0531e−15, D4 2.9122e−15.
This checks the shear algebra with the same spatial symbol. GPU arithmetic
and kernel indexing remain independent comparisons.

Freeze `f95180fc50282714218fb3c0986da98d3fff74ef`. On tosh CPU,
NumPy 2.5.5, from `~/ilk-lanes/cm-peak-split` with the predictor and
its sibling imports:

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 nice -n 15 prlimit --as=1073741824 -- \
  ../.venv-ref/bin/python -u amt_peak_split.py ../cm-front3/random02/41-transverse.amt > receipt.txt
```

SHA-256:

```text
7b0c3075c2b6f98e5f4c080ef0661fd6223696c684a8367ac79c4684f256dc11  41-transverse.amt
60afd44218b17ae5da4b06568855f8026df80bac911b47b06be90783b1fc96e6  amt_peak_split.py
6010ddce3a84bbb28f35a613b2b2ad2919a4969b145f9d60ff182f9400c38351  receipt.txt
```
