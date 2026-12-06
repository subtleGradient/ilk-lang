---
id: task-ddpm-c99
level: low
status: pending
blocked_by: ["task-ddpm-spec"]
---

# ddpm.ilk c99 tier, complete

Implement every column of the DDPM contract that the shared code does not
already provide. Put `ddpm_open`/`ddpm_close` with the weights mmap and the
arena in `_model.c`, and keep the package's sizes in its own prelude, not
in a shared one.

Write the package's hooks for the checker: law helpers, weights resolver,
golden harness, and binding. `eps` must match the golden eps items, and
`step_*`/`sample` must reproduce the golden images from their seeds. Add
the poisoned-arena and back-to-back-call checks that Mayaz runs.

Done when `ilk.py check proto/ddpm.ilk --target c99` passes on `gold`, with
every column, eps, and sampler item green. Record the measured warm eps
time and full DDIM-50 time, and propose `\bud` lines from them.
