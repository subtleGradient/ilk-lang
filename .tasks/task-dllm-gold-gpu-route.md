---
id: task-dllm-gold-gpu-route
level: low
status: pending
blocked_by: ["task-dllm-gpu-tiers"]
---

# Time agx on gold and route generations to the faster engine (implementation-only)

agx passes `check` on gold (ledger, 2026-12-06 11:50) but has no recorded speed. The ceilings in
[`proto/notes/2026-12-06-dllm-tokens-per-second.md`](../proto/notes/2026-12-06-dllm-tokens-per-second.md) put gold's GPU at ≈ 2× the AMX CPU tier for a full-row step
(2.6 vs 1.25 TFLOP/s), and the same kernels reach 42 % (vulkan, GTX 1080) and 53 % (metal, M4) of peak.
Measure `bench gen generate_gpu 256` and `bench gen generate 256` on gold (one short GPU job through
`tools/gold-slot` with `GOLD_SLOT_GPU=1`), then make `auto` (and `bin/dllm complete`'s default) pick the faster
engine per row length, as Mayaz's `auto` does.

Done when both numbers (with load) are in the agx README and `bud`, and the routing choice is recorded.
