---
id: task-dllm-cpu-gpu-split
level: low
status: pending
blocked_by: ["task-dllm-gold-gpu-route", "task-dllm-amx-gemm-peak"]
---

# One step on AMX and agx at once (implementation-only)

On gold the AMX unit and the agx GPU share 68 GB/s of unified memory and nothing else; a full-row step is
compute-bound by ≈ 10× ([`proto/notes/2026-12-06-dllm-tokens-per-second.md`](../proto/notes/2026-12-06-dllm-tokens-per-second.md)). Split each linear gemm's output
features between them in proportion to their measured rates (the GPU tiers already borrow the host's packed panels
a layer at a time), and run the NEON column-wise stages while the GPU works. Expected ≈ 1.4–1.6× over the faster
engine alone. Each output column still comes from one engine, so the result is within the existing `\law`
tolerance; generation tokens are checked by the usual golden evidence.

Done when a split engine passes `check` on gold (denoise golden/poisoned/pairs, generate 8/8) and `bud` shows it
beating both engines alone, or the task records why the split does not pay (sync cost, memory contention).
