# Retro 1: what the first proof cost, and which cell tests whether the second is cheaper

2026-12-11. `mayaz:bias/aarch64` is `proved (draft law)`. One proved cell is a demo. It becomes a way of working only if
the second costs much less, so the next cell is chosen to measure that, and the prediction below is meant to be checked.

## What it cost

Times are wall-clock from git: lane created to last commit, except where noted. **Tokens: unknown** (nothing recorded them).

| work | time | once, or per cell |
|---|---:|---|
| subset charter, toolchain, gate | 6 + 14 + 6 min | once |
| AArch64 model, decoder, loader (633 lines, 34 encodings) | 43 min | once, plus each new encoding |
| hardware diff test (3.58 M cases on one M4) | 43 min, in two sittings | once, plus each new encoding |
| law draft and NumPy cross-check | 7 min | per cell |
| bounded run (513 M cases) | 15 min | per cell |
| footprint proof | at least 41 min (first commit to last; its start is unknown) | per cell |
| functional proof | 55 min | per cell |

That is about 3.8 hours, of which about 2 are per-cell. A usage-limit pause of 33 hours is left out. The ratification work
(procedure, tool, red team, first cross-check) is separate, and the law is still `draft`.

**Size.** Cell: 79 instructions. Law: 263 lines. Proof: 1,152 lines, 57 theorems, 13 straight-line blocks. Library lemmas:
1,487 lines, 197 theorems. **Check:** 5 s with the footprint only, now 11 to 15 s on cake and 22 to 46 s on tosh, depending
on load. Since today an unchanged proof is reused in 0.3 s.

## What the proof bought over the tests

Less than the label suggests.

- **It found no bug in `bias.s`.** Tests had already passed, and the cell was right.
- **Both mutants the task required were already caught by sampling** (window 63, `cmge` → `cmgt`), as was a third. Only a
  fourth slipped past `rand` and the 513 M bounded cases, and it was built to: it is wrong only where `pos ≥ 256`, which
  neither draws. One more `\ev` line with large `pos` would catch it too. The three footprint mutants were never run
  against the tests, so we don't know.
- **What tests cannot give:** every `L`, `Lq`, `ld`, address and `pos < 2^30`, and every byte read. (The bounded run sees a
  stray read only if it changes the output.)
- **Facts nobody had written down:** the return address must lie outside the cell; a row pointer may wrap to 0 after the last
  row; signed loop compares are right only because of `pre`; four no-alias conjuncts are not needed by this cell.

## Admissions, checked

Ten entries: 34 encodings (A-0001) and nine tactics (A-0002 to A-0010). The functional proof needed none.

- **Pain is mostly honest, not always measured.** `simp` (9,672 rewrites) and `have` (539 components) were counted. `omega`'s
  "1,900 lines" scales up one goal. "About 300 lines" for `split`, `first` and `repeat` scales up two cases.
  `and_intros` admits it has no number, which the SOP asks for.
- **Fear was honest.** `omega` did pull in `Classical.choice`, as feared, and the audit caught it. A bare `simp` still passes
  the gate ([open task](../../.tasks/task-lawdd-gate-tactic-args.md)).

## The trusted base today

1. Lean 4.34.0's kernel and `Init`.
2. The model: `State`, `Decode` and `Sem`, tested on one M4 only.
3. The words: `a64cell.py`, and the listing gate that ties each platform's build to the committed listing.
4. The checker: `subset_gate.py`, `prove.py`, and the lexical rule in `labels.py` that decides what a proof earns.
5. The law text. It is **`draft`**: no other model family has reviewed it or the ABI checklist.
6. Callers meeting `pre`, and [four ABI rules the law leaves out](../../.tasks/task-lawdd-aarch64-abi-gaps.md), one of which
   matters (writes below SP).

The proof, the lemmas and the tactics are not trusted.

**A hole closed today.** The proof's ledger record covered the law, words and proof, but not the model. I edited `Sem.lean`
and `ilk status` still said `proved`. Records now cover all the files a verdict depends on
([evidence](../../.tasks/task-lawdd-ledger.md)).

## What surprised us

- The diff test's only two mismatches were harness bugs, not model bugs. The first mutant-evidence script tested the C port
  instead of the cell. The scaffolding failed more often than the model did.
