# Admissions to the ILK Lean subset

Append-only. Rules in [SUBSET.md](SUBSET.md); the lists themselves are in [subset.toml](subset.toml).
Never edit or delete an entry: correct, narrow or remove with a new entry that names the old one in
**Supersedes**. Each entry lands in the same commit as its `subset.toml` change, and that line carries the
entry id in a comment (`allowed = ["decide"]  # A-0001`). Ids are sequential: `A-0001`, `A-0002`, ...

## Entry format

```markdown
## A-NNNN YYYY-MM-DD admit|confirm|remove <kind> `<item>` (<scope: pkg|lib|both>)

- **Tier:** single | cross_review | cross_review_attack, and the admitting agent (model, session or lane).
- **Review:** for cross_review tiers, a link to `ilk/lean/admissions/A-NNNN/review.md` (and `attack.ilk.lean`); else none.
- **Hardware diff test:** isa only: the command, host, job id, date, case counts and mismatches of the passing run.
- **Need:** the real cell and law that is blocked, e.g. `mayaz:bias/aarch64`, law `bias_exact`.
- **Pain:** measured cost of doing without: proof lines, check seconds, or "cannot be proved" and why.
- **Fear:** what it adds to the trusted base; how it could let a false proof pass (or "none: kernel-checked").
- **Cheaper alternative tried:** what was tried, with the result.
- **Removal trigger:** the condition under which this comes back out.
- **Axioms reported:** what `#print axioms` shows for the first proof that uses it (tactics and imports).
- **Supersedes:** A-NNNN, or none.
```

`<kind>` is one of the `[authority]` kinds in `subset.toml`: tactic, option, command, isa, axiom,
import, unforbid, law_helper, verdict, trusted_base. The tier it sits under there says which procedure admits it. No
person signs an admission, the user included; the tiers are trusted, and a bad admission is fixed by strengthening them.

- **single** (tactic, option, command, isa): one agent writes the entry and its `subset.toml` change, and the gate
  tests (`python3 ilk/test_ilk.py`) pass. An isa entry also needs a passing diff test against hardware.
- **cross_review** (import, law_helper, verdict): single, plus a reviewer from another model family (families:
  [ratify.toml](ratify.toml)). The reviewer sees only the entry and the diff, and writes `ilk/lean/admissions/A-NNNN/review.md`
  (front matter: `model`, `family`, `session`, `date`; body: each Need/Pain/Fear claim checked or refuted). Any refuted
  claim blocks. A **retro check** follows: the next lawdd retro either confirms Need and Pain with measured data in a
  `confirm` entry or files a `remove` entry.
- **cross_review_attack** (axiom, unforbid, trusted_base): cross_review, plus `attack.ilk.lean` in the same folder.
  That is the reviewer's budgeted attempt, replayable by `ilk prove`, to prove `False` or a known-false law with the
  addition. A successful attack blocks. Trusted-base changes are also named in the admitting agent's summary.

Entries before A-0001 used the earlier **Signed** field; they stand as written (append-only).

## A-0000 2026-12-09 baseline (both)

- **Signed:** AI (lane/lawdd-sop), from the starting minimum the user set in [task-lawdd](../../.tasks/task-lawdd.md).
- **Need:** a floor to admit against. Axioms `propext` and `Quot.sound`: core `funext`, `simp`, `omega`,
  `split` and `decide` over `BitVec` report them, so without them no practical proof passes.
- **Pain:** not measured; this is the floor, not an addition.
- **Fear:** `propext` and `Quot.sound` are Lean's standard, consistent axioms and add no compiler trust.
- **Cheaper alternative tried:** an axiom-free subset. `rfl`, `cases`, `induction` and `rw` stay axiom-free,
  but anything that touches `BitVec` decidability or `funext` reports `Quot.sound` (tosh, Lean v4.34.0).
- **Removal trigger:** none.
- **Axioms reported:** see the measurements in [SUBSET.md](SUBSET.md).
- **Supersedes:** none.

## A-0001 2026-12-10 admit isa `mayaz:bias/aarch64's 34 encodings` (lib)

One entry for the 34 encodings, because they share one Need, one Pain, one Fear and one hardware run. Each
`[isa]` line in `subset.toml` carries this id. To remove or narrow one encoding later, write a new entry for that
id alone that names this one under **Supersedes**. Admitted, by Arm's encoding id (release 2026-09):
`ADD_64_addsub_imm`, `SUBS_32S_addsub_imm`, `UBFM_64M_bitfield`, `AND_64_log_imm`, `ADD_64_addsub_ext`,
`SUB_64_addsub_ext`, `ADD_64_addsub_shift`, `SUBS_64_addsub_shift`, `ORR_64_log_shift`, `MOVZ_32_movewide`,
`MOVZ_64_movewide`, `MOVN_32_movewide`, `MADD_64A_dp_3src`, `CSINV_32_condsel`, `B_only_condbranch`,
`B_only_branch_imm`, `RET_64R_branch_reg`, `LDR_32_ldst_regoff`, `STR_32_ldst_regoff`, `DUP_asimdins_DR_r`,
`MOVI_asimdimm_L_sl`, `INS_asimdins_IR_r`, `ORR_asimdsame_only`, `AND_asimdsame_only`, `BIC_asimdsame_only`,
`LD1_asisdlsep_I1_i1`, `ST1_asisdlsep_I1_i1`, `CMEQ_asimdmisc_Z`, `CMGE_asimdmisc_Z`, `CMEQ_asimdsame_only`,
`CMGE_asimdsame_only`, `SUB_asimdsame_only`, `ADD_asimdsame_only`, `ABS_asimdmisc_R`. Each is admitted only in the
narrowed form its mask fixes (`ilk/lean/test/encodings.txt`; the restrictions are listed in
`IlkLean/A64/Decode.lean`).

