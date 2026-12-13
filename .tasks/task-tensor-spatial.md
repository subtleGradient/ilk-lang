---
id: task-tensor-spatial
level: low
status: done
blocked_by: ["task-tensor-random"]
---

# Separate spatial dispersion from time error

[Tensor guide](../proto/amtflow/sources/wiki/tensor.md) · [Batch rules](task-shatter-accelerator.md#active-tensor-diagnostics)

In [defect-free weak vacuum](../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1847-L1873), raised skew divergence and lower cyclic closure yield a wave for solenoidal slip. The [mixed sign change](../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L701) matters even when a speed check passes. Compare signed tensor samples at common coordinates and times. Refining a fresh random draw would change the input.

Outputs in [cm-front3](../proto/amtflow/report/cm-front3/), corresponding scripts in [shatter](../proto/amtflow/shatter/):

- `cm-matched` (cake) → `MATCHED.md`: hold Fourier coefficients, box and transit time fixed; report errors by spacing against continuous propagation and isolate time error.
- `cm-peak-space` (tosh) → `PEAK-SPACE.md`: use the [seed-41 recording](../proto/amtflow/report/cm-front3/RANDOM.md) and original peak event. Compare centered and continuous spatial symbols at equal time, documenting mode handling and site selection separately from any new maximum.
- `cm-gpu-space` (tosh) → `GPU-SPACE.md`: refine a manufactured transverse full-box control; compare with analytic propagation and independent CPU steps. Record grids, time steps, discrepancies and resource limits.
- `cm-order4` (cake) → `ORDER4.md`: test a fourth-order spatial approximation on matched weak transverse samples. Compare signed errors and observed order against an independent wave reference and the centered baseline, isolating time error.

Report convergence or its failure separately for each input. No inference of object persistence.

## Reviewed evidence

[Seed-41 peak dispersion audit](../proto/amtflow/report/cm-front3/PEAK-SPACE.md) and [reader](../proto/amtflow/shatter/amt_peak_space.py) `4f64a7d`.

## Verification and limits

- [Matched sparse series](../proto/amtflow/report/cm-front3/MATCHED.md) `943a3fd`: all eight smooth seeds passed on cake; at 384³ four individual frame maxima still disagreed. [Full GPU boxes](../proto/amtflow/report/cm-front3/GPU-SPACE.md) `a270a19`: second order through 256³, exact NumPy agreement at both 64³ checkpoints on tosh.
- [Fourth-order comparison](../proto/amtflow/report/cm-front3/ORDER4.md) `29c1a76`: D4 passed. **Combined suite failed** on D2 coarse L2 order 1.7932 versus 1.8. Keep that exit and threshold; the work order requires recording convergence or failure.
- [Independent signed sum and resolution budget](../proto/amtflow/report/cm-front3/PEAK-BUDGET.md) `52d89d3`, `bbdeaf8` confirmed the marked event. [Phone replay and receipt](../proto/amtflow/report/cm-front3/PEAK-SPACE.md#replay-receipt) `c7fae05`: 7.127× recorded vs 3.152× limit. Tested 390 and 1200 px; served SHA-256 matched.

The [finite-step GPU comparison](task-tensor-transit.md) must test its own errors. No physical conclusion or interpolation uniqueness follows.
