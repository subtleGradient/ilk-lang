---
id: task-dllm-max-tokens-per-second
level: low
status: done
blocked_by: []
---

# Hunt for every way to raise dllm's tokens per second

`task-dllm-cpu-tiers` took a 256-token Qwen3 MDLM generation on `gold` from
0.089 to 2.23 tokens/s (aarch64_amx + aarch64, 4 workers), and the GPU tiers
are in progress. Four threads gave only about 1.3× on gold because the
performance cores share one AMX unit. Each diffusion step re-runs a full
bidirectional pass over the whole row, so the obvious per-kernel tuning will
run out long before the hardware does.

Map the whole space before picking the next optimization:

- **Measure first.** Profile where a generation's time goes on `gold` (and
  on `tosh` and `cake` if their tiers exist), per step and per column:
  gemm, attention, the vocabulary head, the sampler, host/device traffic,
  and idle time. Estimate the physically plausible ceiling for each host
  in the style of `task-mayaz-performance-matrix` (compute, memory traffic,
  per-call overhead), so "maximize" has a target.
- **Coronagraph.** Run the `coronagraph` skill (Standard size unless the
  survey says otherwise) on the category "ways to raise tokens per second
  of masked-diffusion text generation on the hardware we have". Mask the
  bright stars deliberately: kernel tuning, threading, quantization,
  KV caching, speculative decoding, bigger batches, and the dllm paper's own
  tricks. Include the neighbors region (what compilers, databases, video
  codecs, and game engines do for the same shape of problem) and the user's
  local canon (this repo's notes, the ILK sharing design, the M1 ANE proof
  mark, Mayaz's engines). Use a different test-bed host or engine per
  observer lane.
- **Sort the survivors** by expected speedup per unit of effort, keeping
  apart three kinds:
  - **implementation-only** ideas, which keep the contract and the golden
    tokens bit-exact;
  - **contract changes**, such as different sampling, approximate
    numerics, or a new tolerance, which the intent holder must ratify;
  - **model changes**, such as distillation, fewer steps, or a different
    checkpoint, which are out of scope for ILK but worth recording.
- **Prototype the top few.** Give each a quick, timed prototype on `gold`
  that keeps the golden generations exact, or that states exactly which
  evidence it would change.

Done when the profile, the ceilings, the coronagraph finder chart, and a
ranked shortlist with prototype timings are committed under
`proto/notes/`. Each shortlisted idea that should be built gets its own
follow-up task. Contract-changing ideas go on that day's needs-attention
checklist for the intent holder.

## Evidence (2026-12-06, lane/dllm-toks)

Report: [`proto/notes/2026-12-06-dllm-tokens-per-second.md`](../proto/notes/2026-12-06-dllm-tokens-per-second.md). Coronagraph (Standard, isolated `claude -p` lanes,
2 rounds, 140 glimpses): `log/2026/12/2026-12-06-1129-coronagraph-dllm-tokens-per-second/`. Harnesses and raw
logs: `proto/bench/dllm_toks/`.

- **Profile (gold, L = 291, 4 threads, 464–521 ms/step):** linear AMX gemms 70–78 %, head 7–8 %, attention 6–9 %,
  swiglu 4–7 %. The gemms scale only 1.0–1.5× from 1 to 4 threads (one AMX per P-cluster); 8 threads is slower
  than 4. In-model AMX rate 0.55–0.81 TFLOP/s against 1.16–1.36 demonstrated on resident blocks.
- **Ceilings (256-token generation):** gold AMX ≈ 4.2 tok/s (today 2.25), gold agx ≈ 6–9, AMX + agx ≈ 9–13;
  tosh 1080 ≈ 20–29 (today 12.2); cake M4 GPU ≈ 14 (today 7.5). Full-row steps are compute-bound everywhere.
- **Prototypes:** dual K/V cache 2.3× (R = 8) to 3.2× (block start) on the 256-token chat-dfs generation (7.15
  tok/s), good text but not golden tokens (CONTRACT); k = 2 commits 2.0× with visibly worse text (CONTRACT); exact
  trims bit-identical but ≤ 2 %; Horizon Constant dead (0.3 % of head rows); runner-up speculation hits 62 % but
  loses to splitting a step across engines.
- **Follow-ups:** `task-dllm-amx-gemm-peak`, `task-dllm-gold-gpu-route`, `task-dllm-cpu-gpu-split`
  (implementation-only); `task-dllm-dual-cache`, `task-dllm-parallel-commit` (contract, on needs-attention
  2026-12-06). Model changes (BD3LM, step distillation, quantization) recorded, not tasked.
- Not run: tosh and cake profiles (their tiers' speeds are quoted from lane/dllm-gpu); agx timing on gold (its GPU
  slot was busy; `task-dllm-gold-gpu-route`). All gold timings carry the load they ran at; most ran at load 8–10.
