# Retro 3: the stop rule applies

2026-12-11. [Retro 2](lawdd-retro-2.md) said: if no blind mutant is caught by the proof alone, stop proving cells for assurance.
**None can be.** All eight were caught by the bounded run before a proof existed, so the rule applies now and `colscale` isn't proved.

| | predicted | actual |
|---|---:|---:|
| encodings admitted | 4 | 4 |
| trusted lines added to the model | 70 (50 to 120) | 73 of code, 158 with the quoted pseudocode |
| model faults found by the hardware test | 0 | 0 in 12,000,000 products; 21 of 21 planted bugs caught |
| admission time | 40 min | 42 min |
| changes needed in the two existing proofs | - | none |
| blind mutants only the proof can catch, of 8 | 0 | **0** |
| law, proof, lemmas, tokens for the proof | - | not run |

`\ev` alone caught 7 of the 8. The eighth (a callee-saved register) is caught by the register check going into `ilk check`.

## What this does and does not show

- **Shown, for three cells:** hard bounded testing catches the mistakes we could think of, at a fraction of the cost.
- **Not shown:** that tests are enough in general. The eight were large mistakes by the model family that also wrote the tests. In `bias`
  and `gather`, three constructed faults got past every test, and only a proof stopped them.
- **Still unanswered:** what a float proof costs. The model is ready if a reason appears.

## Decision

1. **Stop proving cells just to find bugs.** `task-lawdd-colscale-law` and `-proof` are `stale`. `bias` and `gather` keep their proofs.
2. **The default bar for a new cell** is a law, `ilk check` with the register and empty-size checks, a bounded run, and blind mutants.
3. **A new proof needs a named reason that tests can't cover**, written before it starts. Three qualify today:
   - a rule no output can show, such as the stack rule (`no-frame` passed 513 million cases);
   - a size or value range no run can reach, where real callers go there;
   - a cell other proofs will build on.
4. **Laws stay.** Every check here, tested or proved, is a check against a law.

The user may overrule 1: the original aim was every possible state, and only a proof gives that.

## Addendum, 2026-12-11: 48 more blind mutants, on six cells that round

At least three of each eight were small numeric slips. Full table: [task-ilk-bounded-all](../../.tasks/task-ilk-bounded-all.md).

| caught by | of 48 |
|---|---:|
| `ilk check` | 44 |
| the bounded run, at today's tolerance | 45 |
| the bounded run, at the tolerance the cells really need | 48 |

- **Loose tolerances hid more than thin tests did.** In places the cell uses 5% of what it is allowed or less. A proof of the same loose law would have
  accepted the `geglu` mutant too.
- **Two `softmax` mutants got past the frozen domain.** A proof of today's law for up to 50 keys would have stopped them, so this is the first real
  point for proofs. The tighter tolerance also stops them.
- **The tests found a real bug:** `softmax` itself breaks its law from 54 keys, by 11 times at 576. Trying to prove that law would have found it too, since no
  proof exists.

**Later the same day** the tighter tolerances were adopted and `softmax` fixed: plain `ilk check` now catches all 48
([evidence](../../.tasks/task-ilk-softmax-sum.md)).

The decision stands. The bar gains a step: **measure the slack, and set each tolerance from the cell's measured error.** If a third kind of slip appears that
neither tighter tolerances nor wider domains catch, reopen it.
