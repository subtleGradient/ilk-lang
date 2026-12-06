---
id: task-dllm-dual-cache
level: low
status: pending
blocked_by: ["task-needs-attention-2026-12-06"]
---

# Approximate dual K/V cache for MDLM generation (CONTRACT change: awaits the intent holder)

Prototype: `proto/bench/dllm_toks/cells/denoise_cache.c` (`proto_denoise_cached`), driven by `gen_proto.py` and
timed by `ab.py`. A full step every R steps (and at every block start) keeps every layer's rotated K and transposed
V; between refreshes only the current block's 64 columns run the encoder, attending over the cached keys and values
of every other column (Fast-dLLM's DualCache). Results on gold ([`proto/notes/2026-12-06-dllm-tokens-per-second.md`](../proto/notes/2026-12-06-dllm-tokens-per-second.md)):
refreshing every step reproduces the golden tokens exactly (self-check); R = 8 keeps chat-math identical to golden
and chat-dfs near it at ≈ 1.8× (L ≈ 160–190); refreshing only at block start is ≈ 2.1× but drifts further. At
the 256-token shape (L = 291) the cached step does 64/291 of the work.

If ratified: add a generation mode (a new column or a `generate` argument, e.g. `refresh`), its own `\law`
(token agreement or a quality bound instead of exact tokens) and `\ev`, with `refresh = 1` required to equal the
exact path bit for bit. The cache lives in the arena (28 × 2 × 1024 × Lp floats: 70 MB at L = 291).

Done when the mode exists on the c99 tier and gold's CPU tier with its evidence, and `bud` records tokens/s for
R ∈ {block, 8} on the 256-token chat-dfs generation.
