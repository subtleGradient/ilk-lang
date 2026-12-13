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

## Reviewed evidence

[Seed-41 peak dispersion audit](../proto/amtflow/report/cm-front3/PEAK-SPACE.md) and [reader](../proto/amtflow/shatter/amt_peak_space.py) `4f64a7d`.

## Additional assignments beyond frozen acceptance

- `cm-peak-oracle` (tosh) → `amt_peak_oracle.py` in [shatter](../proto/amtflow/shatter/): independently reconstruct signed components at the archived site and time. Compare with the audit before any change of mode selection.
- `cm-peak-space` (tosh) → `amt-peak-space.html` in [cm-front3](../proto/amtflow/report/cm-front3/): replay the matched event, label the reference and spacing, and verify displayed values against the audit. Keep the original site distinct from a newly selected maximum.
