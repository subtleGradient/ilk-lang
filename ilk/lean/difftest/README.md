# The AArch64 hardware differential test

An instruction enters [`subset.toml`](../subset.toml)'s `[isa]` only if the Lean model of it agrees with real
hardware on this test (the [admission SOP](../SUBSET.md), the `isa` kind of [ADMISSIONS.md](../ADMISSIONS.md)).
The model is [IlkLean/A64](../IlkLean/A64/README.md); the hardware is cake, an M4 Mac mini running macOS, and
since A-0013 also renegade, a Cortex-A53 running Linux ("A second machine" below).

```sh
tools/ilk-remote cake -- ilk/lean/difftest/run.sh      # 10 to 20 minutes; add --detach for a run that survives SSH
tools/ilk-remote cake -- ilk/lean/difftest/fmul.sh     # FMUL's products in bulk, about 40 s (below)
tools/ilk-remote cake -- ilk/lean/difftest/run.sh --setup  # separate exact-word table
```

Options: `-n N` random cases per encoding (default 100000), `-s SEED`, `--only ENCODING_ID`, `--no-edge`, and
`A64_JOBS=N` shards (default 4). It exits 0 only when **every encoding in the model's table** ran its edge set
and at least `-n` random cases with **zero mismatches**; `--only` and `--no-edge` print `PARTIAL`, never `PASS`.
So an instruction added to the model's table without a generator in `a64native.c` stops the run (the harness
refuses an encoding it has no generator for), and one that is in the stream but not in the table fails too.

`--setup` selects the separate [setupExec](../IlkLean/A64/Setup.lean) word table.
Each entry fixes all 32 bits. The edge cases move the effective address through
every fitting sandbox offset, or cycle branch inputs through the integer edge pool.
The comparator checks table coverage independently of the general decoder.

## What it does

| file | role |
|---|---|
| [a64native.c](a64native.c), [a64stub.S](a64stub.S) | generate cases, run each instruction natively, write one record per case to stdout |
| [A64Diff.lean](A64Diff.lean) | compiled with Lean: read the records, run the model's `step` on each pre-state, compare |
| [run.sh](run.sh) | build both, run `P` shards (`a64native --shard i P \| a64diff --shard i P`), merge the verdicts |
| [fmul.sh](fmul.sh), [FmulDiff.lean](FmulDiff.lean), [fmul_numpy.py](fmul_numpy.py) | the bulk product test of FMUL (below) |
| [fmul_mutants.py](fmul_mutants.py) | plants 21 bugs in the float model and the four-register loads and stores; each must be caught |

The generator reads [../test/encodings.txt](../test/encodings.txt) (id, mask, value of each admitted encoding, the
same table the decoder test checks against Arm's XML). For each encoding it makes

- an **edge set**: the fields that select behaviour are enumerated, not sampled (every `imm12` with and without the
  12-bit shift; every `immr`/`imms` of `UBFM` and `AND`; every shift amount 0 to 63; every condition with every NZCV;
  every `hw` and edge `imm16`; every `MOVI` shift and `imm8`; every lane index; every in-sandbox byte offset for a
  load or store; branch offsets ±1 to ±1024 words, plus 16 far ones up to ±2^25 words (B) and ±2^18 words (B.cond)
  so that the whole sign extension is exercised), each with several pre-states drawn mostly from an edge pool;
- **`-n` random cases**: operand fields random (with SP/XZR and equal-register cases made likely), registers random
  or edge (0, 1, −1, INT_MIN, INT_MAX at 32 and 64 bits, sign boundaries, random widths), vector lanes random or
  edge with copied lanes (so equal-lane compares happen), NZCV random, the sandbox bytes random. FPCR is 0 in
  half of the cases and random in RMode, FZ and DN (bits 22 to 25) in the rest, except for FMUL, where it is 0.

`FMUL`'s edge set is every ordered pair of a 78-value pool (zeros, subnormals, both sides of the normal border,
1 and its neighbours, 2^±63 and 2^±64, the largest finite, infinities, three signalling and four quiet NaNs, both
signs), four pairs to a case. Its random cases aim each lane by one of eight kinds (`fpair` in a64native.c): pool
and random bits in each position, ties built by construction with their two neighbours, results around the
subnormal border, around the overflow border, and short fractions at any exponent. The four-register `LD1` and
`ST1` enumerate every 64-byte offset in the sandbox; their first register is v29, v30 or v31 in a quarter of the
random cases, so the register numbers wrap.

