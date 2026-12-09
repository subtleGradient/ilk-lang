---
id: task-lawdd-a64-semantics
level: low
status: done
blocked_by: []
---

# Decode and give semantics to the instructions `bias.s` uses

Context: [task-lawdd](task-lawdd.md). Write ILK's own AArch64 model in Lean
under `ilk/lean/` (core Lean only; follow
[the subset charter](task-lawdd-subset-sop.md) once it exists and record
what you needed in `ADMISSIONS.md`). Cover only the encodings that appear in
the assembled
[proto/mayaz.ilk/impl/aarch64/bias.s](../proto/mayaz.ilk/impl/aarch64/bias.s)
(`abs add and b b.ge b.lt bic cmeq cmge cmp csetm dup ld1 ldr lsl mov movi
movz mul orr ret st1 str sub`, plus macro expansions from `_abi.inc`; derive
the exact list from the object, not from this line).

- **State:** X0–X30, SP, PC, NZCV, V0–V31 as 128-bit vectors, and a
  byte-addressed memory. Choose a memory model that suits footprint proofs:
  for example, a total function plus an access log, or a region map that
  faults outside declared regions.
- **Decoder:** 32-bit word → instruction, for the admitted encodings only.
  Anything else decodes to an explicit `unsupported`. Cross-check the decoder
  against `objdump -d` on the cell's object (cross binutils are fine on tosh).
- **Step function:** semantics follow the Arm ARM pseudocode (cite section
  and revision per instruction). LNSym (leanprover/LNSym) and Sail's Arm
  model are references to read, not dependencies to import.
- **Loader:** a small, auditable tool that extracts the cell's words from the
  object `ilk` builds (the bytes its cell hash covers) into a Lean term.
  It also exports the address of every source line (DWARF line table, or
  labels), so that `//@` comment annotations in the `.s` file can bind to
  instructions later.

Done when the decoder agrees with objdump on every word of `bias`'s cell,
the step function runs `bias` concretely in Lean on a few inputs (`#eval`
is fine in tests outside proof files) and matches the NumPy `mask_bias`
outputs, and the trusted pieces are listed for the charter.

## Evidence (2026-12-09)

Lane `lane/lawdd-a64`. Lean 4.34.0 ran on tosh (x86_64); the cell's words came from gold (linux-aarch64, GNU
Binutils 2.46.0, gcc 16.1.1), the only host with an AArch64 assembler. Nothing heavy ran on gold: one `ilk` unity
build of mayaz (4 s, niced) per loader run, plus `as` and `objdump` on the cell.

