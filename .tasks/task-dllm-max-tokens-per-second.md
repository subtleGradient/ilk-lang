---
id: task-dllm-max-tokens-per-second
level: low
status: pending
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
