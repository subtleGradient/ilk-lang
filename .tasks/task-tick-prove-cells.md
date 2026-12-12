---
id: task-tick-prove-cells
level: low
status: in-progress
blocked_by: ["task-tick-a64"]
---

# Prove `tick`'s pure AArch64 cells

Parse, render and the slot table, against their laws, in the existing Lean model; admit encodings through the SOP with the hardware diff test.
The law to watch: no request byte reaches any output.

Done when each cell is `proved (draft law)` and its blind mutants are rejected.

## Working notes (2026-12-11, lane/tick-prove-cells, Claude Fable 5.2; started 19:33, WIP)

Not Evidence yet: what was worked out from the reading, before any proof ran. A usage limit cut the first sitting
after the reading; nothing had been written. Generated tokens are not reported by the harness.

- **Order**: slots (every word admitted), then the admissions (`adr`, `ldrb`/`strb` register offset, `udiv`, `msub`),
  then render, then parse; re-prove `mayaz:bias` and `dllm:gather` after the model changes.
- **Each cell needs a binding file** `laws/<cell>.aarch64.ilk.lean` (`law_aarch64`, as `dllm:gather` has), a cell
  term under `ilk/lean/IlkLean/A64/Cell/`, and the proof in `impl/aarch64/<cell>.ilk.lean` beside the closed laws
  already proved there.
- **Constant data inside the cell.** parse and render read a table that sits after their `ret` (`adr` + a load). The
  model keeps code out of data memory (`Env.code`; State.lean: "a cell cannot load or store its own words"). So the
  binding has to say what the hardware gives for free: the data memory at the table's address holds the table's bytes
  (the cell's own words), and no output buffer overlaps them. The footprint then allows loads of exactly those bytes
  (spec.ilk's `\cap`: "reads its own 16/48 bytes of constant data").
- **No echo, where it has to live.** render: the binding's `functional` gives the 47 output bytes as `Tick.render t c`,
  a function of the two registers only, and the footprint says no load outside the cell's own template, so no byte of
  any buffer can reach the output. parse: the output is the state word and the verdict word, both functions of
  `Tick.feed`'s three numbers; the footprint says the only stores are those two words, so no request byte is copied
  anywhere. Both are to be stated as conjuncts of `law_aarch64`, not left to the reader.
- **R8** (`sdiv` wrong only for t ≥ 2^63): the Lean law's `t : Nat` bound to x1 as an unsigned number is the wider
  contract and the one to prove; spec.ilk's `t ≥ 0` as a signed long is the narrower one, and the side to change.
