Source: [[log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1638-coronagraph-dogfood-updates-opus-5.5|2026-12-05-1638-coronagraph-dogfood-updates-opus-5.5]]

# Coronagraph: AI approaches to ludicrously fast systems code

This is the first run of the post-dogfood coronagraph skill. The frame is in [00-frame.md](00-frame.md).

- **Category:** approaches to using AI to produce ludicrously high-performance systems code. That means machine
  code, assembly, or new syntaxes and notations.
- **Unit:** one approach: a repeatable workflow, notation, or toolchain that turns intent into fast code a real
  machine executes.
- **Boundary:** an approach leaves the category when it stops yielding executable code.
- **Size:** Standard, two unsteered rounds.
- **Isolation:** 17 lanes before ranking, each in its own subagent session:
  - 4 surveyors and 1 spectrograph
  - 5 + 3 observers
  - 2 spectroscopists and 2 spot surveyors

  Every lane is one model lineage, so stacks count as "same weights" evidence only. Prior-art checks came from
  memory, because web search returned HTTP 402 in both rounds.
- **Ranker:** assembly-golf-2127, run as two independent raters (A, and B with the order reversed). See
  *Ranking* below.
- **Sky:**
  - 118 surveyed stars in [02-catalog.md](02-catalog.md), with 19 merged "of course" items.
  - 60 stars from two spot surveys between rounds, after round 1's satellites clustered in unsurveyed practices:
    [dependable and approximate computing](02a-spot-survey-1.md) and
    [LLM-inference efficiency research](02a-spot-survey-2.md).
  - 106 round-1 glimpses, masked for round 2 ([02b-seen-r1.md](02b-seen-r1.md)).
  - 284 stars in total in `sky-r2.toml`.
  - The 16 slices grew to 20; S17–S20 are below.
- **Glimpses:** 162: 106 in round 1 and 56 in round 2. **30 candidates** survived: 22 in round 1 (7 of them
  stacked) and 8 in round 2 (1 stacked).
- **Files:**
  - lanes: [lanes/](lanes/)
  - decay logs: [06-decay-r1.md](06-decay-r1.md) and [06-decay-r2.md](06-decay-r2.md), which hold every specimen
    verbatim
  - masks: [04-mask-r1.md](04-mask-r1.md) and [04-mask-r2.md](04-mask-r2.md)
  - darkness: [05-darkness-r1.md](05-darkness-r1.md) and [05-darkness-r2.md](05-darkness-r2.md)
  - spec files: `.r1-spec.json` and `.r2-spec.json`
- **Order of steps:** the handoff recipe says to write this chart before ranking. Here the two rater lanes were
  launched a few minutes before it was written. They read only the decay logs' Stacks and Candidates sections,
  so their inputs are the same either way.

## Observers and test-beds

| Round | Lane (filter) | Aim | Test-bed | Glimpses |
|---|---|---|---|---|
| 1 | Fish-water Flip | flip S13, S5, S6 | Q4_K matvec (Qwen3.5-0.8B) on the M1 | 19 |
| 1 | Empty Cell | S4=T×S7=T, S2=T×S10=T, S1=T×S16=T | Gated DeltaNet on the M1 Air | 24 |
| 1 | Distant Organ | far domains + S12 tails | Q1_0 Bonsai matvec on the M1 | 24 |
| 1 | Wrong Medium | media, including sound, + S6 tails | GGUF loader | 19 |
| 1 | Rory's Six | three stars + S4=T×S9=T | MTP verify loop | 20 |

Distant Organ's status line said 23 glimpses, but its response file holds 24. That's why round 1 totals 106.
| 2 | Role Reversal (+82 embers) | people generate, the machine judges | LZ4/zstd decode loop on the M1 | 19 |
| 2 | Zoom | S11=T×S12=T: real strangers, mixed machines | packet filter or SQLite operator, any fleet | 17 |
| 2 | Wide Field | delete O2 ("a reference defines correct") | audio resampler or image downscaler on the M1 | 20 |

## Candidates (ordered by darkness, not value)

Distances are not comparable across rounds. Round 1 was measured against 118 stars and 16 slices, and round 2
against 284 stars and 18 slices, before S19 and S20 were added. Within a round, stacked candidates head their
tier.

### Stacked candidates

