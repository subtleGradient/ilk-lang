---
id: task-dllm-spec
level: low
status: done
blocked_by: ["task-dllm-oracle", "task-ilk-share-extract"]
---

# Write dllm.ilk/spec.ilk

Draft the contract in Mayaz's style. Some columns come from the shared
code; tighten them if dllm needs that:

- `gemm` for the projections, the attention products, and the vocabulary
  head
- `softmax`, `colscale`, and `expneg`
- `rope` and `rope_gather` with head_dim as an argument
- the mask column made general: padding-only now, staircase later

Other columns are new to this package. Merge or split them however keeps
the laws checkable:

- `rmsnorm`, and `qknorm` (the per-head RMSNorm of q and k)
- `swiglu`, with SiLU on `expneg`
- `embed`, a plain gather without Mayaz's fused norm
- GQA head sharing, as a column or as the gemm's block strides
- `vocab_top1`: the head over only the masked columns, reduced to argmax
  and softmax confidence without storing the 151936-wide logits in the
  arena
- `denoise`, the primitive: (ids with masks, the block's range) → each
  masked position's top-1 token and confidence, in a preallocated arena
- `generate`, which runs the block loop, the transfer counts, and the
  remasking without returning to the caller

Each column gets `\law` and `\ev` from the oracle. `\cap` follows Mayaz:
no syscalls, no allocation, one call per handle. Shape the signature so
the Coder weights (q/k/v biases, no q/k norm, head_dim 64, 14/2 heads)
and BD3LM's staircase mask fit as parameters, not as forks. Leave
`@intent` and the quoted `\in` lines for the intent holder, and mark the
drafted text UNRATIFIED. Set `\bud` only after `task-dllm-c99` has
measured.

Done when `ilk/ilk.py align proto/dllm.ilk` passes with every column
declared, `view` reads sensibly, and the intent holder has been asked
through that day's needs-attention checklist to ratify the contract.

## Evidence (2026-12-06, gold, lane/dllm-c99)

`proto/dllm.ilk/spec.ilk` declares 17 columns in 6 sentences; `ilk align` passes and `ilk view` reads as a walk
through one denoising step. Everything is drafted and marked UNRATIFIED; `@intent` and `\in` carry none of the
intent holder's words yet. Ratification is asked in [`.tasks/blocked-by-user/needs-attention-2026-12-06.md`](blocked-by-user/needs-attention-2026-12-06.md).

- **Imported** (`@uses common.ilk gemm softmax colscale expneg rope_heads`), tightened with `-- col` blocks: gemm
  gets dllm's shapes (K = 1024 into panels; the K = 128 attention product), rope_heads gets head_dim 128 with 8 and
  16 heads. Mayaz's `rope_gather` and `embed` are Mayaz-specific (fixed 32 pairs, fused norm), so dllm has its own.
- **New columns:** `rmsnorm`, `qknorm` (per head, in place; the caller folds 1/sqrt(hd) into the q weights),
  `addbias` (Coder's q/k/v biases), `transpose` (v to token-major for the values product), `mask` (key block ≤
  query block: bidirectional, padding and BD3LM's staircase are all data), `swiglu` (SiLU with expneg's clamp),
  `embed` (plain gather, zero padding), `rope_gather` (head_dim and a start position p0 as arguments),
  `gather` (the masked columns side by side), `vocab_top1` (tied head, arg-max with online log-sum-exp; never holds
  the 151936 logits), and the drivers `denoise` and `generate`.
- **GQA** is the gemm's block strides: query head h reads KV head h / (H / KV) by pointer; no column of its own.
- **Coder and BD3LM as parameters:** every size is an argument or comes from weights.toml into the handle; biases
  and q/k norm are optional tensors; `denoise`'s `bs` selects the staircase; `rope_gather`'s `p0` serves cached
  blocks; `generate`'s `s0, s1` resume and step the schedule.
- **Tie rule (decided, UNRATIFIED):** exact tokens; a divergence only at a step with oracle `conf_margin < 1e-4`
  (other position) or `logit_margin < 1e-3` (other token), then replay the oracle trace through that step and
  require the rest (at most 2 replays). The numbers live in the `\ev` line; the harness reads them from there.
- **ilk change:** a second end-to-end driver needed `drivers()` to accept several base drivers (separate commit).
- `\bud` for denoise is set from the c99 measurement (see task-dllm-c99); generate's budget is proposed there only,
  because `ilk bud` would time it 51 times.