- **Tier:** single. Admitting agent: Claude Sonnet 5.5, lane `lane/a64-difftest`.
- **Review:** none (single tier).
- **Hardware diff test:** `tools/ilk-remote cake -- ilk/lean/difftest/run.sh` on cake (Apple M4, macOS 27.0.1),
  job `d20261210-223441-5644f8`, 2026-12-10: 34 encodings and 3,578,224 cases (an edge set for each, plus 100,000
  random states for each), **0 mismatches**, `A64 DIFFTEST PASS`. The model files were as at commit `a134ca5`
  (State, Decode and Sem are unchanged since). The run compared X0–X30, SP, NZCV, V0–V31, the memory sandbox, the
  next PC and the access log. 10,277 of the cases were SP-alignment faults, and they matched too. Twenty-one model
  bugs planted by hand were each caught ([difftest/README.md](difftest/README.md)).
- **Gate tests:** `python3 ilk/test_ilk.py` passes, with the new check that the decoder's table equals `[isa]`.
- **Need:** `mayaz:bias/aarch64`, laws `footprint` and `functional`. A machine-level law is a statement about
  `IlkLean.A64.run`, so every instruction the cell executes must be in the model.
- **Pain:** cannot be proved without it. Without these encodings, `bias`'s words decode to `unsupported` and every
  run of the cell faults at its first instruction.
- **Fear:** it adds 34 `exec` cases, their decoder entries and the shared helpers (`addWithCarry`,
  `conditionHolds`, `decodeBitMasks`, `spMisaligned`) to the trusted base. A false proof could pass where the
  model and the hardware disagree somewhere the test never looked. Those places are: x18 as an operand (the macOS
  platform register), `RET` through XZR, branch offsets outside the ±1024 near words and the 16 far offsets, data
  aborts, alignment faults on bases other than SP (the model has none), and CPUs other than cake's M4.
  [difftest/README.md](difftest/README.md) lists them. The SP-alignment check is modelled for SP bases only.
- **Cheaper alternative tried:** admitting less. Each encoding is already narrowed to the forms `bias` uses (one
  extend or shift kind, `.4S` or `.16B`, `Q = 1`), and nothing is admitted that the cell's 79 words do not need.
  Trusting Arm's pseudocode without a hardware run was rejected, because the SOP requires the run.
- **Removal trigger:** the diff test fails at any later revision of the model (the encoding comes out until the run
  passes again), or no proved or in-progress cell uses the encoding.
- **Axioms reported:** none of the ISA's own; it is definitions only. The library's definitions report `propext`
  and `Quot.sound` (A-0000). No law is proved with it yet.
- **Supersedes:** none.

## 2026-12-10 the tactics of the first proof (A-0002 to A-0010)

Nine tactics, admitted together by lane `lane/bias-footprint` for one need: the proof that `mayaz:bias/aarch64`
obeys `law_aarch64` ([the proof](../../proto/mayaz.ilk/impl/aarch64/bias.ilk.lean), and the library lemmas it
stands on: `IlkLean/A64/Run.lean`, `Bits.lean`, `Sym.lean`, `Frame.lean`). Counts are tactic heads as the gate sees
them in those five files (1,705 lines, 188 theorems). Lean 4.34.0 on cake and tosh. Every proof here reports
`propext` and `Quot.sound` only.

**Tried and not admitted**, because the cheaper alternative cost nothing. The first draft used 21 tactics.
`exact`, `intro`, `apply`, `constructor` and `by_cases` are `refine` with a term (`refine e`, `refine fun x ↦ ?_`,
`refine ⟨?_, ?_⟩`, `refine (Decidable.em p).elim (fun h ↦ ?_) (fun h ↦ ?_)`): 0 lines added at 105 places, and
`Decidable.em` cannot fall back to `Classical.em` the way `by_cases` does. `rw` is `simp only [e]`: 38 of 42 places
worked unchanged, 4 needed a one- to three-line term (`▸`, `Eq.trans`). `induction` is a recursive theorem by
equations (structural recursion, as the model's own `run` uses): 9 places, the same length. `decide` is the term
`of_decide_eq_true rfl`: 10 places. `all_goals` is `<;>`: 14 places. `rfl`, `subst`, `obtain`, `unfold`,
`rename_i`, `done`: `refine rfl`, `cases`, `have ⟨…⟩`, `simp only [f]`, named alternatives, nothing.

**The gate's static pass reads `=>` as the start of a tactic alternative**, so a `fun x => e` inside a block that
has alternatives is reported as tactic `e`. These files write `fun x ↦ e`. That is the charter's "write the proof
differently", not an admission.

## A-0002 2026-12-10 admit tactic `simp` (both)

- **Tier:** single. Admitting agent: Claude Fable 5.2, lane `lane/bias-footprint`.
- **Review:** none (single tier).
- **Need:** `mayaz:bias/aarch64`, law `law_aarch64`. Symbolic execution of the cell's 79 instructions: each step
  rewrites `Runs env G (n + 1) s Q` with the instruction's `exec_*` lemma and reads registers back through the
  setters.
- **Pain:** measured with `set_option diagnostics true` (threshold 0) on the proof file: its `simp only` calls apply
  **9,672 rewrite steps**. Each would be one hand-written rewrite. 156 uses in the five files, always as
  `simp only [...]` with every lemma named.
- **Fear:** none for soundness (the kernel checks the term it builds). Two real hazards. (1) The gate reads the head
  word, so it cannot tell `simp only [...]` from bare `simp`, whose lemma set changes between Lean versions: a bare
  `simp` would pass the gate and break on the next toolchain. Convention until the gate reads arguments: `simp only`
  with an explicit list. (2) Core's own simp lemmas may depend on `Classical.choice` (`BitVec.toNat_not`,
  `getLsbD_not`, `shiftLeft_ushiftRight` and others do in 4.34); the axiom audit catches the use, and it did once here.
