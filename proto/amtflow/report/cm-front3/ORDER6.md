# Sixth-order centered skew reference

In [PP §13.1](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1847-L1873)
Binyamin leaves compression in the symmetric diagonals. In defect-free
vacuum with macro plus dynamic load far below critical pressure, raised
skew divergence gives the mixed rates and lower cyclic closure gives
the spatial rates. Substitution gives propagation at c for solenoidal
transverse motion. [Raising flips only mixed entries](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L701).
Thus for lower e=(01,02,03), b=(23,31,12) and clock ct we use
e′=−curl b, b′=curl e. Flipping both signs preserves speed but reverses
travel; see the [tensor index](../../sources/wiki/tensor.md). Only those
six entries evolve. The periodic grid, stationary extension and analytic
comparison fixtures below are numerical controls.

## Reference and bound

[D6](../../shatter/amt_skew_order6.py) uses `derivative(a, axis, dx)`,
`curl(a, dx)` and `step(skew, dct, dx)` returning new samples. Supply
finite float64 `(6,nx,ny,nz)`, each side ≥7, scalar spacing h=dx>0.
For forward-minus-backward pairs at distances 1,2,3 use (45,−9,1)/(60h).
This gives the [budget symbol](PEAK-BUDGET.md#method-and-receipt) i q/h,
q=3 sin θ/2−3 sin(2θ)/10+sin(3θ)/30 = θ−θ⁷/140+O(θ⁹).

On [0,π], q′=1−2(1−cos θ)³/5 decreases through zero exactly once,
at cos θ=1−(5/2)^(1/3). Both endpoints vanish; odd periodic extension
therefore gives `MAX_SYMBOL` at this interior maximum. Curl has eigenvalues
0, ±‖q‖/h for the three-axis symbol vector. For eigenvalue λ and s=λΔct,
the half-b/full-e/half-b split has determinant one, trace 2−s² and
preserves (1−s²/4)|e|²+|b|². At |s|=2 the repeated root is defective.
Since all axes can approach the maximum together, require strictly
`abs(dct) < CFL*dx`, scalar `CFL = 2/(√3 MAX_SYMBOL)`. Split phase
2 asin(s/2) gives only second-order time accuracy.

## Frozen before execution

* On 9×12×17, h=¼, mode (2,−3,4), excite each lower entry separately
  with a cosine. Compare the generator and both ±h/2 steps to complex
  amplitudes using i(q/h)× for curl; relative L2 ≤1e−12 each. Reject
  both signs at CFL equality.
* Repeat the [D4 traveling fixtures](ORDER4.md#frozen-before-execution)
  on 16³,32³,64³ at ct=1. For each signed m, compare all six entries
  to the continuum wave and measure wrapped phase along its polarization.
  Require both successive log₂ error ratios ≥5.7 for both metrics.
  Isolate space as there: G³=−‖q/h‖²G on the pair, so exponentiate
  the sampled generator exactly in time without removing null parts.
* Reuse [D4 split checks](../../shatter/amt_skew_order4.py#L76-L111):
  all eight alternating/DC corners exact, mixed Nyquist motion >.01,
  gradient drift ≤1e−12, 128 steps at 99% CFL with gain <8 and reversal
  error ≤1e−11, reject ±101%. The [coarse D2 miss](ORDER4.md#cake-receipt--overall-fail-d4-passed)
  at `29c1a76` remains a failure. These tests do not repeat the recording
  search or certify its 96³ exact-time budget for finite steps.

## Cake receipt — D6 passed

Frozen `cd98934`; `MAX_SYMBOL = 1.5859783962656393`,
`CFL = 0.7280682644215842`. On the noncubic grid the largest relative
error across six signed basis tests was 1.222e−15 or less for rates
and 1.137e−15 or less for either step direction.

| m | Relative L2 / phase (rad), 16³ | 32³ | 64³ | Orders 16→32 | Orders 32→64 |
|---|---|---|---|---|---|
| 1,2,1 | .0154123 / .0153825 | .000263435 / .000262920 | 4.20929e−6 / 4.20105e−6 | 5.87049 / 5.87052 | 5.96773 / 5.96773 |
| 2,−1,−2 | .0249629 / .0249636 | .000426795 / .000426795 | 6.82019e−6 / 6.82019e−6 | 5.87010 / 5.87014 | 5.96759 / 5.96759 |

All eight corners stayed exact. Mixed motion was .217319, gradient
drift 8.615e−16, peak gain 1.102919 and reversal error 3.642e−15.
Both signs were rejected at equality and at 101%.

Ran `proto/amtflow/shatter/amt_skew_order6.py` from a frozen Git archive
with its three imports on cake in `~/ilk-lanes/cm-order6`, Nix Python
3.14.10, NumPy 2.5.4, nice 15, one OpenBLAS/OMP/Accelerate thread,
90 s CPU limit, 1 GiB RSS watchdog (0.2 s sampling, peak 138672 KiB).
