# IlkLean.Wasm: a Lean model of the WebAssembly the Flight encoder uses

[task-flight-wasm-model](../../../../.tasks/task-flight-wasm-model.md), following [the proof note](../../../../proto/notes/ilk-wasm-proof.md).
Definitions only, in the library's subset ([SUBSET.md](../../SUBSET.md)); core Lean only; independent of `IlkLean.A64`.

| file | what |
|---|---|
| [Syntax.lean](Syntax.lean) | values, block types, the instruction AST, functions, the module |
| [Decode.lean](Decode.lean) | bytes to instructions: LEB128 by the binary format's rules, every admitted opcode, the block structure matched (`decodeBody`); `admitted` is the list the decoder may produce |
| [Num.lean](Num.lean) | the numeric operators: integers on `BitVec`, the four float operators on the bits, the i8x16 lanes |
| [Sem.lean](Sem.lean) | the state (operand stack, frames with labels, globals, memory, pages), `step`, `runGo`, `invoke`; every step reports its stores |

**What it covers.** The 83 instructions of `proto/flight.ilk/bin/wasm32/encode.wasm` (`proto/flight.ilk/ref/wasm/ops.py`), and nothing else:
`admitted` is exactly subset.toml's `[wasm]` (`ilk/test_ilk.py`), and an instruction that is not on it decodes to nothing. One memory, no
imported functions, no tables.

**How it differs in form from the spec.** The spec reduces structured instructions: a block becomes a label around its body. The model keeps a
program counter into the decoded body and a list of labels. Each label holds the index to continue at, its arity and the operand-stack
height at its entry; the decoder works out each block's `end` and `else` once. Agreement is checked at call boundaries, not proved step by step.
The engines' differential test is the evidence, and the spec's own tests are a second witness ([difftest/wasm/](../../difftest/wasm/README.md)).

**What it assumes.**
- **Bodies validate.** Where an unvalidated one would go wrong, the model says `invalid`; it does not check every type.
- **No stack exhaustion.** The model has no call-depth limit, while an engine traps on deep recursion.
- **`memory.grow` succeeds within the module's maximum.** The spec also permits failure, for instance under resource limits.
- **NaN payloads.** `f64.trunc` of a NaN gives the input with its quiet bit set. That is one member of the set the spec allows, so a proof
  that reads such a payload holds only for engines that choose the same.

**What a proof about Flight's module trusts, beyond the Lean kernel and `Init`:**
- this model;
- the claim that four engines agreeing (V8, SpiderMonkey, JavaScriptCore, Wasmtime) represents the specification ([ADMISSIONS.md](../../ADMISSIONS.md) A-0014 through A-0016);
- the extractor that turns the module into the functions, types, globals and data the model takes. Today that is `gen.lean_module` and
  `WasmDiff.lean`; for proofs it will be the step that writes a module's Lean data, like A64's words file.
