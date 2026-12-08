---
id: task-nuclear-papers-theory-wiring-2
level: low
status: done
blocked_by: ["task-nuclear-calc-anchor-slater-prereg"]
---

# Papers wiring, round 2: heavy-anchor predictions and the remaining results

Follow-up to `task-nuclear-papers-theory-wiring` (`e274030`, which describes the method). Once
the heavy-anchor forecast's predictions and its non-lockbox scores are committed, add:

- the predictions, tagged pending or with their verdict, with sealed rows kept sealed
- M04 `03af72a` Hoyle and ¹³C (final-M05 audit, M04 section)
- the A=7 γ replay
- α-gas and α-gas-3b
- block-bond v1/v2 and the cluster rotor, tagged with their failed verdicts

Same rules: committed artefacts only, tags plus provenance, and ¹¹C still regenerates.

Done when regenerated and committed, with fill counts.

## Evidence

**Blocker treated as met.** `task-nuclear-calc-anchor-slater-prereg` is satisfied in substance for this task: the
predictions (`659d9b2`) and the lap-end score (`c77891b`) are committed
([anchor-forecast.md](../nuclear/theory/results/anchor-forecast.md)). `blocked_by` is left as it was.

Commit `db0e993`. Code: [theory_wiring.py](../nuclear/papers/theory_wiring.py),
[make_paper.py](../nuclear/papers/make_paper.py). Counts: [theory-fill.md](../nuclear/papers/theory-fill.md). Cell rules:
[papers README](../nuclear/papers/README.md#theory-and-comparator-cells).

Run on gold (light, no remote lane): `python3 -I nuclear/papers/make_paper.py --all`, 16.3 s wall, 1,918 MiB peak RSS,
3,558 papers, 98.4 MB.

**Fill counts** (one tagged value printed in one place):

| Tag | Papers before → after | Values before → after |
|---|---|---|
| computed | 671 → 3,556 | 864 → 15,493 |
| computed-then-tuned | 5 → 3,555 | 10 → 7,120 |
| conventional | 3,556 → 3,556 | 79,591 → 79,675 |

| Added | Values |
|---|---|
| Heavy-anchor forecast, 6 readings × (12 nuclei × 3 quantities + 6 contrasts) | 252 |
| Its controls: UNEDF0, SLy4, two liquid drops | 76 |
| M04 `03af72a`: Hoyle, ¹²C, ¹³C, ¹⁴C S_2n | 9 |
| A = 7 γ replay: GCM, closed form, comparators (CK, GFMC) | 13, 7, 3 |
| α-gas (lowest, preregistered rule), Yamada–Schuck | 7, 4, 5 |
| α-gas-3b (variants b–d, e) | 12, 9 |
| block-bond v1/v2: BB-0, BB-fit, BB2-0, BB2-fit, two radii (3,555 each) | 21,330 |
| cluster rotor | 96 |

Most of the growth is block-bond, a failed model. Coverage by tag therefore says nothing about support.

**Checks** (on the regenerated output, against the previous `HEAD`):

- `make_paper.py 6 5` is identical to the new `nuc-6-5.md` and `c11.md`. ¹¹C gains the block-bond rows, the `SEALED`
  wording of the §8 note, and renumbered source keys.
- `spot_check.py`: 0 failures, [spot-check.md](../nuclear/papers/spot-check.md) unchanged.
- 712 lockbox papers: no numeric or agree/differ residual in §8 or §8.1 that was not there before.
- 60 heavy-anchor binding and radius residuals in the papers (6 readings × 5 open anchors × 2) match the score receipt.
- All 3,558 papers: nothing changed outside the header note, §1, the theory cells of §6, and §8. Column counts are
  constant, every cell's tag matches its `[S#]` row, and every results link resolves.
- `tools/markdown-links --check` is clean.

**Choices made here, for review:**

- Sealed now means the gap-loop lockbox only (726 IDs, digest `60332998bfeaf87b`; not opened by this task). Round 1
  also sealed the other heavy-anchor nuclei while the forecast was pending. Their residuals, including §8.1, show again.
- The old cell text `withheld (sealed card)` is now `SEALED`.
- Everything added here is `SEALED` on lockbox cards, even where a results file prints the residual (⁷Be in the A = 7
  replay, block-bond's CSV). Round-1 published residuals on lockbox cards stay as they were.
- The block-bond fits are tagged `computed-then-tuned`. That includes BB2-fit, whose measured cards carry
  out-of-fold values and whose data file labels them `derived`.
- The α-gas candidate energies, Yamada–Schuck values, the A = 7 comparators and a few verdict strings are transcribed
  in `theory_wiring.py` from the results files, because no data file holds them.
- α-gas-3b cells are the results table's text. Their Δ reads "see verdict": several are not states.

**Not wired:** the M04 two-revision, alpha projector, alpha shape generator, anchor-Slater replay/scale and other
results the task does not name. Gap-loop lap 2 was in progress and was not read.
