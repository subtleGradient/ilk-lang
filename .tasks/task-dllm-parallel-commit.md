---
id: task-dllm-parallel-commit
level: low
status: pending
blocked_by: ["task-needs-attention-2026-12-06"]
---

# Several commits per step and stopping at the answer's end (CONTRACT changes: await the intent holder)

Two sampler changes from [`proto/notes/2026-12-06-dllm-tokens-per-second.md`](../proto/notes/2026-12-06-dllm-tokens-per-second.md), each multiplying tokens/s without
touching the encoder:

- **k > 1 commits per step.** The README's `steps` knob already allows it (k = new / steps). Measured on gold with
  k = 2: ≈ 2× tokens/s, but the chat-dfs answer degrades visibly (commented pseudo-code) and chat-math diverges at
  token 15. A confidence-threshold rule (commit every position above τ, at least one) is the standard better
  version (Fast-dLLM); measure it against golden text and agreement before choosing.
- **Stop after the block that holds `<|im_end|>`.** The demo already does it; `generate` and `bud` run every
  block. It pays only when `max_new` overshoots the answer by a block or more: the 256-token chat-dfs answers end
  at answer tokens 205 (exact) and 210 (dual cache), inside the last block, so it saves nothing there. Worth having
  for interactive use with a generous `max_new`, not as a benchmark lever.

Done when the intent holder has chosen, and the chosen rule is a `generate` argument with its own `\ev` (and the
exact k = 1 path is unchanged).
