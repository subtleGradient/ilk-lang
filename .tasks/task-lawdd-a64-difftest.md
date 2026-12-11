---
id: task-lawdd-a64-difftest
level: low
status: done
blocked_by: ["task-lawdd-a64-semantics"]
---

# Differential-test the Lean AArch64 model against real hardware

For every admitted instruction, generate random register, flag and vector
states and immediates (including edge values: 0, −1, INT_MIN, sign
boundaries, every shift amount used). Run the single instruction natively in
a tiny harness and in the Lean model, and compare full post-states. Run on
cake (M4, macOS; see [tools/README.md](../tools/README.md)). Gold is
optional, and only through `tools/gold-slot`.

Done when every admitted instruction has passed at least 100k random states
plus its edge set on cake with zero mismatches, mismatches found along the
way are fixed in the model (each with a note), and the harness re-runs with
one command so that every future admission must pass it.

## Evidence (2026-12-09)

Lane `lane/a64-difftest`. Written 2026-12-09, finished 2026-12-10, after a usage-limit pause. Native runs were on cake
(Apple M4, macOS 27.0.1, Lean v4.34.0) and the model's own tests on tosh. Nothing heavy ran on gold.

**What exists.** [ilk/lean/difftest/](../ilk/lean/difftest/README.md): `a64native.c` and `a64stub.S` (the case
generator and native executor), `A64Diff.lean` (the comparator, compiled; it runs the model's `step`), and `run.sh`
(one command: `tools/ilk-remote cake -- ilk/lean/difftest/run.sh`, about 8 minutes on 4 shards). The README covers
the design, what is and isn't covered, and how to add an instruction. The run exits 0 only if every encoding in
the model's table ran its edge set and at least 100,000 random states with zero mismatches, and the stream and
the table name the same encodings. The comparison covers X0–X30, SP, NZCV, V0–V31, a 256-byte memory sandbox, no
model write beside it, the next PC, the access log (class, size, inside the sandbox, and every byte the hardware
changed lies inside a reported store), and the decoded encoding id.

**Result.** Job `d20261210-223441-5644f8` on cake: **34 encodings, 3,578,224 cases, 0 mismatches**,
`A64 DIFFTEST PASS`. The model files were as at `a134ca5`: this task did not change State, Decode or Sem.

| encoding | edge set | random | mismatches | SP-alignment faults among them |
|---|---:|---:|---:|---:|
| ADD_64_addsub_imm | 16,384 | 100,000 | 0 | |
| SUBS_32S_addsub_imm | 16,384 | 100,000 | 0 | |
| UBFM_64M_bitfield | 8,192 | 100,000 | 0 | |
| AND_64_log_imm | 15,360 | 100,000 | 0 | |
| ADD_64_addsub_ext | 320 | 100,000 | 0 | |
| SUB_64_addsub_ext | 320 | 100,000 | 0 | |
| ADD_64_addsub_shift | 1,024 | 100,000 | 0 | |
| SUBS_64_addsub_shift | 1,024 | 100,000 | 0 | |
| ORR_64_log_shift | 1,024 | 100,000 | 0 | |
| MOVZ_32_movewide | 256 | 100,000 | 0 | |
| MOVZ_64_movewide | 256 | 100,000 | 0 | |
| MOVN_32_movewide | 256 | 100,000 | 0 | |
| MADD_64A_dp_3src | 4,096 | 100,000 | 0 | |
| CSINV_32_condsel | 4,096 | 100,000 | 0 | |
| B_only_condbranch | 6,144 | 100,000 | 0 | |
| B_only_branch_imm | 2,064 | 100,000 | 0 | |
| RET_64R_branch_reg | 960 | 100,000 | 0 | |
| LDR_32_ldst_regoff | 2,024 | 100,000 | 0 | 2,599 |
| STR_32_ldst_regoff | 2,024 | 100,000 | 0 | 2,475 |
| DUP_asimdins_DR_r | 4,096 | 100,000 | 0 | |
| MOVI_asimdimm_L_sl | 2,048 | 100,000 | 0 | |
| INS_asimdins_IR_r | 4,096 | 100,000 | 0 | |
| ORR_asimdsame_only | 8,192 | 100,000 | 0 | |
| AND_asimdsame_only | 8,192 | 100,000 | 0 | |
| BIC_asimdsame_only | 8,192 | 100,000 | 0 | |
| LD1_asisdlsep_I1_i1 | 1,928 | 100,000 | 0 | 2,615 |
| ST1_asisdlsep_I1_i1 | 1,928 | 100,000 | 0 | 2,588 |
| CMEQ_asimdmisc_Z | 8,192 | 100,000 | 0 | |
| CMGE_asimdmisc_Z | 8,192 | 100,000 | 0 | |
| CMEQ_asimdsame_only | 8,192 | 100,000 | 0 | |
| CMGE_asimdsame_only | 8,192 | 100,000 | 0 | |
| SUB_asimdsame_only | 8,192 | 100,000 | 0 | |
| ADD_asimdsame_only | 8,192 | 100,000 | 0 | |
| ABS_asimdmisc_R | 8,192 | 100,000 | 0 | |

What the edge sets enumerate: every imm12 with and without the shift; every immr/imms pair (and every N for AND,
where the 1,024 reserved immediates are skipped because they are not instructions); every shift amount 0–63 and
every UXTX amount 0–4; every condition against every NZCV; every hw with 16 edge imm16 values; every MOVI shift
and imm8; every INS lane; every sandbox offset with both LDR/STR scales. Branches get ±1–1024 words plus 16 far
offsets up to ±2^25 (B) and ±2^18 (B.cond). Registers are drawn from an edge pool: 0, 1, −1, INT_MIN and INT_MAX
at 32 and 64 bits, sign boundaries, and random widths. Vector lanes are mixed edge values with copied lanes. The
random states keep the same edge bias.

**Mismatches found, and what they were.** The first full run (job `d20261209-132057-48bb08`, same seed, the same
3,578,224 cases) had 2 mismatches, both ADD (immediate): word `9111d52f` (`add x15, x9, …`), x0 model `1`,
hardware `0x1009`; and word `9120027a` (`add x26, x19, …`), x0 model `0x80000000`, hardware `0x1008`. Neither
instruction writes x0. **Fault: the harness, not the model.** Its exit veneer parked x0 in `TPIDR_EL0` for two
instructions, and macOS rewrote that register across a context switch in the window. The fix keeps all scratch
out of the path: entry loads x0 from a per-case literal, and every exit word is `brk #0`, so the SIGTRAP handler
reads the post-state from the kernel's saved context. This also made x30 and the next PC observed values for
every instruction, not assumed ones. No case was excluded: the re-run covered exactly the same cases. No model
change was needed, so there is no Arm note to add. Small harness bugs found while building it were fixed before
any full run and are not model mismatches: `stp` offset range, LD1/ST1 drawing base x18, MAP_JIT not taking
MAP_FIXED, and `bl` reach to far pages.

**Teeth.** On the final harness, 21 bugs planted by hand in `Sem.lean` (listed in the difftest README) were each
caught at `-n 200` by the encoding they break.

**Admission.** [ADMISSIONS.md](../ilk/lean/ADMISSIONS.md) A-0001 (tier `single`, kind `isa`) admits the 34
encodings by Arm id, and `subset.toml` `[isa]` lists them, each line tagged `# A-0001`. Decision, with its reason:
one entry for the 34, because they share one Need, Pain, Fear and run; a later removal names one id and
supersedes A-0001. Also decided: `[isa]` holds Arm encoding ids, not mnemonics, because a mnemonic is assembler
syntax (`mov` is six encodings here); the comment in `subset.toml` says so. The entry format gains a **Hardware
diff test** line for isa entries. A new gate test (`test_decoder_table_is_exactly_the_admitted_isa` in
`ilk/test_ilk.py`) requires the decoder's table in `Decode.lean` to equal `[isa]`, with an ADMISSIONS mention for
each id. So a new encoding cannot enter the model without an admission, and an admission needs this run.

**Trusted-base change (reported here, as AGENTS.md asks).** The semantics of the 34 instructions are now
admitted: `State.lean`, `Decode.lean` and `Sem.lean` (the 34 `exec` cases with `addWithCarry`,
`conditionHolds`, `decodeBitMasks` and `spMisaligned`) are trusted by any proof about `mayaz:bias/aarch64`, as
diff-tested on cake's M4.

**Labels.** This task: `done`, because its done-criteria are met. The model: diff-tested against one CPU
(cake's M4). The cell `mayaz:bias/aarch64` gains no label from this; it is about the model, not the cell.

**Not covered** (also in the README): x18 as an operand; RET through XZR; branch offsets outside the near ±1024
words and the 16 far ones; data aborts and alignment faults on bases other than SP; FPCR/FPSR, interrupts and
self-modifying code; other CPUs (gold's M1 and others are unchecked).

**Other checks.** On tosh after merging master: `ilk/lean/test/run.sh` passes (decoder = objdump, the cell = NumPy
on 7 inputs, 5 fault cases, kernel `rfl` facts, hook type-check). `python3 ilk/test_ilk.py` passes: 90 tests, 1
skipped, on two runs. One earlier run, inside `bash -c` together with `run.sh`, reported 10 failures that did not
reproduce. Their names were not captured, so the cause is unknown.

Orchestrator note: the unexplained 10-failure tosh run above matches [task-ilk-flaky-tosh](task-ilk-flaky-tosh.md), a missing
IlkLean build on the first run in a new lane, fixed in `ed5c539`.
