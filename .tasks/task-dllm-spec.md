---
id: task-dllm-spec
level: low
status: pending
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
