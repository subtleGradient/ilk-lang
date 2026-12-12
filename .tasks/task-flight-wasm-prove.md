---
id: task-flight-wasm-prove
level: low
status: pending
blocked_by: ["task-flight-wasm-model", "task-flight-wasm"]
---

# Prove the Flight WebAssembly encoder

Bind the [Lean model](../ilk/lean/IlkLean/Wasm/README.md) to the checked module bytes. Start with a leaf function
and a mutation that changes its result. Reuse the package laws; name the well-formed arena, memory growth and
stack assumptions. Keep host scheduling and the duplex protocol outside the encoder claim.

Done when the actual module earns `proved (draft law)` for byte output, termination and memory footprint on
valid arenas, proof reuse tracks the module and model, and the proof rejects a behaviour-changing mutant.
