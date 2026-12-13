# Full-history CPU control

[CM 141–167](../../../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L141-L167) starts with isotropic stress from dilation and shape change. Both spatial terms accelerate displacement against baseline density. The reduced inertia in the photon specialization would change this operator. We change the implementation of the spatial step only; the driven box and integration scheme are ours.

## Reproduce

Use a fresh output directory on each host. The [frozen comparison](../../../../.tasks/task-front3-backend.md) uses the [original recipe](README.md). Driver SHA-256 `683598081d92acada8fb47bcdf12e2ee2edccc691abfbd6e58a264fc4137b88f`, CM blob `47f8eb0ef90a773e2dd4dbacdae79758ca5af074`. Runs in `~/ilk-lanes/cm-front3/parity01` on tosh and cake. Use `--backend cpu` for the [driver](../../shatter/front3.py); default NumPy.

```sh
nice -n 10 ilk-python proto/amtflow/shatter/front3_backend_check.py parity01
nice -n 10 ilk-python proto/amtflow/shatter/front3_time_check.py --backend cpu
nice -n 10 ilk-python proto/amtflow/shatter/front3_energy_check.py
```

## Results

[Whole-run test](../../shatter/front3_backend_check.py): same-host exact displacement and velocity at all 81 states for each of paired, left and right. All 41 velocity frames per run reloaded exactly with identical viewer payloads. Mixed backends and changed library digests rejected. Original `front3/1` comparison also replayed on tosh. Forced rate overflow stopped at step 3, node (0,4,4), x velocity. Both implementations saved the exact step-2 state in a `.failed.npz` file instead of publishing an incomplete replay.

| Host | First CPU build + load | Evolution NumPy → CPU | Compressed record NumPy → CPU | Peak worker RSS MiB NumPy → CPU |
|---|---:|---:|---:|---:|
| tosh, GCC 16.2.1 | 131 ms | 216 → 68 ms | 685 → 550 ms | 105.3 → 106.0 |
| cake, Apple clang 21 | 130 ms | 107 → 36 ms | 399 → 334 ms | 119.4 → 117.4 |

Medians of three different drive configurations per backend, one run each. Record includes evolution, allocation, compression and close; excludes printing, rendering, comparison and durable flush. RSS is process high water, not state size. These small shared-host measurements are indicative; the [kernel-only benchmark](../../shatter/front3_cpu_check.py) does not measure recording.

[Time refinement](../../shatter/front3_time_check.py) passed unchanged against NumPy RK4 on the fixed 7³ lattice; largest finest-step relative maximum error `2.10e-4` (velocity at time 8). The [discrete energy check](../../shatter/front3_energy_check.py) on the 13³ NumPy fixture gave relative balance error and post-release drift `2.02e-16` on both hosts. Omitting the Verlet correction gave drift `6.83e-3`. This checks numerical work on the interior, not the physical stress-energy law or a cavitation transition.
