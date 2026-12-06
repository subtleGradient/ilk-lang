---
id: task-mayaz-performance-matrix
level: low
status: pending
blocked_by: ["task-mayaz-resident-weights"]
---

# Compare MayaZ-17M speed and hardware headroom

On each hardware target with actual Mayaz test evidence, benchmark the
available execution paths with identical model weights and inputs. Include
C99, native CPU, GPU, NPU, auto selection, and a reference runtime where
available. Record the engine actually used, including fallback. Cover short
and long inputs with the same correctness criteria across paths.

For each path, measure a single decision and many decisions per run, both
with and without explicitly preloaded weights. Distinguish a real batch
from repeated single requests. Report raw wall-clock latency (including
median and tail), batch elapsed time, decisions per second, and separate
one-time setup and preload timings. State whether the model, device buffers,
and OS file cache were already warm. Without preload, include first-load
cost; only call a run cold if its cache state was verified.

For each device and workload, estimate the best physically plausible
latency and throughput for the same model and correctness target as if the
device were dedicated to Mayaz with no unrelated OS work. Base the estimate
on required compute, minimum memory traffic, and unavoidable storage and
host/device transfers for that scenario. State assumptions about precision,
peak rates, batching, and overlap. Report latency potential achieved as
`100 × ideal minimum time / measured time` and throughput potential achieved
as `100 × measured rate / ideal maximum rate`. Mark these percentages as
estimates and give a range or report unknown where the inputs do not support
a useful estimate. Do not use the fastest observed run as the ceiling.

Done when a reproducible report gives hardware, OS/runtime, workload, batch
size, and measurement method alongside the raw results, estimated limits,
and percentages. Mark unavailable or untested paths explicitly.
