---
id: task-dllm-coder
level: low
status: pending
blocked_by: ["task-dllm-c99"]
---

# Second weight set: Qwen2.5-Coder-0.5B-Instruct MDLM

Run the dllm-hub Qwen2.5-Coder MDLM through the same package. It differs
from Qwen3 in these ways:

- width 896
- 24 layers
- GQA 14/2 with head_dim 64
- q/k/v projection biases
- no q/k norm
- SwiGLU 4864

These should be parameters and optional inputs in the existing columns,
not new columns. Extend the oracle with these differences and cross-check
it as `task-dllm-oracle` did, then add golden items. Add code-completion
prompts: function bodies from a signature, and the next lines of a file.

Done when `check` passes for the Coder weights on c99 and on every tier
already verified for Qwen3 on `gold`, and `bin/dllm complete --model
coder` reproduces its golden tokens. Record samples and speed next to
Qwen3's, and say whether either model is good for code completion without
a chat template.
