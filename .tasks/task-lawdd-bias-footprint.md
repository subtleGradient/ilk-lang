---
id: task-lawdd-bias-footprint
level: low
status: done
blocked_by: ["task-lawdd-bias-law", "task-lawdd-a64-semantics", "task-lawdd-subset-gate", "task-ilk-mc-design"]
---

# Prove `bias`'s footprint law for every input (verdict L1)

Write the AI-owned proof file at the place the design chose (beside the
cell, if that is what was decided). Prove the footprint law from
[task-lawdd-bias-law](task-lawdd-bias-law.md) against the decoded words of
the built cell under the Lean AArch64 model. That needs loop invariants for
the copy loop and the two nested mask loops. Write those invariants as
annotations where [the listing design](../proto/notes/ilk-mc-listing-design.md)
says they live (in the committed listing, or in `bias.s` comments), using
its syntax, so they sit next to the instructions they describe. The proof file treats them as obligations it must
discharge, never as facts. Progressive refinement: don't wait for
[the round-trip tool](task-ilk-mc-roundtrip.md). Start from the hand-made
sample listing, or keep the invariants in the proof file for now, and move
them into the generated listing once the tool lands. Admit each tactic or lemma
through the SOP as you need it, with real pain numbers.

Done when `ilk prove` passes under the gate on tosh and cake, `#print axioms`
is clean, the warm re-check time is recorded, and three hand mutations of
`bias.s` are each rejected: a store one row past `Lq`, a stack
over-allocation that breaks the bound, and a skipped SP restore.

## Evidence (2026-12-10)

**Status `done`:** the four done-criteria are met, as shown below. The body's other request, the invariants written
in the listing, is not: it is split into [task-lawdd-bias-invariants-listing](task-lawdd-bias-invariants-listing.md).

Lane `lane/bias-footprint`. Lean 4.34.0 on cake (M4, macOS) and tosh (x86_64). Nothing heavy ran on gold: `as` and
`objcopy` on `bias.s` four times, for the mutants.

**Rung earned: `footprint-proved` for `mayaz:bias/aarch64`, against a `draft` law.** `ilk prove` prints
`earns: footprint-proved` on both hosts, and `ilk status proto/mayaz.ilk` reads it from the merged ledger record
`mayaz:bias/aarch64@proof`. Missing: `proved` (the functional law, L4:
[task-lawdd-bias-functional](task-lawdd-bias-functional.md)), and a ratified law: `law_aarch64` and the shapes it
binds are `draft` ([task-lawdd-bias-ratify](task-lawdd-bias-ratify.md)). The model is diff-tested against hardware
([A-0001](../ilk/lean/ADMISSIONS.md)).

**What is proved.** [`law_aarch64`](../proto/mayaz.ilk/laws/bias.aarch64.ilk.lean), for every entry state: if the PC
is at the cell's first word, `pre` holds of `x0`–`x6`, SP and the entry memory, and the return address in `x30` is
outside the cell, then **the cell returns**, and of that run:

- `footprint`: every byte it loaded is in `pos[0:L]`, `seg[0:L]` or the `8·Lq` bytes below the entry SP; every byte
  it stored is in a cell of `bg` or `bl` with row and column below `Lq`, or in that scratch; every other byte of
  memory is unchanged;
- `returns`: PC = the entry `x30`, SP restored, `x18`–`x30` and `d8`–`d15` unchanged.

It is the existence form the ratification procedure v2 asks for. A call is unique (`returns_unique`), so the same
holds of every run `Returns` describes. The functional law is not a conjunct yet.

**Where it lives, and why.**

- The statement is in `laws/bias.aarch64.ilk.lean` as `law_aarch64`, the home v2 fixes. `ilk prove` now splices
  that file after the cell's words, inside the law's namespace ([prove.py](../ilk/prove.py), `tier_law_file`, with a
  test). A law file whose only closed law is the tier's is accepted.
