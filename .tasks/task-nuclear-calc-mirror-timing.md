---
id: task-nuclear-calc-mirror-timing
level: low
status: done
blocked_by: []
---

# Time the mirror-displacement kernel before funding a solve

[Synthesis §3](../log/2026/12/2026-12-07-astrapair-gan-working-calculators/FINAL.md).
¹³C/¹³N first. Load `temp.py` definitions through line 2476 without `main()`, build the
species-exchanged packets, and time diagonal and off-diagonal tiles on cake or tosh. This tests
the draft kernel, not V3.4. Stop as unresolved if the full refined run would swap or exceed four
wall-hours per pair. Comparator to beat later: interpolation MAE 13.866 keV on the same pairs.

Done when a timing receipt (host, tiles, s/tile, memory, projected total) and a go/no-go are
recorded. No binding-energy comparison in this task.

## Evidence

Receipt and verdict: [mirror-timing.md](../nuclear/theory/results/mirror-timing.md).
**No-go: unresolved (budget stop).** No solve was run and no binding energy was computed.

- `temp.py` is byte-identical at `d2bda8d` (via `8ae18a7`) and `01ada1f` (sha256
  `8fdf34e9…`). Lines 1–2476 were executed without `main()`; the cut's sha256 `d188b780…`
  matches the replay receipt.
- Code: `nuclear/theory/machines/mirror_timing.py` (tile probe plus a `run_full_k_cov`
  cross-check) and `mirror_timing_pool.py` (concurrent workers). Raw JSON is in
  `nuclear/theory/results/mirror-timing-work/`.
- Hosts: cake (Apple M4, 24 GiB) and tosh (i7-7700K, 31 GiB), via
  `tools/ilk-remote --lane mirror-timing[-c2] --no-merge`. Other workers' jobs were running
  on both hosts.
- Doubled grid: 4,608 orientations, 64 tiles of 72 per packet pair.
- s/tile on cake: 3.1–3.4 in one process (diagonal ≈ off-diagonal); 1.12–1.26 aggregate
  with 4 workers × 1 thread (11.3 GiB peak in total); 1.37–1.50 with 7 workers (18.6 GiB).
  The real `run_full_k_cov` at the default grid ran at 4.50 (¹³C) and 4.28 (¹³N) s/tile
  under rising load. Tosh: 11.9 s/tile with 1 worker, 7.3–7.9 aggregate with 4 workers.
- Projected wall time per pair on cake with 4 workers: FINAL's 7,040-tile floor takes
  2.2–3.6 h. The minimal complete ladder (11 packets, 9,744 tiles) takes 3.0–5.0 h; the
  literal ladder (17 packets, 22,272 tiles) takes 6.9–11.4 h. This exceeds four hours or
  passes only without margin, so the result is a no-go.
- Open: a full-builder rerun on an idle cake; freezing the ladder at ≤11 packets before
  funding; timing ¹⁴C/¹⁴O separately.
