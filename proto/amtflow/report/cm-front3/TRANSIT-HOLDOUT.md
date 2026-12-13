# One transit on four fresh starts · D6 numerical holdout

In [PP §13.1](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1847-L1874),
Binyamin keeps compression in the symmetric diagonals. In defect-free vacuum
with macro plus dynamic load far below Pc, raised skew divergence gives
the transverse response to rotation; lower cyclic closure gives the return
response to slip. Substitution removes rotation, and zero transverse
divergence reduces the result to a wave at c. Reversing both first-order
signs can leave that speed intact. [Raising flips only mixed entries](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L701);
we compare the six ordered lower planes, following the [tensor guide](../../sources/wiki/tensor.md#L20).
The synthetic start is transverse for the original centered derivative.
Retaining the Fourier-longitudinal remainder as stationary is our numerical
choice, not a claim about a physical medium.

## Frozen protocol

* **Given:** seeds 801, 802, 803, 804, fixed before scoring. Use
  [amt_random.initial](../../shatter/amt_random.py#L18-L42) with case
  `transverse` at 48³. Hash each original `(01,02,03,23,31,12)` frame
  as C-order little-endian float64 bytes, no header, SHA-256.
* **Derive:** [driver](../../shatter/amt_transit_holdout.py) uses one
  [signed Fourier lift](../../shatter/amt_peak_space.py#L19-L39) per seed,
  splitting each Nyquist axis equally. [Expand](../../shatter/amt_peak_gpu.py#L27-L35)
  to 96³; require relative L² < 1e−13 against frame zero on common nodes.
  Use only [resident D6](PEAK-GPU.md#d6-result-and-receipt), periodic side
  48, dx=.5, 960 steps of Δct=.05. Compare every second node per axis
  from index zero at steps 0,16,…,960 (61 saves) with the
  [unprojected Fourier reference](../../shatter/amt_peak_space.py#L52-L71)
  of the same lift sampled at the same times. No further input projection,
  fitting or retuning.
* **Compare:** per save, relative L² is `‖GPU − Fourier‖₂ / ‖Fourier‖₂`
  over all six planes and all 48³ common nodes. For each method separately
  sum the six squares per node, then divide the largest sum by that
  frame's own common-grid mean sum to get M. Score `abs(M_GPU/M_Fourier − 1)`.
  **Both worst errors must be strictly below 1% for each seed.** Keep
  all misses; no averaging between times or seeds.
* Separately count saves with different argmax sites and report each
  method's maximum M over the saved times, step and zero-based common-grid
  site. First C-order site and earliest step win ties. These are descriptive,
  never gates, trajectories or inputs to either calculation.

## Reproduction

From a fresh `~/ilk-lanes/cm-transit-holdout` on tosh with the frozen
`proto/amtflow/shatter` sources extracted by `git archive`:

```sh
nice -n 15 timeout 600 flock -x -w 300 ../amtflow-env/gpu.lock systemd-run --user --scope -p MemoryMax=3G -p MemorySwapMax=0 -p CPUQuota=100% env OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 ../amtflow-env/.venv/bin/python -u proto/amtflow/shatter/amt_transit_holdout.py > transit-holdout.jsonl
```

JSONL records every save (errors as fractions), seed summaries and total.
GPU stream wall time includes setup, downloads, checks and teardown;
the four starts share one process and compiled kernel cache. Total wall
time includes preparation, reference evaluation and scoring.
