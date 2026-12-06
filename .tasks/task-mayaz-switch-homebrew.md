---
id: task-mayaz-switch-homebrew
level: low
status: pending
blocked_by: ["task-needs-attention-2026-12-06"]
---

# Investigate Mayaz on a launch-model Nintendo Switch

Confirm the exact hardware revision and homebrew environment of the
day-one Switch. On a console already set up for homebrew, try packaging
the portable Mayaz C99 path as an NRO using devkitA64 and libnx. Check
filesystem access, model-loading assumptions, and the memory available in
the launch mode actually used.

Start with CPU and golden decision parity. Assess shared AArch64/NEON
optimizations and the feasibility of a GPU backend only after measuring
the CPU baseline.

Done when a launch-model Switch runs a golden decision or the investigation
records a reproducible blocker. Record hardware, toolchain, launch mode,
load time, warm latency, peak memory, and which paths were actually tested.
