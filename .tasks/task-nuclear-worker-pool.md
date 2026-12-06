---
id: task-nuclear-worker-pool
level: low
status: done
blocked_by: ["task-nuclear-pilot-atom"]
---

# Run nuclear cases across cake, tosh and future homelab workers

cake and tosh are the primary workers; gold is never scheduled automatically. Grow `tools/ilk-remote` only as the
physics needs it:

1. Replay the same hydrogen case on cake and tosh with identical source, constants and precision. Compare within a
   declared numerical tolerance; record gas under the same schedule and wall time per host. This is a portability
   check, not two independent confirmations of the physics.
2. A request such as "run the starter spectroscopy cases" splits into independent jobs by case and method. A
   portable CPU job can go to any qualified worker; a specialized one only to a worker with that backend. One job
   per host and one coordinator merging results, so lanes and ledger merges cannot race. If a host is offline,
   keep finished results, resume only missing work, and never fall back to gold.
3. Adding a worker (e.g. omnik) is one inventory entry: SSH alias, concurrency, local limits. A short probe checks
   its runtime and usable ILK tiers; a known hydrogen replay qualifies it. No hostname branches in the dispatcher,
   no edits to cases, no always-on daemon. An unsupported worker is reported, not assigned work.

Scientific results belong to the case; execution evidence belongs to the platform that produced it.

Done when one request runs the starter batch on cake and tosh, survives one worker being unavailable, and the
documented onboarding steps would let a new worker join without changing the request (demonstrate on omnik if it
is reachable; otherwise say so).

## Evidence

Dispatcher `9d6f532`, first three live summaries `c575332`, final `nuclear/workers/evidence/04-with-omnik.json`. `python3 -B nuclear/workers/test_synthetic.py` passed 7 tests. `tools/nuclear-workers starter --batch outage-v1 --offline cake` returned 1 with four tosh entries complete and four cake jobs missing. Without `--offline`, return 0: four unchanged tosh attempts plus four completed cake entries. Repeating it validated all eight from cache. `ssh -oBatchMode=yes -oConnectTimeout=5 omnik 'hostname -s; uname -sm; command -v cc'` returned omnik, Linux x86_64, /usr/bin/cc. Same starter request with `--inventory nuclear/workers/inventory-with-omnik.json --batch outage-v1` retained all eight and added four verified omnik entries (qualification and C/F/U), no missing jobs. Science fields match registered `567bc39` kernel output with exact tolerance on every qualified host; times are host-specific. Inventory concurrency=1, no daemon or gold fallback.
