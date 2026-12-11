---
id: task-amtflow-overnight
level: low
status: done
blocked_by: ["task-amtflow-loop"]
---

# The overnight run

Run the loop through the night. Progressive refinement: coarse runs over many variants first, then resolution and ensembles on the contested ones. Scheduled check-ins re-plan the queue from the gap tracker, at low AI cost.

Done when the queue is exhausted or the night is over, with the gap tracker and verdict tables current.

## Evidence (2026-12-11 06:40 EST)

- The loop ran from 20:37 to 06:40 on tosh and cake, unattended between check-ins: 182 runs done, 0 failed, 3 incomplete. The incomplete ones are N 384, which ran out of CUDA memory at 1.0–1.5 τ0 and are being retried (see the [loop README](../proto/amtflow/loop/README.md)).
- Order changes, all decided before any verdict: breadth and video data first; the false invalidation at 21:47 (as_min ln(0/0)), fixed, with the strata restored.
- Gap tracker and verdict tables are current as of the 06:16 snapshot: [report/night-2026-12-11/](../proto/amtflow/report/night-2026-12-11/gaps.md).
- The loop keeps running: n and p at 384 (refine tier, falling back to cake), then the 6 fm box control.
