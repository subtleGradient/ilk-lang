---
id: task-lawdd-bias-functional
level: low
status: done
blocked_by: ["task-lawdd-bias-footprint"]
---

# Prove `bias`'s functional law for every input (verdict L4)

Extend the footprint proof's invariants so they also carry the values:
after the run, every `bg`/`bl` cell in range equals `mask_bias` bit for bit.
Reuse the footprint proof; don't fork it.

Done when `ilk prove` passes under the gate on tosh and cake, `#print axioms`
is clean, the warm re-check time is recorded, and a mutation that changes
the local window from 64 to 63 is rejected, as is a mutation that swaps
`cmge` for `cmgt` (or a nearest equivalent). Say whether each mutation also
slips past the existing `rand 16` evidence, which shows what the proof buys.

## Evidence (2026-12-11)

**Status `done`:** every done-criterion is met, as shown below.

Lane `lane/bias-functional`. Lean 4.34.0 on cake (M4) and tosh. Nothing heavy ran on gold: `as` and `objcopy` on
`bias.s` and its seven mutants, for their words (`bias_mutants.py --assemble`, three times).

**Rung earned: `proved (draft law)` for `mayaz:bias/aarch64`.** `ilk prove` prints `earns: proved (draft law)` on
both hosts and `ilk status proto/mayaz.ilk` reads it from the ledger. `footprint-proved` held at every commit on
the way. Missing: a ratified law. `ilk ratify proto/mayaz.ilk --col bias` on cake after this change still says
`draft`: G1 refuses for want of an AAPCS64 checklist
([task-lawdd-aapcs64-checklist](task-lawdd-aapcs64-checklist.md)), as before.

**What is proved.** [`law_aarch64`](../proto/mayaz.ilk/laws/bias.aarch64.ilk.lean) now has the `functional`
conjunct: for every entry state that meets `pre`, `pre_aarch64` and the two binding conditions, the cell returns,
and in the exit memory every word `bg[m, j]` and `bl[m, j]` with `m, j < Lq` equals `maskBias pos seg L false m j`
and `maskBias pos seg L true m j`, bit for bit. `pos i` and `seg i` are the entry memory's i32 at `posA + 4·i` and
`segA + 4·i`, read as signed numbers (the `seg` binding is new in the law file). `footprint` and `returns` are
proved as before. This is a change to law text: one conjunct and one `let`, which the procedure counts as a
strengthening.

**How, in one paragraph.** The footprint proof was extended, not forked: the same six cut points, the same block
and loop lemmas, each invariant now with three parts (registers; vector registers as four lanes; memory in terms of
the entry memory). The copy loop establishes that the scratch holds `pos`/`seg` padded with 0 and -1 (`Copied`). The
row loop establishes, cell by cell, that memory holds `gcell`/`lcell` (`Cells`): the stored word exactly as the
instructions compute it from one lane. Two lemmas about memory alone (`copied_step`, `cells_step`) carry those
facts across the stores. Last, `gcell_spec` and `lcell_spec` prove the machine's word is the law's
`maskWord (sees …)` and `maskWord (near …)`: the compare masks are Booleans, the Booleans are `sees` and `near`.

**Done criteria.**

- `ilk prove` under the gate, cake (`tools/ilk-remote cake -- ilk-python ilk/ilk.py prove proto/mayaz.ilk --col bias`,
  three warm runs): `lean-ok bias/aarch64 14.02s` to `15.36s`, `earns: proved (draft law)`,
  `1/1 typechecked in 14.27s (subset gate 0.079s)`. Lean alone on the same generated file took 10.3 s earlier in the
  day, so cake was sharing its cores during these runs. The footprint-only proof took 5.3 s.
- `ilk prove` under the gate, tosh (`tools/ilk-remote tosh -- python3 ilk/ilk.py prove proto/mayaz.ilk --col bias`):
  `lean-ok bias/aarch64 45.97s`, `earns: proved (draft law)`, `1/1 typechecked in 46.36s (subset gate 0.232s)`, warm;
  42.1 s on the run before. Tosh's load average was about 5 on 8 CPUs. Tosh skips the listing gate (it does not
  build the tier); cake ran it.
- `#print axioms`: `law_aarch64_proof` and `mayaz.bias.law_aarch64` depend on `propext` and `Quot.sound` only, as
  do all 254 theorems of the proof file and the six lemma files (checked one by one on cake).
- Mutations: table below. `ilk/lean/test/bias_mutants.py` on cake: **7/7 rejected as expected**; the same seven
  results on tosh.
- Also: `ilk/test_ilk.py` and `ilk/test_labels.py` pass on gold (Lean-free part); on tosh, with
  Lean: `test_ilk.py` 107 tests OK (2 skipped), `test_labels.py` 19 OK, `ilk/lean/test/run.sh` every check passes.
  `ilk align proto/mayaz.ilk`: aligned.

