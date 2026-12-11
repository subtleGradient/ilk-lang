---
id: task-tick-baseline
level: low
status: done
blocked_by: []
---

# Node.js baseline and a load generator

- A Node.js `tick` that follows the same laws as closely as Node allows, written the ordinary idiomatic way (no exotic tuning), plus a Bun one if cheap.
- A load generator in C (epoll, no libc dependency beyond the usual), that holds N streaming clients, spreads them over loopback addresses so ports
  don't run out, and reports: clients held, updates received per client, update lateness (p50, p99, max), server RSS and CPU.
- A ramp: raise N until a law breaks (late updates, dropped clients, refused connections) or memory runs out, then report the highest N that held.

Run on tosh, keeping the load generator on its own CPUs. Done when the baseline numbers are in Evidence with exact versions and settings, and the
generator runs unchanged against any `tick`.

## Evidence (2026-12-11)

Everything lives in [proto/tick.ilk/baseline/](../proto/tick.ilk/baseline/README.md) (generator, servers, scripts, `out/*.json`, one file per step).

**Honest status: done, with one open edge.** The generator and both baselines are measured. The protocol is still the provisional one from
[task-tick](task-tick.md) (the laws had not landed), so "runs unchanged against any `tick`" is shown against Node, Bun and a C server, not yet
against the final laws: [task-tick-protocol-sync](task-tick-protocol-sync.md) holds that. No tuned (root) numbers yet; see the end.

**Versions and settings.** tosh: i7-7700K, 8 CPUs, Linux 7.3.6-11-omarchy, governor `powersave` (left as is), gcc 16.2.1 `-O2`, Node v26.13.0
(linux-x64), Bun 1.4.5. renegade: Firefly RK3328, 4x A53, Linux 6.18.43-current-rockchip64, governor `ondemand`, Node v26.13.0 official
`linux-arm64` tarball (sha256 `406fe3fb...a92`, checked against nodejs.org SHASUMS256) unpacked in `~`, nothing installed system-wide.
Server pinned to tosh cpus 0,1; generator to cpu 3 (renegade: no pinning). Each step is a fresh server; ramp 2000 connects/s, 3 s settle,
10 s window opened half a period after a tick, so a healthy client sees exactly 10 updates. Window lateness = receive time minus the tick's
own timestamp (the *scheduled* second, so a late timer shows up as lateness). "intact" = nobody failed, dropped or short of updates;
"held" = intact and p99 <= 100 ms.

