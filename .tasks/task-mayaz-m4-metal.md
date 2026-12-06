---
id: task-mayaz-m4-metal
level: low
status: pending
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