**The mutations, and what the existing evidence sees.** Lean: the committed proof fails at `insts_ok` for every
mutant (it is pinned to the words); the last column is where the proof fails when only its instruction list is
changed to the mutant's. Evidence: [bias_mutant_evidence.py](../proto/mayaz.ilk/laws/bias_mutant_evidence.py) on
cake runs each mutant natively on the column's `\ev rand` cases exactly as `ilk check` draws them (6 cases), and
through the bounded run's 513 M cases ([result](../proto/mayaz.ilk/laws/bias_mutant_evidence.result.json)).

| mutation of `bias.s` | `\ev rand` | bounded run | proof fails in |
|---|---|---|---|
| window 64 → 63 (`movi v30.4s, #63`) | caught, by 2 of 6 cases | caught at once (`pos=[64,0]`) | `constants` |
| `cmge v5, v30, v5` → `cmgt` (64 > \|d\|) | caught, by 2 of 6 | caught at once | `col_body` |
| `cmge v7, v4, #0` → `cmgt` (seg_j > 0) | caught, by 5 of 6 | caught at once | `col_body` |
| column position cut to its low byte (two instructions added) | **slips**: 0 of 6 differ | **slips**: all 513 M cases pass (179 s) | `insts_ok` (layout changed) |

- Both mutations the task names are caught by the existing `rand` evidence and by the bounded run. For these two
  the proof buys nothing the tests did not already give. The window mutant is caught only by the two large cases
  (`L` = 33 and 140): the four smaller ones cannot tell 63 from 64.
- CMGT is not an admitted encoding, so in the model the two `cmgt` cells fault at that word and the proof fails for
  that reason. The window mutant is the first of them with admitted encodings only (for integers, 64 > x is
  63 ≥ x), and it fails on its meaning: `VConst` says the window is 64. Nothing was admitted to test this.
- The fourth mutant is mine, built to show what the proof does buy. It is wrong only where some `pos ≥ 256`
  (`pos=[0,300]`, `seg=[0,0]`: the real cell is right, the mutant is not). `\ev rand` draws `pos < 140`, the bounded
  domain stops at 130, and both pass it. The law covers `pos < 2^30`, so no proof of it exists.
- A fault in my own first run, kept here because it is the kind of error this ladder exists to catch: the script
  first compared `bias_bounded.c`'s `dump` with NumPy, and `dump` prints that file's C port of the reference, not the
  cell. All three mutants "slipped". The script now links its own driver that calls the cell, and it asserts that
  the real cell passes and that the built-to-slip mutant is wrong on its witness.

**Size.** Proof file: 1,152 lines, 57 theorems, 23 definitions (the footprint-only proof was 628 lines, 36
theorems). Library lemma files: 1,487 lines, 197 theorems; new for this task are
[Vec.lean](../ilk/lean/IlkLean/A64/Vec.lean) (182 lines: lanes, masks, widths),
[Mem.lean](../ilk/lean/IlkLean/A64/Mem.lean) (153 lines: read after write, `store4`), the W-register compares in
`Bits.lean`, and two rule sets in `Sym.lean`. Law: one conjunct and one binding.

**Admissions: none.** The same nine tactics (`omega` 339 uses, `have` 312, `simp` 249, `refine` 189, `cases` 50,
`and_intros` 11, `split` 3, `first` 3, `repeat` 2 in the seven files). No encoding was added.

**What the proof found.**

- `pre` keeps `bg` and `bl` apart from `pos` and `seg` (four conjuncts). This cell does not need them: it has
  copied both inputs before its first store outside the scratch. The proof uses only "bg and bl apart" and the four
  scratch conjuncts of `pre_aarch64` (`Apart` in the proof file). They are right for a hardware-neutral `pre`; for
  the ratify lane they are assumption-only as far as this tier goes.
- Two facts the cell relies on and does not check, both from `pre`: `Lq < 2^32`, or the 32-bit lane compare
  "column = row" would alias (it follows from `bg + 4·Lq·ld ≤ 2^64` with `Lq ≤ ld`); and `pos < 2^30`, or the
  32-bit `sub` and `abs` could wrap.
- `ilk prove` has no time limit. One `simp only` given a literal's own definition as a rewrite rule ran for minutes
  until killed. Added to [task-lawdd-gate-tactic-args](task-lawdd-gate-tactic-args.md).
- A conjunction used as a rule set must bind its variables inside each conjunct: `simp` cannot instantiate a
  theorem argument that a conjunct does not mention (`vec_rules`).
- Five disjunctions in scope (the overlap facts) made `omega` time out in block lemmas that do not use them. They
  are kept in their own bundle and opened only in the two lemmas about memory.
- Check time went from 5 s to 14 s on cake. Still seconds, and the direction to watch.

**Not done here.**

- The invariants are still in the proof file, and there are more of them now:
  [task-lawdd-bias-invariants-listing](task-lawdd-bias-invariants-listing.md) (updated).
- The law is `draft`: [task-lawdd-bias-ratify](task-lawdd-bias-ratify.md),
  [task-lawdd-aapcs64-checklist](task-lawdd-aapcs64-checklist.md).
- The proof record's key: [task-lawdd-ledger](task-lawdd-ledger.md).

**Trusted-base changes to report.** The law text `law_aarch64` gained the `functional` conjunct and the `seg`
binding. No change to the model, the gate, `prove.py` or `labels.py`. No tactic or encoding admitted.