- `ilk prove` reported "earns nothing" for it, because only laws named `footprint` and `functional` could earn a
  rung. Rule added to [labels.toml](../ilk/labels.toml) and `labels.py`, with a test: a proved `law_<tier>` that
  mentions the cell's words earns the rung of each shape it applies, but only if it says the run returns (an `∃`
  before `Returns`). The conditional form of the old hook earns nothing. This is a lexical rule; what the statement
  means is the ratification procedure's to check.
- The proof is [impl/aarch64/bias.ilk.lean](../proto/mayaz.ilk/impl/aarch64/bias.ilk.lean). Reusable lemmas are in
  the library (scope `lib`): [Run](../ilk/lean/IlkLean/A64/Run.lean), [Bits](../ilk/lean/IlkLean/A64/Bits.lean),
  [Sym](../ilk/lean/IlkLean/A64/Sym.lean), [Frame](../ilk/lean/IlkLean/A64/Frame.lean). The four bridge lemmas the
  a64 lane named are there except (4), which the footprint did not need: (1) is `Runs` carrying its access
  predicate, (2) `run_mem`, (3) `run_add_ok`/`run_add_of`.
- One `exec_*` lemma per encoding (33, in `Sym.lean`), so a change to one instruction's semantics breaks that
  lemma only.

**Added to the law by the binding** (both are facts about the machine, listed in the law file):

- The return address is not inside the cell (`4 · words.length ≤ (x30 − base)`). Without it the hook's statement is
  false: `Returns` ends a call when the PC first equals the entry `x30`, and an `x30` pointing at one of the cell's
  own words stops the run before SP is restored.
- The entry PC is the cell's first word.

**Done criteria.**

- `ilk prove` under the gate, cake: `tools/ilk-remote cake -- ilk-python ilk/ilk.py prove proto/mayaz.ilk --col bias`
  → `lean-ok bias/aarch64 5.32s laws: worked_example, law_aarch64 [law: draft; ilk ratify has not run]`,
  `earns: footprint-proved`, `1/1 typechecked in 5.52s (subset gate 0.047s)`. That is the warm time (second run,
  library already built; the first was 5.41 s). The packaged `ilk` cannot run `prove` on cake
  ([task-ilk-prove-packaged](task-ilk-prove-packaged.md)); `ilk-python ilk/ilk.py` is the same code.
- `ilk prove` under the gate, tosh: `tools/ilk-remote tosh -- python3 ilk/ilk.py prove proto/mayaz.ilk --col bias`
  → `lean-ok bias/aarch64 31.00s`, `earns: footprint-proved`, `1/1 typechecked in 31.43s (subset gate 0.193s)`,
  warm; 33.7 s and 33.8 s on two earlier runs. Tosh's load average was 10 to 11.5 on 8 CPUs throughout (other
  lanes), so this is an upper figure for that machine. Tosh prints `listing gate skipped for bias/aarch64: this host
  does not build that tier`; cake ran the listing gate.
- `#print axioms`: `law_aarch64_proof` and `mayaz.bias.law_aarch64` depend on `propext` and `Quot.sound` only, as
  do all 188 theorems of the proof file and the four lemma files (checked one by one on cake).
- Mutations, `ilk/lean/test/bias_mutants.py` (words assembled on gold, checked on cake in 37 s and on tosh):
  **3/3 rejected**. Each is checked twice. The committed proof against the mutant's words fails at `insts_ok`: the
  proof is pinned to the words. The proof with only its instruction list changed to the mutant's fails in the block
  whose invariant the mutation breaks:

  | mutation of `bias.s` | fails in |
  |---|---|
  | a store one row past `Lq`: `mul x12, x9, x11` → `madd x12, x9, x11, x11` | `row_head` (x13 is no longer `bg + 4·ld·m`) |
  | stack over-allocation: `add x6, x6, #15` → `#31`, so the copies sit 16 bytes below the bound | `prologue` (x6 is no longer `8·Lq`) |
  | skipped SP restore: `add sp, sp, x6` deleted | `epilogue` (SP is not the entry SP) |

  Tosh gave the same six results.