- Ratification is the slow part: the law waits on access to another model family, not on Lean.
- Law vocabulary (`within`, `disjoint`, `inCells`, `returns`) lives in Mayaz's law file. Another package must restate it.

## The next cell, by measured reuse

Counts are from [count.py](lawdd-retro-1/count.py). The three drafts are assembled from
[drafts.s](lawdd-retro-1/drafts.s); each matched its `\law` on 3,000 random rounds on gold ([run.py](lawdd-retro-1/run.py)).

| cell | instructions | encodings to admit | law | loops, against `bias` | library that applies |
|---|---:|---:|---|---|---|
| **`dllm:gather`** (new) | 24 | **0** | exact | rows, with a copy loop then a pad loop inside | Run, Bits, Sym, Frame, Mem; not the lanes |
| `dllm:mask` (new) | 36 | **0** | exact | rows; a vector loop, then a scalar tail | all, with the −∞ mask lemmas |
| `dllm:maskcols` (new) | 21 | **0** | exact, but a filtered list | two in a row; the store index depends on data | as gather, plus new counting lemmas |
| `hello` | 5 | 3 | exact | none | Run, Sym; too small to show anything |
| `colscale` | 20 | 4 | rounds once | two nested, as `bias` | all but the mask lemmas; no float theory |
| `rope` | 35 | 7 | rounds | three nested | as colscale |
| `expneg`, `ln` | 42, 106 | 12, 15 | rounds | one; several | little |
| `geglu`, `gelu`, `softmax` | 89, 75, 153 | 20, 21, 23 | rounds | one to several | little |

Every float cell needs float arithmetic in the trusted model first. That would measure the model's cost, not the second proof's.

**Recommendation: `dllm:gather/aarch64`, written directly as a listing.** `y[r, t] = x[r, cols[t]]`, then zeros up to `ldy`. It
adds nothing to the trusted base, so whatever it costs is the cost of proving. It is a real cell in a real package, and
NEON has no gather instruction, so scalar code should lose nothing to C99 (to be measured). It is also not a copy of `bias`:
the load address comes from memory, which no lemma has met yet.

*Measured later that day: scalar code does lose to C99, by up to 4 times where a row has padding. The cell is held out of builds
([evidence](../../.tasks/task-lawdd-gather-cell.md)).*

**Runner-up: `dllm:mask`.** It reuses more, but it is nearly `bias` again, so success would say less. Do it next if `gather`
lands in between.

### Prediction, to check in [retro 2](../../.tasks/task-lawdd-retro-2.md)

| | `bias` | `gather`, predicted | does not scale if |
|---|---:|---:|---:|
| proof lines | 1,152 | **500** (400 to 650) | > 800 |
| proof lines per block | 89 (13 blocks) | **50** (10 blocks) | > 80 |
| new library lemmas | 197 | **5** (0 to 10) | > 20 |
| admissions (encodings, tactics) | 34, 9 | **0, 0** | any |
| proof time | at least 96 min | **45 min** | > 90 min |
| whole cell: listing, law, bounded run, proof | about 120 min | **75 min** | > 120 min |
| check on an idle cake | 10 s | **5 s** | > 10 s |

These are my estimates, and the basis is thin: the line count assumes each block costs what `bias`'s simpler ones did. They
assume the ABI lane has moved the reusable parts into the library; without that, add about 100 lines. Lines per
*instruction* will look worse than `bias`'s (21 against 15), because cost follows blocks, not instructions.

### What would show the approach doesn't scale

- **`gather` crosses a limit in the last column.** Then the library isn't compounding. Stop proving cells, and spend the time on
  wider `\ev` domains and bounded runs, which caught every mutant not built to evade them.
- **`gather` is cheap but `colscale` is not.** Seven of the nine committed AArch64 listings round. If one float multiply
  needs a large trusted definition or its own theory, the method covers only integer and data-moving cells. That is still
  useful, but it should be said plainly.
- **Small edits cost a new proof.** If changing a few instructions takes more than about a third of the first proof's time,
  proofs will lag the cells. Retro 2 measures this with one small edit.
- **Laws stay `draft`.** A proof is worth no more than its law. If none can be ratified, proving more cells adds little.
