---
id: task-mayaz-renegade-performance
level: low
status: pending
blocked_by: ["task-mayaz-renegade-support"]
---

# Maximize Mayaz CPU performance on Renegade

Deferred for a later session; do not start this work today. The
[support investigation](task-mayaz-renegade-support.md) established that the
portable Linux/aarch64 build works on the RK3328's four Cortex-A53 cores.
Its tiled C99 GEMM reduced unpinned warm decisions to roughly 183 ms, 499 ms,
1.08 s and 7.25 s at 23, 71, 149 and 565 tokens respectively. These are
exploratory measurements, not on-device checker evidence.

Establish a reproducible on-device checker and build environment, then profile
the current portable build on Renegade before selecting optimizations. Compare
representative short and long inputs, cold startup, warm latency, peak memory,
and sustained performance, recording CPU affinity, clocks, governor,
temperature, toolchain and build identity. Investigate portable improvements
first where sensible; assess a reusable baseline AArch64/NEON tier, fused
operations and multicore scheduling against the measured bottlenecks. Check
numerical tolerance, overhead, memory bandwidth and thermal behavior rather
than assuming a speedup. Preserve the complete C99 fallback and avoid selecting
Apple-specific AMX on this machine.

Mali-450/Lima is not an established Mayaz compute path; do not assume a
render node provides Vulkan or compute shaders. Revisit accelerators only if
new evidence makes a viable path plausible. Before merging on-device checker
records, resolve how `linux-aarch64` records interact with the M1's evidence;
do not overwrite unrelated platform evidence.

Done when the best practical, measured CPU path and its tradeoffs are recorded
against the same baseline and workloads, including correctness and selection
evidence on Renegade. Run package alignment, relevant column and decision
checks, and `cap` for any assembly changes; run a full check before publishing
any platform binaries. If a promising approach is infeasible, record the
reproducible blocker and results instead of claiming a theoretical maximum.
