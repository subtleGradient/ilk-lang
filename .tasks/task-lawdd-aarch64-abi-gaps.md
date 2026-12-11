---
id: task-lawdd-aarch64-abi-gaps
level: low
status: done
blocked_by: ["task-lawdd-bias-functional"]
---

# State the ABI rules `law_aarch64` leaves out

Writing [the AAPCS64 checklist](../ilk/lean/anchors/aapcs64.toml) showed what
[`law_aarch64`](../proto/mayaz.ilk/laws/bias.aarch64.ilk.lean) does not say. `bias.s` complies with each where it
applies, but the law would also accept a cell that does not:

1. **Memory below SP:** a cell that writes its scratch without first lowering SP passes the law. A signal handler could
   then overwrite it. This one matters; state that every access to the scratch happens with SP at or below it.
2. **Stack limit:** `pre_aarch64` asks only `8·Lq ≤ sp`, not that the scratch stays above the thread's stack limit.
3. **FPCR and streaming mode:** the model has neither, so the law should name them as assumptions.
4. **Tagged pointers:** two pointers with different top bytes can name the same memory. Assume untagged pointers, named.

Wait for the functional proof, which is editing the same statement, then add each as a clause or a named assumption and
re-prove. Every later AArch64 cell inherits the result, so put the shared part where the next cell can reuse it.

Done when 1 is proved for `bias`, a mutant that writes below SP is rejected, and 2 to 4 are clauses or named assumptions
anchored to the checklist.

## Evidence (2026-12-11)

**Status `done`:** item 1 is proved for `bias` and a mutant that uses the scratch without lowering SP is rejected;
items 2 to 4 are clauses or named assumptions anchored to the checklist.

Lane `lane/abi-gaps`. Lean 4.34.0 on cake and tosh. On gold: `as`/`objcopy` for the mutants' words, and
`ilk/a64cell.py` once through `tools/gold-slot` to regenerate the cell term (only its header line changed).

**Rung: unchanged, `proved (draft law)`**, at every commit of the lane. The law is stronger than before; it is
still `draft`. `ilk ratify proto/mayaz.ilk --col bias` fails exactly where it did before this lane: G1, on the
checklist's missing outside review (`aapcs64`, `a64-stack`, `m:abi:aapcs64`), plus on cake the ONNX file that host
does not have. G3 stays not-run behind G1, and the other gates' artifacts are missing as before. The four new
anchors raise no finding.

**What [`law_aarch64`](../proto/mayaz.ilk/laws/bias.aarch64.ilk.lean) says now, by item.**