| Stack | Round | Core | Members | Nearest known neighbors |
|---|---|---|---|---|
| A | 1 | **Memory skeleton first, arithmetic poured in afterward.** | Hollow Kernel Derby (empty-cell), Figured-Bass Realization (distant-organ) | performance skeletons; decoupled access/execute |
| B | 1 | **A living per-machine kernel culture, fed on its own traces and handed on with its lineage.** Round 2 re-found it twice as an attractor. | Session-Grown Kernel, Starter Share, Sourdough Model; r2 echo Same-Ears Succession | self-rewriting binaries; ShinkaEvolve-style archives |
| K | 1 | **Per-instruction ownership decides what survives.** Echoed in round 2. | Mason's Marks, Explain-or-Delete; r2 echo Hours-on-the-Line Assembly | bandit budgets across generators; code-age maps |
| L | 2 | **Only the number travels.** The author receives performance testimony, never code, and must re-achieve it. | Rumor of a Faster Neighbor (zoom), Testimony-Only Author (halo member, role-reversal) | cTuning / Collective Knowledge (which shares the code) |

### Single candidates, round 1 (distance against 118 stars)

| Distance | Candidate | Lane | The spectroscopist's reason, shortened |
|---|---|---|---|
| 4.5 | Fog Breeding | empty-cell | ACCEPT-style approximate tuning, gated by cross-engine disagreement re-measured daily |
| 4 | Δ-ISA Phylogeny | empty-cell | AI-invented per-workload micro-ISAs with lineage; closest is IBM TIMI retranslation |
| 3.5 | Fog-Bounded Approximation | empty-cell | approximation licensed by measured cross-engine disagreement, not user tolerance |
| 3 | Wanted Poster Profile | empty-cell | draw the desired profile shape first; keep kernels by shape distance |
| 2.5 | Tag-Bit Superblocks | fish-water-flip | the branch predictor is the specializer for mixed bit-widths |
| 2.5 | Format Descriptors, Not Kernels | fish-water-flip | one shuffle-driven kernel decodes any quant layout from a descriptor |
| 2 | Foulbrood Order | distant-organ | purge every descendant of a bench-gaming ancestor, by lineage |
| 2 | Stopwatch Autocomplete | empty-cell | completions built, timed on the target, ranked by µs as you type |
| 2 | Juggling the Loads | wrong-medium | siteswap validity as a load-latency notation |
| 2 | Lemma Bounty Board | rorys-six | each unproven invariant's price posted in cycles |
| 1 | Honest Forecast Breeding | empty-cell | cull generated kernels on forecast error before ranking speed |
| 1 | Glance Reward | rorys-six | reward from human approval latency on optimization diffs |
| 1 | Eval Bar | rorys-six | an engine-style bar of cycles ahead or behind per typed move |
| 1 | Grammar Fitted to the Drafter | rorys-six | freeze a model's own habits as the legal assembly grammar |
| 0.5 | Proof Golf | rorys-six | a posted cycles-to-proof-lines exchange rate as the selection rule |

### Single candidates, round 2 (distance against 284 stars)

| Distance | Candidate | Lane | The spectroscopist's reason, shortened |
|---|---|---|---|
| 3 | Found Decoder | role-reversal | search finds the fastest surjective decoder loop first, then people and a local model write its encoder |
| 3 | Cross-Family Phrasebook (echo) | zoom | a fused phrase is admitted only when five unrelated chip families each report it faster |
| 3 | Same-Ears Succession (echo, B) | wide-field | only listeners who lived with the parent may carry the child |
| 2 | Hours-on-the-Line Assembly (echo, K) | wide-field | per-line hours of lived use set the AI's edit budget |
| 2 | What-Count (stack M) | wide-field | count of "sorry, what?" in calls is the only score |
| 2 | Last Rites Bench | zoom | e-waste conveyor times the code once on every long-tail SKU |
| 1.5 | Bulls and Cows Against the Champion | role-reversal | the unexplained champion is sealed; a person's reconstruction ships |

The rare-side credit on Found Decoder and Bulls and Cows is discounted. S19 is thin because no surveyor looked
there.

A specimen (Found Decoder, round 2):

```
found/0007.S   38 GB/s on random input · surjective onto 64B windows: yes
encoder (beam search, qwen-coder, day 3): enwik8 -> 41% of original via 0007
standup: "0007 turns out to be an LZ with a 2-slot offset cache and XOR'd literals. Nobody designed that."
```

## Ranking (assembly-golf-2127)

Two independent rater lanes scored 27 alternatives on all 12 axes: 23 single candidates, 4 stacks and the
control. They worked from the decay logs only, rater B in reversed order. Their reports are
[07-rank-a.md](07-rank-a.md) and [07-rank-b.md](07-rank-b.md), the orient.py output is in `07-rank-*.orient.txt`,
and the scores are in `.rank-*.json`. Agreement and the aggregate are in
[07-rank-agreement.md](07-rank-agreement.md).

