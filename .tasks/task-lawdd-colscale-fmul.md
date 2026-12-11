---
id: task-lawdd-colscale-fmul
level: low
status: done
blocked_by: []
---

# Put FMUL, FPCR and the four-register loads and stores in the Lean model, and test them on hardware

Four encodings, by Arm's id: `FMUL_asimdsame_only` (`.4S`), `LD1_asisdlse_R4_4v`, `LD1_asisdlsep_I4_i4` and `ST1_asisdlsep_I4_i4`
(`.4S`). Follow "Adding an instruction" in [the model's README](../ilk/lean/IlkLean/A64/README.md). Admit nothing else.

- **The product** is integer arithmetic in core Lean. [fmul.py](../proto/notes/lawdd-retro-2/fmul.py) is a 20-line draft that matched gold
  on a million pairs. It is scratch work: write the Lean version from Arm's `FPMul` pseudocode, and cite it. Keep the rounding step
  separate, because add, subtract and fused multiply-add will use it too.
- **FPCR** becomes part of `State`, since it now changes results. FMUL is defined only when the bits that matter are 0 (AH, FIZ, NEP,
  RMode, FZ, DN, and the trap enables); otherwise it is a fault. No admitted instruction writes FPCR: prove that, as `exec_x` does
  for registers. FPSR stays out, by name.
- **The hardware test** needs: every pair from an edge pool (zeros, subnormals, both sides of the normal border, ones and their
  neighbours, the largest finite, infinities, quiet and signalling NaNs, both signs); products aimed at ties, the subnormal border and the
  overflow border; at least 10 million lane products; FPCR set to 0 before each case and compared after. Then the same cases under
  round-to-zero, flush-to-zero and default-NaN, each of which must **fail**.
- **Teeth:** plant at least six bugs and show each is caught. Include ties rounded up, results below the normal range flushed, double
  rounding, NaN operands swapped, and infinity times zero.
- Compare the Lean product with NumPy on tosh too (a different vendor's chip). Payloads of NaNs may differ there.

A change to `State` voids both proofs. Re-prove `bias` and `gather` with `--fresh` and say what had to change.

Record start and end times, and generated tokens: `opencode api GET /api/session/$OPENCODE_SESSION_ID`, `output` plus `reasoning`,
at the start and at the end. Predicted: 70 trusted lines, 40 minutes. **Stop and report** at 200 trusted lines, 90 minutes, or any mismatch
you can't explain.

Done when the diff test passes on cake for all 38 encodings, the admission is in [ADMISSIONS.md](../ilk/lean/ADMISSIONS.md), and both proofs
check again on cake and tosh.

## Evidence (2026-12-11)

Lane `lane/colscale-fmul`, Claude Fable 5.2. Started 07:16:37 UTC. Both proofs re-checked on both hosts at 07:58:51,
**42 minutes** (predicted 40, stop at 90); with this text and one more re-proof (below), finished 08:02:24, 46 minutes.
Generated tokens (output plus reasoning): 403 at the start, 125,236 at 42 minutes, 134,704 at the end: **about 135 k**. Native runs on cake (Apple M4, macOS 27.0.1), Lean and NumPy on tosh
(i7-7700K) and cake. Nothing heavy ran on gold: `as` and `objdump` on five words, and stdlib tests.

**Status: done.** All three done-criteria are met. Admission [A-0011](../ilk/lean/ADMISSIONS.md). No mismatch between
model and hardware was seen at any point, so there was nothing to explain. The model's files have not changed
since the first hardware run.

**Against the prediction** ([retro 2](../proto/notes/lawdd-retro-2.md)):

| | predicted | stop at | result |
|---|---:|---:|---:|
| encodings admitted | 4 | > 4 | **4** |
| tactics, axioms, imports | 0 | any | **0** |
| trusted lines added | 70 (50 to 120) | > 200 | **158**, of which 73 are code, 76 quote Arm's pseudocode or explain, 9 are blank |
| model faults found by the hardware test | 0 (0 to 2) | any unexplained | **0** |
| admission time | 40 min | > 90 min | **42 min** (46 with the write-up) |

The prediction did not say whether comments count. Counted as code the result is on it; counted as lines added it is
over the range and under the limit. By file, code lines: `Float.lean` 35 (new), `Sem.lean` 19, `Decode.lean` 13,
`State.lean` 6.

**What was added to the trusted base.** `State.fpcr` and `Fault.fpcr`; `load4` and `store4` in `State.lean`
(`store4` moved there from `Sym.lean`, a lemma file, because `Sem.lean` now uses it); the new
[Float.lean](../ilk/lean/IlkLean/A64/Float.lean) (`fpMul32`, `fpRound32` and six helpers, each beside the lines of
Arm's `FPMul`, `FPUnpackBase`, `FPProcessNaNs`, `FPProcessNaN` and `FPRoundBase` it stands for, read from release
2026-09 on tosh); four decoder entries and four `exec` cases. `exec_fpcr` and `run_fpcr` in `Frame.lean` prove that
no admitted instruction writes FPCR.

**Hardware results (cake).**

- `difftest/run.sh`, job `d20261211-023355-6fa939`: **38 encodings, 3,985,898 cases, 0 mismatches**, PASS, 18 minutes
  beside other jobs. FPCR is compared, and was random in RMode, FZ and DN for half the cases of the other 37.
  FMUL: 3,042 edge cases (every ordered pair of the 78-value pool, twice) and 100,000 random, four lanes each.
- `difftest/fmul.sh`: **12,000,000 lane products, 0 differ**; FPCR 0 before and after each of 3,000,000 groups of
  four; 887,852 ties, 1,063,355 subnormal results, 741,107 infinities, 1,052,944 NaNs. The first time it ran it
  showed 0 (the run before that did not build: a syntax error in the comparator).
- The same cases under round-toward-zero, flush-to-zero, default-NaN: **FAIL** with 3,164,530, 1,792,996 and
  979,059 products differing.
- tosh, `fmul.sh --numpy`: 12,000,004 lane products, 0 differ, any NaN accepted for a NaN.
- The table equals Arm's XML for all 38 (`a64_encodings.py`, on tosh); `test/run.sh`, `leancheck.py --lean`,
  `test_ilk.py` and `test_mclist.py` pass.

**Planted bugs: 21 of 21 caught** (`difftest/fmul_mutants.py`, cake, 9 min 39 s). Mismatches of 12,000,000 products:
ties up 418,280 · ties down 463,336 · truncation 2,561,461 · subnormal results flushed 1,063,355 · double rounding
12,032 · NaN operands swapped 22,210 · quiet before signalling 11,361 · signalling NaN not quieted 236,550 ·
infinity times zero 2,005 · default NaN's sign 2,005 · late overflow 70,763 · lost carry 8,483 · lost promotion to
normal 11,896 · subnormal operand's scale 918,590 · sign 5,475,453. Per-instruction runs: FPCR ignored 1,805 of
5,042 cases · FMUL operands swapped 78 of 5,042 · LD1 ×4 third register 3,450 of 3,544 · LD1 ×4 post-index 16
3,453 · ST1 ×4 second register twice 3,431 · ST1 ×4 no wrap 1,026.

**The cost to the two proofs of growing `State`: nothing.** Neither
[bias.ilk.lean](../proto/mayaz.ilk/impl/aarch64/bias.ilk.lean) nor
[gather.ilk.lean](../proto/dllm.ilk/impl/aarch64/gather.ilk.lean) changed by a character, nor did either law. The
stale records showed as not proved until rerun (`test_labels` failed on it, as it should). They were rerun with
`--fresh` three times, each `lean-ok` on the first try: on the first buildable tree (tosh only), on `61f4e91`, and
on `8f3ba00` after a one-sentence correction to A-0011 voided them again (`ADMISSIONS.md` is one of a proof's
inputs). The last, which is the committed ledger:

| on `8f3ba00` | tosh | cake |
|---|---:|---:|
| library build | 16.13 s | 7.55 s |
| `bias/aarch64` | lean-ok, 37.49 s | lean-ok, 12.16 s |
| `gather/aarch64` | lean-ok, 9.45 s | lean-ok, 2.81 s |

Both earn `proved (draft law)`, as before. In the library no existing lemma's
statement changed. One existing proof did, `exec_v`, and because of the four-register loads, not FPCR: its script
closes one destination register per instruction, and those loads have four, so they got two hand cases. Three
test fixtures that build a `State` literal needed `fpcr := 0`, and `showFault` one more case.

**Where this differs from the task text, and why.**

- **FPCR must be 0 as a whole**, not only the named bits. A mask would claim that AHP and FZ16 don't matter, and
  nothing here tests that. Narrower is the model's rule; widen it when a caller needs to.
- **The 10 million products are in a bulk test**, not in `run.sh`. A `run.sh` record is 2 KiB of state, and one
  encoding sits in one shard. `run.sh` carries 412,168 FMUL lane products with the full state compared; `fmul.sh`
  carries 12,000,000 with operands, result and FPCR. FPCR is written and read once per group of four lanes.
- **The three modes fail in the bulk test**, by value. In `run.sh` an honest record under another FPCR makes the
  model fault, which is a mismatch on every case and shows nothing about values; the planted bug `fmul-fpcr-ignored`
  is the per-instruction version.
- **`ilk prove` on cake** is `ilk-python ilk/ilk.py prove` (the flake's `ilk` cannot build in the Nix store: a known
  task).
- **Also touched:** the listing table [a64.toml](../ilk/mc/a64.toml) got `lean` keys for the four, with a guard form
  for the two entries Lean now splits (`o=7 => ld1Post4s: n t | o=2 => ld1FourPost4s: n t`), and `leancheck.py`
  reads it. `A64Diff.lean` now imports `Sem.lean` alone, so a planted bug in `Sem.lean` reaches the test without
  the lemma files having to build.

**Not done, and what the evidence does not show.**

- **No other model family has read `Float.lean`.** One family wrote the definitions, the generator, the comparator
  and the planted bugs. The hardware is the only outside check. A review against `shared_pseudocode.xml` is 35 lines
  of code with the source quoted beside each.
- **`fpRound32` has only been run on products** (`mant < 2^48`, `exp` from -298 to 208). Add, subtract and fused
  multiply-add each need their own run before they rest on it.
- 12,000,000 pairs of 2^64, on one M4. NaN bits were compared there only.
- FPSR is not modelled. Gold was not run; nothing here needed it.
- The full `run.sh` now takes 18 minutes when cake is shared: the four-register ST1 alone is about 9, because the
  model's memory after it is 64 nested byte writes and the comparator reads 384 bytes through them.
