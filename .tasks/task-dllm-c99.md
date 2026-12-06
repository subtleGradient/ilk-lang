---
id: task-dllm-c99
level: low
status: done
blocked_by: ["task-dllm-spec"]
---

# dllm.ilk c99 tier, complete

Implement every column the shared code does not already provide. Put
`dllm_open` and `dllm_close` in `_model.c`; they cover the weights mmap
and an arena sized for the longest supported row. Keep the package's sizes
in its own prelude, not in a shared one.

Write the package's checker hooks: law helpers, weights resolver, golden
harness, and binding. `denoise` must match the golden logits and
confidences. `generate` must reproduce the golden token sequences exactly.
Add the poisoned-arena and back-to-back-call checks that Mayaz runs.

Done when `ilk/ilk.py check proto/dllm.ilk --target c99` passes on `gold`,
with every column, denoise item, and generation item green. Record the
measured time of a warm denoising step (L = 128 and 512) and of a
256-token generation, and propose `\bud` lines from them.

## Evidence (2026-12-06, gold: M1 Air, Linux aarch64, gcc 16.1.1; lane/dllm-c99)

**Check.** `ilk check proto/dllm.ilk --target c99` passes on gold: 25 records, 0 failures (ledger committed;
keys `dllm:<col>/<tier>@linux-aarch64`). The imported cells are also checked on agx and vulkan, because
`--target` only narrows the CPU chain.
- Every own column passes its rand evidence (rmsnorm, qknorm, addbias, transpose, mask, swiglu, embed,
  rope_gather, gather, vocab_top1), as do the imported gemm (with dllm's K = 1024 panel shapes and K = 128
  attention shapes), softmax, colscale, expneg (exhaustive) and rope_heads (head_dim 128).
- **denoise**: golden 8 (L 32 to 1024), golden-poisoned 8, and pairs 12. Against the float64 oracle the max
  |Δ top-1 logit| is 8.3e-5, |Δ logsumexp| 8.1e-5 and |Δ conf| 1.4e-5, with tol abs 1e-3 and 0 near-tie flips.
  Stock fp32 torch differs from the oracle by up to 9.4e-5.
- **generate**: golden 8, all 8 exactly the oracle's 128 tokens with 0 near-tie replays. That includes
  prose-short (min conf margin 2.3e-7) and chat-math (min logit margin 6.6e-4). golden-poisoned 1 (prose-short,
  arena NaN before every step) is also exact. The generations took 468 to 623 s each; the whole check took 82 min.

**Timings** (c99 bound throughout, one core, warm, via ctypes; weights packed in panels):

| workload | time |
| --- | --- |
| one denoising step, L = 128, 64 masked | 6.30 s (median of 3) |
| one denoising step, L = 512, 64 masked | 36.7 s (median of 3) |
| 128-token generation (golden, 128 steps, block 64, L 136 to 191) | 468 to 623 s (3.7 to 4.9 s per step) |
| 256-token generation (chat-dfs prompt, 256 steps, block 64, L = 291) | 2866 s (11.2 s per step) |

`dllm_open` takes 1.9 s with the file in the page cache. It packs 1.76 GB of panels and maps the 0.62 GB
embedding; the arena is about 90 MB. The c99 gemm runs about 25 GFLOP/s on panels and 5 GFLOP/s on the
row-major file, which is why the matrices are packed at open.

**Proposed `\bud`** (drafted from these c99 figures with about 25% headroom; UNRATIFIED; a faster tier should
tighten them):
- denoise: `golden L128 ≤ 8000 ms · golden L512 ≤ 46000 ms`. This is in spec.ilk.
- generate: `golden gen128:prose-short ≤ 600000 ms · golden gen256:chat-dfs ≤ 3600000 ms`. This is not in
  spec.ilk, because `ilk bud` times a driver 51 times (20 warm-up + 31), which would take days on c99. Add it once
  a fast tier is bound, or give bud a per-workload repeat count.
- The hooks' workload ids are `L<n>` (a synthetic row with its last 64 masked), a rows.jsonl id, and
  `gen<N>[:<golden id>]`.

**Not done here:** temperature > 0 (the seeded Gumbel sampler; `dllm_generate` returns -5), random remasking,
Coder weights (the code paths for biases, no q/k norm and head_dim 64 exist but are unchecked: no export yet),
and BD3LM (denoise's `bs` staircase is unchecked: no golden data yet).
