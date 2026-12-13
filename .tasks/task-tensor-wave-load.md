---
id: task-tensor-wave-load
level: low
status: done
blocked_by: ["task-tensor-edge"]
---

# Does a transverse wave determine the symmetric response?

**Result:** [pressure regimes](../proto/amtflow/sources/TENSOR-WAVE-LOAD.md) and [independent amplitude and spacing checks](../proto/amtflow/report/cm-front3/STEP.md#wave-load) verified on both hosts. The conditional slip cost is quadratic. These data alone do not determine the symmetric response. [Next constraint](task-tensor-reserve.md).

[PP §13.1](../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1847-L1873) gives skew propagation in a defect-free weak vacuum, whereas [§§2–3](../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L149-L209) charge transverse slip against pressure. Given only a manufactured weak skew tensor history, derive which symmetric entries the source constrains, at which order. Do not assume a zero rotation cost from a missing speed, or assign the remaining pressure to fit. Compare against the [signed bound](../proto/amtflow/sources/TENSOR-CANDIDATES.md), [weak divergence](../proto/amtflow/shatter/amt_sample.py) and [edge compatibility](../proto/amtflow/shatter/amt_inc_edge.py) within their actual domains. Separate truncation error from missing dynamics by refining amplitude and spacing independently. No physical run or extra medium state.
