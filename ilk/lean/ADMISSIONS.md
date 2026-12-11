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