- **Frame:** a way to produce ludicrously fast systems code for the M1 Air 16 GB on Asahi, with AI help including
  local weights. Cutoff late 2026, semantic parity, `2026-landing`.
- **Control:** "Agentic kernel benchmark loop", the 2026 default practice for this intent. Three stars have a
  higher surveyor count, but none of them is default practice on an M1.
- **Agreement:** Spearman ρ = 0.58. 72% of axis scores are identical, and 98% are within one stroke. The largest
  per-axis gaps are M3 (0.6) and R1 (0.5).
- **Envelope:** rater A put Wanted Poster Profile out of bounds, because its specimen uses `BFMLAL`, which needs
  FEAT_BF16, and the M1 has none. Rater B missed it. That accounts for Wanted Poster's split (27th vs 11th).
  There were no vetoes from either rater.
- **Control placement:** 22nd for rater A and 26th for rater B. Its drift is in the Judge family and on B1, where
  one agent writes, grades, and holds a shell. Its only near-par axes are its edges (B2, B3).

| Aggregate | Alternative | Rank A | Rank B | Darkness (round, distance) | Quadrant |
|---|---|---|---|---|---|
| 1 | Δ-ISA Phylogeny | 1 | 2 | r1, 4 (2nd darkest) | **dark + high: the headline** |
| 2 | Lemma Bounty Board | 2 | 1 | r1, 2 | mid + high |
| 3 | Honest Forecast Breeding | 4 | 4 | r1, 1 | lit + high |
| 4 | Proof Golf | 7 | 3 | r1, 0.5 | lit + high |
| 5 | stack A: memory skeleton first | 3 | 12 | r1, 1.5–3 (stacked) | mid + high |
| 6 | Cross-Family Phrasebook | 10 | 6 | r2, 3 | dark + mid |
| 8 | Fog Breeding | 15 | 5 | r1, 4.5 (darkest) | dark + split |
| 25 | control: Agentic kernel benchmark loop | 22 | 26 | catalog star | lit + low |

- **Top two:** both raters put Δ-ISA Phylogeny and Lemma Bounty Board above every other alternative, mostly on
  the strong tier. Between them the verdicts are "slight" in opposite directions (A: Δ-ISA, B: Lemma), so the top
  is a tie within rater noise.
- **What the leaders win on:**
  - Δ-ISA wins on R2, R3, J1, J2, J3, M1, M3 and B1, because kernels are confined to a tiny ISA and proved
    translations preserve meaning.
  - Lemma Bounty wins on R1, R3, J1, J2 and J3, because any party proves and the Lean kernel, not the prover,
    accepts.
- **Remaining gaps:**
  - Δ-ISA: R1 3 (no human intent layer), M2 3, and B2 2–3 (a bespoke JIT at the edge).
  - Lemma Bounty: M1 3 (an x86 specimen with no target profile), M2 3, and an unstated seam between the proof
    and the binary.
  - **M2 (budgets) is 3 for all three leaders under both raters.**
- **Mutations the raters proposed:**
  - Δ-ISA: compile ahead of time to one plain ELF per SKU, with the `.d8` kernels and proofs kept in the middle
    (B2 3→1). The intent holder ratifies each ISA generation against written laws (R1 3→1).
  - Lemma Bounty: a `TRUSTED.md` naming the Lean-to-binary seam, plus an on-M1 seam test per dropped check
    (J2 2→1). An opposing-counsel lane hunts degenerate lemmas (J1 1→0).
- **Wide Field's deletion of the reference didn't pay.** Its three candidates landed beside the control at the
  bottom, losing more on M3 and J3 than the human judge gained on J1.

### Steered round (labeled steered: its darkness is shaped by the raters' taste, by design)

Three observers saw the top three, the axes they're strong on, their gaps, and the par line of each axis. Every
glimpse is still masked against the whole 340-star sky ([04-mask-r3.md](04-mask-r3.md)).

| Lane | Filter | Aim | Test-bed |
|---|---|---|---|
| r3s-binary-star | Binary Star | seeds Δ-ISA Phylogeny and Honest Forecast Breeding | the MayaZ-17M semantic-decision forward pass on the M1 |
| r3s-alien-eye | Alien Eye | S6=T × S11=T (the deepest empty cell) by changing who reads the form | byte-level BPE tokenizer on a household's mixed machines |
| r3s-narrowband | Narrowband | budgets as laws (the shared M2 gap), plus the S18 and S20 tails | fp16 matrix work on the ANE or AMX, sustained an hour on the fanless Air |

