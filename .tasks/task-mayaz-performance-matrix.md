---
id: task-mayaz-performance-matrix
level: low
status: done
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

## Evidence (2026-12-06, tosh · cake · gold)

- Script: `proto/bench/perf_matrix.py` (`run` per host, `report` for tables and ideal estimates). Report:
  [`proto/notes/perf-matrix-2026-12-06.md`](../proto/notes/perf-matrix-2026-12-06.md). Raw JSON per host and generated tables: `proto/notes/perf-matrix-2026-12-06/`.
- Paths: c99 cpu, native cpu, gpu, auto (engine used per item recorded bitwise), npu (cake), and onnxruntime 1t/Nt.
  All paths passed the same golden criterion: |Δlogit| ≤ 1e-4, npu ≤ 5e-2 (fp16).
- tosh (i7-7700K + GTX 1080, load 0.8–1.8): ran 01:56–02:04. Best path vulkan: 1.0 ms at L=23, 3.7 ms at L=565, 780 decisions/s.
- cake (M4, load 1.6–4.4 including background XprotectService): ran 01:50–01:53. Best path ane: 0.47 ms at L=23,
  4.97 ms at L=565, 1094 decisions/s.
- gold (M1 Asahi): ran 02:04–02:07 at load 6.4–19.3, so **provisional**.
- omnik: untested (owned by another agent).
- Real batch: unavailable (no batched entry point). Cold page cache verified with mincore on Linux; on macOS the cache
  was recorded as found.
- Ideal limits and potential-achieved percentages are estimates, given as ranges with stated assumptions. The
  sequential streams reach 6–36 % of the batched ceilings. 4 parallel CPU handles reach 41–69 %.
