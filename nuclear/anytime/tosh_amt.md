# M05 direct-packet charge-radius preview

[`from_configs(configs)`](tosh_amt.py) accepts a sequence of M05 `prep_su4_cfg`
tuples and returns one rms charge radius (fm) per configuration, in input order.
With centers alone, `intrinsic(points, widths=1.43, charge_shift_fm2=0)` returns
point radii by default. Each point array is `(number of alpha clusters, 3)` in fm;
width and charge shift may be scalars or one value per configuration.

**Approximation.** For `n` equal alpha clusters (`A=4n`), use the identity
orientation and the diagonal, direct Gaussian packet density. Then

```
r_charge² = mean_i |R_i − mean(R)|² + (3/2)b² − (3/2)b²/(4n) + shift
shift = (1 − ETA_CAV_PKT * sigma/(1+sigma))^(-1/2) * (R2_EP + RE2_N)
```

The centered coordinates remove the classical displacement of the whole shape;
the separate negative term removes the Gaussian center-of-mass variance of the
`4n` nucleons. Both are needed. `b` is the packet width in fm, not the rms radius.
All additive terms are in fm²; `sigma` is the mean of the prepared proton and
neutron pocket values. The finite-charge term is the pinned upstream Stage 2A
convention for these equal-proton/neutron alpha cores. See
[M05 at the audited revision](../../repos/asymmetric-tensor/Nuclear%20Geometry/trefoil_05_supernucleon_periodic_ladder.py),
`prep_su4_cfg`, `su4_proj_alphasq` and the tournament's `lam_m`/`re_v`.
This preview drops the inverse-overlap contraction (exchange) and the weighted
O(3) projection. The measured difference includes both omissions.

**Evidence.** The benchmark uses the nine saved
[winner geometries](../theory/results/m05-final-audit-work/replay-cake/m05final-replay.json).
It verifies that each matches its upstream architecture builder at the recorded
scale, then compares against the same configuration's
[rebuilt projected charge radius and pocket value](../theory/results/m05-final-audit-work/checks-cake.json).
The [receipt](tosh_amt_receipt.json) gives all nine differences. The direct
preview is smaller in every case, by 0.054–0.150 fm (RMSE 0.116 fm). FP64 GPU
and independent centered CPU arithmetic agree to within `9e-16` fm.

**Timing.** On tosh's GTX 1080 the nine-configuration batch took 137 ms
end-to-end with fresh CUDA setup, given prepared centers and charge shifts.
Warm launch plus synchronization took 9.44 µs, or 24.74 µs for the same nine
fixtures replicated to 9,216 configurations. The latter measures throughput;
there are only nine distinct fixtures. Neither figure includes upstream
configuration preparation. Reproduce from the repository root:

```sh
tools/ilk-remote --lane radius-fast-gpu --no-merge \
  --fetch nuclear/anytime/tosh_amt_receipt.json tosh -- \
  env OPENBLAS_NUM_THREADS=1 ilk-python nuclear/anytime/tosh_amt.py
```