How one instruction runs natively: a 16 KiB `MAP_JIT` page holds an entry veneer, the instruction word, and
`brk #0` in every other word within ±1024 words of it (each far branch target is a `brk` on a page of its own).
`a64_run` loads X1–X30 (not x18), SP, NZCV and V0–V31 from a context and jumps to the veneer, which loads x0 from a
literal written per case and falls into the word. FPCR is written before the registers are loaded and read
back at once: that reading is the pre-state. Wherever the instruction continues, it traps. The SIGTRAP
handler copies the post-state out of the signal context the kernel saved (X0–X30, SP, NZCV, V0–V31, and the PC of
the trap, which is the next PC, and FPCR) and resumes at `a64_resume`, which restores the harness's callee-saved
registers and its FPCR. `a64_resume` first reads FPCR again with `mrs`; the run stops if that is not the signal
context's value, so a kernel that mislaid FPCR would show as a harness fault and not as the model's.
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

The comparison covers X0–X30, SP, N Z C V, V0–V31, FPCR, the 256 sandbox bytes, the next PC, no write beside the
sandbox in the model, and the access log (class, size, inside the sandbox, every byte the hardware changed lies inside a
reported store). The word must also decode to the encoding the generator named.

## Not covered natively (stated, not tested)

- **x18** as an operand (the macOS platform register). The generator never names it; it is neither loaded nor
  changed. The model treats x18 like x0–x17.
- **RET through XZR** (`ret` with Rn = 31 jumps to address 0: the hardware would fault in fetch). The model reads XZR.
- **B and B.cond offsets** other than the near ones and the 16 far ones listed in `far_init`. They are the same
  adder; the far ones cover the sign bit and all high bits.
- **Data aborts** (an access outside any mapping), alignment of non-SP bases (macOS does not check; the model
  never faults on it), and memory attributes: the model has none.
- **Self-modifying code, interrupts, FPSR** (the cumulative floating-point flags): not modelled.
- **FMUL with FPCR other than 0**: the model faults (`fpcr`); the hardware has no such fault, so nothing can be
  compared. `run.sh --fpcr V` shows the fault on every FMUL case. The FPCR bits that do not touch single precision
  (AHP, FZ16) are refused with the rest, untested.
- **FMUL's products beyond the 12,000,000 sampled**, of 2^64 pairs. The cases are aimed, not exhaustive.
- **Another host**: each encoding's evidence is one machine's: cake's M4 for the 38 of A-0001 and A-0011,
  renegade's Cortex-A53 for the 5 of A-0013 ("A second machine"). Gold (M1, Linux) is unchecked. Behaviour here is
  architectural (no `IMPLEMENTATION DEFINED` or `UNPREDICTABLE` field is generated), so another conforming CPU
  should agree; where both machines have run an encoding, the table below says so.

## Does the test have teeth? (mutation check, 2026-12-09)

Twenty-one hand-made bugs, each put into `Sem.lean` and run with `-n 200`, were each caught by the encoding they
break: `ADD` imm shift 12→11, `SUBS` imm carry-in, `UBFM` rotate direction, `CMGE` ≥→>, `B.cond` and `B` immediate
zero-extended, `LDR` index shift 2→3, `LD1` writeback +16→+8, `MOVN` `hw` scale, `CSINV` inversion, `ABS` of the
most negative value, SP-alignment check removed, `RET` target + 4, `INS` lane, `CMEQ #0` ≥, `SUB` ext carry, `AND`
imm as OR, `BIC` without the complement, `MADD` without the addend, `ST1` lane stored twice, `SUBS` imm with no
12-bit shift. A change to the model that reaches this test and is wrong therefore shows up here.

## FMUL's products in bulk

`run.sh` checks FMUL as an instruction: 103,042 cases with the full state. The arithmetic needs more cases
than that, and they need not carry 2 KiB of state each. `fmul.sh` runs `fmul v0.4s, v0.4s, v1.4s` on cake on
12,000,000 pairs (every pair of the pool, then the eight kinds in equal shares), writing FPCR = 0 before each
group of four and reading it before and after, and [FmulDiff.lean](FmulDiff.lean) requires `fpMul32 a b` to be the
hardware's word for every one. It imports [Float.lean](../IlkLean/A64/Float.lean) and nothing else.

Run 2026-12-11 on cake (Apple M4): **12,000,000 lane products, 0 differ**; the hardware's results were 1,136,399
zeros, 1,063,355 subnormals, 8,006,195 normals, 741,107 infinities and 1,052,944 NaNs; 887,852 of the exact
products were ties (counted by a64native in 64-bit integers, apart from the model). FPCR read 0 before and after
all 3,000,000 groups, and 0 when the process started.