- **Cheaper alternative tried:** `rw` chains for one block were not written: at 9,672 steps this is "cannot be
  proved" in any budget. `rfl` in the kernel works for closed states (`test/A64Kernel.lean`) but not for a state
  with unknown registers.
- **Removal trigger:** a symbolic-execution step for straight-line blocks that is cheaper to check than rewriting
  (a reflective checker proved once in the library), or the gate learning to require `only`: then narrow to that.
- **Axioms reported:** `propext`, `Quot.sound` (`law_aarch64_proof`).
- **Supersedes:** none.

## A-0003 2026-12-10 admit tactic `omega` (both)

- **Tier:** single. Admitting agent: Claude Fable 5.2, lane `lane/bias-footprint`.
- **Review:** none (single tier).
- **Need:** `mayaz:bias/aarch64`, law `law_aarch64`. Every address and bound: "this access lies inside the scratch",
  "the pointer did not wrap at 2^64", "the loop counter is still below `Lq`". 111 uses.
- **Pain:** one of the 111 goals written by hand, in full Lean, as a measurement:
  `(sp - 8 * Lq + i * 4 % 2 ^ 64) % 2 ^ 64 + 4 ≤ sp` from `i < Lq`, `8 * Lq ≤ sp`, `sp < 2 ^ 64` took **17 lines**
  of `Nat` lemmas against 1. At that rate the arithmetic alone is about 1,900 lines.
- **Fear:** none for soundness. One measured hazard, which the first draft of [SUBSET.md](SUBSET.md) had wrong:
  `omega` does **not** always stay inside `propext` and `Quot.sound`. In Lean 4.34 it reaches for `Classical.choice`
  when (1) a hypothesis in scope or the goal contains `↔`, (2) the goal is a conjunction, or (3) the goal is not
  arithmetic and it argues from contradictory hypotheses. The axiom audit rejected five lemmas for this before they
  were rewritten: keep `↔` out of scope, split conjunctions first (A-0007), and state the contradiction
  (`refine absurd h (by omega)`).
- **Cheaper alternative tried:** the hand proof above; and core's `Nat` lemmas directly, kept where they are one
  line (`row_bound`, `ok_scratch`, `ok_store`).
- **Removal trigger:** a decision procedure for this fragment that is proved in the library, or `omega` starting to
  need an axiom outside the allowlist on plain goals (the audit will show it).
- **Axioms reported:** `propext`, `Quot.sound`.
- **Supersedes:** none.

## A-0004 2026-12-10 admit tactic `refine` (both)

- **Tier:** single. Admitting agent: Claude Fable 5.2, lane `lane/bias-footprint`.
- **Review:** none (single tier).
- **Need:** `mayaz:bias/aarch64`, law `law_aarch64`. Closing or shaping a goal with a term: the one way a tactic
  block here ends, introduces names, splits on a decidable proposition, or applies a lemma. 127 uses.
- **Pain:** cannot be done without it once any other tactic is admitted: `simp only` and `omega` leave goals that
  only a term closes, and no admitted tactic gives one. It replaces five tactics that are therefore not admitted
  (above), at 0 added lines.
- **Fear:** it accepts any term, so anything forbidden could be written inside one: the static pass still sees every
  forbidden word, and the audit every axiom. A `?_` left unassigned is an error, not a hole.
- **Cheaper alternative tried:** whole proofs as terms. Fine for the short ones (most of `Sym.lean` is terms); not possible where `simp only` or `omega` must run first.
- **Removal trigger:** none while any tactic is admitted.
- **Axioms reported:** none of its own.
- **Supersedes:** none.

## A-0005 2026-12-10 admit tactic `have` (both)

- **Tier:** single. Admitting agent: Claude Fable 5.2, lane `lane/bias-footprint`.
- **Review:** none (single tier).
- **Need:** `mayaz:bias/aarch64`, law `law_aarch64`. Naming an intermediate fact, and taking an invariant apart:
  `have ⟨hf, hpc, h9, hm, …⟩ := ha` opens `AtCol`'s eleven conjuncts in one line. 155 uses.
- **Pain:** counted in the five files: 74 destructuring uses bind **539 components**. With `cases … with | intro a b`
  that is one line per component, 465 lines more. The other 81 uses would each be
  `refine (fun (h : T) ↦ ?_) e`: the same length, with the fact's name after its use.
- **Fear:** none: it is the term `have`.
- **Cheaper alternative tried:** `refine (fun h ↦ ?_) e` in `returns_unique` (it works and reads backwards) and
  nested `cases` for the invariants (counted above, not written).
- **Removal trigger:** none foreseen; remove if invariants become records with projections, which would make the
  destructuring unnecessary.
- **Axioms reported:** none of its own.
- **Supersedes:** none.

## A-0006 2026-12-10 admit tactic `cases` (both)

- **Tier:** single. Admitting agent: Claude Fable 5.2, lane `lane/bias-footprint`.
- **Review:** none (single tier).
- **Need:** `mayaz:bias/aarch64`, law `law_aarch64`. Case analysis on `Except`, `Option`, `Or` and `Inst` (34
  constructors), and equations between constructors: `cases h` turns `Except.ok (s, l) = Except.ok (s', l')` into
  the two substitutions, and closes `Except.error f = Except.ok p`. 47 uses.
