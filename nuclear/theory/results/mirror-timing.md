# Mirror-displacement kernel (¹³C/¹³N): timing receipt

**Verdict: no-go. Record the mirror calculator as *unresolved (budget stop)*; do not fund
the 2–4 development days yet.** The cheapest complete refined run I can define for ¹³C/¹³N
projects to **3.0–5.0 wall-hours** on cake with 4 workers. The low end depends on an idle host
I could not get. The real builder ran 1.4–1.5× slower than the tile samples under the load I
actually saw. A literal reading of the refinement ladder projects to **6.9–11.4 h**, and tosh
runs about 6× slower than cake. No reading clears four wall-hours per pair with margin. This
was a timing test only. Nothing here was solved, and no binding energy was computed or
compared with data.

Task: [task-nuclear-calc-mirror-timing](../../../.tasks/task-nuclear-calc-mirror-timing.md).
Spec: [FINAL.md §3](../../../log/2026/12/2026-12-07-astrapair-gan-working-calculators/FINAL.md).

## What was timed

- **Source.** `repos/asymmetric-tensor/Nuclear Geometry/temp.py`, sha256 `8fdf34e9…fa29`. It
  is **byte-identical** at the old pin `d2bda8d` (read from local `8ae18a7`) and at the current
  `01ada1f`, so the two-revision split doesn't apply to this file. Lines 2477–2493 are a
  pasted console log, so lines 1–2476 are executed with `__name__ != "__main__"`. `main()`
  never runs. The sha256 of the cut, `d188b780…6964`, matches the `sha256_run` of the
  [cake replay receipt](../../upstream/replay/cb149d3/cake/temp.receipt.txt).
- **Packets.** The five bounded-width ¹³C packets from temp.py 2223–2243 (engine and `sig_a0`
  from 1713–1725 and 1764–1766). These are `main()` locals, so
  [`mirror_timing.py`](../machines/mirror_timing.py) reproduces them line for line. For ¹³N,
  protons and neutrons are exchanged packet by packet; widths and spinors move with their
  packets. `prep_config` (471–479) already recentres on the mass-weighted centre with
  M_P and M_N.
- **Tile.** One call each to `slater_ie_covariant`, `delta_t_box_unified` and `r2_ilam_cov`
  on 72 orientations of one packet pair. This is the body of `run_full_k_cov` 1684–1699.
  Flags: `need_c3=True, nc_box=6, include_tan=True`; IE4 kept, as FINAL specifies.
  **Discrepancy:** upstream `main()` builds ¹³C with `use_ie4=False` (2244, positional).
  `slater_ie_covariant` computes both Hamiltonians in one pass (1350–1352), so the flag does
  not change cost.
- **Doubled grid.** `n_az` 6→12 and `n_b_half` 4→8 give 4,608 orientations, which is 64
  tiles per packet pair (step 72, line 1680). The upstream default grid is 576 orientations,
  or 8 tiles.

## Measurements

| host, CPU | run | s/tile (diagonal / off-diagonal) | peak RSS | load (1-min, start→end) |
|---|---|---|---|---|
| cake, Apple M4, 10 cores, 24 GiB, Py 3.14.10, NumPy 2.5.4 | 1 process, default threads, 24 tiles | ¹³C 3.11 / 3.16; ¹³N 3.44 / 3.36 | 2.90 GiB | 7.2→8.7 |
| cake | 1 process, 1 thread, 12 tiles | 3.60 / 3.21 (mean 3.40) | 2.73 GiB | 5.3→3.8 |
| cake | **4 processes × 1 thread, 48 tiles** | per worker 4.66 / 4.28; **aggregate 1.12** (mean÷4), **1.26** (pool wall 65.7 s ÷ 52 tiles incl. warm-up) | 11.3 GiB total | 3.8→11.5 |
| cake | 7 processes × 1 thread, 84 tiles | per worker 10.3 / 8.9; aggregate 1.37 (mean÷7), 1.50 (wall) | 18.6 GiB total | 11.5→14.5 |
| cake | real `run_full_k_cov`, upstream default grid, 120 tiles each, 1 thread | ¹³C 539.5 s = **4.50**/tile; ¹³N 513.5 s = **4.28**/tile (same process: tile sample 3.07) | 3.16 GiB | 8.2→62.1 |
| tosh, i7-7700K, 4C/8T, 31 GiB, Py 3.12.16, NumPy 2.5.5, OpenBLAS | 1 process, 1 thread, 12 tiles | 11.3 / 12.5 | 1.60 GiB | 4.4→9.2 |
| tosh | 4 processes × 1 thread, 48 tiles | per worker 27.7 / 30.5; aggregate 7.28 (mean÷4), 7.90 (wall) | 6.4 GiB total | 9.2→20.2 |
| tosh | smoke test, 1 process, default threads (8), 4 tiles | 36–50 | 1.61 GiB | 2.9→17.1 |

