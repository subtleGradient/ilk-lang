---
id: task-tick-renegade
level: low
status: pending
blocked_by: ["task-tick-a64", "task-tick-baseline", "task-needs-attention-2026-12-11"]
---

# Make AArch64 `tick` as fast as possible on renegade

The user (2026-12-11): make the server as fast as possible on `renegade.local`, an ARM Linux single-board computer.

The host: Firefly ROC-RK3328-CC, four Cortex-A53 cores at 1.3 GHz (in-order, dual-issue, small caches), 4 GB, Linux 6.18 (io_uring available), eMMC,
`ondemand` governor, no compiler or Node installed, nothing else running. tosh reaches it over a dedicated gigabit link (tosh `10.42.0.1`, renegade
`10.42.0.184`), so the load generator runs on tosh and the server has renegade to itself.

"Fast" here means, in order: most concurrent streaming clients held with every update on time; least memory and CPU per client; lowest update lateness.
Measure, don't guess: perf counters if available, per-update CPU time, kernel memory per socket.

Things worth measuring, not assuming: one thread or one per core (`SO_REUSEPORT`); `write` per client against `io_uring` batches (a bigger
system-call contract to prove, so weigh it); rendering each update once and sending the same bytes to everyone; socket buffer sizes; A53-friendly
instruction choices. A faster design that breaks a law, or makes it unprovable, doesn't count: say what each choice costs the proof.

Node baseline on renegade too (a static `linux-arm64` build in `~`, not installed system-wide), same generator, same link.

Tuning the kernel (governor, `somaxconn`, file limits, extra addresses) needs root: ask through `.tasks/blocked-by-user/` with the exact commands, and
report results with and without it.

Done when the table for `tick` and Node on renegade is in Evidence with every command, and each optimisation kept shows its measured gain.

## Notes from task-tick-a64 (2026-12-11), for this task

- The untuned AArch64 `tick` (one loop, `sendto` per client, render once) fails conform's `many` on renegade: one tick's
  2000 chunks arrive 93.7 ms apart measured from tosh (169.9 ms with conform on renegade itself), over `Timely`'s
  50 ms + 2000 x 15 us = 80 ms. That is about 47 us per client at 2000 clients, against about 18 us per client at
  40 000 (the ramp: max lateness 736 ms). Unverified guess: the `ondemand` governor keeps the A53s slow at light load.
  Under qemu on tosh the same binary passes (24.6 ms). `Timely`'s `latePer = 15` was set from x86; on the A53 a single
  loop can't reach 65 536 clients in one period at ~18 us each. Either the speed work gets under it or the law's
  constant is per host: say which.
- First numbers to beat are in [task-tick-a64](task-tick-a64.md)'s Evidence (`out/tick-a64-untuned-*.json`).
- Laws to keep in view while tuning (task-tick-a64 Evidence): `Timely`'s `latePer = 15 us` is the open one; the loop
  law already allows `k` loops (`LoopLaw (N / k) (among k)`), and render-once holds in every design. The baseline to
  beat, untuned: highest intact 40 000 at 644 kB, 71% of a core, max lateness 736 ms; Node 7 000 at 213 MB.

## Evidence (2026-12-11, lane/tick-renegade, Claude Opus 5.5; started 18:34, this entry 19:34)

**Honest status: the untuned half is done; the task is not.** "Report results with and without [root tuning]": the
tuned half waits on root (`task-needs-attention-2026-12-11`, updated with the script). Everything below is untuned:
governor `ondemand`, the NIC's defaults, tosh shared with other lanes (load 2 to 11 during the runs). Every command
is in [the README section "Speed on renegade"](../proto/tick.ilk/README.md) and its scripts.

- **conform first.** The four wire witnesses of task-tick-a64 are checks now: `cut` (R + 1 bytes cut at 1000, 2049,
  4095, 4097), `halfopen` (the count beside a silent and an unfinished connection), `wide` (10 001 clients), and
  CR CR LF in `undecided`. The reference passes all 14 + cap (tosh). Writing `halfopen` exposed a conform bug:
  `page` never closed its client, so the next check's counts included it (it passed in the full suite only because
  other checks ran between); `page` now closes it. The 24 blind mutants against the new probes (qemu):
  [mutants-witness-checks](../proto/tick.ilk/ref/results/mutants-witness-checks/) (summary below).
- **Where the time goes** (one loop, `tickprof.py`, per client per tick at 20 000 to 43 000 clients): tick's code
  0.2 us; entering the kernel 0.47 us (`bench/sendto_ebadf`, 10 M calls; `getppid` 0.41); the TCP send path about
  17.5 us (system time 18.0 in all); the clients' ACKs and transmit completions 12.6 us of softirq, all on cpu0 (one
  NIC queue, one interrupt). Kernel memory about 4 KB of slab per connection; tick's own 16 bytes. At 2000 clients
  the governor keeps the cores at 680 to 950 MHz and the send path costs 27 us.
- **Candidates** (README table, `bench/variants.py`, `baseline/out/<variant>-N.{json,prof,link}`): io_uring and
  `write` bounded by the entry cost (2.5%) and not built; instruction choices bounded by user time (1%); one loop per
  core (k4), pinned (k4pin, k3pin, k2pin), two loops (k2), and one loop pinned (v0pin3) measured. Multi-loop wins
  lateness at 10 000 (p99 131 to 184 ms against 266) and loses clients at 40 000: renegade's NIC drops 40% of inbound
  packets when two loops send (1 107 104 of 2 735 005 in one step; one loop: 72 278 of 1 249 824, 5.8%, recovered),
  and four loops also overflow the 1000-packet qdisc (31 604 drops, read by rtnetlink; `tc` is not installed). Kept:
  **one loop with its cap set to 43 000**, derived from the proposed `Timely` bound.