- **Pain:** measured on `runs_zero`: its one `cases hr` as a term is **4 lines** (`Except.ok.inj`, `Prod.mk.inj`,
  `▸`), and needs the motive when the equation is used in a dependent position. About 190 lines over the 47 uses.
- **Fear:** none: it builds a `casesOn` term for the kernel.
- **Cheaper alternative tried:** the term above; `match h : e with` for the non-equation uses, which works and was
  used in definitions, but the equation hypotheses then need the same injection lemmas.
- **Removal trigger:** none foreseen.
- **Axioms reported:** none of its own.
- **Supersedes:** none.

## A-0007 2026-12-10 admit tactic `and_intros` (both)

- **Tier:** single. Admitting agent: Claude Fable 5.2, lane `lane/bias-footprint`.
- **Review:** none (single tier).
- **Need:** `mayaz:bias/aarch64`, law `law_aarch64`. After a block is executed the goal is the next invariant: a
  conjunction of 2 to 13 arithmetic facts, depending on how many `simp only` already closed. `omega` must get them
  one at a time (A-0003: a conjunction as its goal brings in `Classical.choice`). 11 uses, all in the proof file.
- **Pain:** without it each of the 11 places counts its conjuncts by hand (`refine ⟨?_, ?_, ?_⟩`), and the count
  changes whenever an invariant gains a conjunct or `simp only` closes one more. Not measured in lines: the cost is
  that every edit of an invariant breaks its block lemmas.
- **Fear:** none: it applies `And.intro`.
- **Cheaper alternative tried:** the explicit split, at one place (`touches_range`, two conjuncts, kept). `repeat`
  with `refine ⟨?_, ?_⟩` splits only the first conjunct of a right-nested conjunction.
- **Removal trigger:** `omega` proving a conjunction without `Classical.choice`.
- **Axioms reported:** none of its own.
- **Supersedes:** none.

## A-0008 2026-12-10 admit tactic `split` (both)

- **Tier:** single. Admitting agent: Claude Fable 5.2, lane `lane/bias-footprint`.
- **Review:** none (single tier).
- **Need:** `mayaz:bias/aarch64`, law `law_aarch64`, through three library lemmas: `exec_mem` (an instruction changes
  only the bytes of the store it reports), `exec_x`, `exec_v` (it writes only its destination registers). Each holds
  for every instruction, so `exec` is unfolded for all 34 and its `if`s and `match`es are split. 3 uses.
- **Pain:** the two cases of `exec_mem` that are written out by hand (`strW`, `st1Post4s`) take 12 and 22 lines.
  Without A-0008 to A-0010 the three lemmas are 34 cases each: about **300 lines** in place of 30, and a new
  instruction adds three hand cases.
- **Fear:** none for soundness. Used on a hypothesis it may pick an `if` other than the one meant; the script then
  fails, it does not prove something else.
- **Cheaper alternative tried:** `refine (Decidable.em c).elim …` per `if`, which is what the hand cases do; it needs
  the condition written out, and the conditions differ by instruction.
- **Removal trigger:** the frame lemmas being generated from the per-encoding `exec_*` lemmas instead of from `exec`.
- **Axioms reported:** `propext`, `Quot.sound` (`exec_mem`).
- **Supersedes:** none.

## A-0009 2026-12-10 admit tactic `first` (both)

- **Tier:** single. Admitting agent: Claude Fable 5.2, lane `lane/bias-footprint`.
- **Review:** none (single tier).
- **Need:** as A-0008: one script for the 34 cases of `exec_mem`, `exec_x` and `exec_v`. The cases are of three
  kinds (the state is unchanged where it matters; one field is written; the instruction faulted), and `first` tries
  the three closers in order. 3 uses.