- Neither host was idle. During the cake runs another worker's `m04_two_revision.py` was
  using about one core the whole time. In the last ~2 minutes of the full-builder check an
  `alpha_gas_3b.py` fit was using 880% CPU. On tosh, `m04_two_revision.py`,
  `m05_numerics.py` and `anchor_slater_run.py` were running. Every number above was measured
  under that load.
- Diagonal and off-diagonal tiles cost the same within noise. Every array shape is fixed by
  the nucleon counts and the 72-orientation slice. ¹³N runs about 6–11% slower than ¹³C.
- Extra BLAS threads don't help: cake's default threads ≈ 1 thread. On tosh, 8 OpenBLAS
  threads made it worse (36–50 s against 11–12 s). Speed has to come from running tiles in
  separate processes.
- Engine init, `prep_config` and `orb_f_mats`, the warm-up tile and the K-projection einsums
  each cost well under one tile per nucleus.
- **Not resolved:** the real builder ran 1.39–1.46× slower per tile than the tile samples
  in the same process. The builder adds no other heavy work (the projection einsums are
  2×2×576). The load rose from 8 to 62 during that run, so contention is the likely cause,
  but I didn't separate it out. The pessimistic projection applies this ratio.
- Memory: about 2.5–3.2 GiB RSS per worker on macOS and about 1.6 GiB on Linux. With 4
  workers, cake used 11.3 GiB of 24 GiB and tosh 6.4 GiB of 31 GiB. Seven workers on cake
  used 18.6 GiB. No swap was observed. A=14 (8×8 same-species minors) was not measured.

## Projection for one pair (¹³C + ¹³N), cake, 4 workers

Rates: optimistic **1.117** s/tile (mean÷4), wall-based **1.263**, pessimistic **1.850**
(wall-based × the 1.46 builder ratio).

| scenario | tiles | optimistic | wall-based | pessimistic |
|---|---:|---:|---:|---:|
| A. FINAL's floor: 10 packets/nucleus, doubled grid only, no checks | 7,040 | 2.19 h | 2.47 h | 3.62 h |
| B. Minimal complete ladder (ours): 5 packets + 4 radial midpoints + 1 valence packet at 4 fm + 1 at 8 fm = 11 nested packets; base + doubled grid (72 tiles/pair); norm cuts reuse matrices; charge-symmetric null on the base basis and grid (240 tiles) | 9,744 | 3.02 h | 3.42 h | **5.01 h** |
| C. Literal ladder (ours): 4 midpoints plus 4 fm and 8 fm packets on each of the 4 distinct valence directions = 17 packets; otherwise as B | 22,272 | 6.91 h | 7.81 h | 11.44 h |

For comparison, scenario A takes 6.0–6.7 h in a single process on cake (3.07–3.40 s/tile).
On tosh with 4 workers it takes 15.5 h, and B takes 21.4 h. Even A uses 55–90% of the four
hours before any of FINAL's checks. FINAL's 2.05 s/tile allowance holds only for aggregate
throughput across several processes, not for a single tile.

## Go / no-go

**No-go, unresolved (budget).** By FINAL's rule the run must not exceed four wall-hours per
pair. Scenario B passes only at the optimistic or wall-based rate on a quiet cake. It fails
at the rate the real builder achieved under today's shared load. Scenario C fails at every
rate. A budget stop says nothing about mirror physics.

What would change this, and should be decided before anyone reruns it:

1. Repeat the full-builder check on an idle cake. If it matches the tile rate (≤1.3 s/tile
   aggregate with 4 workers), scenario B projects to about 3.4 h.
2. Freeze the refinement ladder at ≤11 nested packets per nucleus *before* scoring, and
   reuse sub-basis and norm-cut matrices. At the wall-based rate 12 packets already exceeds
   four hours (11,472 tiles, 4.02 h). With 13 packets it exceeds even the optimistic rate
   (13,344 tiles, 4.14 h).
3. Only then fund the 2–4 days. ¹⁴C/¹⁴O must be timed separately because A=14 arrays are
   larger.

## Reproduce

```sh
tools/ilk-remote --lane mirror-timing --no-merge cake -- \
  ilk-python nuclear/theory/machines/mirror_timing.py --out /tmp/mt.json        # 24 tiles, about 90 s
tools/ilk-remote --lane mirror-timing --no-merge cake -- \
  ilk-python nuclear/theory/machines/mirror_timing_pool.py --workers 4 --threads 1 --out /tmp/p4.json
#   add --full-default 13C 13N to mirror_timing.py for the builder cross-check (about 18 min)
```

Raw JSON for every row, including per-tile times and per-worker files, is in
[`mirror-timing-work/`](mirror-timing-work/). Use a separate `--lane` and `--no-merge`: the
shared lane directory is rsynced with `--delete` by other workers, and this probe writes no
ledger records.