- Also, on tosh with Lean present: `ilk/test_ilk.py` 94 tests OK (1 skipped), `ilk/test_labels.py` 19 OK,
  `ilk/lean/test/run.sh` every check passes (model tests, kernel `rfl` facts, hook type-check). The first tosh run of
  `test_ilk.py` failed two gate tests, because their helper replaced the tactic allowlist and the library now uses
  tactics; the helper now adds to the live list. `ilk align proto/mayaz.ilk`: aligned (gold).

**Size and time.** Proof file: 628 lines, 36 theorems (79 of the lines are the decoded cell, 6 definitions are the
invariants). Library lemmas written for it: 1,077 lines, 152 theorems (`Run` 226, `Bits` 160, `Sym` 450, `Frame`
241). Law: 46 lines. Check: 5.3 s on cake, 31 s on tosh under load; the subset gate 0.05 s and 0.19 s.

**Tactics admitted: nine** ([A-0002 to A-0010](../ilk/lean/ADMISSIONS.md), tier `single`), with the measured pain:

| tactic | uses | pain without it |
|---|---|---|
| `simp` (as `simp only`) | 156 | 9,672 rewrite steps in the proof file (Lean's diagnostics), each a hand rewrite |
| `omega` | 111 | one goal by hand: 17 lines against 1; about 1,900 lines for all |
| `refine` | 127 | nothing else closes a goal with a term; it replaces five tactics at 0 lines |
| `have` | 155 | 74 destructurings bind 539 components: 465 more lines as nested `cases` |
| `cases` | 47 | 4 lines against 1 on `runs_zero`; about 190 lines |
| `and_intros` | 11 | each block counts its conjuncts by hand, and breaks when an invariant changes |
| `split`, `first`, `repeat` | 3, 3, 2 | the three frame lemmas as 34 hand cases each: about 300 lines against 30 |

The first draft used 21 tactics. Twelve were written out of it at no cost and are not admitted: `exact`, `intro`,
`apply`, `constructor`, `by_cases` (all `refine`), `rw` (`simp only`), `induction` (recursive theorems), `decide`
(`of_decide_eq_true rfl`), `all_goals` (`<;>`), `rfl`, `subst`, `obtain`.

**What the proof found.**

- `omega` is not always inside the axiom allowlist: with `↔` in scope, a conjunction as its goal, or a
  non-arithmetic goal it uses `Classical.choice`. The audit rejected five lemmas until they were rewritten.
  [SUBSET.md](../ilk/lean/SUBSET.md) is corrected. Core's lemmas about `~~~` are classical too; `toNat_not` is proved
  again without it.
- A wrap corner the samples in the listing miss: after the last column of the last row, `x13`/`x14` are one past
  the matrix, which is address 0 when the matrix ends at 2^64. The law allows that and nothing is accessed there;
  the invariant at word 72 is stated modulo 2^64.
- The hook's statement needed the return-address precondition (above).
- Both loops' compares are signed (`b.ge`, `b.lt`). They are right because `pre` bounds `L`, `Lq` and the counters
  below 2^60 (`bg + 4·Lq·ld ≤ 2^64` with `4 ≤ Lq ≤ ld`), not because the cell guards them.
- The gate reads `fun x => e` inside a block with alternatives as a tactic `e`; and it cannot tell `simp only` from
  `simp` ([task-lawdd-gate-tactic-args](task-lawdd-gate-tactic-args.md)).

**Not done here, split out.**

- The invariants are in the proof file, not in the listing:
  [task-lawdd-bias-invariants-listing](task-lawdd-bias-invariants-listing.md).
- `ilk prove` from the packaged `ilk`: [task-ilk-prove-packaged](task-ilk-prove-packaged.md).
- The ledger's proof record is keyed by the generated file's hash only; keying it by cell hash, law, model and
  toolchain is [task-lawdd-ledger](task-lawdd-ledger.md).

**Trusted-base changes to report.** None to the model. `ilk prove` now reads one more law file
(`laws/<col>.<tier>.ilk.lean`), and `labels.py` has one more rule by which a proof earns a rung; both are in the
gate's path, so both are named here. Nine tactics joined the subset; none adds an axiom.
