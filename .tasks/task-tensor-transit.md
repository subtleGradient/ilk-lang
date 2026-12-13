---
id: task-tensor-transit
level: low
status: done
blocked_by: ["task-tensor-spatial"]
---

# Can the resident stepper resolve the seed-41 transit?

[Tensor guide](../proto/amtflow/sources/wiki/tensor.md) · [Batch rules](task-shatter-accelerator.md#active-tensor-diagnostics)

[PP §13.1](../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1847-L1873) combines raised skew divergence and lower closure in weak defect-free vacuum. [Raising](../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L701) reverses mixed signs only. Compare all six signed entries, not just wave speed or the brightest pixel. Preserve the initial stationary mismatch as a numerical control.

Use only the [pinned frame zero](../proto/amtflow/report/cm-front3/PEAK-SPACE.md#receipt) with the same split of Nyquist aliases. The [spatial budget](../proto/amtflow/report/cm-front3/PEAK-BUDGET.md) is exact in time. For the actual split, freeze D4 at 144³ and D6 at 96³, period 48, Δct=.05, 960 steps, every 16th step including zero. Compare on the common 48³ nodes. Require worst relative six-entry L2 and relative concentration error at `(42,20,37)` at `ct=33.6` both below 1% versus the chosen Fourier limit. Separate space, time and combined errors. Preserve every miss; no realignment or retuning.

Outputs in [reports](../proto/amtflow/report/cm-front3/) and [shatter](../proto/amtflow/shatter/):

- `cm-peak-split` (tosh CPU): predict both split results in the sparse basis; verify one step and report discrepancies.
- `cm-order6` (cake CPU) and `cm-gpu-space` (tosh GPU): check signed reference derivatives, stability, reversal, parity and throughput. Require a verified kernel before its full transit.
- `cm-peak-gpu` (tosh GPU): measure resident D4 first, then D6 when cleared; compare all 61 samples and the marked event with the independent calculation. Record memory and timing boundaries separately. No physical admission.
- `cm-peak-reserve` (tosh CPU): compare the transverse [archive maxima](task-tensor-reserve.md) with each refined series and the limit on the same sites and times. Do not presume unchanged winners.

The [D4 kernel](../proto/amtflow/report/cm-front3/GPU-ORDER4.md) `fb77e53`, [D6 reference](../proto/amtflow/report/cm-front3/ORDER6.md) `92feb0f` and [D6 kernel](../proto/amtflow/report/cm-front3/GPU-ORDER6.md) `80e50a4` passed their separate tests. [Split powers](../proto/amtflow/report/cm-front3/PEAK-SPLIT.md) `4d2860c` predicted marked concentrations of 3.145994650 and 3.147993081. [Resident runs](../proto/amtflow/report/cm-front3/PEAK-GPU.md) `4134fff` and `daac80f` reproduced both and passed the frozen gates. [Independent peak selection](../proto/amtflow/report/cm-front3/PEAK-RESERVE.md) `1e36d85` found three distinct events across the 61 saves, each at the same step and site in both split predictions and the Fourier limit.

`cm-peak-parity` (tosh GPU): compare signed resident fields directly with split powers on every common node and save, rather than inferring parity from similar scores. Require relative L2 < 1e−12 and maximum absolute discrepancy divided by the reference frame's largest absolute entry < 1e−11. The [fresh-start test](task-tensor-holdout.md) has separate acceptance criteria.

**Verified `e7c64bb2`.** [All 122 comparisons](../proto/amtflow/report/cm-front3/PEAK-PARITY.md#results) passed. Largest relative L2 was `6.005e−15`; largest normalized entry difference was `7.572e−15`. The [timings and state sizes](../proto/amtflow/ACCELERATOR.md#which-gpu-grid-for-the-transverse-control) favor 96³ on this workload.
