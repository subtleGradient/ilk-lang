---
id: task-tick-prove-cells
level: low
status: done
blocked_by: ["task-tick-a64"]
---

# Prove `tick`'s pure AArch64 cells

Parse, render and the slot table, against their laws, in the existing Lean model; admit encodings through the SOP with the hardware diff test.
The law to watch: no request byte reaches any output.

Done when each cell is `proved (draft law)` and its blind mutants are rejected.

## Evidence (2026-12-12, lane/tick-prove-cells)

- `ilk align proto/tick.ilk` aligned. On tosh, `ilk prove proto/tick.ilk --fresh` checked 4/4 files with the
  subset and axiom gates. [Parse](../proto/tick.ilk/laws/parse.aarch64.ilk.lean),
  [render](../proto/tick.ilk/laws/render.aarch64.ilk.lean) and [slots](../proto/tick.ilk/laws/slots.aarch64.ilk.lean)
  each earned footprint and functional evidence: **`proved (draft law)`**. The fresh ledger matched the recovered
  records except for timestamps. `ilk status` still lists swept and golden as missing; no law is ratified.
  The loop's closed examples earn no machine-code label. The x86 host skipped the native listing gate; a separate
  `mclist` comparison on tosh matched all 73, 41 and 14 listing words respectively to the Lean cell terms.
- No echo within the cells: parse writes only `feed` state and verdict (`feed_small` bounds reachable states);
  slots writes the serving count; render reads only its template and writes the fixed chunk and zero from the two
  registers. R8 is covered over unsigned 64-bit values, beyond the signed checker's nonnegative range.
  The [package README](../proto/tick.ilk/README.md) records the literal-table assumptions and remaining loop obligation.
- [Recovered proof results](../proto/tick.ilk/laws/proof_mutants.result.json): 8/8 per cell, **24/24 rejected**
  by the [mutant runner](../ilk/lean/test/tick_mutants.py). For 21 instruction edits the committed proof fails at
  `insts_ok` and the regenerated decode fails in block proofs; R6, R7 and M6 fail the literal checks both ways.
  These are proof failures, not counterexamples to every mutant under every precondition.
- Trusted base: [A-0013](../ilk/lean/ADMISSIONS.md), five decoder and execution cases, no new axiom.
  The [2026-12-11 hardware run](../ilk/lean/difftest/README.md#a-second-machine-renegade-cortex-a53-linux)
  compared those five on renegade's Cortex-A53 with Lean on tosh: 513,440 cases, zero mismatches; replay caught
  24/24 planted semantics bugs. No second CPU for these encodings. The model files match `068c935`.
- On tosh `ilk checks` matched master `cb2c16e` for rand, empty, exh, golden, pairs and bounded. Proof library
  and subset hashes changed; `ilk prove` confirmed the refreshed `mayaz:bias`, `dllm:gather` and `hello:hello`
  records reusable. The last is a closed law only.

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