**The same cases must fail under another FPCR**, or the test could not tell the modes apart:

| `fmul.sh --fpcr` | mode | products that differ from the model |
|---|---|---:|
| `0xc00000` | round toward zero | 3,164,530 |
| `0x1000000` | flush to zero | 1,792,996 |
| `0x2000000` | default NaN | 979,059 |

**A second vendor.** `tools/ilk-remote tosh -- ilk/lean/difftest/fmul.sh --numpy` multiplies the same kinds of
pairs as NumPy float32 on tosh's Intel i7-7700K: 12,000,004 lane products, 0 differ, where a NaN is accepted for a
NaN. Intel keeps a different operand's payload and makes a negative default NaN, so NaN bits are cake's evidence alone.

**Teeth** ([fmul_mutants.py](fmul_mutants.py), 2026-12-11, cake): 21 bugs planted one at a time, 21 caught.

| planted bug | caught by | mismatches |
|---|---|---:|
| a tie always rounds up | bulk | 418,280 |
| a tie always rounds down | bulk | 463,336 |
| no rounding up at all | bulk | 2,561,461 |
| a result below the normal range becomes zero | bulk | 1,063,355 |
| double rounding: to 24 bits, then to the subnormal's fewer | bulk | 12,032 |
| the second operand's NaN taken before the first's | bulk | 22,210 |
| a quiet NaN in the first operand wins over a signalling one in the second | bulk | 11,361 |
| a signalling NaN passed on without its quiet bit | bulk | 236,550 |
| infinity times zero is zero | bulk | 2,005 |
| the default NaN is negative | bulk | 2,005 |
| overflow one exponent too late | bulk | 70,763 |
| rounding up to the next power of two does not raise the exponent | bulk | 8,483 |
| a subnormal that rounds up to the smallest normal keeps exponent 0 | bulk | 11,896 |
| a subnormal operand scaled as 2^-150 | bulk | 918,590 |
| the result takes the first operand's sign | bulk | 5,475,453 |
| FMUL defined for every FPCR (run under round toward zero) | `a64native --only`, 5,042 cases | 1,805 |
| FMUL multiplies Vm by Vn | `a64native --only`, 5,042 cases | 78 |
| LD1 ×4 loads the third register from the second's bytes | `a64native --only`, 3,544 cases | 3,450 |
| LD1 ×4 post-index advances by 16 | `a64native --only`, 3,544 cases | 3,453 |
| ST1 ×4 stores the second register where the third belongs | `a64native --only`, 3,544 cases | 3,431 |
| ST1 ×4 does not wrap its register numbers | `a64native --only`, 3,544 cases | 1,026 |

The weakest catches are operand order (78 cases: only a lane with two NaNs shows it) and the two
infinity-times-zero bugs (2,005 products). Those come from the pool's pairs, which every run includes.

## A second machine: renegade (Cortex-A53, Linux)

