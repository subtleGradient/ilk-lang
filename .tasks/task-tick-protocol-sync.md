---
id: task-tick-protocol-sync
level: low
status: pending
blocked_by: ["task-tick-laws"]
---

# Sync the generator and baselines with the final `tick` laws

[task-tick-baseline](task-tick-baseline.md) built the load generator against the provisional protocol in [task-tick](task-tick.md).
When the laws land, change [protocol.h](../proto/tick.ilk/baseline/protocol.h) (request, status, chunk format, period, `tick_parse`) and the matching
constants at the top of `server.js` and `trivial_server.c`; `loadgen.c` should not need to change. Also decide whether `tick` listens on one port or several
(the generator needs several past ~17 000 clients per source address; see the baseline Evidence), and whether the timestamp is the scheduled tick (it is,
today: lateness reads timer lateness too).

Done when `loadgen` runs unchanged against the Python reference of the laws and against `server.js`, and the Node/Bun table is re-run if the protocol changed the work per update.