**What exists** (map and rules: [the model's README](../ilk/lean/IlkLean/A64/README.md)):

- `ilk/lean/IlkLean/A64/State.lean`, `Decode.lean`, `Sem.lean`: state, decoder, step function. 633 lines, definitions
  only. The subset gate's static pass reports 0 findings on the library (7 files, scope `lib`).
- `ilk/a64cell.py`: the loader. It builds the package with `ilk`'s own `write_build`, reads the symbol's bytes with
  its own ELF reader, reassembles the source alone with `as --gdwarf-2` and requires equal bytes, decodes the DWARF
  line table, and cross-checks the words with `objdump`. Output: `ilk/lean/IlkLean/A64/Cell/MayazBiasAarch64.lean`
  (79 words, sha256 `34ff558c3cb11ea3…`, one source line per word). `--check` on gold: both files `same`.
- `ilk/prove.py`: `cell_hook` now splices that generated file into a proof's file (it was an empty hook left for
  this lane). The library's root does not import cell files.
- `ilk/lean/test/`: the tests, as a Lake package of their own so the library's lakefile is untouched.

**Labels** (AGENTS.md, "Progressive refinement, honest labels"). This task: `done`, its three done-criteria are
met as shown below. The model itself: tested against `objdump` and NumPy, **not** diff-tested against hardware.
The cell `mayaz:bias/aarch64` gains no label from this task: the model ran it on 7 inputs (four of its `\ev`
shapes; `L` = 32, 33 and 140 were not run in the model), which is a test of the model, not evidence about the cell.
The machine-level statement of the bias laws is `draft` (it type-checks); nothing is proved.

**Done criteria.** `tools/ilk-remote tosh -- ilk/lean/test/run.sh`, 39 s, every check passes:

- Decoder = `objdump -d` on all 79 words of the cell (default alias syntax, exact text).
- Decoder = `objdump -d -M no-aliases` on the 1,674 words it accepts out of 3,895 (every single-bit flip of each
  cell word, 12 two-bit flips each, 600 random). So no mask is too loose on those.
- The 34 table entries are pairwise disjoint. `test/a64_encodings.py` passes against Arm's XML: every bit Arm
  fixes is fixed to the same value, and the extra fixed bits are exactly the listed restrictions.
- The model runs the cell on 7 inputs and `bg`, `bl` equal NumPy `mask_bias` (through `proto/mayaz.ilk/hooks.py`,
  NumPy 2.5.5 on tosh) bit for bit: the window edge (64 vs 65), every seg pairing with `ld > Lq`, `pos` up to
  `2^30 − 1`, and the column's `\ev` shapes `L` = 1, 5, 16 (`Lq` 16) and 17 (`Lq` 32; 7,096 instructions).
  Each run also: stays inside the law's footprint (as a policy, and from the reported accesses), leaves the
  padding columns and surrounding words alone, and restores SP, x18–x30 and d8–d15.
- 5 fault cases fault as named: last `bl` row 4 bytes short, scratch 16 bytes short, `seg` one element short, an
  unadmitted word (`ADD W`), a fetch past the end.
- `test/A64Kernel.lean`: decode facts and the first 16 instructions of the cell hold by `rfl` in the kernel, in
  1.2 s, with axioms `propext` and `Quot.sound` only. So closed facts need no tactic and no `native_decide`.
- `test/hook_check.py`: the law file's shapes (`pre`, `footprint`, `functional`, `returns`) type-check when
  instantiated from a run (`test/MayazBiasAarch64.hook.lean`). The law lane can take that statement as its
  machine-level law.
- Also on tosh after merging master: `ilk/test_ilk.py` 42 tests OK, `ilk prove` on the good and bad fixtures
  behaves as before, `ilk align proto/mayaz.ilk` OK.

**The 34 admitted encodings** (Arm's encoding id; the fixed form where narrower than Arm's):

| in `bias.s` | encoding id | form |
|---|---|---|
| `add x, x, #imm`, `mov x7, sp` | `ADD_64_addsub_imm` | |
| `cmp w10, #0` | `SUBS_32S_addsub_imm` | |
| `lsl x, x, #n` | `UBFM_64M_bitfield` | |
| `and x6, x6, #-16` | `AND_64_log_imm` | reserved immediates refused |
| `add sp, sp, x6` | `ADD_64_addsub_ext` | option UXTX, imm3 ≤ 4 |
| `sub sp, sp, x6` | `SUB_64_addsub_ext` | option UXTX, imm3 ≤ 4 |
| `add x, x, x{, lsl #n}` | `ADD_64_addsub_shift` | shift LSL |
| `cmp x, x` | `SUBS_64_addsub_shift` | shift LSL |
| `mov x, x` | `ORR_64_log_shift` | shift LSL |
| `mov x, #0`, `mov w, #n`, `movz w, #…, lsl #16` | `MOVZ_64_movewide`, `MOVZ_32_movewide` | |
| `mov w10, #-1` | `MOVN_32_movewide` | |
| `mul x, x, x` | `MADD_64A_dp_3src` | |
| `csetm w, cond` | `CSINV_32_condsel` | |
| `b.ge`, `b.lt` | `B_only_condbranch` | all 16 conditions |
| `b` | `B_only_branch_imm` | |
| `ret` | `RET_64R_branch_reg` | |
| `ldr w, [x, x, lsl #2]` | `LDR_32_ldst_regoff` | option LSL (an X index) |
| `str w, [x, x, lsl #2]` | `STR_32_ldst_regoff` | option LSL |
| `dup v.4s, w` | `DUP_asimdins_DR_r` | Q = 1, 32-bit elements |
| `movi v.4s, #imm` | `MOVI_asimdimm_L_sl` | Q = 1 |
| `mov v.s[i], w` | `INS_asimdins_IR_r` | 32-bit element |
| `orr`/`mov v.16b` | `ORR_asimdsame_only` | Q = 1 |
| `and v.16b` | `AND_asimdsame_only` | Q = 1 |
| `bic v.16b` | `BIC_asimdsame_only` | Q = 1 |
| `ld1 {v.4s}, [x], #16` | `LD1_asisdlsep_I1_i1` | Q = 1, `.4S` |
| `st1 {v.4s}, [x], #16` | `ST1_asisdlsep_I1_i1` | Q = 1, `.4S` |
| `cmeq v.4s, v.4s, #0` | `CMEQ_asimdmisc_Z` | Q = 1, `.4S` |
| `cmge v.4s, v.4s, #0` | `CMGE_asimdmisc_Z` | Q = 1, `.4S` |
| `cmeq v.4s, v.4s, v.4s` | `CMEQ_asimdsame_only` | Q = 1, `.4S` |
| `cmge v.4s, v.4s, v.4s` | `CMGE_asimdsame_only` | Q = 1, `.4S` |
| `sub v.4s` | `SUB_asimdsame_only` | Q = 1, `.4S` |
| `add v.4s` | `ADD_asimdsame_only` | Q = 1, `.4S` |
| `abs v.4s` | `ABS_asimdmisc_R` | Q = 1, `.4S` |

Masks and values are in `ilk/lean/test/encodings.txt`. These are not in `subset.toml`'s `[isa]` yet: the SOP admits
an instruction only with a passing hardware diff test, which is
[task-lawdd-a64-difftest](task-lawdd-a64-difftest.md). For the machine-code listing's table
(`ilk/mc/a64.toml`), join on Arm's encoding id: every row of `encodings.txt` starts with it.

**Decisions made here, with the reason.**

- *Citations name Arm's page, XML file and encoding id, not subsection numbers.* Source: Arm A64 ISA release 2026-09
  (`ISA_A64_xml_A_profile-2026-09`, tarball sha256 `44cfb89c763c7eea…`), the machine-readable source of DDI 0487
  C6.2, C7.2 and the shared pseudocode. Subsection numbers move between issues; ids do not.
- *Memory is a total function; footprints come from the run.* Each memory instruction reports its access, `run`
  returns the list, and `Env.allow` turns a footprint into a fault. This instantiates the law's `reads`/`writes`
  directly, and a region list stays available as a policy (`allowRegions`). A map that only holds declared regions
  was rejected: overlapping regions would hold two copies of one byte, and a law that forgot to forbid aliasing
  would be proved about a machine that does not exist.
- *A call is `Returns env s₀ n s₁ log`* (first arrival at the entry X30). It is partial correctness as the law's
  hook is written; a proof can add `∃ n` for termination.
- *Natural-number views are inert from 2^64 up* (`byteAt` is 0, `loaded`/`stored` are false there), because the
  law quantifies over all `Nat` addresses.
- *Generated cell terms are committed* under `IlkLean/A64/Cell/`, named by `a64cell.cell_name`, because Lean runs
  on hosts that cannot assemble AArch64. The loader is Linux/ELF only.
- *The source-line export is kept.* It costs about 100 lines, no proof trusts it, and the listing design still uses
  the DWARF rule to move existing `//@` annotations.

**Where sources disagreed, or might seem to.** No disagreement between Arm's pseudocode and observed behaviour was
found: the first complete run matched NumPy on every case, and the decoder matched `objdump` on every word.
Smaller points:

- The task's mnemonic list is assembler syntax, not instructions. `lsl` is UBFM, `cmp` is SUBS (two encodings),
  `csetm` is CSINV, `mul` is MADD, and `mov` is six encodings (ADD immediate, MOVZ, MOVN, ORR shifted, ORR vector,
  INS). `mov w10, #-1` is MOVN, which the list did not name.
- LD1 and ST1: Arm performs four 4-byte element accesses; the model reports one 16-byte access over the same
  bytes. Under a region policy this is stricter (all 16 bytes in one region), never looser.
- DUP: Arm ignores the top bit of `imm5` for 32-bit elements. `objdump` agrees (`4e140d5f` is `dup v31.4s, w10`), and
  so does the decoder.
- ABS of the most negative value is itself (Arm truncates `Abs`). `\cap`'s `pos < 2^30` keeps `bias` away from it.
- The cell never uses SP as a base register (it copies SP to x7), so no instruction checks SP alignment. The law's
  `sp % 16 = 0` is an ABI precondition, not something the cell's instructions need.
- My own comment said LD1's restriction included `opcode = 0111`; the XML check showed Arm's diagram already fixes
  it (class `xx1x`, encoding `01x1`). The mask was right; the comment is corrected.
- Tooling, not Arm: `as -g` writes a DWARF 2 line table here (the loader pins `--gdwarf-2`); `objdump` labels the
  cell in the library by its bound alias `ilk_bias`, so the loader selects by address range; Arm's 2026-09 tarball
  also contains a 2026-06 directory (2026-09 was used).

**Lean features the library relies on** (for `ADMISSIONS.md`; nothing here needs an admission beyond the baseline):

- Commands: `import` (own modules), `namespace`, `end`, `structure`, `inductive`, `def`, `abbrev`.
- Terms: `fun`, `let`, `if … then … else` on decidable propositions and on `Bool` (one dependent `if h :`),
  `match` on inductives, `Option`, `Except` and pairs, structure literals and `{ s with … }`, `⟨_, _⟩`,
  numeric and list literals, `decide p` as a term, implicit arguments, structural recursion on `Nat` and `List`.
  In `Prop`-valued definitions: `∀ ∃ ∧ ≠ ∈ <`.
- `Init` only: `BitVec` (`ofNat ofBool toNat toInt setWidth signExtend extractLsb' getLsbD msb rotateRight ++ &&&
  ||| ~~~ <<< >>> + -`, decidable equality), `Nat`, `Int` (`natAbs`, order), `Bool`, `List` (`any`, `[i]?`,
  membership), `Fin`, `Option`, `Except`, `Prod`, `String` (names only).
- Not used: tactics, `do`, instances, `deriving`, attributes, `where`, `open`, `set_option`, well-founded
  recursion, `Std`. The definitions report `propext` and `Quot.sound` (through core's instances), nothing else.
- Test files are outside the subset and use `do`, `IO`, string interpolation and a native `lean_exe`.

**What later proofs will need** (expected, not tried): closed facts go by `rfl`. Symbolic execution of `step` on a
state with unknown registers will need a rewriting tactic (`simp only` with the accessors, or `rw`), `omega` for
address arithmetic, and `cases`/`induction` for loops. Lemmas worth proving once in the library, each by cases on
`Inst` or induction on `n`: (1) `run` under a policy only reports accesses the policy allows; (2) a byte that no
reported store touches is unchanged; (3) `run (n + m)` is `run n` then `run m`, with the logs appended; (4) a
load's result depends only on the bytes its access names. With (1) and (2), "no fault under the law's regions"
gives the law's `footprint`.

**Trusted pieces** (the charter's list, made concrete):

1. `State.lean`, `Decode.lean`, `Sem.lean`, including the stated assumptions at the top of `Sem.lean` (EL0,
   little-endian, SIMD enabled, SP alignment check on, no MTE/GCS/BTI, no interrupts, the policy in place of data
   aborts). Not yet diff-tested against hardware.
2. The transcription of Arm's pseudocode: `addWithCarry`, `conditionHolds`, `decodeBitMasks` and each `exec` case.
3. The cell's words: `a64cell.py`'s ELF reader and its use of `ilk.write_build`, the committed generated file, and
   `prove.cell_hook`, which splices it. Cross-checked by `objdump` and by the standalone assembly, and re-checkable
   with `--check` on an AArch64 host.
4. The definition of a call (`Returns`) and the views a law reads the state through (`xn`, `dn`, `byteAt`,
   `wordAt`, `loaded`, `stored`): a law is only as meaningful as these.
5. Lean's kernel and `Init`, as in the charter.

Not trusted: the tests and printers, `objdump`, the DWARF line table, Arm's XML check, NumPy.

**Limits.** The model is not diff-tested against hardware (next task). The XML check runs only where Arm's
release is downloaded (its licence keeps it out of the repository). A run in the model costs quadratic time in
its length, because registers and memory are functions that grow one closure per write: `Lq` = 32 takes about 25 s
natively, which is enough for tests and is not what proofs use. Interrupts, signals and writes below SP are not
modelled.
