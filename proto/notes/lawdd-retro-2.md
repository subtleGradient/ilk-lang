# Retro 2: the second proof was cheaper. Is it worth a third?

2026-12-11. `dllm:gather/aarch64` is `proved (draft law)`. No limit set in [retro 1](lawdd-retro-1.md) was crossed. **Decision: prove one
more cell, `colscale`, under a stop rule written below.** The proofs have become cheap. They have not yet shown that they are worth having.

## Prediction against result

| | `bias` | `gather`, predicted in retro 1 | does not scale if | result |
|---|---:|---:|---:|---:|
| proof lines | 1,152 | 500 (400 to 650) | > 800 | **688**, over the range |
| proof lines per block | 89 | 50 | > 80 | **69**, over |
| new library lemmas | 197 | 5 (0 to 10) | > 20 | **9** |
| admissions (encodings, tactics) | 34, 9 | 0, 0 | any | **0, 0** |
| proof time | at least 96 min | 45 min | > 90 min | **15 min** to `lean-ok`, 29 with checks and text |
| whole cell | about 120 min | 75 min | > 120 min | **52 min** |
| check on an idle cake | 10 s | 5 s | > 10 s | **2.7 s** |
| *generated tokens, law + tests + proof (not predicted)* | *722 k* | | | *237 k* |

I was too optimistic about size and too pessimistic about time. Lines per instruction got worse, 29 against 15.

**Tokens were recorded after all**, by OpenCode, per session. These are output plus reasoning. `bias`'s 722 k also paid for the
library and the ABI clauses, because one session did all three, so "three times cheaper" flatters the second cell.

## What an edit costs

I hadn't worked on this proof. I made the row pointers advance by one row each time round, in place of two multiplies: 24 words became 22.

| | time since the edit began |
|---|---:|
| listing edited, proof repaired (112 lines added, 115 removed, of 688) | 1 min 1 s |
| `lean-ok` on cake, on the first run | **1 min 36 s** |
| check, cage, 7.8 M bounded cases, speed and all 4 mutants redone | **3 min 8 s** |

That is about a tenth of the first proof's 15 minutes. Retro 1's limit was a third.

**The edit is not kept.** Old and new ran at the same speed, to within 0.5% at the median on every shape
([ab.c](lawdd-retro-2/ab.c)), so it bought nothing. The proved cell and its record are as they were; the edit is commit `3ba7ac6`.

**Read this number with care.** I read the whole proof in the minute before the clock started. The edit was named in advance, it is
mechanical, and it left every loop as it was. The edit that would make `gather` worth shipping, copying several columns at a time,
changes the loops. Its repair cost is still unknown.

## What only the proof caught

Twelve mutants so far. All were chosen by us.

| mutant | `\ev` | bounded | the proof |
|---|---|---|---|
| `gather`: `cols-low-12-bits` | slips | slips | **caught**, in the block where it is wrong. Built to slip |
| `bias`: `no-frame` (uses stack below SP) | slips | slips | **caught**, but only after someone reading the ABI added the clause. The first law accepted it. Built to test that clause |
| `bias`: `pos-low-byte` | slips | slips | **weak:** rejected only because the words changed. Nobody repaired the proof to see it fail. Built to slip |
| `gather`: `no-empty-guard`, `t-in-register-t` | slip | caught | caught, where they are wrong |
| `gather`: `pad-one-too-many` | caught | caught | **weak:** the library has no rule for `b.gt`, so it stopped before the wrong store |
| `bias`: two `cmge` → `cmgt` | caught | caught | **weak:** CMGT isn't in the model |
| `bias`: window 63 | caught | caught | caught, where it is wrong |
| `bias`: three footprint mutants | not run | not run | caught, where they are wrong |

**In plain terms: two proofs, no bug found in either cell, and no everyday slip that only the proof caught.** `no-frame` comes closest,
since tests can't see that fault at all. The bounded run caught every plausible slip we ran through it, for at most a few minutes of machine time.

## Against continuing

- **`gather` is a small textbook loop**, and I picked it partly because it would be easy.
- **It is up to 4 times slower than C99 and doesn't ship.** I had guessed it would lose nothing. `bias` does ship.
- **One model family wrote the cells, laws, model, proofs, mutants and both retros.** A shared mistake would look like success. Neither
  law can be ratified until another family reviews, and more proofs don't help with that.
- **The evidence for value is thin**, as the table above shows.

## Why one more, and why `colscale`

