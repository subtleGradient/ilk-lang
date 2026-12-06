---
id: task-ddpm-spec
level: low
status: pending
blocked_by: ["task-ddpm-oracle", "task-ilk-share-extract"]
---

# Write ddpm.ilk/spec.ilk

Draft the contract in Mayaz's style, as two kinds of column.

**Columns taken from the shared code**, tightened if DDPM needs that:

- `gemm` for 1×1 projections, attention products, and convolution by
  im2col
- `softmax`, `colscale`, and `expneg` for the single-head spatial attention
  over 256 positions
- `gelu` if it is useful

**Columns new to this package.** Merge or split these however keeps the
laws checkable:

- `conv3x3`, directly or as `im2col` plus gemm
- the stride-2 down convolution and the nearest ×2 upsample
- `groupnorm`, optionally with SiLU fused
- `silu`, built on `expneg` or on its own exhaustively checked cell
- the time embedding (sinusoid, then MLP) and the per-resnet time
  projection add
- the skip concatenation
- `eps`, the primitive: one UNet call, (x_t, t) → eps, in a preallocated
  arena
- `step_ddpm` and `step_ddim`, each taking the caller's noise
- `sample`, which loops the step without returning to the caller

Each column gets `\law` and `\ev` from the oracle, and `\cap` follows Mayaz:
no syscalls, no allocation, one call per handle. Leave `@intent` and the
user's quoted `\in` lines for the intent holder, and mark the drafted text
UNRATIFIED, as `mayaz.ilk/spec.ilk` does. Set `\bud` targets only after
`task-ddpm-c99` has measured.

Done when `ilk.py align proto/ddpm.ilk` passes with every column declared,
`ilk.py view` reads sensibly, and the intent holder has been asked to
ratify the contract through that day's needs-attention checklist.
