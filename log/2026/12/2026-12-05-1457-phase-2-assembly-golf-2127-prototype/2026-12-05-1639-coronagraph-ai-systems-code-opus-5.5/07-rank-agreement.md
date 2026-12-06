Source: [[log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5|coronagraph: AI systems code]]

# Two-rater agreement and aggregate (assembly-golf-2127)

Controller arithmetic over `.rank-a.json` and `.rank-b.json` by `.agree.py`. No score was changed. Alternatives were matched by label, because rater B's order was reversed by round with the stacks in the middle. The aggregate is total pairwise wins across both raters, with ties broken by summed strong-tier strokes.

```
Spearman rho over 27 alternatives: 0.58 · axis scores identical 72%, within 1 stroke 98%
mean |A-B| per axis: R1 0.5 R2 0.1 R3 0.3 J1 0.3 J2 0.4 J3 0.3 M1 0.1 M2 0.0 M3 0.6 B1 0.4 B2 0.1 B3 0.4
```

| Agg | Alternative | Wins A+B | Rank A | Rank B | Strong strokes A/B | Total A/B |
|---|---|---|---|---|---|---|
| 1 | empty-cell: Δ-ISA Phylogeny | 26 + 25 | 1 | 2 | 17/15 | 25/23 |
| 2 | rorys-six: Lemma Bounty Board | 25 + 26 | 2 | 1 | 18/14 | 26/21 |
| 3 | empty-cell: Honest Forecast Breeding | 23 + 22 | 4 | 4 | 19/17 | 27/25 |
| 4 | rorys-six: Proof Golf | 19 + 24 | 7 | 3 | 20/17 | 28/24 |
| 5 | stack 1-A: Memory skeleton first; the arithmetic is poured in  | 23 + 15 | 3 | 12 | 19/20 | 27/28 |
| 6 | zoom: Cross-Family Phrasebook | 15 + 21 | 10 | 6 | 19/19 | 29/26 |
| 7 | wrong-medium: Juggling the Loads | 19 + 14 | 6 | 13 | 20/15 | 28/23 |
| 8 | empty-cell: Fog Breeding | 11 + 22 | 15 | 5 | 21/18 | 30/25 |
| 9 | distant-organ: Foulbrood Order | 15 + 16 | 9 | 8 | 19/18 | 29/27 |
| 10 | stack 2-L: Only the number travels. The author receives perfor | 14 + 16 | 13 | 9 | 20/19 | 29/27 |
| 11 | stack 1-K: Per-instruction ownership decides what survives (on | 14 + 13 | 12 | 14 | 20/20 | 29/29 |
| 12 | fish-water-flip: Format Descriptors, Not Kernels | 16 + 11 | 8 | 16 | 21/22 | 28/30 |
| 13 | empty-cell: Fog-Bounded Approximation | 8 + 16 | 19 | 10 | 22/19 | 31/27 |
| 14 | fish-water-flip: Tag-Bit Superblocks (the branch predictor is  | 19 + 4 | 5 | 21 | 18/22 | 29/33 |
| 15 | role-reversal: Found Decoder | 6 + 16 | 21 | 7 | 21/18 | 33/27 |
| 16 | role-reversal: Bulls and Cows Against the Champion | 15 + 4 | 11 | 20 | 19/22 | 29/33 |
| 17 | empty-cell: Stopwatch Autocomplete | 8 + 10 | 18 | 17 | 21/22 | 31/32 |
| 18 | rorys-six: Eval Bar | 11 + 5 | 14 | 19 | 20/19 | 30/30 |
| 19 | empty-cell: Wanted Poster Profile | 0 + 16 | 27 | 11 | 22/20 | 31/27 |
| 20 | zoom: Last Rites Bench | 9 + 6 | 17 | 18 | 20/21 | 31/33 |
| 21 | stack 1-B: A living, per-machine or per-context kernel culture | 3 + 12 | 23 | 15 | 23/20 | 34/31 |
| 22 | rorys-six: Grammar Fitted to the Drafter | 11 + 4 | 16 | 22 | 21/23 | 30/33 |
| 23 | wide-field: Same-Ears Succession | 7 + 1 | 20 | 24 | 22/24 | 32/37 |
| 24 | rorys-six: Glance Reward | 3 + 4 | 24 | 23 | 23/23 | 34/33 |
| 25 | control: Agentic kernel benchmark loop | 5 + 1 | 22 | 26 | 23/25 | 33/37 |
| 26 | wide-field: Hours-on-the-Line Assembly | 2 + 1 | 25 | 25 | 24/25 | 36/37 |

Head-to-head among the aggregate top five (rater A's verdict, then rater B's):

```
  empty-cell: Δ-ISA Phylogen vs rorys-six: Lemma Bounty Bo: A→ empty-cell: Δ-ISA Phyl (slight) · B→ rorys-six: Lemma Bount (slight)
  empty-cell: Δ-ISA Phylogen vs empty-cell: Honest Forecas: A→ empty-cell: Δ-ISA Phyl (strong tier) · B→ empty-cell: Δ-ISA Phyl (strong tier)
  empty-cell: Δ-ISA Phylogen vs rorys-six: Proof Golf     : A→ empty-cell: Δ-ISA Phyl (strong tier) · B→ empty-cell: Δ-ISA Phyl (strong tier)
  empty-cell: Δ-ISA Phylogen vs stack 1-A: Memory skeleton: A→ empty-cell: Δ-ISA Phyl (strong tier) · B→ empty-cell: Δ-ISA Phyl (strong tier)
  rorys-six: Lemma Bounty Bo vs empty-cell: Honest Forecas: A→ rorys-six: Lemma Bount (slight) · B→ rorys-six: Lemma Bount (strong tier)
  rorys-six: Lemma Bounty Bo vs rorys-six: Proof Golf     : A→ rorys-six: Lemma Bount (dominant) · B→ rorys-six: Lemma Bount (strong tier)
  rorys-six: Lemma Bounty Bo vs stack 1-A: Memory skeleton: A→ rorys-six: Lemma Bount (slight) · B→ rorys-six: Lemma Bount (strong tier)
  empty-cell: Honest Forecas vs rorys-six: Proof Golf     : A→ empty-cell: Honest For (slight) · B→ rorys-six: Proof Golf (slight)
  empty-cell: Honest Forecas vs stack 1-A: Memory skeleton: A→ — (parallel) · B→ empty-cell: Honest For (strong tier)
  rorys-six: Proof Golf      vs stack 1-A: Memory skeleton: A→ stack 1-A: Memory skel (slight) · B→ rorys-six: Proof Golf (strong tier)
```
