# tick baseline: Node/Bun servers and the load generator

Part of [task-tick-baseline](../../../.tasks/task-tick-baseline.md); results are in that task's Evidence.

| file | what |
|---|---|
| `protocol.h` | **The one file that says what a `tick` server speaks** (request, status, chunk format, tick period, how to parse a chunk). Provisional, from [task-tick](../../../.tasks/task-tick.md). When `task-tick-laws` lands, change this file, and the constants at the top of `server.js` / `trivial_server.c`; `loadgen.c` itself does not change. |
| `loadgen.c` | The generator: one epoll thread, libc only. Holds N streaming clients and measures update lateness (receive time minus the chunk's own timestamp, per `read()`), updates per client, drops, refused/timed-out connects, and the server's CPU and RSS. Documented at the top of the file. Last stdout line is `RESULT {json}`; exit 0 held, 1 intact but p99 over the limit, 2 broken. |
| `server.js` | The ordinary idiomatic Node server (`node:http`, `res.write`, one `setTimeout` chain). The same file runs under Bun. `PORT` or `PORTS=a,b,c`. |
| `trivial_server.c` | Cheapest possible C tick server, only to find the generator's ceiling. `trivial_server PORT [PERIOD_MS]`. |
| `ramp.sh` | Ramp on one host (server pinned to cpus 0,1; generator to cpu 3), loopback. Fresh server per step; refuses to measure a server that is not the listener on its port. |
| `ramp-remote.sh` | Ramp a server on another host (renegade) from tosh over the link: clock offset, remote CPU/RSS sampling. |
| `ceiling.sh` | Generator ceiling test against four trivial C servers. |
| `clockoff.py`, `clockecho.py`, `procsample.py`, `sumjson.py` | Helpers for the remote run: clock offset, remote `/proc` sampler, merge. |
| `smoke.sh` | Build and a 1000-client smoke test. |
| `out/*.json` | One result per ramp step (`<label>-<N>.json`), with load average before/after. |

Commands (from the repo root; `tools/ilk-remote tosh --lane tickbase -- ...` syncs, runs on tosh and returns; add `--detach` for long runs):

```sh
tools/ilk-remote tosh --lane tickbase -- proto/tick.ilk/baseline/ramp.sh node "1000 5000 10000 20000 50000"   # or: bun
tools/ilk-remote tosh --lane tickbase -- proto/tick.ilk/baseline/ramp-remote.sh node-arm64 "500 1000 5000 10000"
tools/ilk-remote tosh --lane tickbase -- proto/tick.ilk/baseline/ceiling.sh 100000 1000      # N, tick period in ms
# against any other server, e.g. the asm one (ports must be free; PORT is 27080 by default):
taskset -c 0,1 ./tick & loadgen -p 27080 -n 20000 -P $! -c 3    # -P local server pid for CPU/RSS
```

Limits, the right way (no root): the hard `RLIMIT_NOFILE` on tosh and renegade is 524288, so the scripts do `ulimit -n $(ulimit -Hn)`
(the loadgen also raises its own soft limit to the hard limit). The 28k ephemeral-port limit is per (source address, destination address,
destination port); the generator spreads over **127.1.x.y source addresses** (5000 clients each) on loopback, and over **server ports**
(`-p a,b,c`, 8 ports on renegade) on the real link, with `-S BASE,COUNT` source addresses ready for when root adds them.
A single source address managed only ~17 000 connects here, not 28 000, hence the 5000 default.

What a result does and does not say: see the Evidence in the task.
