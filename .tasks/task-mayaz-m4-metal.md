---
id: task-mayaz-m4-metal
level: low
status: done
blocked_by: []
---

# Validate and complete the M4 Metal tier

Start with the existing [`metal` tier](../proto/mayaz.ilk/impl/metal/README.md).
A live `MTLDevice` probe on `cake` reported Apple GPU family 9, Metal 4,
unified memory and 32 KiB of threadgroup memory. Verify the existing
SIMD-group matrix kernels and their end-to-end `decide_gpu` path.

Done when Metal runs the column and end-to-end evidence (including poisoned
arena and repeated-handle cases), and explicit GPU selection reaches the
Metal device. Verify the CPU fallback and measure the CPU/GPU crossover
before using it in `decide_auto`.

## Evidence (2026-12-05, `cake`, macOS 27.0.1)

- **Column evidence.** All 13 `impl/metal/` kernels pass their laws with the agx tier's margins, including
  exhaustive expneg (1.9 ulp) and gelu (max rel 6.81e-6, 0 NaN). The checker's buffers have NaN guards, and no
  kernel wrote outside them.
- **End to end.** `decide_gpu/metal` passes golden 22, golden-poisoned 22 (the GPU arena is NaN before every
  call), and pairs 462 (consecutive decisions on one handle): max |Δlogit| 1.45e-5, 0 argmax flips. The agx
  tier on the M1 gives 8.11e-6.
- **Explicit GPU selection.** `bin/mayaz golden gpu` and `decide --engine gpu` run on the Metal device. The runner
  offers the GPU only after `bench selftest gpu` passes in a child process.
- **CPU fallback.** With `libmayaz_metal.dylib` removed, the runner reports `gpu: none`, `golden gpu` refuses
  (exit 2), and `golden cpu` still passes (8.94e-6). The metal runtime returns NULL or a negative code and never
  aborts. `decide_gpu` returns −5 for a model and GPU handle that don't belong together, and −10 for a GPU or
  compile failure.
- **Crossover, measured before use.** `proto/notes/bench-engines-m4.txt`:
  - The CPU wins up to 64 tokens: 1,087 against 1,086 µs at 64, a tie.
  - The GPU wins from 66: 1,264 against 1,302 µs.
  - Metal's `decide_auto` switches at 65 tokens (the M1's agx tier switches at 289).
- **Warm timings** (`proto/notes/bench-latency-m4-gpu.txt`):
  - 23 tokens: 0.97 ms
  - 71: 1.22 ms
  - 272: 2.49 ms
  - 565: 5.42 ms
  - Both engines together: 269 decisions/s at 565 tokens (`bench-duo-m4.txt`).

