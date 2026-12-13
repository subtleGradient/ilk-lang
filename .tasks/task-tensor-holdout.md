---
id: task-tensor-holdout
level: low
status: done
blocked_by: ["task-tensor-spatial"]
---

# Does the D6 grid budget transfer to fresh starts?

[Tensor guide](../proto/amtflow/sources/wiki/tensor.md) · [Batch rules](task-shatter-accelerator.md#active-tensor-diagnostics)

[PP §13.1](../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1847-L1874) uses separate skew divergence and lower cyclic closure in weak defect-free vacuum. The [mixed signs](../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L701) matter even when two schemes agree on wave speed. Here the six initial planes are synthetic and retain the longitudinal mismatch. Only the [verified D6 kernel](../proto/amtflow/report/cm-front3/GPU-ORDER6.md) and [seed-41 grid choice](../proto/amtflow/report/cm-front3/PEAK-GPU.md) carry over.

`cm-transit-holdout` (tosh GPU): freeze seeds 801–804 with the 48³ transverse [generator](../proto/amtflow/shatter/amt_random.py). Evolve the same lifted start on 96³ for 960 steps, Δct=.05. Compare all six entries with the unprojected Fourier limit on common nodes every 16 steps including zero. Require worst relative L2 and worst absolute relative difference of per-frame maximum concentration values below 1% for each seed. Record changes in winning sites separately, including each overall winner. Close on reproducible results including misses; no retuning or physical inference.

**Verified.** Freeze `f178621`, [results](../proto/amtflow/report/cm-front3/TRANSIT-HOLDOUT.md#results) `a4f0d29`. Across 244 comparisons the worst errors were 0.248811% and 0.187930%. All four overall winners agreed. The brightest site differed at seed 802 step 512 and seed 804 step 768. [Raw receipt](../proto/amtflow/report/cm-front3/transit-holdout.jsonl) SHA-256 `f3cafadcd245fb7aa7df3888f751715b05bfd5fced133360ca783d9fd2e7a088`.
