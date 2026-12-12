---
id: task-flight-wasm
level: low
status: pending
blocked_by: ["task-flight-laws", "task-flight-wasm-listings"]
---

# The Flight encoder in WebAssembly

The same encoder as WebAssembly listings, conforming byte for byte, run in Node and in browsers, and measured against React's own encoder in the same
engine. SIMD where it pays.

Done when `conform` passes in Node and a headless browser, and the speed table is in Evidence.
