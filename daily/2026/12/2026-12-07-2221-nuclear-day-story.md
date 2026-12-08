Source: [[nuclear/decision-records/calculator-planning-gates|calculator-planning-gates]]

# The nuclear lab, 7 December 2026: "Undeniable, or nothing"

**Who's who.** Binyamin has a theory: space is a kind of medium, and nuclei are knots of
structure inside it. If he's right, the theory should predict atomic nuclei from almost nothing.
Tom's team, a swarm of AI workers on three computers, tries to *break* those predictions fairly:
freeze each one before looking at the answer, then score it. Anything that survives counts.

---

### 1. The morning mail

Binyamin answered our questions overnight and shipped new code. We pulled it in and ran it. It
reproduced his numbers exactly. It also gave us our first surprise: some of the best-looking
matches leaned on details that weren't settled yet. Grids were too coarse. A "box" was too small.
Sizes were typed in by hand.
→ [What he answered](../../../nuclear/theory/upstream-replies-2026-12-07.md) ·
[The audit](../../../nuclear/theory/results/m05-final-audit.md)

### 2. He fixed it himself

We reported that his nuclei collapsed when left free to choose their own size. By lunch he had
found the cause and fixed it. That's how this is supposed to work.
→ [His reply on #112](https://github.com/lilalittle/asymmetric-tensor/issues/112)

### 3. The one clean win

Frozen test: does the theory get the *shape* of the lightest nuclei (³H and ³He) right? The
first try failed by about 25%. With his improved wavefunctions, it **passed**. The honest
footnote: most of the gain was getting the *size* right, not the shape.
→ [The pass](../../../nuclear/theory/results/trinucleon-ff-locv.md)

### 4. Four failures, one culprit

Helium-4's shape, the magnetism of ³H/³He, carbon-14's famously slow decay… each test failed in
its own way. Then it clicked: they all fail for the same reason. The theory's *energies* know about
the short-range tug between nucleons, but the *wavefunctions* we can pull out of the code don't
carry it. One missing ingredient explains four misses.
→ [The cluster](../../../nuclear/decision-records/calculator-planning-gates.md#outcomes-so-far)

### 5. The too-good-to-be-true moment

We built a patch from his own ingredients, with nothing fitted. It moved helium-4's shape
**exactly** into the measured window, and the room got excited. Then we checked it on nuclei the
patch had never seen (lithium-6, carbon-12). It failed there. The lesson of the day: a fix that
only works where you designed it is a mirage.
→ [The mirage](../../../nuclear/theory/results/corr-variants-precision.md)

### 6. The big swing

The bold one: predict eight heavy nuclei, calcium-48 to lead-208, that the code had never touched.
We froze the method, ran 288 calculations, then compared. It **missed**: the nuclei came out too
small and too tightly bound. But one variant got much closer, which points straight at a single
ingredient to ask Binyamin about.
→ [The forecast](../../../nuclear/theory/results/anchor-forecast.md)

### 7. The shape-shifter

We let the computer find each nucleus's own best shape instead of hand-picking it. The pattern
was the clearest signal of the day: the bigger the nucleus, the more it overbinds. That looks
like one missing physical effect (saturation), not random noise.
→ [Shape search](../../../nuclear/theory/results/alpha-shape-gen-v2-replay.md)

### 8. Meanwhile, in the engine room

His Python took 40 minutes for one run; our compiled version takes about 30 seconds, giving the
same numbers to 12 decimal places. We also built a paper for **every one of 3,558 known
nuclides**, a ledger for future predictions, and a pipeline that sends the weird cases to
Binyamin as tidy GitHub issues.
→ [Speed-up](../../../nuclear/theory/results/m04-fast-kernel.md) ·
[Papers](../../../nuclear/papers/README.md) ·
[Edge cases](../../../nuclear/edge-cases/README.md) ·
[Forecast ledger](../../../nuclear/forecasts/README.md)

---

**Scoreboard:** 1 clean pass, about 10 honest fails, 3 principled stops, and 0 results we had to
take back. More importantly, every miss now has a name and a next question.

**Tomorrow's cliffhanger:** two questions are with Binyamin, about how the short-range tug and the
pair "stress" are meant to work. If his answers fix the four-failures cluster, the next frozen
test is the one that could make it undeniable.
