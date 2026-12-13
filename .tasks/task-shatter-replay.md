---
id: task-shatter-replay
level: medium
status: done
blocked_by: ["task-shatter-record", "task-shatter-store", "task-shatter-replay-tool"]
---

# What we keep: recipes, tiers, eviction and replay

[COLLIDER-PLAN.md](../proto/amtflow/COLLIDER-PLAN.md) §6. Done when every run is a checked recipe, the store evicts by its rule within its caps, and one flagged run has been replayed in the tool.

The [viewer checks](task-shatter-replay-tool.md) used a compact archive directly. Verify the full path with a flagged diagnostic run: ingest, exercise eviction under the cap, resolve through the store, regenerate in the viewer and compare against the original run identity and samples. Keep the [store's production limits](../proto/amtflow/STORE3.md) explicit.

## Evidence — 2026-12-12

[`store_check.sh`](../proto/amtstream/replay/store_check.sh), on tosh (nice, one thread, lane `amt-viewer`, disposable data), all PASS:

* The MEET diagnostic, flagged (failure + control, pre-run probability .5), was ingested with seven replicas into a scaled
  tosh store. T2 reached 30,897,888 of a 31,000,000 cap, over its 85% watermark. `settle` demoted `000002` then `000000`
  (the .999 and .95 replicas) by surprise per GB; the flagged run stayed in T2; afterwards usage was (12,471, 21,448,
  23,173,416) bytes, within caps. The receipt carries the flag and its reason.
* Resolved through the store into viewer archives: the flagged key from its T2 epoch, both evicted keys regenerated from
  their T0 recipe alone, each reproducing the receipt's state digest first. Each was reconstructed in `stored`,
  `checkpoint` and `recipe` modes; every run verified and ended ok. Recipe hash and state digest equal the receipt's, and
  all 111 (stored) and 265 (checkpoint) chunk sha256 values equal the original run's reconstruction. Regeneration checks:
  8 from the checkpoint, 17 from the recipe, all exact. The original compact run was byte-identical afterwards.
* In headless Chromium at 390 px and 1280 px, the viewer listed the store-resolved archive with the store's recipe hash and
  18 stored steps, regenerated it on request, and opened a run whose recipe and state digest equal the receipt, with 8 of 8
  states exact and the control banner shown. `check.sh` (viewer) still passes.

**Limits kept explicit.** Scaled caps and replicas test ranking and mechanism, not production capacity or independent
evidence. Single-writer, fresh store, same host and build; production caps (tosh 20/130/250 GB, cake 0/5/5 GB) and
concurrent intake remain untested, as in [STORE3](../proto/amtflow/STORE3.md). Only cake's side was not rerun.