- **Before / after, renegade, untuned** (generator on tosh, same link, 2000 connects/s, 10 s windows; tick before:
  task-tick-a64's run, tick after and Node: this session, 19:14 to 19:25):

  | server | highest N intact | highest N held (p99 <= 100 ms) | past capacity | at its highest intact: RSS, CPU | late p50 / p99 / max (ms) |
  |---|---|---|---|---|---|
  | tick before (task-tick-a64, N = 65 536) | 40 000 | 2 000 | 60 000: 56 635 short; 65 000: 1159 connects failed and every client short | 644 kB, 71% | 361 / 717 / 736 |
  | **tick after (cap 43 000)** | **43 000** | 2 000 (26 / 94 / 100) | **offered 50 000 and 65 000: 43 000 on time, the rest refused at once** (278 short at 50 000, 0 at 65 000) | **696 kB, 79%** | 399 / 802 / 819 |
  | Node 26.13, final protocol | 10 000 (7 000 had 212 short this session; the other session, 7 000 intact and 10 000 99 short) | none (500: p99 114) | 11 000: 2101 short (earlier session) | 249 MB, 71% | 335 / 675 / 714 |

  tick after, per step (N: p50/p99/max ms, RSS, CPU, us per client of system time): 2k 26/94/100 48 kB 5.8% 27.1;
  10k 111/288/306 176 kB 22% 20.5; 20k 184/369/378 332 kB 38% 18.0; 30k 279/559/574 488 kB 57% 17.8; 43k 399/802/819
  696 kB 79% 18.0. Node per step: 500 31/114/120 74 MB; 1k 44/156/173 94 MB; 2k 96/290/315 122 MB; 5k 195/458/494 192 MB;
  7k 228/558/596 215 MB (212 short); 10k 335/675/714 249 MB. Per client per tick at 10 000: tick 0.2 us of its own
  code and 20.5 of system time; Node 70 us of user time and 40 of system time. Kernel slab per connection is the same
  for both (about 4 KB), so tick's whole footprint at 43 000 clients is about 167 MB of kernel and 0.7 MB of its own.
- **What each change gained.** The cap: past capacity, 43 000 clients keep every update instead of nearly all missing
  them (v0cap45 at 60 000: 45 000 intact against v0's 56 635 short), and the highest intact rose from the 40 000
  tested to 43 000 (45 000 also held, with v0cap45, max 964 ms). Lateness at a given N is unchanged, as it should be:
  the cap changes nothing below it. Nothing else was kept: every other candidate lost clients, gained nothing (one loop pinned), or was bounded
  below 2.5% by measurement.
- **conform on the final binary**: on renegade, natively, driven from tosh over the link (`ref/conform_remote.sh`):
  **14/14 + cap 2/2** ([results](../proto/tick.ilk/ref/results/tick-renegade-remote/)); `many`'s spread at 2000 was
  61.5 ms this time (93.7 ms in task-tick-a64's run): the governor makes light-load timing vary. Under qemu on tosh
  (`conform_tick.sh`): **14/14 + cap 2/2**. The 24 blind mutants against only the four new probes: **17 caught**; the 7
  that slip (M8, R4, R8, S1, S4, S6, S7) are exactly those task-tick-a64 showed cannot reach this server's wire, so
  conform now catches every blind mutant that can show on the wire (13 with the old checks, plus M2 by `cut`, M5 by
  `undecided`, R3 by `wide`, S5 by `halfopen`).
- **`Timely` for the A53, proposed, not applied** (README, "Speed on renegade"): `late <= 50 ms + n x 21 us` under a
  full-clock condition; 21 us is the largest of seven measured per-client costs (17.2 to 20.3) rounded up. With it a
  loop meets its period only up to about 45 200 clients, hence the cap of 43 000. Untuned the condition fails at
  light load. The tuned rerun is what tests it.
- **Proof cost of the final design: none added.** Same instructions as the merged server (no new encodings); the
  law instance is `LoopLaw 43000 exact`, which the law already takes as a parameter; `AtMostN 43000` implies
  `AtMostN N`; K-nofile (task-tick-prove-loop) is now exact: RLIMIT_NOFILE = cap + 64 = 43 064 and the loop's fd
  check is cap + 64. The rejected designs' costs are in the README table.
- **Tuned, ready:** `baseline/tune-renegade.sh apply|undo` (governor, txqueuelen 10 000, RPS on cpus 1-3, the NIC
  interrupt on cpu0, tcp_mem, somaxconn, netdev_max_backlog) and `baseline/retick-tuned.sh` (v0, final, k2pin, k4 and
  Node, the same steps). Multi-loop is the design to retry there; it needs conform to accept a count that lags one
  tick (a tested law to add with it).
- **Tool code:** nothing under `ilk/` changed in this lane; `ilk checks` equals master's (compared 19:13 and at the end).
- **Cost:** 18:34 to 19:35, about an hour of wall clock. Generated tokens not measured; estimate about 60k.