**Decay ([06-decay-r3s.md](06-decay-r3s.md), [05-darkness-r3s.md](05-darkness-r3s.md)):** 50 steered glimpses
(16 + 17 + 17) became 43 satellites, 3 halos, 1 ghost, 1 hot pixel, and **2 candidates**:

- **Delta Task Chain** (r3s-narrowband, steered, distance 3, rare side S20). The whole ANE program for a model
  must fit in 4 KB. The layers are reshaped until each layer's task differs from the previous one by a dozen
  register writes or fewer, and the model file stores only those deltas beside each layer's weights. It needs
  hand-made ANE register programs. On this machine, the only route to ANE programs is macOS-compiled `.hwx`.
- **Interlinear Kernel** (r3s-alien-eye, steered, distance 2, nearest Δ-ISA Phylogeny). The program is a field
  linguist's interlinear text:
  - `\in`: the household's intent in plain words
  - `\law`: the portable rule
  - one tier per machine
  - `\ev`: the evidence

  The tiers are aligned column by column. A glossing checker refuses any machine cell that doesn't validate
  against the law cell above it. Only humans write `\in`, and every tier below `\law` regenerates.

**What steering did:**

- **A rubric-shaped sky is a bright sky.** Each par line names a property, and the shortest path to it is mature
  infrastructure (pledge, cgroups, code signing, pre-registration, calorimetry). So 43 of 50 were satellites.
- **Observers chased the par lines.** M2 was claimed in 25 "Beats" lines, and S18 took 28 of 50 glimpses, more
  than its 21 stars.
- **The leaders were re-derived only where seeded.** That happened in Binary Star (three halos). Nobody re-derived
  Lemma Bounty Board: proofs came back only as gates, never as currency.
- **A signature became a costume for R1 and B3** ("owner-signed v3"). Meanwhile 48 of 50 glimpses keep people out
  of the loop, and round 2's role reversal vanished.
- **Notation came back through infrastructure.** S14 tails held 17 of 50 glimpses, mostly existing formats put to
  new use. Interlinear Kernel is the exception.

**Steered re-rank** ([07-rank-a-steered.md](07-rank-a-steered.md), [07-rank-b-steered.md](07-rank-b-steered.md)).
The same two rater sessions kept their calibration and carried over their own scores for the two leaders as
controls (C1 Δ-ISA Phylogeny, C2 Lemma Bounty Board).

| Candidate | Rater A | Rater B |
|---|---|---|
| **Interlinear Kernel** | beats C1 and C2, on the strong tier each (19 strokes vs 25 and 26) | dominates C1, beats C2 by the lean tier. R3 is `?`; only R3 = 5 would hand C2 the pair. |
| Delta Task Chain | parallel with C2, loses to C1 | loses to both |

- **What Interlinear Kernel wins on:** authorship (R1, R2), evidence (J2, and J1 for rater A), target and fidelity
  (M1, M3), and boring edges (B2).
- **What it still lacks, and the raters' mutations for it:**
  - M2 3 for both raters: no timing anywhere. Fix: a `\bud` tier of bytes and µs measured after a fanless warm-up.
  - B1 3 or 2: tiers run natively with no capability set. Fix: a declared cage per tier (a leaf, no calls or
    syscalls, writes only its output), checked by an objdump lint.
  - R3 3 or `?`: no history or generator pin. Fix: a versioned `\in` and `\law`, and a pinned generator.
  - J1 2 (rater B): no opposing counsel. Fix: a second lane attacks each tier outside its `\ev` domains, then the
    household ratifies `\law`.
- **Claims:** Interlinear Kernel's "Beats the leaders on" claims held for R1 and J2, and in part for M1 (tier
  names are shown, not profiles). Delta Task Chain's held only for B1.
- **Caveat (rater B):** every rater and every steered observer is one model lineage, and the observers were
  steered by the very rubric the raters apply. Read the win as "fits the rubric best", not as independent
  evidence.

## Pick: the least unfit idea

**Interlinear Kernel**, carrying the raters' four mutations (`\bud`, a capability cage, a ledger and generator
pin, opposing counsel). It's the only candidate in the run that beats both leaders under both raters.

Its nearest star is Δ-ISA Phylogeny, the first-pass co-leader. So the pick keeps that idea's checked-translation
middle, and adds what the raters said it lacked: human intent on top, and plain assembly at the edge.

The prototype applies it to the MayaZ-17M semantic-decision primitive on the M1:
[[log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1845-interlinear-mayaz-prototype-opus-5.5/2026-12-05-1845-interlinear-mayaz-prototype-opus-5.5|Interlinear MayaZ-17M prototype]].

## What the mask taught us about our own eyes