**Baseline table.** tosh was shared: load average (1 min) before/after is in each json (2.7 to 9, other agents' work), so treat latencies as
indicative to maybe 30%; the shape (fan-out cost is linear in clients) is robust.

| server | highest N intact | highest N held (p99 <= 100 ms) | at highest intact: RSS | server CPU (of one cpu) | late p50 / p99 / max (ms) | next step, what broke |
|---|---|---|---|---|---|---|
| Node 26.13, tosh loopback | 50 000 | 5 000 (p50/p99/max 33/61/64) | 1.33 GB (idle 1.0 GB) | 56% | 353 / 701 / 737 | 60 000: 9189 connects timed out (accept stalled behind the fan-out); 70 000: also every client short of updates |
| Bun 1.4.5, tosh loopback | 40 000 | 10 000 (46/98/108) | 334 MB | 28% | 268 / 567 / 627 | 45 000: 570 clients missed an update; 50 000: 1 connect failed |
| Node 26.13, renegade over the link | 10 000 | none (500 clients: p99 113) | 246 MB (idle 245 MB) | 67% (one thread near its limit) | 293 / 629 / 688 | 11 000: 270 clients short; 15 000: 1383 never answered, server CPU 115% |

Per-step rows (N: p50/p99/max ms, RSS MB, server CPU%):
Node tosh: 1k 11/24/26 99MB 1%; 2k 18/41/45 124MB 2%; 5k 33/61/64 201MB 4%; 10k 66/144/151 253MB 9%; 20k 133/323/357 375MB 18%; 30k 204/469/518 718MB 30%; 50k 353/701/737 1332MB 56%.
Bun tosh: 1k 10/26/30 54MB 1%; 5k 26/55/58 80MB 3%; 10k 46/98/108 111MB 5%; 20k 110/256/275 175MB 13%; 30k 134/328/366 233MB 16%; 40k 268/567/627 334MB 28%.
Node renegade: 500 29/113/118 74MB 8%; 1k 62/200/211 93MB 14%; 2k 78/261/281 122MB 22%; 3k 113/283/305 135MB 25%; 5k 149/331/354 190MB 32%; 7k 253/541/595 214MB 52%; 10k 293/629/688 246MB 67%.
Memory per client above the idle floor: Node about 20 kB (tosh, 50k), Bun about 7 kB, Node on arm64 about 17 kB. RSS is process RSS only; the kernel's socket memory is extra and not counted.

**What breaks first, in every case, is lateness, not memory:** the server writes to each client in turn, so the last client of a tick is
roughly N x (cost of one `write`) late: Node and Bun about 15 us per client on tosh (loopback, where the kernel also runs the
receiver's side of the write), about 60 us per client on the A53 (688 ms for 10 000). Past ~1 s of fan-out the ticks overlap and updates go missing.
Connect timeouts at high N are the accept queue (`ListenOverflows` climbed on tosh, listen backlog 4096) overflowing while the server is
busy fanning out; the generator's ramp rate matters there, and a few connects (7 of 100 000, with a C server) still time out at 2000/s.

**The generator's own ceiling** (`ceiling.sh`: four trivial C servers on cpus 4-7, one generator on cpu 2, 1 s ticks; tosh load 4 to 9):

| clients | updates/s | generator CPU | longest loop turn | note |
|---|---|---|---|---|
| 20 000 | 20 000 | 4.4% | 0.0 ms | |
| 100 000 | 100 000 | 23 to 28% | 0.3 to 16 ms | 6 to 11 connects timed out |
| 200 000 | 200 000 to 209 000 | 55% | 10 to 23 ms | 14 timed out |
| 100 000 at 4 ticks/s | 399 000 | 96.5% | 22 ms | saturated: lateness then reads ~1 s (run of 2026-12-11 16:05 with the build before the 5000-per-address change; same loop) |

So the generator costs about 2.4 us per update on one core and saturates near **400 000 updates/s** (400 000 clients at one update a second), 8 times
what Node reaches (50 000): at the numbers above it is not the
bottleneck, and its longest event-loop turn was <= 0.3 ms through 50 000 clients (so at most that much of any lateness above is the
generator's). Lateness in the ceiling runs belongs to the trivial servers' own fan-out, not the generator. Ports: one source address held only
~17 000 connects, so loopback uses 5000 per 127.1.x.y address; a run at 20 000 on one address hung ~1500 connects (found and fixed).
Over a real NIC the generator's CPU number (0.5% at 15 000 clients) leaves out the receive softirq work, which runs on other cpus and is not
billed to it; per-update cost over the link is therefore not measured, only the loopback figure above.

**Remote runs (renegade).** Choice: **several server ports** (8: 18080 to 18087, about 17 000 connects each, so ~136 000 clients) and no
extra source addresses, because those need root on tosh; `-S BASE,COUNT` is in the generator and the exact `ip addr add` commands are in
[needs-attention-2026-12-11](blocked-by-user/needs-attention-2026-12-11.md). The `tick` server must therefore listen on a few ports
(a law/design choice for the laws lane; a single port tops out near 17 000 here). Clocks: the two hosts are NTP-synced but 1.7 ms apart; the
generator measures the offset before and after each step (UDP echo, 2000 probes, lowest-RTT 5%, min RTT 0.37 ms, spread 5 to 14 us,
drift 1.655 to 1.714 ms across the whole 25 minute run) and puts every timestamp on the server's clock (`-O`). Remote CPU/RSS come from
a sampler on renegade (`/proc`, 0.5 s, clock ticks 10 ms resolution). `ssh tosh` to renegade needed `StrictHostKeyChecking=accept-new`
once, which wrote renegade's key into tosh's `~/.ssh/known_hosts`.

**Not done / caveats.**
- Root tuning is not applied, so renegade ran at `ondemand` (Node at 500 clients already shows p99 113 ms, with the server 8% busy, which looks like
  the governor, not Node), `tcp_mem` 366 MB total, `somaxconn` 4096. Exact commands are in the needs-attention file; the renegade Node
  numbers above are the "without" half and say so. Re-run with `ramp-remote.sh node-arm64 ...` after.
- Bun was not run on renegade (not asked). No numbers between the steps (e.g. Node tosh between 50k and 60k).
- Throughput was never the limit; lateness at 1 Hz ticks is. Per-client socket buffers and the kernel's memory were not measured.
- Another lane's server was found listening on tosh :18080 during a run (a ramp briefly measured it, 60 000 clients, discarded and re-run);
  scripts now default to port 27080 and refuse to measure a process that is not the listener.
