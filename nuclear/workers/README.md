# One-shot spectroscopy workers

From the repository root, run `tools/nuclear-workers starter`. This schedules the public H 1S–2S starter: a C qualification followed by separate C, F and U method jobs on **each** eligible inventory node. The two copies support a portability comparison; they do not count as two independent observations. This request does not run deuterium cases, score a new prediction or publish case receipts.

## Integration and recovery

```sh
python3 -B nuclear/workers/test_synthetic.py
tools/nuclear-workers starter --batch starter-live
cat .ilk-remote/nuclear-workers/starter-live/summary.json
```

The live run requires Git, Python 3, SSH and rsync on the coordinator and the [ilk-remote prerequisites](../../tools/README.md) plus a C99 compiler on each worker. Expect exit 0, `missing: []`, and four distinct completed entries on both cake and tosh. To exercise partial completion, **use a new batch name**:

```sh
tools/nuclear-workers starter --batch outage-demo --offline cake
# Expected exit 1; tosh complete, cake/qualify, cake/C, cake/F, cake/U missing.
cat .ilk-remote/nuclear-workers/outage-demo/summary.json
tools/nuclear-workers starter --batch outage-demo
# Expected exit 0; compare tosh attempt IDs, which must be unchanged.
tools/nuclear-workers starter --batch outage-demo
# Both sets complete; validates receipts without contacting either worker.
```

`--offline` suppresses contact with that inventory node; it does not invalidate accepted results. Real identity, transport, fetch, qualification and validation failures are also missing work and return nonzero. The coordinator does one pass, never loops on a failed job, and never substitutes gold. A new batch name requests fresh evidence. A repeated name resumes by node, job, frozen source, payload and registered answers, not by the mere presence of a directory.

## Evidence

* Source: `H-A6-replay-v1/native/hpilot.c`, SHA-256 `3f94fa83330a7e5eee66178f5699e3679a657e18f99144b1f615a8e78fee8ff6` at `567bc39`. Each dispatch uses `ilk-python`, checks `ilk align proto/common.ilk`, queries the compiler, and builds and executes the actual unmetered and metered C99 binaries. Qualification proves **only** this runtime and tier. Every workload repeats these checks. Unsupported tiers stay missing.
* Replay tolerance is **zero** on science fields: compare parsed JSON (including hex binary64 answers, grid diagnostics, warm primer, all samples and both count vectors) to registered tosh output, whose hash is pinned in the coordinator. Cake and tosh originally agreed on these fields; see the [case receipts](../cases/H-A6-replay-v1/receipts/). Wall times are measured per platform; a zero inner-clock tick remains zero. Summary gas uses the frozen schedule (divide costs four; all other counted operations cost one).
* `.ilk-remote/nuclear-workers/BATCH/NODE/JOB/UUID/` contains the fetched report, source, and both binaries. Never execute the fetched binaries locally. Sibling `.log`, `.transport.json` and `.accepted.json` record the transport output, its exit status, and the accepted report digest. The coordinator checks both executable digests, source and payload hashes, exact commands, return codes and outputs before accepting or skipping. Failed and damaged attempts remain available; a retry gets a different UUID. The coordinator can recover a verified fetch after interruption between recording transport success and accepting it. Without a recorded transport status it must retry.
* `summary.json` describes the last finished invocation, with host, platform, toolchain, attempt, science output, gas, cold and warm times, and missing work. A coordinator lock covers all batches/worktrees of this Git repository on this coordinator. Jobs run serially (at most one per host). Use one coordinating checkout/machine; independent clones do not share that lock. Every call uses a fresh `nw-UUID` lane with `--rm --no-merge --fetch <unique-directory>`. `ilk-remote` excludes `.ilk-remote/` from uploads. Interrupted transport can leave its UUID lane on the worker: inspect with `tools/ilk-remote ls HOST` before using `tools/ilk-remote clean HOST nw-UUID`.

## Onboard a worker

`omnik` access was not tested here. Check it explicitly:

```sh
ssh -oBatchMode=yes -oConnectTimeout=8 omnik 'hostname -s; uname -sm; command -v cc'
```

If unreachable, report the SSH error and leave its work missing. Once reachable, add one entry to a copy of `inventory.json`, e.g. `{"node":"omnik","ssh":"omnik","concurrency":1,"command_seconds":90}`. `node` must match the remote short hostname; `ssh` may be `user@alias`. `command_seconds` (1–600) limits each remote probe/build/solver command; SSH/bootstrap/transfer time is separate. Only concurrency 1 is supported. Gold is excluded by inventory name, SSH target, SSH config destination, and remote hostname. No daemon or configuration install is needed:

```sh
tools/nuclear-workers starter --inventory /path/to/extended-inventory.json --batch starter-live
```

Existing validated jobs stay complete. The new node gets its own evidence only after qualification; no hostname list or frozen case changes are needed.

Integration on 2026-12-06: the [four summaries](evidence/) show forced cake outage,
resumption, cache-only pass, then successful addition of omnik via
[inventory-with-omnik.json](inventory-with-omnik.json). The SSH check and C99
qualification succeeded; the earlier access uncertainty in the proposed procedure
is resolved for this batch. No new physics observation is implied.
