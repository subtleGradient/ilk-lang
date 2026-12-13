---
id: task-tensor-wave-load
level: low
status: in-progress
blocked_by: ["task-tensor-edge"]
---

# Does a transverse wave determine the symmetric response?

**Assignments:** pressure regimes → `TENSOR-WAVE-LOAD.md` in [sources](../proto/amtflow/sources/); linear residuals → `amt_wave_residual_check.py` in [shatter](../proto/amtflow/shatter/) on cake (`cm-wave-residual`). Orchestrator checks the signed load bound against these results before integrating.

[PP §13.1](../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1847-L1873) gives skew propagation in a defect-free weak vacuum, whereas [§§2–3](../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L149-L209) charge transverse slip against pressure. Given only a manufactured weak skew tensor history, derive which symmetric entries the source constrains, at which order. Do not assume a zero rotation cost from a missing speed, or assign the remaining pressure to fit. Compare against the [signed bound](../proto/amtflow/sources/TENSOR-CANDIDATES.md), [weak divergence](../proto/amtflow/shatter/amt_sample.py) and [edge compatibility](../proto/amtflow/shatter/amt_inc_edge.py) within their actual domains. Separate truncation error from missing dynamics by refining amplitude and spacing independently. No physical run or extra medium state.
