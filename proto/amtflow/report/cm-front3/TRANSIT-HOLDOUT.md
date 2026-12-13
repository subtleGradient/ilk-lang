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

**All four starts passed both frozen gates.** Across 244 saves the largest
six-plane discrepancy was 0.248811% and the largest discrepancy in maximum
concentration was 0.187930%, both on seed 803. The maximum's location
differed twice. [Per-seed results and exceptions](#results).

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

Driver and criteria frozen before execution in
`f17862104507ae63a8714da4b92d43965f054a27`. From the repository root,
with a fresh `~/ilk-lanes/cm-transit-holdout` directory on tosh:

```bash
git archive f178621 -- proto/amtflow/shatter/amt_gpu.cu proto/amtflow/shatter/amt_{transit_holdout,gpu,random,peak_gpu,peak_space,skew_order6,skew_order4,peak_budget,peak_oracle,record,sample,transverse,skew_exact}.py | ssh tosh 'tar -xf - -C ~/ilk-lanes/cm-transit-holdout'
```

From that directory on tosh:

```sh
nice -n 15 timeout 600 flock -x -w 300 ../amtflow-env/gpu.lock systemd-run --user --scope -p MemoryMax=3G -p MemorySwapMax=0 -p CPUQuota=100% env OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 ../amtflow-env/.venv/bin/python -u proto/amtflow/shatter/amt_transit_holdout.py > transit-holdout.jsonl
```

JSONL records every save (errors as fractions), seed summaries and total.
GPU stream wall time includes setup, downloads, checks and teardown;
the four starts share one process and compiled kernel cache. Total wall
time includes preparation, reference evaluation and scoring.

## Results

[Full JSONL](transit-holdout.jsonl). Each row links to its seed summary.
Both error columns give worst relative error and step. The global peaks
were taken independently over the 61 common saves. Their steps and sites
coincided within each seed, so the last three columns share one location.

| Seed | Six-plane L² | Maximum M error | Different sites / 61 | Global step · site (both) | GPU M | Fourier M |
|---|---:|---:|---:|---|---:|---:|
| [801](transit-holdout.jsonl#L64) | 0.246423% @ 960 | 0.099013% @ 944 | 0 | 944 · (23,31,18) | 7.306446185 | 7.299219022 |
| [802](transit-holdout.jsonl#L127) | 0.244325% @ 960 | 0.144364% @ 720 | 1 | 400 · (29,29,24) | 7.503012395 | 7.500324255 |
| [803](transit-holdout.jsonl#L190) | 0.248811% @ 960 | 0.187930% @ 944 | 0 | 592 · (1,31,5) | 7.104714777 | 7.104332137 |
| [804](transit-holdout.jsonl#L253) | 0.248699% @ 960 | 0.130311% @ 960 | 1 | 576 · (10,6,42) | 6.512813588 | 6.508782070 |

Small differences in maximum value did not guarantee the same site:

* [802, step 512](transit-holdout.jsonl#L98): GPU 4.619610307 at (25,42,4);
  Fourier 4.616452821 at (25,42,3). Relative difference 0.068396%.
* [804, step 768](transit-holdout.jsonl#L240): GPU 4.444349931 at (18,2,14);
  Fourier 4.441088324 at (17,10,33). Relative difference 0.073442%.

These comparisons cover one transit on this input family, at the saved
times and common nodes only. They do not establish persistence or motion.

## Receipt

Frame-zero SHA-256 and wall seconds on tosh (GTX 1080, driver 580.196.11,
[Python 3.12.16 and NumPy 2.5.5](transit-holdout.jsonl#L1)):

| Seed | SHA-256 | GPU stream s | Total s |
|---|---|---:|---:|
| [801](transit-holdout.jsonl#L2) | `01c1b5ed812a4842ffe03c4b3b54cc13c290e35c75a27463e2e8a070a7f48158` | 2.6251 | 5.4951 |
| [802](transit-holdout.jsonl#L65) | `aa7c406ee6ffbadfa16fca768c5af6306270b9dd89b7427f3e41e4ae6d33e3ec` | 2.5691 | 5.4929 |
| [803](transit-holdout.jsonl#L128) | `cddd72d57fbbebb2878475a44de629cbf155d8d9aafba69ecd11230429fd3f3d` | 2.4569 | 5.3535 |
| [804](transit-holdout.jsonl#L191) | `c53f6ac7bf2662f5715b1c00d046b59d2c9c24baca2d3825372bf02fc67d5bcf` | 2.4403 | 5.3516 |

[Total](transit-holdout.jsonl#L254): 21.6942 s, peak host RSS 423,248 KiB.
All four round trips were below 5.74e−16. A separate receipt check on
tosh verified the save steps, maxima, error gates and differing-site
counts against all 244 rows.

SHA-256 verified locally and on tosh:

* Driver: `9cda3cbd74bfe21f7ace73f2d14784b0ea06776f1c7b25f05c9b87de1cd917e5`.
* Concatenated source bytes in archive path order:
  `1b6cc7a211ce17500a9dcda34982e0f9beb125ddb38756eb53502e1b8a61137a`.
* Raw stdout including timings, `~/ilk-lanes/cm-transit-holdout/transit-holdout.jsonl`:
  `f3cafadcd245fb7aa7df3888f751715b05bfd5fced133360ca783d9fd2e7a088`.
