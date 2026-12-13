---
id: task-tensor-spatial
level: low
status: in-progress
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
