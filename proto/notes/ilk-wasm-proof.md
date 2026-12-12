# Proving WebAssembly machine code: what exists, and the plan (2026-12-11)

For [task-flight-wasm-listings](../../.tasks/task-flight-wasm-listings.md), feeding [task-flight-prove](../../.tasks/task-flight-prove.md). The
AArch64 Lean model was checked against hardware: every admitted encoding passed 100,000 random states and an edge set, run natively on cake, with
zero mismatches ([task-lawdd-a64-difftest](../../.tasks/task-lawdd-a64-difftest.md), [difftest/](../../ilk/lean/difftest/README.md)).
WebAssembly has no hardware to run against. Its engines and its specification's own executables take that place.

Sources were read on 2026-12-11 from the repositories themselves (GitHub pages and API; the web search tool returned HTTP 402 all day). Points
marked *(memory)* were not re-checked today.

## What exists

| what | prover | covers | executable | checked against | state, 2026-12-11 |
|---|---|---|---|---|---|
| the specification (WebAssembly 3.0, W3C) | none: SpecTec DSL | everything: syntax, validation, execution, binary and text format | SpecTec's interpreter backend runs `.wast` from the DSL itself; the OCaml reference interpreter (`interpreter/`, `wasm`) | the official core test suite (`test/core/*.wast`), which every engine also runs | the document is generated from SpecTec (`spectec/` in WebAssembly/spec). Its main branch has backends for AST, interpreter, LaTeX, prose and splices, and no prover backend |
| SpecTec prover backends | Lean 4, Rocq, Isabelle, Agda | the whole DSL, so the whole spec, generated | Lean: whatever the generated definitions compute | Rocq branch: proofs regenerated with the spec (`rocq-backend-proof`, 2026-12-08) | **Lean: active and unmerged.** Branch `lean-backend-pr` of Wasm-DSL/spectec (Yong Zheng Yew, last commit 2026-12-11 20:30Z). `lean-backend-proof` (Maxime Legoupil, 2026-11-12) has generated `wasm1.0/2.0/3.0.lean` and a type preservation and progress effort. `lean4-wip` (Joachim Breitner, 2026-02) was the start |
| WasmCert-Rocq (was WasmCert-Coq) | Rocq | Wasm 2.0, plus subtyping and tail calls; SIMD by opaque opcodes | WasmRef-Rocq, an interpreter proved sound against the semantics, extracted to OCaml (`wasm_rocq_interpreter`) | the official core test suite in CI | maintained (copyright 2019–2026). Type safety, a sound and complete type checker, numerics via CompCert, sound instantiation. The binary parser is not verified. Iris-Wasm (PLDI'23), a separation logic for Wasm programs, sits on a branch and in logsem/iriswasm |
| WasmCert-Isabelle | Isabelle2026 + AFP | Wasm type soundness (Watt, CPP'18, updated) | extracted OCaml definitions, plugged into a modified reference interpreter | the reference interpreter's tests | maintained (tested with the AFP of 2026-11-19). WasmRef-Isabelle, a verified monadic interpreter published as an industrial fuzzing oracle (PLDI'23), comes from the same group *(memory)*. Today's Wasmtime fuzz crate depends on wasmi and V8, not on it |
| Wasm.lean (argumentcomputer) | Lean 4 | an implementation | yes | — | last push 2023-12: stale |
| lean-wasm (aionescu) | Lean 4 | an intrinsically typed interpreter, small | yes | — | last push 2025-03 |
| engines | — | V8 (Node, Chromium), SpiderMonkey, JavaScriptCore, Wasmtime/Cranelift, wasmi | yes | each other and the core test suite; Wasmtime fuzzes against wasmi and V8 | three of them run on tosh today (`tools/wasm-toolchain`) |

The spec test suite's assertions match a NaN result with `nan:canonical` or `nan:arithmetic`, not with a bit pattern. Float results that are NaN are
nondeterministic by the specification, so engines may legitimately differ in the payload, and every comparison below has to match NaNs as a set. Integer
instructions, memory and control are deterministic. A trap is an outcome to compare too.

## What a model needs here

`flight`'s encoder runs in linear memory with integers and branches: i32 and i64 arithmetic, comparisons, loads and stores, `memory.copy` and `memory.fill`,
blocks, loops, `br`, `br_if`, `br_table`, `if`, calls, locals and globals. Floats appear only where a number is formatted, and integer code with
`f64.reinterpret_i64` can do that. The proofs are about specific functions in specific modules (`ilk prove` style: annotations bound to units, as the
listing already binds them). Metatheory of the whole language is not needed.

## Recommendation: a small hand-written Lean model, diff-tested against four engines and the spec's tests

**Build** `ilk/lean/IlkLean/Wasm/` in the repository's Lean subset ([SUBSET.md](../../ilk/lean/SUBSET.md)), shaped like `A64/`:

- `Decode.lean`: bytes to instructions for the admitted rows of [`wasm.toml`](../../ilk/mc/wasm.toml), with block structure. The words a proof sees are
  then the listing's bytes, as for Arm.
- `State.lean`, `Sem.lean`: an operand stack of values, locals, globals, linear memory as bytes (little-endian, with bounds), and a label stack.
  Use a small-step `step` over the instruction sequence with explicit labels, as in the spec, so that a loop's invariant sits at its header and
  `br` is a jump to a known place. Traps are a result. Integer ops are `BitVec 32` and `BitVec 64`, and the A64 model's `Bits` lemmas carry over.
- Admit integers, memory and control first, about 110 rows. Floats come later, by admission, with NaN results as a set.

**Check** it the way A64 was checked, with engines in the place of the hardware. One command (`ilk/lean/difftest/wasm.sh`) runs on tosh:

1. **Decoder parity**: Lean's `decode` against `wasm.py` on every admitted row, and on the million random sequences of `test_wasm.py`. This is what
   `leancheck.py` does for Arm.
2. **The spec's own tests**: `wasm-tools json-from-wast` turns `test/core/{i32,i64,memory,address,br,br_if,br_table,block,loop,if,call,local_*,global,...}.wast`
   into modules and commands. The Lean model runs every `assert_return` and `assert_trap` whose module uses only admitted instructions. These are
   the spec authors' edge cases, and the nearest thing to a rank-1 anchor ([RATIFY.md](../../ilk/lean/RATIFY.md)).
3. **Engine difftest**: for each admitted instruction, an edge set plus 100,000 random states (operands, locals and a 256-byte memory window,
   including out-of-bounds addresses), as for A64. The cases go into one module per instruction. A JS driver calls `run(i)` per case and catches
   traps, and the same driver runs in Node (V8), SpiderMonkey's `js` shell and WebKitGTK's `jsc`. Wasmtime, a pinned release added to
   `tools/wasm-toolchain`, runs it as a fourth engine that is not a browser's. Each case's post-state (stack, the memory window, trap or not) must be
   equal across all engines and the Lean model (`#eval`, compiled as `A64Diff.lean` is). When engines disagree with each other on a deterministic
   instruction, that is an engine bug to report, not a model fix.
4. **Mutants**: the model with one rule changed must fail step 2 or 3. `gather_mutants.py` does this for A64.

**Later, as the anchor**: when SpecTec's Lean backend lands upstream, generate the spec's Lean definitions and prove that the hand-written `step` agrees with the generated reduction
relation for each admitted instruction. Until then, steps 2 and 3 are the evidence, and the model's label is `cross-checked`, not `ratified`.

**Why this one.** The hand-written model is small, in the subset that `ilk prove` already trusts, and it follows the listing's bytes. The
SpecTec Lean output is the authoritative source but is unmerged, generated outside the subset, relational and large, and it moves with the spec every
week. It is the right anchor and the wrong working model. WasmCert-Rocq is verified and conformance-tested, but a Rocq proof can't be used from
Lean; its extracted interpreter is worth adding as a fifth oracle only if the four engines ever disagree. Engines alone are not a model: they show
behaviour, not the reasons a proof needs.

**Cost** (agent time; compute is minutes on tosh):

| step | work | estimate |
|---|---|---|
| Decode, State, Sem for about 110 integer, memory and control rows; a `run` that a proof can unfold | Lean, about 1,500–2,000 lines | 2–3 days |
| decoder parity (step 1) | about 150 lines, plus the existing generator | ½ day |
| spec tests through the model (step 2): json-from-wast, a runner, the filter by admitted rows | about 300 lines | 1 day |
| engine difftest (step 3): case generator, JS driver, comparator, `wasm.sh`; Wasmtime pinned | about 600 lines | 1–1½ days |
| mutants (step 4) | reuse `gather_mutants.py`'s shape | ½ day |
| **total to `cross-checked` for integers, memory and control** | | **5–6½ agent-days** |
| floats with NaN sets (later) | IEEE f32/f64 in Lean; `A64/Float.lean` has f32 pieces | 2–3 days |
| SpecTec agreement (when it is merged) | generation, then one lemma per row | unknown until the backend lands; watch `lean-backend-pr` |

Nothing here needs the user: the tools install user-locally, and the engines are already on tosh.
