---
id: task-tensor-random
level: low
status: done
blocked_by: ["task-tensor-step"]
---

# Tom’s randomized tensor experiment

[PP §13.1](../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1847-L1873) propagates weak defect-free transverse motion by skew divergence and cyclic closure. Raw random skew samples need not obey the spatial constraints. A stationary component could be supplied in the input. Compare the six indexed entries only; no implied symmetric completion, yield, particle claims or change to the uniform-rest discovery baseline.

**Frozen pilot.** Periodic 48³, dx=1, c dt=.4, 120 steps, every second step. Seeds 41–44, PCG64; display seed 41 regardless of outcome. Same input noise per seed, component RMS 1e-7 across the six planes. Compare iid, smooth noise (Gaussian spectral amplitude width four cycles per box, zero mean), and its transverse counterpart (remove longitudinal and centered-null modes at initialization only). No further drive, filtering or damping. Require relative divergence change ≤1e−12 in units RMS/dx, initial transverse divergence ≤1e−12, reversal relative maximum error ≤1e−12. Fail on nonfinite state. Report peak local sum of six squares relative to spatial mean, final overlap with initial tensor, and fixed-site concentration correlation. No classification threshold. Preserve all six samples on tosh for seed 41. Independent checks: GPU, multicore CPU, discrete invariant, exact time reference, frozen modes, full-matrix domain.

**Follow-up after pilot.** Compare the final tensor at .4, .2 and .1 time spacing with the centered-space exact-time reference, require decreasing relative L2 error and split invariant drift <1e−12. Check the frozen squared fraction at initialization and maximum end-to-start concentration correlation over all periodic translations. For seed 41 compare all stored samples against native stepping and inspect the peak site at the original peak time and ±8 steps (no extrapolation) using both split and exact time. No threshold for interpreting a spot as an object.

**Refinement after measuring pilot errors.** Repeat at .05 (960 steps, every 16th, identical display times). GTX 1080 on tosh for seeds 41–44, three CPU workers on cake for new seeds 45–48. Save 41 again; require exact agreement with tosh native CPU on every stored frame, original divergence and reversal tolerances and final relative L2 <1% versus exact time for all cases. Check the largest concentration within ±4 grid cells per axis at the peak time ±3.2 in ct. A neighborhood maximum need not belong to the same feature.

**Completed.** [Measurements and recipe](../proto/amtflow/report/cm-front3/RANDOM.md) · [Phone replay](https://tosh.tailb4944b.ts.net/amtflow/amt-random-fine.html). Numerical controls passed. Peak brightness and signed patch similarity selected different neighbors. [Next: test which random samples can satisfy the pressure budget](task-tensor-reserve.md).
