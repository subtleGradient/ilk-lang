---
id: task-tick-renegade
level: low
status: in-progress
blocked_by: ["task-tick-a64", "task-tick-baseline"]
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
