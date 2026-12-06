---
id: task-mayaz-web-wasm
level: low
status: pending
blocked_by: ["task-mayaz-web-contract"]
---

# Build and check the browser WebAssembly baseline

Compile the complete portable C99 Mayaz path to WebAssembly and provide the
browser bindings, text/tokenizer and asset loading needed by the web contract.
Start with a broadly usable single-threaded baseline; feature-detect SIMD or
threads rather than requiring them. Document toolchain, browser security and
serving requirements, model memory, and any cross-origin isolation needed
for optional threads.

Done when a real browser loads the actual model and runs text and golden
decisions locally with the documented correctness evidence, reports its
actual engine, reuses and releases the model, and has reproducible build and
test instructions. Record unsupported browsers or reproducible blockers.
