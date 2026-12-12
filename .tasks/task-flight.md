---
id: task-flight
level: high
status: pending
blocked_by: ["task-flight-laws", "task-flight-a64", "task-flight-wasm-listings", "task-flight-wasm", "task-flight-prove", "task-flight-bench", "task-flight-wasm-model", "task-flight-wasm-prove", "task-flight-demo"]
---

# `flight`: a law-driven React Flight encoder in machine code

The user (2026-12-11): "a machine code implementation of the React Flight and add that to our trial here. And law driven React Flight via machine code",
"a ludicrously high perf React Flight via machine code with laws that we can ship as WASM and arm machine code and x86 machine code and with Lean laws
and stuff so we can prove that its legit. We can skip the react specific stuff and focus first on the basics and progressively refine it."

React Flight is the wire format React Server Components stream to the browser: rows of `id:payload\n`, where a model is JSON with `$`-prefixed references to
other rows, so parts can arrive late and out of order. Package `proto/flight.ilk`, exempt like `tick.ilk`. React itself is reference material at a pinned
commit in `repos/react` (`tools/repos-pull`); its own encoder is the strongest anchor for every law (rank 1 in [RATIFY.md](../ilk/lean/RATIFY.md)).

**Progressive, basics first:** values (null, booleans, numbers, strings, arrays, plain objects), the escaping of `$`, row ids and references, outlined
and deferred rows (promises), long text rows, then errors, special values and the rest. Components, hooks, client references and bundler
details come last or never.

**Targets in order:** AArch64 (the model, the tools and renegade exist), then WebAssembly, which needs a listing format and, for proof, a model; x86-64
stays paused (user, 2026-12-11) until it is resumed. Speed is measured against React's own encoder.

**Later, not yet:** publishing to npm ([task-flight-npm](task-flight-npm.md), paused until the user resumes it). Nothing waits on it.