cake went offline while `tick`'s five encodings were being admitted (2026-12-11), so the harness was ported to
Linux. [a64native.c](a64native.c) and [a64stub.S](a64stub.S) differ between the two hosts in three places, each
behind `#ifdef __APPLE__`: how the page of code is made writable and then run (Linux: one read-write-execute
mapping), how the instruction cache is flushed, and the layout of the signal context (Linux keeps V0 to V31 and FPCR
in a record of the context's reserved area). On Linux x18 is an ordinary temporary, so `a64_run` records the live
x18 on entry and that is the case's value. A misaligned SP as a base raises SIGBUS before anything happens, as on
macOS. Nothing else changed: the generator, the edge sets and the record format are one source.

renegade has no compiler and no Lean, so the three parts run on three machines:

```sh
mkdir -p .scratch
tools/gold-slot gcc -O2 -Wall -Werror -static -o .scratch/a64native-linux ilk/lean/difftest/{a64native.c,a64stub.S}
tools/ilk-remote tosh -- ilk/lean/difftest/run-remote.sh .scratch/a64native-linux 10.42.0.184 "ID ID ..."   # or: all
tools/ilk-remote tosh -- ilk/lean/difftest/run-remote.sh .scratch/a64native-linux 10.42.0.184 "ID ..." -n 2000 --keep build/a13
tools/ilk-remote tosh -- python3 ilk/lean/difftest/tick_isa_mutants.py --streams=ilk/lean/difftest/build/a13
```

[run-remote.sh](run-remote.sh) copies the harness and the table to the host, runs each encoding there over ssh and
pipes the records to `a64diff` on tosh. Its verdict is per encoding (`PARTIAL`) unless the IDs were `all`.

Run 2026-12-11, renegade (Firefly RK3328, Cortex-A53 r0p4, Linux 6.18.43), comparator on tosh (x86-64), harness
sha256 `f287bc8ea83cfbf6…`, job `d20261211-232808-e0b8cc`: **5 encodings, 513,440 cases, 0 mismatches**.

| encoding | edge set | random | mismatches | SP faults (matched) | CPU |
|---|---:|---:|---:|---:|---|
| `ADR_only_pcreladdr` | 2,048 | 100,000 | 0 | 0 | Cortex-A53 |
| `UDIV_64_dp_2src` | 3,200 | 100,000 | 0 | 0 | Cortex-A53 |
| `MSUB_64A_dp_3src` | 4,096 | 100,000 | 0 | 0 | Cortex-A53 |
| `LDRB_32BL_ldst_regoff` | 2,048 | 100,000 | 0 | 2,566 | Cortex-A53 |
| `STRB_32BL_ldst_regoff` | 2,048 | 100,000 | 0 | 2,562 | Cortex-A53 |

Edge sets: `UDIV` runs every ordered pair of a 20-value pool as (dividend, divisor), eight states each: zero as the
divisor, `UINT64_MAX` by 1, both sides of the sign bit, powers of two and their neighbours, 10^10 and its
neighbour. `ADR`: 32 immediates over the 21 bits; the model is given the slot's real address as PC. `LDRB` and
`STRB`: every byte offset of the sandbox, SP as the base aligned and misaligned, XZR as the index. `MSUB`: the
edge-value states `MADD` uses.

**Teeth** ([tick_isa_mutants.py](tick_isa_mutants.py), 2026-12-11, replaying the A53's records of the edge sets
and 2,000 random cases per encoding, job `d20261211-234338-5437d3`): 24 bugs planted one at a time in `Sem.lean`,
24 caught.

| planted bug | mismatches | of cases |
|---|---:|---:|
| ADR's immediate is zero-extended | 1,731 | 4,048 |
| ADR's immediate is immlo:immhi | 3,442 | 4,048 |
| ADR adds to the next instruction's address | 3,548 | 4,048 |
| ADR's immediate is shifted by 12 | 3,493 | 4,048 |
| UDIV by zero gives all ones | 881 | 5,200 |
| UDIV divides as signed numbers | 870 | 5,200 |
| UDIV divides Xm by Xn | 2,418 | 5,200 |
| UDIV rounds the quotient up | 2,113 | 5,200 |
| UDIV divides the low halves | 1,291 | 5,200 |
| MSUB adds the product | 2,924 | 6,096 |
| MSUB computes Xn - Xa * Xm | 4,099 | 6,096 |
| MSUB computes Xn * Xm - Xa | 4,332 | 6,096 |
| MSUB multiplies the low halves | 2,329 | 6,096 |
| LDRB sign-extends the byte | 1,636 | 4,048 |
| LDRB leaves the upper 32 bits of Xt | 1,751 | 4,048 |
| LDRB shifts the index left by one | 3,448 | 4,048 |
| LDRB loads the next byte | 2,952 | 4,048 |
| LDRB from a misaligned SP does not fault | 98 | 4,048 |
| LDRB reads register 31 as zero for the base | 523 | 4,048 |
| STRB stores bits 15:8 | 1,346 | 4,048 |
| STRB also clears the next byte | 3,512 | 4,048 |
| STRB reports a 4-byte store | 3,948 | 4,048 |
| STRB reads register 31 as SP for the index | 425 | 4,048 |
| STRB reports its store and writes nothing | 3,680 | 4,048 |

The weakest catch is the missing SP check (98 cases: only a misaligned SP as the base shows it).

## Adding an instruction

1. Add it to the model ([the model's README](../IlkLean/A64/README.md#adding-an-instruction)) and to
   [../test/encodings.txt](../test/encodings.txt).
2. Add a `Meta` row (its kind and which fields are general registers) and a `case` in `gen_case`, and its edge-set
   size in `edge_size`, in [a64native.c](a64native.c). Say how the generator keeps the instruction safe to run.
3. Teach `expectAcc` in [A64Diff.lean](A64Diff.lean) its access class if it touches memory. A float instruction
   also gets a bulk run of its arithmetic and planted bugs, as FMUL has above.
4. Run this test to zero mismatches, then write the entry in [ADMISSIONS.md](../ADMISSIONS.md) and add it to `[isa]`.
