---
id: task-flight-wasm-model
level: low
status: pending
blocked_by: ["task-flight-wasm"]
---

# A Lean model of WebAssembly, checked against four engines

The plan is [the WebAssembly proof note](../proto/notes/ilk-wasm-proof.md): a hand-written model of the integer, memory and control instructions the
WebAssembly Flight encoder uses (not all ~110 unless it uses them), checked against `wasm.py`, the spec's core tests, and an edge set plus random states
per instruction in V8, SpiderMonkey, JavaScriptCore and Wasmtime, with mutants of the model shown to fail. Its estimate is 5 to 6½ agent-days to
`cross-checked`; record the real cost against it.

Done when every instruction the encoder uses is admitted through the SOP with its engine evidence, and the cost is in Evidence.
