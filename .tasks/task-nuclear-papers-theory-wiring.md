---
id: task-nuclear-papers-theory-wiring
level: low
status: pending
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
