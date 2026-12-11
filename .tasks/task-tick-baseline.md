---
id: task-tick-baseline
level: low
status: pending
blocked_by: []
---

# Node.js baseline and a load generator

- A Node.js `tick` that follows the same laws as closely as Node allows, written the ordinary idiomatic way (no exotic tuning), plus a Bun one if cheap.
- A load generator in C (epoll, no libc dependency beyond the usual), that holds N streaming clients, spreads them over loopback addresses so ports
  don't run out, and reports: clients held, updates received per client, update lateness (p50, p99, max), server RSS and CPU.
- A ramp: raise N until a law breaks (late updates, dropped clients, refused connections) or memory runs out, then report the highest N that held.

Run on tosh, keeping the load generator on its own CPUs. Done when the baseline numbers are in Evidence with exact versions and settings, and the
generator runs unchanged against any `tick`.
