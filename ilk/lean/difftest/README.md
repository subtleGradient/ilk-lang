# The AArch64 hardware differential test

An instruction enters [`subset.toml`](../subset.toml)'s `[isa]` only if the Lean model of it agrees with real
hardware on this test (the [admission SOP](../SUBSET.md), the `isa` kind of [ADMISSIONS.md](../ADMISSIONS.md)).
The model is [IlkLean/A64](../IlkLean/A64/README.md); the hardware is cake, an M4 Mac mini running macOS.

```sh
tools/ilk-remote cake -- ilk/lean/difftest/run.sh      # about 10 minutes; add --detach for a run that survives SSH
```

Options: `-n N` random cases per encoding (default 100000), `-s SEED`, `--only ENCODING_ID`, `--no-edge`, and
`A64_JOBS=N` shards (default 4). It exits 0 only when **every encoding in the model's table** ran its edge set
and at least `-n` random cases with **zero mismatches**; `--only` and `--no-edge` print `PARTIAL`, never `PASS`.
So an instruction added to the model's table without a generator in `a64native.c` stops the run (the harness
refuses an encoding it has no generator for), and one that is in the stream but not in the table fails too.

## What it does

| file | role |
|---|---|
| [a64native.c](a64native.c), [a64stub.S](a64stub.S) | generate cases, run each instruction natively, write one record per case to stdout |
| [A64Diff.lean](A64Diff.lean) | compiled with Lean: read the records, run the model's `step` on each pre-state, compare |
| [run.sh](run.sh) | build both, run `P` shards (`a64native --shard i P \| a64diff --shard i P`), merge the verdicts |

The generator reads [../test/encodings.txt](../test/encodings.txt) (id, mask, value of each admitted encoding, the
same table the decoder test checks against Arm's XML). For each encoding it makes

- an **edge set**: the fields that select behaviour are enumerated, not sampled (every `imm12` with and without the
  12-bit shift; every `immr`/`imms` of `UBFM` and `AND`; every shift amount 0 to 63; every condition with every NZCV;
  every `hw` and edge `imm16`; every `MOVI` shift and `imm8`; every lane index; every in-sandbox byte offset for a
  load or store; branch offsets ±1 to ±1024 words, plus 16 far ones up to ±2^25 words (B) and ±2^18 words (B.cond)
  so that the whole sign extension is exercised), each with several pre-states drawn mostly from an edge pool;
- **`-n` random cases**: operand fields random (with SP/XZR and equal-register cases made likely), registers random
  or edge (0, 1, −1, INT_MIN, INT_MAX at 32 and 64 bits, sign boundaries, random widths), vector lanes random or
  edge with copied lanes (so equal-lane compares happen), NZCV random, the sandbox bytes random.

How one instruction runs natively: a 16 KiB `MAP_JIT` page holds an entry veneer, the instruction word, and
`brk #0` in every other word within ±1024 words of it (each far branch target is a `brk` on a page of its own).
`a64_run` loads X1–X30 (not x18), SP, NZCV and V0–V31 from a context and jumps to the veneer, which loads x0 from a
literal written per case and falls into the word. Wherever the instruction continues, it traps. The SIGTRAP
handler copies the post-state out of the signal context the kernel saved (X0–X30, SP, NZCV, V0–V31, and the PC of
the trap, which is the next PC) and resumes at `a64_resume`, which restores the harness's callee-saved registers.
No register or system register is borrowed between the instruction and the capture, so every observed value,
x30 and the next PC included, is the hardware's. Loads and stores use the 256-byte sandbox in the context: the
generator solves the base and index registers so the address lands in it (high bits of both stay random, so the
sum wraps as the hardware's does).

*History.* The first exit parked x0 in `TPIDR_EL0` for two instructions and jumped through a veneer. On the
first full run (2026-12-09, 3,578,224 cases) two ADD (immediate) cases came back with x0 = 0x1009 and 0x1008
although their destinations were x15 and x26: macOS does not preserve `TPIDR_EL0` for that window across a
context switch. That was a harness fault, not the model's, and the trap exit replaced it.

A misaligned SP used as a base register is run too: macOS raises SIGBUS before the instruction does anything, the
handler captures the unchanged state, and the record is flagged. The model must answer
`spAlign` (and a model fault the hardware did not take is a mismatch). The `(SP faults)` column counts these.

The comparison covers X0–X30, SP, N Z C V, V0–V31, the 256 sandbox bytes, the next PC, no write beside the sandbox
in the model, and the access log (class, size, inside the sandbox, every byte the hardware changed lies inside a
reported store). The word must also decode to the encoding the generator named.

## Not covered natively (stated, not tested)

- **x18** as an operand (the macOS platform register). The generator never names it; it is neither loaded nor
  changed. The model treats x18 like x0–x17.
- **RET through XZR** (`ret` with Rn = 31 jumps to address 0: the hardware would fault in fetch). The model reads XZR.
- **B and B.cond offsets** other than the near ones and the 16 far ones listed in `far_init`. They are the same
  adder; the far ones cover the sign bit and all high bits.
- **Data aborts** (an access outside any mapping), alignment of non-SP bases (macOS does not check; the model
  never faults on it), and memory attributes: the model has none.
- **Self-modifying code, interrupts, FPCR/FPSR**: not modelled.
- **Another host**: the evidence is cake's M4 only. Gold (M1, Linux) and any other AArch64 CPU are unchecked.
  Behaviour here is architectural (no `IMPLEMENTATION DEFINED` or `UNPREDICTABLE` field is generated), so another
  conforming CPU should agree, but that is not tested.

## Does the test have teeth? (mutation check, 2026-12-09)

Twenty-one hand-made bugs, each put into `Sem.lean` and run with `-n 200`, were each caught by the encoding they
break: `ADD` imm shift 12→11, `SUBS` imm carry-in, `UBFM` rotate direction, `CMGE` ≥→>, `B.cond` and `B` immediate
zero-extended, `LDR` index shift 2→3, `LD1` writeback +16→+8, `MOVN` `hw` scale, `CSINV` inversion, `ABS` of the
most negative value, SP-alignment check removed, `RET` target + 4, `INS` lane, `CMEQ #0` ≥, `SUB` ext carry, `AND`
imm as OR, `BIC` without the complement, `MADD` without the addend, `ST1` lane stored twice, `SUBS` imm with no
12-bit shift. A change to the model that reaches this test and is wrong therefore shows up here.

## Adding an instruction

1. Add it to the model ([the model's README](../IlkLean/A64/README.md#adding-an-instruction)) and to
   [../test/encodings.txt](../test/encodings.txt).
2. Add a `Meta` row (its kind and which fields are general registers) and a `case` in `gen_case`, and its edge-set
   size in `edge_size`, in [a64native.c](a64native.c). Say how the generator keeps the instruction safe to run.
3. Teach `expectAcc` in [A64Diff.lean](A64Diff.lean) its access class if it touches memory.
4. Run this test to zero mismatches, then write the entry in [ADMISSIONS.md](../ADMISSIONS.md) and add it to `[isa]`.
