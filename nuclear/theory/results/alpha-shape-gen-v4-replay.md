# V4 validation on exposed M05 cores

## Handoff (paused 2026-12-08)

**State.** The lane is paused on Tom's request. No forecast preregistration exists, no target has been
generated, and no measured target value has been read. The current method is the
[v4 rule](alpha-shape-gen-search-rule-v4.md) (`56378ae`; code `ba676c3`). v4 is v3 plus a double-precision
polish, applied when a fit found with the FP32 GPU gradient fails the double certificate. Everything tests
M05 at **`03af72a` only**. Upstream `22b2b43` changes the energy (the P_tan unit step), so none of these
receipts carry over to it.

**Validated.**

- **4–9 α:** v4 is restart-confirmed with v2's memberships and lands within +0.00004 MeV of the v2 best
  (table below). No polish was needed.
- **⁴⁰Ca (10 α), replay-only:** v4 fixed v3's numerical failure. Start 4's certificate went from 0.061 to
  0.018 MeV/fm after one polish. At the [8-start checkpoint](alpha-shape-gen-v4-calcium/checkpoint-08.json)
  all 8 starts are accepted. The status is `needs_more_starts`: the best basin, −396.112216 MeV, has starts
  0 and 5, and a second shape lies only 0.0038 MeV higher. Starts 8–11 were killed mid-run on pause and
  their partials discarded.
- **13 and 14 α under v4:** not run. The 14 α panel on cake was killed before any start finished. The v3
  data for them is in the [v3 replay](alpha-shape-gen-v3-replay.md).
- **History:** the v2 history is in the [v2 replay](alpha-shape-gen-v2-replay.md), the v3 history in the v3
  replay.

**Next: the forecast prereg for ⁴⁴Ti (11 α) and ⁴⁸Cr (12 α), with caps.**

1. Commit `nuclear/theory/results/alpha-shape-gen-panel.json` (`{"counts": [11, 12]}`) and
   `alpha-shape-gen-prereg.md` **before any target run**. The scorer checks that the prereg commit precedes
   the forecast commit.
2. In the prereg, state per count:
   - host and engine
   - concurrency
   - a search wall budget (`--budget-s`, a checkpoint-level cost stop)
   - a hard kill cap, after which the count enters as `unresolved`, "cost stop"
   - the M05 `03af72a` scope note
3. Size the budgets from the exposed costs:

   | Count | Host / engine | Starts | Time |
   |---|---|---|---|
   | 10 α (v4) | tosh GTX 1080, 4 starts at a time, 2 threads each | 8 | 1,824 s elapsed, 6,371 s summed |
   | 13 α (v3) | same | single starts | 2.7–4.2 ks per start |
   | 14 α (v3) | cake Metal | single starts | 2.2 ks to more than 8.9 ks per start |

   Near-degenerate basins, as in ⁴⁰Ca, mean 12 or more starts are realistic.
4. After the runs, assemble with [`alpha_shape_gen_v3_forecast.py`](../machines/alpha_shape_gen_v3_forecast.py)
   (`--dir 11 DIR --dir 12 DIR [--capped N]`). Commit the forecast, then score with
   [`alpha_shape_gen_score.py`](../machines/alpha_shape_gen_score.py) `PREREG_COMMIT FORECAST_COMMIT OUT`.

**How to resume.** Run from a clean detached worktree with M05 pinned. The shared worktree can hold other
workers' uncommitted edits, and `ilk-remote` syncs uncommitted files.

```sh
git worktree add --detach "$W" lane/nuclear && cd "$W"
git checkout 86e671b -- repos/asymmetric-tensor     # the 03af72a subtree; do not commit this
sha256sum "repos/asymmetric-tensor/Nuclear Geometry/trefoil_05_supernucleon_periodic_ladder.py"  # f49585c1…
# Finish the 40Ca checkpoint at 12 starts (resumes from the committed seeds 0-7):
tools/ilk-remote tosh --lane alpha-v4 --detach -- bash -c 'cd nuclear/theory/machines && \
  $HOME/ilk-lanes/.venv-gpuproj/bin/python alpha_shape_gen_v3_panel.py 10 ../results/alpha-shape-gen-v4-calcium \
  --method v4 --fast-receipt ../results/alpha-shape-gen-fast-tosh-v3.json --jobs 4 --threads 2 --engine gpu'
```

On cake, use `ilk-python` with `--fast-receipt ../results/alpha-shape-gen-fast-cake-v3.json --engine auto`.
Both [cake](alpha-shape-gen-fast-cake-v3.json) and [tosh](alpha-shape-gen-fast-tosh-v3.json) receipts
qualify binding `4bde8ae7`, which `09baab5` pinned for everyone. The rule hashes `97842a2`/`d5ce678` (v3) and
`56378ae` (v4) are accepted by the [pool](../machines/alpha_shape_gen_pool.py).

## Validation, 4–9 α

These ran on cake with engine `auto`, 4 starts at a time, 1 thread each. Endpoints are identical to the
[v3 replay](alpha-shape-gen-v3-replay.md), because no polish triggered. Energies are \(E_\mathrm{LOCV4}\) in
MeV. The objective is UPSTREAM-EXACT; the search numerics are OURS.

| Core | Best basin / tried | V4 best | \(r_\mathrm{ch}\) (fm) | Δ vs v2 best | Gap | Elapsed / summed search (s) | Fine (s) |
|---|---:|---:|---:|---:|---:|---:|---:|
| [¹⁶O](alpha-shape-gen-v4-oxygen/checkpoint-08.json) | 8/8 | −132.600768 | 2.56142 | −0.000011 | none | 10.1 / 22.1 | 1.0 |
| [²⁰Ne](alpha-shape-gen-v4-neon/checkpoint-08.json) | 8/8 | −165.762192 | 2.87678 | −0.000002 | none | 32.1 / 91.0 | 0.9 |
| [²⁴Mg](alpha-shape-gen-v4-magnesium/checkpoint-08.json) | 8/8 | −200.646236 | 2.98163 | −0.000066 | none | 88.3 / 237.6 | 1.8 |
| [²⁸Si](alpha-shape-gen-v4-silicon/checkpoint-08.json) | 5/8, vertex and mixed | −245.422513 | 3.07179 | −0.000204 | 4.248496 | 172.7 / 562.3 | 0.2 |
| [³²S](alpha-shape-gen-v4-sulfur/checkpoint-08.json) | 3/8, compact and mixed | −285.358428 | 3.09154 | +0.000038 | 5.716135 | 215.0 / 677.1 | 9.4 |
| [³⁶Ar](alpha-shape-gen-v4-argon/checkpoint-08.json) | 3/8, compact and vertex | −336.863527 | 3.10100 | −0.000648 | 20.564181 | 526.5 / 1,907.6 | 12.6 |
| [⁴⁰Ca](alpha-shape-gen-v4-calcium/checkpoint-08.json) | 2/8 (needs more starts) | −396.112216 (upper bound) | 3.13909 | no v2 result | 0.003838 | 1,824.1 / 6,370.9 (tosh GPU) | 228.5 |

All six counts with a v2 result pass the v4 criterion (≤ 0.01 MeV above v2, restart-confirmed).
