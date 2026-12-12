---
id: task-flight-wasm-model
level: low
status: done
blocked_by: ["task-flight-wasm"]
---

# A Lean model of WebAssembly, checked against four engines

The plan is [the WebAssembly proof note](../proto/notes/ilk-wasm-proof.md): a hand-written model of the integer, memory and control instructions the
WebAssembly Flight encoder uses (not all ~110 unless it uses them), checked against `wasm.py`, the spec's core tests, and an edge set plus random states
per instruction in V8, SpiderMonkey, JavaScriptCore and Wasmtime, with mutants of the model shown to fail. Its estimate is 5 to 6½ agent-days to
`cross-checked`; record the real cost against it.

Done when every instruction the encoder uses is admitted through the SOP with its engine evidence, and the cost is in Evidence.

## Evidence — 2026-12-12

- **Cross-checked** [Lean model](../ilk/lean/IlkLean/Wasm/README.md). The [encoder inventory](../proto/flight.ilk/ref/wasm/ops.py)
  counts 1,681 occurrences in 14 functions. [Admissions A-0014 through A-0016](../ilk/lean/ADMISSIONS.md) cover
  all 83 distinct instructions: 67 scalar/memory/control, 10 SIMD and 6 binary64. None missing from this encoder.
- [Four-engine receipts and reproduction](../ilk/lean/difftest/wasm/README.md): tosh, V8, SpiderMonkey,
  JavaScriptCore and Wasmtime, 6,927,551 calls including 681,095 traps, zero engine or model disagreements.
  Coverage counts cases in tagged modules, not instructions retired. The final decoder agreed with `wasm.py` on
  every encoder function and 1,000,000 generated bodies; 6,595 applicable core-suite calls passed.
  The harness found reversed result order and an unmatched `else` accepted by the decoder (fixes `64e5f04`, `fb6ad32`).
- [Mutants](../ilk/lean/difftest/wasm/results/mutants.json): tosh `d20261212-100302-c667e2`, using the
  four engine outputs from `d20261212-095517-b84c20` (`--phase all -n 128`, one shard).
  The expanded original agreed on all 180,963 calls. 36 mutants disagreed with engines and one accepted
  an overflowing unsigned LEB128 that the reference refused. A wrong shift mask replaces an unbounded
  shift mutant that consumed excessive memory. Build failures do not count.
- `ilk checks` matched master `9bf179e` byte for byte (all six versions). Lean proof identities changed.
  Cake `d20261212-101010-c2493a` refreshed all ten AArch64 proof records: `dllm:gather`, `mayaz:bias`,
  `tick:parse`, `tick:render`, `tick:slots` earn **proved (draft law)**. `hello:hello`, `tick:loop` and
  Flight's three worked-example proofs typecheck but earn no cell proof.
- Gate suite: `python3 ilk/test_ilk.py` on tosh `d20261212-101154-c77709`, 148 tests, 14 skipped,
  zero failures after refreshing the proof records. This includes the decoder-list and receipt checks.
- **Cost:** about 56 minutes of observed lane time versus the 5–6½ agent-day estimate. Approximation from
  the branch base to the last WIP edits (23:24–23:58 EST December 11), plus resumption through verification
  (about 09:53–10:15 December 12), including waits within those windows. Excludes the overnight interruption;
  the first engine run took 38m48s of wall time and finished during that gap.
- The model assumes engine consensus, validated bodies, sufficient stack and successful in-limit growth.
  Truncation chooses one permitted NaN payload. No new Lean axiom. Neither a ratified semantics nor an encoder
  proof; the latter belongs to [task-flight-wasm-prove](task-flight-wasm-prove.md).
