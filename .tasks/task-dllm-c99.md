---
id: task-dllm-c99
level: low
status: pending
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
