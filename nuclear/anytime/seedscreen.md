# No-model seed screen for the M05 α-centre search: paused, no results

**Status: paused on 2026-12-08 by the orchestrator (change of direction). No comparison has run and there is no
verdict.** This is the follow-up proposed in [diffseed.md](diffseed.md#next-best-step). Provenance: OURS (screen
and accounting) on M05 `03af72a`.

## What exists

- [seedscreen.py](seedscreen.py), with the wrapper [seedscreen.sh](seedscreen.sh):
  - `screen`: scores v2 seeds 1000–5095 at Euler order 10 on the GPU (FP32), confirms the best 32 in double with
    m05core, and keeps 8 diverse ones.
  - `search`: runs the unchanged v4 start (`alpha_shape_gen_v4.run_start`) from a given seed index, then the
    frozen pool fine check. A screened start is an ordinary v2 seed of higher index, so nothing is patched.
  - `batch`: `screen:N`, `pair:N:K` (K screened and K plain starts, interleaved) and `top:N:K`.
- Exposed counts only (4–10, 13, 14); the script refuses others.
- No report script yet.

## What ran

Only a smoke test: `screen` with 256 samples for 4 and 9 α on cake and tosh. Each run stopped with a `TypeError` in
the final print line of `screen`. That line is fixed in the committed file, **and the fix has not been rerun**.
`search` has never run. No outputs were kept; the `seedscreen` lanes on both hosts are removed.

## How to resume

1. Make a detached worktree and restore the pinned upstream there (never commit the restore):
   `git checkout 39e97a1 -- repos/asymmetric-tensor`.
2. Smoke test again, then run `search` once:

```sh
R=nuclear/theory/results; D=nuclear/anytime/seedscreen_runs
tools/ilk-remote cake --lane seedscreen --no-merge -- nuclear/anytime/seedscreen.sh batch $D/smoke \
  --fast-receipt $R/alpha-shape-gen-fast-cake-v3.json --samples 256 screen:4 top:4:1
```

3. Planned run (use `--detach`; the default `--jobs 2 --threads 1` keeps to 2 CPU threads per host):
   - cake: `pair:4:8 pair:5:8 pair:6:8 pair:7:8 pair:8:8 pair:9:8 pair:10:8`, 4096 samples
   - 13 and 14 α: `top:13:2 top:14:2` if affordable
   - tosh: use `alpha-shape-gen-fast-tosh-v3.json`. The screen caps its GPU batch at 0.4 GB there, because the
     card is shared.
4. Write the report:
   - Cost of each arm: screen wall plus process wall of each start.
   - Hits at K = 2, 4, 8 as prefixes of the screened order, with the agreeing families.
   - Reference basins: the confirmed v2/v3 checkpoints for 4–9 α. 10, 13 and 14 α are replay only.
   - Plain v4 compared at equal wall time.
