---
id: task-flight-wasm-listings
level: low
status: pending
blocked_by: []
---

# Machine-code listings for WebAssembly

A third ISA for listings: `.ilk.wasm.htm`, spelled in the standard text format (WAT) as the official tools print it, round-tripping exactly to the
binary module, with `ilk fmt`, teaching errors and the viewer, as for AArch64. WebAssembly is structured (no free jumps), so say what a "word" is
and how labels and blocks map. Check against `wasm-tools` or WABT, and run a hello module in Node and in a headless browser on tosh.

Find out what exists for proving WebAssembly (WasmCert in Isabelle and Coq, the spec's own reference interpreter, anything in Lean) and recommend how a
Lean model for the instructions we use should be built and checked, in the way the AArch64 one was checked against hardware.

Done when the round trip holds on every module the tools produce for the hello program and on a million random valid instruction sequences, and the
recommendation is written.
