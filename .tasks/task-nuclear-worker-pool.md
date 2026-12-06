---
id: task-nuclear-worker-pool
level: low
status: in-progress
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
