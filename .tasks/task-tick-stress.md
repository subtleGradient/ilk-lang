---
id: task-tick-stress
level: low
status: pending
blocked_by: ["task-tick-a64", "task-tick-x64", "task-tick-baseline", "task-tick-renegade"]
---

# Stress test: machine-code `tick` against Node.js

With the baseline's generator: highest N held, RSS, CPU and update lateness for x86-64 `tick` and Node on tosh, and for AArch64 `tick` and Node on renegade (from [task-tick-renegade](task-tick-renegade.md); gold not needed). Same settings everywhere; say what limits each result (memory, fds, CPU, the generator).

Done when the table is in Evidence and every number has its command.
