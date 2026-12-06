---
id: task-dllm-amx-gemm-peak
level: low
status: pending
blocked_by: []
---

# dllm's AMX gemm toward its demonstrated peak (implementation-only)

From [`proto/notes/2026-12-06-dllm-tokens-per-second.md`](../proto/notes/2026-12-06-dllm-tokens-per-second.md): on gold the four linear gemms are 78 % of a 4-thread step
at L = 291 and do not speed up with threads (one P-core saturates the P-cluster's one AMX unit). In the model they
run at 0.65–0.73 TFLOP/s; `proto/bench/dllm_toks/gemm_peak.c` shows the same 32×32 block at 1.25 TFLOP/s on a
cache-resident 256×256×1024 problem. Close that gap in `proto/dllm.ilk/impl/aarch64_amx/gemm.s` (or common's, with
Mayaz re-checked): weight-panel prefetch distance, a larger output tile per X/Y load pair, keeping all four Z
quadrants busy, CHUNK size. Same bits per output (each output keeps its k-ordered sum), so `\law` and the golden
tokens do not move.

Optional, bit-identical on the golden rows but ≤ 2 % each (below a shared gold's noise): last-layer liveness
pruning and one-division swiglu (`proto/bench/dllm_toks/cells/denoise_ll.c`, `swiglu_sel.c`).

Done when `gemm_peak` on dllm's four shapes and an `ilk profile ... L291` show the gain (state the load), `check`
and `cap` pass for aarch64_amx on gold, and `bud` records the new tokens/s. Develop the kernel's logic on cake
(AMX, macOS) where possible; gold only for the final evidence.
