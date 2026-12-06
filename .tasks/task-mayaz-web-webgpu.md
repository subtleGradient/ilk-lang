---
id: task-mayaz-web-webgpu
level: low
status: pending
blocked_by: ["task-mayaz-web-contract"]
---

# Implement and evaluate browser WebGPU inference

Probe WebGPU adapter features and limits and build a Mayaz compute path, using
Wasm for any explicitly identified CPU work. Evaluate raw WGSL against
[TypeGPU](https://docs.swmansion.com/TypeGPU/), a TypeScript toolkit that
generates WGSL and interoperates with WebGPU. Compare kernel expressiveness,
build/dependency cost, portability, debugging and measured performance; record
the choice rather than assuming TypeGPU is mandatory.

Handle missing adapters, insufficient limits, device loss and model resource
cleanup with visible, correct fallback. Measure initialization, uploads and
warm inference separately. Done when real browser/device runs produce golden
and text decisions within the contract's tolerances, identify actual GPU and
CPU work and build identity, and demonstrate fallback, or document a
reproducible blocker without claiming GPU support.