- **Pain:** as A-0008 (about 300 lines in place of 30).
- **Fear:** a reader cannot see from the text which alternative closed which case. The kernel can.
- **Cheaper alternative tried:** one `cases i with | … => …` alternative per instruction, written for two of them
  (A-0008's numbers).
- **Removal trigger:** as A-0008.
- **Axioms reported:** none of its own.
- **Supersedes:** none.

## A-0010 2026-12-10 admit tactic `repeat` (both)

- **Tier:** single. Admitting agent: Claude Fable 5.2, lane `lane/bias-footprint`.
- **Review:** none (single tier).
- **Need:** as A-0008: `repeat (split at h)`, because an unfolded `exec` case has zero, one or two `if`/`match` to
  split depending on the instruction. 2 uses.
- **Pain:** as A-0008.
- **Fear:** it stops only when its tactic fails; a tactic that always succeeds would run to Lean's recursion limit
  and fail the check, not pass it.
- **Cheaper alternative tried:** `split at h` written twice fails on the cases that have one.
- **Removal trigger:** as A-0008.
- **Axioms reported:** none of its own.
- **Supersedes:** none.


## A-0011 2026-12-11 admit isa `common:colscale/aarch64's 4 encodings, FMUL's arithmetic and FPCR` (lib)

One entry, because the four share one Need and one hardware run. Admitted, by Arm's encoding id (release 2026-09):
`FMUL_asimdsame_only` (`.4S`), `LD1_asisdlse_R4_4v`, `LD1_asisdlsep_I4_i4` and `ST1_asisdlsep_I4_i4` (four
registers, `.4S`), each in the narrowed form its mask fixes (`Q = 1`; `sz = 0` or `size = 10`). With them come the
first floating-point definitions of the model, [IlkLean/A64/Float.lean](IlkLean/A64/Float.lean), and a new field of
`State`, FPCR. This is the largest change to the trusted base since A-0001: every later float proof rests on it.

- **Tier:** single. Admitting agent: Claude Fable 5.2, lane `lane/colscale-fmul`.
- **Review:** none (single tier). No other model family has read `Float.lean`; see Fear.
- **Hardware diff test**, all on cake (Apple M4, macOS 27.0.1), 2026-12-11, model files as at commit `7365f11`
  (State, Decode, Float and Sem are unchanged since):
  - `tools/ilk-remote cake -- ilk/lean/difftest/run.sh`, job `d20261211-023355-6fa939`: **38 encodings,
    3,985,898 cases, 0 mismatches**, `A64 DIFFTEST PASS`. FPCR is now part of the compared state: it was random in
    RMode, FZ and DN for half of the cases of the 37 other encodings, and none of them changed it or depended on it.
    17,955 cases were SP-alignment faults, and they matched. FMUL: every ordered pair of a 78-value pool and 100,000
    random cases of four lanes. The four-register loads and stores: every offset, 100,000 random cases each.
  - `tools/ilk-remote cake -- ilk/lean/difftest/fmul.sh`: **12,000,000 lane products of FMUL, 0 differ** from
    `fpMul32`, with FPCR written as 0 before each group of four and read as 0 before and after. 887,852 exact ties,
    1,063,355 subnormal results, 741,107 infinities, 1,052,944 NaNs.
  - The same 12,000,000 under round-toward-zero, flush-to-zero and default-NaN **fail**, as they must: 3,164,530,
    1,792,996 and 979,059 products differ.
  - `tools/ilk-remote cake -- python3 ilk/lean/difftest/fmul_mutants.py`: **21 planted bugs, 21 caught**
    (the table is in [difftest/README.md](difftest/README.md)): ties up, ties down, truncation, results below the
    normal range flushed, double rounding, NaN operands swapped, a quiet NaN before a signalling one, a signalling
    NaN not quieted, infinity times zero, the default NaN's sign, late overflow, a lost carry, a lost promotion to
    normal, a subnormal operand's scale, the sign, FPCR ignored, operands swapped, and four in the loads and stores.
  - A second vendor, tosh (Intel i7-7700K), `fmul.sh --numpy`: 12,000,004 lane products of NumPy float32, 0 differ,
    with any NaN accepted for a NaN.
- **Gate tests:** `python3 ilk/test_ilk.py` passes (the decoder's table equals `[isa]`); the table equals Arm's XML
  (`a64_encodings.py`, 38 encodings, release 2026-09, on tosh); `ilk/lean/test/run.sh` passes; `leancheck.py --lean`
  passes.
- **Need:** `common:colscale/aarch64`, the third cell to prove ([retro 2](../../proto/notes/lawdd-retro-2.md)), law
  to be written: each output is the correctly rounded product. Its 24 words use these four encodings beyond A-0001's.
- **Pain:** cannot be proved without it: the cell's words decode to `unsupported`. FPCR cannot stay out of the
  state, since the modes above change up to a quarter of the products.
- **Fear:** 158 lines in the trusted files, 73 of them code (`Float.lean` 35, `Sem.lean` 19, `Decode.lean` 13,
  `State.lean` 6); the rest quote Arm's pseudocode beside each line. A false proof could pass where the model and
  the hardware disagree somewhere the test never looked:
  - **the 2^64 pairs not sampled.** The cases are aimed (ties, both borders, the pool), not exhaustive;
  - **`fpRound32` away from products.** It is written for any `mant × 2^exp` so that add, subtract and fused
    multiply-add can end in it, but it has only been run on what a multiply gives it: `mant < 2^48` and `exp` from
    -298 to 208. Each later use needs its own hardware run;
  - **FPCR other than 0**, where the model faults and says nothing. The fault is stricter than Arm's text needs;
  - **FPSR**, which is not modelled. A cell that reads the cumulative flags cannot be stated;
  - **NaN bits on other CPUs.** They were compared on the M4 only. Arm's text fixes them, Intel's differ;
  - **one model family.** The same family wrote the definitions, the generator, the comparator and the planted
    bugs, from one reading of Arm's pseudocode. A shared misreading would pass all of it, except where the
    hardware itself contradicts it. A review of `Float.lean` against `shared_pseudocode.xml` by another family is the
    missing check, and it is cheap: 35 lines with the source text quoted beside them;
  - `Nat.log2`, `<<<`, `>>>` and `%` on `Nat` from Lean's `Init`, trusted as `Init` already is.
- **Cheaper alternative tried:** (1) Requiring nothing of FPCR: refuted by the three mode runs. (2) A mask of the
  bits Arm's `FPMul` reads, leaving AHP and FZ16 free: more to trust and nothing to test it with here, so the whole
  register must be 0; widen it when a caller needs to. (3) An opaque product with axioms about it: no axiom may be
  added, and a law could not then say "correctly rounded". (4) The Python draft of retro 2 as the definition: it
  matched gold on a million pairs, but it was written from memory of IEEE 754, not from Arm's text; the Lean
  definition follows `FPRoundBase` line by line and agrees with it.
- **Removal trigger:** either hardware test fails at any later revision of the model, or no proved or in-progress
  cell uses the encoding. `Float.lean` leaves with its last user.
- **Axioms reported:** none of its own; definitions only. `bias` and `gather` re-proved on the new `State` report
  `propext` and `Quot.sound`, as before.
- **Supersedes:** none (A-0001 stands; its count of 34 is now 38).

## A-0012 2026-12-11 admit tactic `decide` (both)

- **Tier:** single. Admitting agent: Claude Opus 5.5, lane `lane/tick-laws`.
- **Review:** none (single tier).
- **Need:** `proto/tick.ilk`, the worked examples that pin its laws byte for byte: `tick:parse` (`ex_served` ... 14
  laws), `tick:render` (`ex_render`, `ex_head`, ...), `tick:loop` (`ex_loop`, `ex_echo_rejected`, ... 8 laws: whole
  traces of system calls that the loop law must accept or reject). Each is a closed proposition that is true by
  evaluation. Written `by refine (?_ : _ = _); decide +kernel` (or `refine ⟨?_, ?_⟩ <;> decide +kernel`).
- **Pain:** cannot be proved otherwise in the subset. The term `rfl` makes the elaborator evaluate the law (Meta
  `isDefEq`), which stopped at `maxRecDepth` on every example longer than a few dozen bytes (tosh, 2026-12-11: all of
  `loop`'s, `ex_head`, and most of `parse`'s), and `set_option maxRecDepth` is not admitted. `decide +kernel` hands the
  same `Decidable` instance straight to the kernel: all 28 check in about 15 s on tosh. Two 16 KiB examples exceed
  even the kernel's recursion limit; they became tested shapes (`tick:parse` `Limit`).
- **Fear:** none for soundness: the kernel checks the evaluation, as it checks every proof. Two ways it could be
  misused, both closed: `decide +native` is `native_decide` (an axiom per proof, trusting the compiler); the token
  `native` is now forbidden, and the axiom audit refuses `*._native.*` anyway. And evaluation proves only the closed
  instance written: an example is evidence about the definitions, not a general law, and the package READMEs say so.
- **Cheaper alternative tried:** `rfl` and `of_decide_eq_true rfl` (maxRecDepth, as above). Proving general lemmas
  instead (`render_length` is one, by `simp only` and `omega`): right for laws over all inputs, but a worked example
  is a specific byte string a reader checks by eye, and the general proof would not show it.
- **Removal trigger:** no package uses it.
- **Axioms reported:** none of its own; the tick examples report `propext` (from the definitions) or nothing.
- **Supersedes:** none.

## A-0013 2026-12-11 admit isa `tick:parse and tick:render's 5 encodings` (lib)

One entry, because the five share one Need and one hardware run. Admitted, by Arm's encoding id (release 2026-09):
`ADR_only_pcreladdr`, `UDIV_64_dp_2src`, `MSUB_64A_dp_3src`, `LDRB_32BL_ldst_regoff` and `STRB_32BL_ldst_regoff`
(the shifted-register forms with an X index, narrowed to `S = 0`, the form written without a shift amount; Arm's
shift is 0 whatever S is). `tick:slots` needed nothing new.

- **Tier:** single. Admitting agent: Claude Fable 5.2, lane `lane/tick-prove-cells`.
- **Review:** none (single tier).
- **Semantics, from Arm's pseudocode** (ISA_A64_xml_A_profile-2026-09; each `exec` case in
  [Sem.lean](IlkLean/A64/Sem.lean) quotes its lines): `adr.xml` "X{64}(d) = PC64() + SignExtend(immhi::immlo)";
  `udiv.xml` "if divisor == 0 then result = 0; else result = dividend DIVRM divisor" on `UInt` of both operands;
  `msub.xml` "result = UInt(operand3) - UInt(operand1) * UInt(operand2)", low 64 bits; `ldrb_reg.xml` and
  `strb_reg.xml` with "shift = 0", `CheckSPAlignment()` for an SP base, "X{32}(t) = ZeroExtend{32}(Mem{8}(address))"
  and "Mem{8}(address) = X{8}(t)".
- **Hardware diff test**, on **renegade** (Firefly RK3328, Arm Cortex-A53 r0p4: implementer 0x41, part 0xd03,
  revision 4; Linux 6.18.43), 2026-12-11. cake, the M4 every earlier admission ran on, was offline from about 22:00,
  so this admission rests on the A53 alone; a rerun on cake is cheap when it is back (`run.sh --only ID`).
  - The harness was ported to Linux ([difftest/README.md](difftest/README.md), "A second machine"): built static
    on gold (one compile through `tools/gold-slot`; renegade has no compiler), sha256 `f287bc8ea83cfbf6…`, run on
    renegade over ssh, with the Lean comparator on tosh (x86-64).
  - `tools/ilk-remote tosh -- ilk/lean/difftest/run-remote.sh HARNESS 10.42.0.184 "ADR_only_pcreladdr UDIV_64_dp_2src
    MSUB_64A_dp_3src LDRB_32BL_ldst_regoff STRB_32BL_ldst_regoff"`, job `d20261211-232808-e0b8cc`: **5 encodings,
    513,440 cases, 0 mismatches** (`A64 DIFFTEST PARTIAL`: these five only). Per encoding, edge set + random:
    ADR 2,048 + 100,000; UDIV 3,200 + 100,000; MSUB 4,096 + 100,000; LDRB 2,048 + 100,000 (2,566 SP-alignment
    faults, all matched); STRB 2,048 + 100,000 (2,562). The model files were as at commit `068c935` (State, Decode,
    Float and Sem are unchanged since).
  - Edge sets: UDIV runs every ordered pair of a 20-value pool as (dividend, divisor), eight states each: zero as
    the divisor against every dividend, `UINT64_MAX` by 1, both sides of the sign bit (where a signed divide
    differs), powers of two and their neighbours; in the random cases the divisor is XZR once in twelve and a small
    number or zero once in four. ADR: 32 immediates (both ends of the 21 bits, both sides of zero and of the sign
    bit), with the model given the slot's real address as PC. LDRB and STRB: every byte offset of the sandbox, SP as
    the base aligned and misaligned, XZR as the index. MSUB: the edge-value states MADD uses, Ra = XZR once in four.
  - Planted bugs: `tick_isa_mutants.py --streams=…` replays the hardware's records (edge set + 2,000 random per
    encoding, job `d20261211-234338-5437d3`) against 24 one-line bugs in `Sem.lean`: **24 caught**. Among them
    UDIV by zero giving all ones (881 cases), UDIV signed (870), UDIV on the low halves, ADR zero-extended, LDRB
    sign-extended or leaving the upper half, the SP check removed (98, the hardware's faults), STRB storing two
    bytes or none. The table is in the README.
- **Gate tests:** `python3 ilk/test_ilk.py` passes (the decoder's table equals `[isa]`); the table equals Arm's XML
  (`a64_encodings.py`, 43 encodings, release 2026-09, on tosh); `ilk/lean/test/run.sh` passes on tosh (the decoder
  equals `objdump -M no-aliases` on the 2,006 words it accepts of 4,521).
- **Need:** `tick:render/aarch64` and `tick:parse/aarch64`, law `law_aarch64` of each
  ([task-tick-prove-cells](../../.tasks/task-tick-prove-cells.md)): render reads its template through `adr`, and
  makes decimal digits with `udiv` and `msub` and stores them with `strb`; parse reads the request and its table
  with `ldrb`.
- **Pain:** cannot be proved without them: the words decode to `unsupported` and the run faults.
- **Fear:** 25 lines of `exec` and 5 table entries join the trusted base. Where the model and a CPU could still
  disagree unseen: **one CPU design** for these five (the A53), and for the other 38 only the M4; UDIV and MSUB
  on the 2^128 operand pairs not sampled (the edge pool is aimed, not exhaustive); ADR at one address per process
  (the harness's code page; the sum is the same adder B uses); LDRB and STRB with `S = 1`, other extends and
  W registers as index, which the mask refuses; data aborts and tagged addresses, which the model does not have. A
  cell that reads its own constant data needs more than `adr`: the model keeps code out of data memory, so each
  such law has to assume the data memory at the cell's address holds the cell's words
  ([render's binding](../../proto/tick.ilk/laws/render.aarch64.ilk.lean) says it); that assumption is the law's,
  not the model's, and no test here covers it.
- **Cheaper alternative tried:** rewriting the cells to avoid them. `slots` already does (its author chose admitted
  forms). For render, division by ten without `udiv` is a multiply-high (`umulh`, also not admitted) or a
  subtraction loop of up to 2^64 steps; a table without `adr` would have to be built from `movz` immediates, 12
  words at two instructions each, and `movk` is not admitted either. Byte access without `ldrb` is a word load and
  shifts, which reads up to three bytes past a buffer's end: a footprint the law must not have.
- **Removal trigger:** the diff test fails at any later revision of the model, on either machine, or no proved or
  in-progress cell uses the encoding.
- **Axioms reported:** none of its own; definitions only. `tick:render` and `tick:parse` proved with them report
  `propext` and `Quot.sound`; `bias` and `gather` re-proved on the new model report the same.
- **Supersedes:** none (A-0001 and A-0011 stand; the table is now 43).

## A-0014 2026-12-12 admit isa `flight:encode/wasm scalar, memory and control` (lib)

`unreachable`, `block`, `loop`, `if`, `else`, `end`, `br`, `br_if`, `br_table`, `return`, `call`,
`select` (untyped), `local.get`, `local.set`, `global.get`, `global.set`,
`i32.load`, `i64.load`, `i32.load8_u`, `i32.load16_u`, `i32.store`, `i32.store8`, `i32.store16`,
`memory.size`, `memory.grow`, `memory.copy`, `memory.fill`, `i32.const`, `i64.const`,
`i32.clz`, `i32.ctz`, `i32.popcnt`, `i32.add`, `i32.sub`, `i32.mul`, `i32.and`, `i32.or`, `i32.shl`, `i32.shr_u`,
`i64.add`, `i64.sub`, `i64.mul`, `i64.div_u`, `i64.and`, `i64.or`, `i64.shl`, `i64.shr_s`, `i64.shr_u`,
`i32.eqz`, `i32.eq`, `i32.ne`, `i32.lt_s`, `i32.lt_u`, `i32.gt_s`, `i32.gt_u`, `i32.le_s`, `i32.ge_s`, `i32.ge_u`,
`i64.eqz`, `i64.ne`, `i64.lt_s`, `i64.gt_u`, `i64.le_u`, `i64.ge_u`, `i32.wrap_i64`, `i64.extend_i32_s`, `i64.extend_i32_u`.

- **Tier:** single, lane `lane/flight-wasm-model`. **Review:** none.
- **Hardware diff test:** WebAssembly has no hardware target. For A-0014 through A-0016 the
  [engine test](difftest/wasm/README.md) uses V8, SpiderMonkey, JavaScriptCore and Wasmtime on tosh.
  `WASM_JOBS=6 ilk/lean/difftest/wasm/run.sh -n 100000`, job `d20261211-234440-b5c7b9`, December 11–12:
  [5,480,546 calls](difftest/wasm/results/phase1.json), 525,161 traps, zero disagreements. The later
  decoder fix rejects an unmatched `else`; no engine-valid body changes. All three groups also ran
  [decoder parity](difftest/wasm/results/parity.json) and the [core suite](difftest/wasm/results/spec.json)
  in `d20261212-095628-05b13d`. See the [mutant witnesses](difftest/wasm/results/mutants.json).
- **Gate tests:** `python3 ilk/test_ilk.py` checks [the list](subset.toml) against the decoder and admissions.
- **Need:** the [Flight encoder](../../proto/flight.ilk/impl/wasm/encode.ilk.wasm.htm) and its
  [encode law](../../proto/flight.ilk/laws/encode.ilk.lean). **Pain:** all 14 functions end with `end`;
  without these semantics the bytes cannot be related to a returned document.
- **Fear:** the [model](IlkLean/Wasm/README.md) and module extraction enter the trusted base of a Wasm proof.
  We assume engine consensus represents the spec. A shared bug, unvisited branch, wrong extraction or an
  unobserved intermediate state could hide a false result. Assume valid bodies, sufficient call stack and
  successful growth within the maximum. No validator or resource-exhaustion proof.
- **Cheaper alternative tried:** the listing decoder supplies bytes and operands but cannot execute the law.
- **Removal trigger:** a deterministic disagreement or loss of the last use; withdraw affected instructions.
- **Axioms reported:** definitions only; no new axiom. **Supersedes:** none.

## A-0015 2026-12-12 admit isa `flight:encode/wasm SIMD` (lib)

`v128.load`, `v128.store`, `v128.const`, `i8x16.eq`, `i8x16.lt_s`, `i8x16.lt_u`, `i8x16.ge_u`,
`v128.or`, `v128.any_true`, `i8x16.bitmask`.

- **Tier:** single, lane `lane/flight-wasm-model`. **Review:** none.
- **Hardware diff test:** tosh, December 12, `WASM_JOBS=3 ilk/lean/difftest/wasm/run.sh --phase 2`.
  Engine outputs `d20261212-095538-d8beda`, expanded decoder replay `d20261212-095843-db6206`,
  comparison `d20261212-100602-ac14f0` ([923,451 calls](difftest/wasm/results/phase2.json), zero disagreements).
- **Need:** Flight's [string law](../../proto/flight.ilk/laws/string.ilk.lean). **Pain:** the encoder uses
  three bitmasks and seven vector constants; omitting any used opcode rejects the containing function.
- **Fear:** A-0014's engine consensus assumption plus lane order, signed comparisons and masks. Vectors
  cross the test boundary through memory, so complementary load/store bugs could cancel.
- **Cheaper alternative tried:** the scalar subset refused the vector functions. Scalarizing would change the bytes.
- **Removal trigger:** any deterministic disagreement or the last use disappearing.
- **Axioms reported:** definitions only; no new axiom. **Supersedes:** none.

## A-0016 2026-12-12 admit isa `flight:encode/wasm binary64` (lib)

`f64.const`, `f64.reinterpret_i64`, `f64.eq`, `f64.lt`, `f64.trunc`, `i64.trunc_f64_u`.

- **Tier:** single, lane `lane/flight-wasm-model`. **Review:** none.
- **Hardware diff test:** tosh, December 12, `WASM_JOBS=3 ilk/lean/difftest/wasm/run.sh --phase 3`.
  Engine outputs `d20261212-095545-c06764`, expanded decoder replay and comparison `d20261212-095843-db6206`:
  [523,554 calls](difftest/wasm/results/phase3.json), 47,554 traps, zero disagreements.
- **Need:** Flight's [number law](../../proto/flight.ilk/laws/number.ilk.lean). **Pain:** the encoder uses
  each of these six instructions once; the integer subset alone cannot decode that path.
- **Fear:** A-0014's engine consensus assumption plus NaN nondeterminism. The model quiets the input
  payload for truncation; a proof depending on that choice may not transfer. JS exposes NaN classification,
  not reliable payloads. Wasmtime checks exact bits for constants and reinterprets, quiet NaNs for truncation.
- **Cheaper alternative tried:** integer-only decoding refused the float bodies. Replacing them with bit
  arithmetic would prove a different listing.
- **Removal trigger:** any disagreement outside the spec's allowed results or loss of the last use.
- **Axioms reported:** definitions only; no new axiom. **Supersedes:** none.

## A-0017 2026-12-12 admit isa `setupExec` exact AArch64 words (lib)

- **Tier:** single, GPT-6.3 Astra on `lane/tick-prove-loop`. **Review:** none.
- **Hardware diff test:** `tools/ilk-remote --lane tick-history --no-merge cake -- ilk/lean/difftest/run.sh --setup`,
  job `sh_26c10f26b001BR1Q6Gx1xsi2OQ`, cake M4, 2026-12-12. All 31 distinct
  [setup words](IlkLean/A64/Setup.lean), 2,048 edge and 100,000 random states each:
  **3,163,488 cases, zero mismatches**. The [comparator](difftest/A64Diff.lean)
  checks the PC, registers, memory and access class against the native stream.
- **Need:** [tick ELF setup](../../.tasks/task-tick-setup-proof.md), `setupBound`.
  **Pain:** the existing decoder faults on 31 distinct non-SVC words before L5.
  CBNZ X and TBNZ #63 check errors; STR W/X and LDR X use unsigned offsets;
  MOVK, ORR immediate and SUB shifted register form flags and the timer delay.
- **Fear:** additional trusted ISA semantics, including store width, zero register,
  branch displacement and MOVK lane. One hardware implementation; no claim about
  other immediates, SP bases, or other words of these families. The general cell
  decoder and `step` are unchanged. Only `setupExec` consults `[isa].setup_words`.
- **Cheaper alternative tried:** the general decoder returned `unsupported`;
  rewriting the program to use register offsets would change the ELF. The separate
  exact-word table avoids extending the decoder for unrelated cells.
- **Removal trigger:** any hardware disagreement or loss of the last use. Replace
  individual entries when covered by a general admission.
- **Axioms reported:** definitions only; no new axiom. **Supersedes:** none.