1. *Memory below SP.* Two new conjuncts about the run's `events` (SP before and after each instruction, with the
   access it made):
   - `respectsStack limit`: no access to the inactive region `[limit, SP)` (checklist item 43, and Apple's 47). A
     load reads at or above SP as it was before the instruction; a store leaves its byte at or above SP as it is
     after it, so a push and a pop are allowed.
   - `holdsFrame (sp − 8·Lq) sp`: for each scratch byte, all accesses lie in one stretch of the run, and SP is at or
     below the byte at every instruction boundary inside it. This is the part that makes the functional law
     survive a signal handler: what the cell stored is what it loads back.

   The model still has no interrupts. These clauses are the rule that keeps a run safe from one; they do not
   model one.
2. *Stack limit.* The law quantifies over a number `limit` with `stackRoom limit sp (8·Lq)` and, for each buffer,
   `outsideStack limit sp …` (no buffer in `[limit, sp)`: items 41 and 43 forbid any access there, so a caller cannot
   pass a pointer into it). The proof uses both. Anchor `a64-stack-limit` names what stays assumed: that the
   caller's real limit is such a number.
3. *FPCR and streaming mode.* Named assumptions `a64-fpcr` (items 26–30) and `a64-streaming` (items 33, 34), in
   the law's prose and in `anchors.toml`. No conjunct: the model has no such state.
4. *Tagged pointers.* Five `untagged` preconditions (every address the law names ends at or below 2^56), anchor
   `a64-untagged` (items 10, 11, 36). The proof does not use them; they narrow the law to where the model is
   faithful.

**The mutant.** `no-frame` in [bias_mutants.py](../ilk/lean/test/bias_mutants.py): `sub sp, sp, x6` becomes
`sub x7, sp, x6`, and the two other uses of SP are neutralised (three words). Its outputs, footprint and registers
at return are the real cell's.

- Lean: rejected. The committed proof fails at `insts_ok`; with only its instruction list changed it fails in
  `prologue_a` (SP is not below the scratch at word 5). 8/8 mutants rejected on cake and on tosh.
- Existing evidence ([bias_mutant_evidence.py](../proto/mayaz.ilk/laws/bias_mutant_evidence.py), cake): **it slips
  past both.** 0 of 6 `\ev rand` cases differ, and the bounded run passes all 513 M cases (176 s). The law before
  this lane accepted it too. Only the two new conjuncts tell it from the real cell.

**Checks.**

- `ilk prove` under the gate, cake: `lean-ok bias/aarch64 10.13s` (10.35 s in all) on the tree merged with master `2954645`; about 10 s before the lane, so the new clauses cost no measurable checking time, `earns: proved (draft law)`. (Since the
  proof-record lane merged, a second run is `reused … Lean not run`.)
- `ilk prove --fresh` under the gate, tosh: `lean-ok bias/aarch64 39.69s`, `earns: proved (draft law)`. tosh is
  x86-64, so the listing gate is skipped there ("this host does not build that tier"); cake runs it.
- `#print axioms`: `law_aarch64_proof` and all 269 theorems of the proof file and the lemma files depend on
  `propext` and `Quot.sound` only.
- No tactic or encoding admitted: the same nine tactics.
- Tests, tosh: `ilk/test_ilk.py` 108 tests OK (2 skipped), `ilk/test_labels.py` 27 tests OK,
  `ilk/lean/test/run.sh` both PASS. gold: `ilk align proto/mayaz.ilk`, the subset gate scan and
  `tools/markdown-links --check` clean.

**Where the shared part is, and what a second cell gets for free.**

- *Statement.* [Abi.lean](../ilk/lean/IlkLean/A64/Abi.lean), 11 definitions, no proofs: `Event`, `events`,
  `Event.loads/stores/touches`, `stackRoom`, `outsideStack`, `respectsStack`, `holdsFrame`, `untagged`, and
  `returnsAapcs64` (the return shape, the same text as `bias`'s `returns`). With `Returns`, a second cell's
  `law_aarch64` is: its own argument binding, its own `pre`, footprint and functional shapes, and then these lines
  with its own buffers and frame size. Nothing about the stack or the return has to be thought out again.
- *Not shared:* `within`, `disjoint`, `inCells`. They are layout vocabulary, not AArch64, so their home would be a
  law helper in the library, which needs another family's review
  ([ADMISSIONS.md](../ilk/lean/ADMISSIONS.md), `cross_review`). `gather`'s law restates the two or three it needs
  (one line each). The four `a64-…` assumption anchors are per law: the next `anchors.toml` copies them.
- *Proof, generic and reusable as is* (1,694 lines with Abi.lean, 208 theorems in the six lemma files): the event-carrying `Runs` and
  `Reaches` with their composition lemmas; one `exec_*` lemma for each of the 34 encodings; the frame lemmas
  (`run_mem`, `run_keepsX`, `run_keepsV`); `returnsAapcs64_of_run`, which gives the whole return clause from two
  closed checks on the decoded cell and the final SP; `respectsStack_of_phases` and `holdsFrame_of_phases` for a
  cell with one frame, `respectsStack_of_fixed` for a cell with none (`gather`); `returns_of_run` for "the run
  returns"; the lane, mask and read-after-write lemmas.
- *Not free:* the cell's own cut points and invariants, its `okAccess`, its value specification and the lemma
  that this is the law's; any encoding outside the 34 (admission, hardware diff test, `exec_*` lemma,
  destination fields). A cell that pushes registers in steps does not fit `frameEvent` (SP pinned at one value):
  the law's shapes allow it, the phase lemma does not cover it.
- For `bias` the cost of the new clauses was: the prologue cut in two at the instruction after `sub sp`, three
  hypotheses threaded to the final theorem, one lemma (`ok_above`), and no change to any loop or block proof beyond
  the predicate's name. The proof file went from 1,152 to 1,249 lines.

**Trusted-base changes to report.**

- `Abi.lean` is new and trusted the way `Returns` and the views in `State.lean` are: a law means what these
  definitions mean. It has not been read by another model family:
  [task-lawdd-abi-shapes-review](task-lawdd-abi-shapes-review.md).
- The law text `law_aarch64` changed: one quantified number, ten preconditions, two conjuncts.
- `Runs`/`Reaches` were redefined over events. They are proof devices, checked by the kernel, not trusted.

**Left as it is, on purpose.** `bias.ilk.lean` keeps its own `returns`, which is `returnsAapcs64` word for word;
replacing it is an edit to an anchored clause of the hardware-neutral file and belongs to the ratify lane.
