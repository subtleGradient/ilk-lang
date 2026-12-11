---
id: task-tick-protocol-sync
level: low
status: done
blocked_by: ["task-tick-laws"]
---

# Sync the generator and baselines with the final `tick` laws

[task-tick-baseline](task-tick-baseline.md) built the load generator against the provisional protocol in [task-tick](task-tick.md).
When the laws land, change [protocol.h](../proto/tick.ilk/baseline/protocol.h) (request, status, chunk format, period, `tick_parse`) and the matching
constants at the top of `server.js` and `trivial_server.c`; `loadgen.c` should not need to change. Also decide whether `tick` listens on one port or several
(the generator needs several past ~17 000 clients per source address; see the baseline Evidence), and whether the timestamp is the scheduled tick (it is,
today: lateness reads timer lateness too).

Done when `loadgen` runs unchanged against the Python reference of the laws and against `server.js`, and the Node/Bun table is re-run if the protocol changed the work per update.

## Evidence (2026-12-11, lane/tick-a64, Claude Opus 5.5)

**Done.** The generator speaks the final laws; `loadgen.c` did not change.

- [protocol.h](../proto/tick.ilk/baseline/protocol.h): the update is now `<script>t("TTTTTTTTTT","CCCCC")</script>` LF (10 and 5
  digits, strings), `tick_parse` checks the digit counts and the whole payload, and returns `T * 1000` as the tick's ms.
  `server.js` sends the laws' page, headers it can set, the update format and the laws' 404 body (Node still adds `Date`,
  `Connection`, `Keep-Alive`: "as closely as Node allows"); `trivial_server.c` the update format.
- **Ports:** the laws settled it: 8 listeners, 8080-8087 (README, "ports"). The scripts already take `-p a,b,...`;
  `ramp-remote.sh` keeps 18080-18087 as its default for Node, and a `tick` run passes `PORTS=8080,...,8087`.
- **The timestamp:** the laws put `clock_gettime(CLOCK_REALTIME).tv_sec` at the tick in the chunk, not a scheduled time,
  and fix no timer phase. So lateness = receive time minus `T` s is the tick's lateness only for a server whose timer
  fires on whole realtime seconds. Decision (a measurement convention, not a law): servers arm their timer there.
  server.js already schedules on whole seconds; the reference now arms its timerfd for the next whole second + 1 ms
  ([tick_ref.py](../proto/tick.ilk/ref/tick_ref.py)), and the AArch64 `tick` does the same at setup.
- **Work per update:** unchanged (one write of one chunk: 47 bytes now, 45 to 49 before), so the tosh Node/Bun table
  stands. The renegade Node rows are re-run with the new protocol in [task-tick-a64](task-tick-a64.md), beside `tick`.
- **Run** (tosh, `tools/ilk-remote tosh --lane tick-a64 -- proto/tick.ilk/baseline/sync_check.sh`, a private network
  namespace, 200 clients, 4 s window): the reference HELD (late p50/p99 2.9/8.8 ms), server.js under Node v26.13.0 HELD
  (13.5/21.2 ms), trivial_server HELD (7.7/9.6 ms); every client got exactly 4 updates.
