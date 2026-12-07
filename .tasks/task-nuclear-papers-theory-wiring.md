---
id: task-nuclear-papers-theory-wiring
level: low
status: done
blocked_by: []
---

# Wire computed theory and comparator values into the per-nuclide papers

The 3,558 papers in `nuclear/papers/` (`5440f8f`) have empty theory slots. Our tests have already
produced values for many nuclides. Fill them automatically, with provenance tags and residuals
next to the measured values:

- **M05 Stage 4A WKB α half-lives** for 637 emitters
  ([alpha-chartwide](../nuclear/theory/results/alpha-chartwide.md))
- M05 Stage 2/3 cores and levels at `03af72a`, both the printed values and the converged ones
  ([final-M05 audit](../nuclear/theory/results/m05-final-audit.md))
- the A=3 form factors, moments and GT ([trinucleon-ff-locv](../nuclear/theory/results/trinucleon-ff-locv.md),
  [a3-moments](../nuclear/theory/results/a3-moments.md), [gt-matrix](../nuclear/theory/results/gt-matrix.md)),
  plus ⁴He and ¹⁴C GT
- the odd-spins replay and forecast
- conventional comparators from `nuclear/cards/data/comparators/` (Royer and Viola–Seaborg with
  their range flags, Woods–Saxon, liquid drop, β phase space), as a separate column

**Rules:**

- Every value carries its tag (computed / computed-then-tuned / conventional), code, pin and the
  results file it came from. Preregistered-test values are marked with their verdict.
- Never fill a slot from a calculation that wasn't committed in a results file; the generator
  reads committed artefacts only.
- Respect sealed data: nothing may expose sealed heavy-anchor forecast truth joins. Lockbox
  nuclides may show *predictions* but not residuals for sealed panels.

Extend `make_paper.py` (¹¹C must still regenerate correctly), regenerate, and record the slot fill
counts.

Done when the wiring, regenerated papers and fill-count table are committed.

## Evidence

Commit `e274030`. Code: [theory_wiring.py](../nuclear/papers/theory_wiring.py) (new) and
[make_paper.py](../nuclear/papers/make_paper.py). Counts: [theory-fill.md](../nuclear/papers/theory-fill.md).
Rules for the cells: [papers README](../nuclear/papers/README.md#theory-and-comparator-cells).

Run on gold (light): `python3 -I nuclear/papers/make_paper.py --all`, 16.1 s wall, 1,916 MiB peak RSS,
3,558 papers, 92.1 MB.

**Fill counts** (one tagged value printed in one place):

| Tag | Papers with at least one | Values |
|---|---|---|
| computed | 671 | 864 |
| computed-then-tuned | 5 | 10 |
| conventional | 3,556 | 79,591 (61,929 of them are the §8.1 mass models, which the papers already had) |

| Wired | Values |
|---|---|
| M05 Stage 4A α half-lives, chart-wide + its five replays | 637 + 5 |
| Royer, Viola–Seaborg | 642 each |
| liquid drop (Geant4, refit) | 7,110 each |
| β phase space | 1,824 |
| Woods–Saxon (comparator table, odd-spins replay, forecast) | 261, 36, 16 |
| M05 odd-spins replay, forecast | 64, 28 |
| M05 Stage 2A cores, printed and converged | 36 each |

**Checks** (all on the committed output):

- `make_paper.py 6 5 | diff - nuclear/papers/c11.md`: identical.
- `spot_check.py`: 0 failures; [spot-check.md](../nuclear/papers/spot-check.md) unchanged.
- All 3,558 papers against the previous commit: no difference outside the header note, the §1 tournament lines, the
  theory cells of §6, and §8. `data-notes.csv` unchanged.
- Every table has a constant column count, every cell's tag matches its `[S#]` row, and every results link resolves.
- The wired α residuals reproduce the chart-wide rms: 1.222 / 0.748 / 1.409 (all, M05 / Royer / Viola–Seaborg) and
  0.676 / 0.750 / 2.165 (even–even; the published 2.164 differs by rounding of the printed residuals).
- Sealed cards (lockbox ∪ heavy-anchor roster, 720 papers): no §8.1 mass-model difference is shown. The only
  comparator residuals shown are ones already in committed results (105 α cards, a few light and odd-spins cards).

**Choices made here, for review:**

- Residuals on sealed cards are withheld unless a committed results file already reports them. This also removed the
  §8.1 mass-model differences that those papers showed before.
- M05's typed per-transition Σ (Stage 4B) and the 1.12 in the ¹⁷F E2 are tagged `computed-then-tuned`. That is our
  reading; their origin is not stated.
- The heavy-anchor forecast is not wired: at commit time only its preregistration, inputs, LD fit and custody note
  were committed, no predictions. `anchor-forecast.md` (untracked) was not read.
- Only the results named above are wired. Others in `theory/results/` (for example M04 Hoyle and ¹³C, α-gas,
  block-bond, cluster rotor, A = 7 γ) are not.