- It **ships**, in Mayaz and dllm, and is about 3.6 times faster than C99 on gold.
- It was **written for speed, before any proof existed**, as `bias` was and `gather` wasn't. Easy cells written to be proved prove little.
- It **needs float arithmetic in the model**, which all seven float cells need before anything else.

`dllm:mask` would answer none of these. Stopping now is defensible, but it would leave the float question unanswered to save about 90 minutes.

## The law: exact, not a tolerance

Each output is one multiply, so the law can be: *the new `y[r, c]` is the correctly rounded product of the old `y[r, c]` and `r[c]`*.

- **Simpler.** No error analysis. The proof carries the product as an opaque word and never looks inside it.
- **Stronger where it matters.** `rel 1.2e-7` is a whole unit in the last place. A chip set to round toward zero would pass it.
- **Different at the edges.** `\law` multiplies in float64, so where float32 overflows or goes subnormal it asks for a value that can't
  be stored. The exact law is right there, and `\law` is not.
- **NaN:** the result must be a NaN. Its payload is left open, because C99 may swap the operands.

This works only because one operation makes one output. **Success here says nothing about cells that approximate.**

Reading the cell turned up a missing precondition: with `R = 0` or `L = 0` it still writes a row or 16 columns. `\cap` doesn't say so. The
drivers never pass 0.

## What multiplication adds to the trusted base

- **A definition in integers:** multiply the mantissas, round to even, handle subnormals, overflow, zero and NaN. A
  [20-line draft](lawdd-retro-2/fmul.py) in Python matched gold's FMUL on all 1,000,000 pairs, 177,156 of them with subnormal results.
- **FPCR.** The same run in round-to-zero mode differed on 22% of pairs, and in flush-to-zero mode on 26%. For integer cells FPCR was a
  harmless footnote. Here it changes the answer, so it goes into the model's state, and the law says which bits must be 0.
- **Four encodings:** FMUL `.4S`, LD1 of four registers with and without post-index, and ST1 of four with post-index.

**The hardware test must cover:** every pair from a pool of edge values; products aimed at ties, the subnormal border and the overflow
border; quiet and signalling NaNs in both positions; FPCR set to 0 before each case and read after. The same cases with each FPCR mode
switched on must *fail*, which proves the test can see it. Random bits alone would miss most of this. Of 2^64 pairs it samples some
millions, on one M4.

**Who reuses it:** FMUL serves all seven float cells. The rounding step also serves add, subtract and fused multiply-add, so it covers
all the arithmetic in `rope`. `ln`, `softmax`, `gelu` and `geglu` also need division,
`ln` square root, and `expneg` rounding to an integer.

## Prediction for `colscale`, written before any work

| | `gather` | predicted | doesn't scale if |
|---|---:|---:|---:|
| encodings admitted | 0 | **4** | > 4 |
| tactics, axioms, imports | 0 | **0** | any |
| trusted lines added to the model | 0 | **70** (50 to 120) | > 200 |
| model faults found by the hardware test | | **0** (0 to 2) | any left unexplained |
| new library lemmas, beyond one per encoding | 9 | **12** (6 to 20) | > 30 |
| proof lines | 688 | **650** (500 to 800) | > 900 |
| proof lines per block | 69 (10) | **80** (8 blocks) | > 110 |
| admission time (model and hardware test) | | **40 min** | > 90 min |
| proof time, to first `lean-ok` | 15 min | **30 min** | > 90 min |
| whole cell, admission included | 52 min | **90 min** (60 to 130) | > 180 min |
| generated tokens, whole cell | 237 k | **300 k** (200 to 450) | > 700 k |
| check on an idle cake | 2.7 s | **6 s** | > 20 s |
| blind mutants only the proof catches, of 8 | | **0** (0 to 2) | **0: stop** |

**The last row decides.** An agent that has seen neither the tests nor the proof will write eight plausible mistakes. I expect the tests to
catch them all. If they do, that is three cells with nothing to show, and we stop proving cells for assurance.

## What would mean floats aren't worth proving this way

1. **The model can't be trusted cheaply:** over 200 trusted lines, or a mismatch with hardware nobody can explain.
2. **The proof catches nothing new**, as above.
3. **Both go well, and `rope` doesn't.** Its law has a tolerance, so it needs real error bounds. If that takes over 500 lines of float lemmas,
   or an import, floats stop at cells with one operation per output. That is `colscale`, `addbias` and little else.

## Whatever happens, widen the tests

Two of the three `gather` mutants that got past `\ev` would be caught if `ilk check` verified callee-saved registers and tried empty sizes.
[That task](../../.tasks/task-ilk-check-registers-and-empty-sizes.md) covers every CPU cell, proved or not, and is ready now.
