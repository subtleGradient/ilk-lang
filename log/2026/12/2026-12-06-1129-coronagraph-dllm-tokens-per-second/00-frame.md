Source: [[.tasks/task-dllm-max-tokens-per-second|task-dllm-max-tokens-per-second]]

# Frame

- **Category**: ways to raise the tokens per second of masked-diffusion text generation (dllm-hub Qwen3-0.6B MDLM, its Coder and BD3LM siblings) on the hardware we have.
- **Unit**: one idea = one change to how a generation is computed, scheduled, stored, sampled, or served that would raise committed (answer) tokens per wall-clock second on at least one of our hosts.
- **Hardware we have**: `gold` (MacBook Air M1, 4P+4E, one AMX unit shared by the P cluster, 8-core agx GPU under Asahi Linux, M1 ANE reachable via an in-tree `ane.ko` and libane, 16 GB, 68 GB/s); `tosh` (i7-7700K 4C/8T AVX2, GTX 1080 via Vulkan, 31 GB); `cake` (Mac mini M4, macOS, Metal, ANE via Core ML, AMX/SME, 24 GB).
- **Today's shape**: one denoising step = a full bidirectional 28-layer encoder pass (width 1024, GQA 16/8 heads × 128, SwiGLU 3072) over the whole row (prompt + every answer position, masks included), then a 151936-word tied vocabulary head at the masked positions of the current 64-token block. Temperature 0, low-confidence remasking: one token committed per step (steps = new tokens), blocks of 64 filled left to right. fp32 weights (2.4 GB). Best today: 2.23 tok/s for a 256-token answer on gold's CPU (AMX + NEON, 4 threads, ~0.45 s per step).
- **Boundary**: an idea leaves the category if it no longer produces text from a masked-diffusion LM (e.g. "just use an autoregressive model instead") or needs hardware we don't have. Crossing it on purpose is allowed but gets flagged `boundary`. Ideas may keep the golden tokens bit-exact, change the numeric/sampling contract, or change the model — all three are in the category.
- **Local canon** (the user's own notes; brightest stars for this user):
  - [`.tasks/task-dllm.md`](../../../../.tasks/task-dllm.md), [`.tasks/task-dllm-cpu-tiers.md`](../../../../.tasks/task-dllm-cpu-tiers.md), [`.tasks/task-dllm-gpu-tiers.md`](../../../../.tasks/task-dllm-gpu-tiers.md), [`.tasks/task-dllm-bd3lm.md`](../../../../.tasks/task-dllm-bd3lm.md), [`.tasks/task-dllm-max-tokens-per-second.md`](../../../../.tasks/task-dllm-max-tokens-per-second.md)
  - `proto/dllm.ilk/spec.ilk`, `proto/dllm.ilk/impl/*/README.md`, [`proto/dllm.ilk/demo/README.md`](../../../../proto/dllm.ilk/demo/README.md)
  - [`proto/notes/perf-matrix-2026-12-06.md`](../../../../proto/notes/perf-matrix-2026-12-06.md), [`proto/notes/ilk-sharing-design.md`](../../../../proto/notes/ilk-sharing-design.md), [`proto/notes/2026-12-06-m1-ane-native-linux.md`](../../../../proto/notes/2026-12-06-m1-ane-native-linux.md), [`proto/notes/2026-12-06-near-instant-law-checks.md`](../../../../proto/notes/2026-12-06-near-instant-law-checks.md)
  - `proto/mayaz.ilk/impl/*/README.md` (Mayaz's engines: aarch64, agx, ane, metal, vulkan, x86_64_v3)
  - the dllm framework and paper: `/var/lib/shared-models/diffusion/_refs/dllm/` (README, `dllm/`), `/var/lib/shared-models/diffusion/_refs/2602.15014.pdf`
- **Ranker**: none beyond the task's own sort (expected speedup per unit of effort, in three kinds). Applied by the controller after the finder chart.
- **Size**: Standard — 4 surveyors, 5 round-1 observers, 1 round of 3. Lanes are isolated `claude -p` processes (Opus 5.5, one model lineage).