- **The non-text program is always a time × resource grid** (r1). At least 14 glimpses drew cycle-by-pipe grids
  under other names: quartet, figured bass, siteswap, change ringing, weaving draft. In round 2, with no lane
  aimed at form, only 3 of 56 glimpses left linear text at all.
- **Optimizing means editing instructions** (r1 → S17). Twelve glimpses kept the code fixed and moved weights,
  formats, residency, or knobs. Only 3 of 118 stars lived there.
- **AI proposes, human disposes** (r1). In round 2 it was broken on purpose, with 16 glimpses on the new S19
  where people serve the machine, but it persisted underneath:
  - The reversals were known human-computation practice.
  - The machine still judges only speed or correctness, never taste.
  - In 36 of 56 glimpses one local model still writes whole kernels in a loop.
  - No glimpse has an AI lane derive or prove code.
- **Renegotiate, then re-pin** (r1). Deleting the reference (round 2) brought it back in two costumes: a scalar
  read off people's behavior (stack M) and someone's memory of the parent.
- **One laptop, one model family.** Round 1 ran everything on the M1, four of five test-beds were LLM kernels,
  and fanless heat became S18. Round 2 broke the test-bed half with phones, Chromebooks and library PCs. The
  observers are still one lineage.
- **Parties are model weights** (r1), then **the commons is always warm** (r2). Real strangers arrived in round 2,
  but always as friendly civic volunteers. No vendor, competitor, regulator, attacker, or paid contractor appears.
- **Notation and scope go quiet unless aimed at.** Only 4 of 56 round-2 glimpses designed a notation, in a
  category that names notations.
- **Test-bed bleed.** LZ4's "the stream is a program for a copy machine" became the method five times. Zoom's
  institutions' calendars became the pipeline four times.
- **Embers fell back.** 10 of about 12 relit embers decayed into their source. Changing who an idea is built
  around isn't enough when the ember names its own mechanism. Hand embers on as constraints, not mechanisms.
- **Stale aim.** Zoom's target cell already held 8 stars when the lane ran, because the aim was written before
  the spot surveys landed. Re-run `darkness.py` after spot surveys and before writing aims.

### New slices found by decay

| ID | Razor | Dark side | Revealed by |
|---|---|---|---|
| S17 | what the optimizer edits | the data (weight layout, format, residency, parameters) while the code stays put | Tide Layout |
| S18 | physics of fast | heat, power, or energy is in the objective | Paceline, stack D |
| S19 | who serves whom | people serve the machine: it sets the task, people generate or guess, the machine decides what's kept | Surprise Sieve and 4 more at distance 0 |
| S20 | where the code lives | the code is carried inside, or compiled from, the data it processes | The Dictionary Brings Its Own Loop, Blocks That Write Themselves |

Named but not added: **direction of the walk** (start fast and wrong, then add correctness) and **who judges** (a
check versus the people the output acts on, in use).

### Darkest regions left for a further round

1. **S6=T × S11=T:** a non-text program form fanned out to many ISAs or units. Empty among 284 stars (6.6
   expected). Aim it with a filter that changes who reads the form.
2. **S2=T × S19=T:** people serve the machine while behavior is renegotiated, or the machine judges taste.
   Empty (1.8 expected).
3. **S13 tails × S11 tails:** one generic artifact kept general on purpose across a varied fleet. Survey S20
   (TrueType hinting, PostScript, ZPAQ, eBPF, regex JIT) before aiming there.

## Decay log (brief, unashamed)

| Round | Satellites | Halos | Ghosts | Hot pixels / hallways | New slices | Candidates |
|---|---|---|---|---|---|---|
| 1 | 63 | 5 | 5 | 9 | 2 | 22 (7 stacked) |
| 2 | 36 (14 echoes) | 4 (3 echoes) | 3 (1 echo) | 3 | 2 | 8 (1 stacked; 3 echoes) |

Hallways in both rounds leave the unit the same way: they make the people the runtime (Plainsong Runtime,
Zero-Instruction Day), and then no code runs.

Favorite hot pixels:

- **Rosetta Bytes** (r1): one 2,048-byte buffer that is both an AArch64 function and an AGX shader.
  `tok 77 → CPU   tok 78 → GPU   tok 79 → CPU`
- **Flat-Fold Proof** (r1): Maekawa's theorem as a totality proof for a GGUF loader.
- **Bucket Brigade Filter** (r2): nine BPF instructions split across three neighbors' phones on a radio mesh.
- **Pencil Decode** (r2): a stopwatch on four people with pencils, used as a branch profiler. "median 14 s, 3 of 4
  asked a neighbour."
