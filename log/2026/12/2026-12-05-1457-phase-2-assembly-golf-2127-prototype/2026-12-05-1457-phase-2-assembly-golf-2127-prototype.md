Source: [[log/2026/12/2026-12-05-1311-2127-retro-future-and-culture/2026-12-05-1311-2127-retro-future-and-culture|2026-12-05-1311-2127-retro-future-and-culture]]

# Phase 2: go deep with the assembly-golf-2127 prototype

- Date: 2026-12-05 14:57
- Model: claude-opus-5-5 (suffix `opus-5.5`)
- Phase shift: phase 1 went wide, slicing seeds with two independent runs
  under a no-peeking rule. Phase 2 goes deep on one prototype. For the first
  time, every note in the folder was read, including all sol-6.2 notes and
  both m1 notes, as the user asked.
- Phase 1 bundles:
  - [[log/2026/12/2026-12-05-1116-assembly-syntax-and-ai-fitness/2026-12-05-1116-assembly-syntax-and-ai-fitness|assembly syntax and AI-assembly fitness]]
  - [[log/2026/12/2026-12-05-1159-human-needs/2026-12-05-1159-human-needs|human needs]]
  - [[log/2026/12/2026-12-05-1204-m1-open-weight-models/2026-12-05-1204-m1-open-weight-models|M1 open-weight models (reference)]]
  - [[log/2026/12/2026-12-05-1220-software-engineering-class-elimination/2026-12-05-1220-software-engineering-class-elimination|software engineering class elimination]]
  - [[log/2026/12/2026-12-05-1311-2127-retro-future-and-culture/2026-12-05-1311-2127-retro-future-and-culture|2127 retro-future and culture]]

## The prototype: a pairwise 2127-orientation golf skill

The skill lives in the project at `.agents/skills/assembly-golf-2127/`. It's a
hidden folder, so Obsidian won't index it; the links below are plain relative
links.

- [SKILL.md](../../../../.agents/skills/assembly-golf-2127/SKILL.md): the workflow, the decision order, the output contract, the intent axiom and doubt protocol, and the rule that release decisions belong to the user
- [01-axes.md](../../../../.agents/skills/assembly-golf-2127/references/01-axes.md): 12 axes with anchors 0–5, evil twins, mutations toward par, and sources
- [02-era-envelope.md](../../../../.agents/skills/assembly-golf-2127/references/02-era-envelope.md): the E1–E6 gate (hardware, OS, network, models, checkers, physics), plus the rule that boring ≠ old
- [03-comfort-firewall.md](../../../../.agents/skills/assembly-golf-2127/references/03-comfort-firewall.md): 2026 discomfort never adds strokes, and weirdness never removes them
- [04-superposition-provenance.md](../../../../.agents/skills/assembly-golf-2127/references/04-superposition-provenance.md): the inter-rater map, the divergences, and the alternate futures
- [05-casebook.md](../../../../.agents/skills/assembly-golf-2127/references/05-casebook.md): 15 pairwise cases (12, some with variants) and 5 forward tests
- [orient.py](../../../../.agents/skills/assembly-golf-2127/scripts/orient.py): a standard-library calculator that implements the decision order

**Shape.**

- Par is the overlap of the two runs.
- Strokes are drift from par: 0–5 on each of 12 axes, in four families:
  - Recipe: R1 Intent Primacy, R2 Faithful Lenses, R3 Assertion Ledger
  - Judge: J1 Independent Judges, J2 Fitted Evidence, J3 Witnessability
  - Machine: M1 Target Specificity, M2 Budgets and Conservation, M3 Determinism and Authenticity
  - Boundary: B1 Caged Capabilities, B2 Boring Edges, B3 Keys and Exit
- Out of bounds means anachronism.
- Two vetoes: lying guarantee (J2), and keys held against the risk bearer (B3).
- Verdict order: bounds → vetoes → dominance → strong tier → lean tier → total.

**Superposition finding.** Each of the 12 axes was found independently by
both opus-5.5 and sol-6.2, often in nearly the same words. For example, sol's
"you already have the tools you need to call my bluff" is opus's
`./reproduce`. The real divergences were:

- what a 2026 release ships
- how much weight proofs carry
- whether machine source is a cache or a linked, editable view

Each is resolved in the provenance reference. The release question is handed
to the user and never scored.

## Reorganization record (2026-12-05 14:48)

- The 15 phase 1 notes moved into the five bundles above, with filenames
  unchanged. Each bundle got an index note.
- Links in 11 notes were rewritten so they still resolve:
  - 18 path-qualified wikilinks
  - three relative `../repos/bend` links in sol-6.2's software-engineering note, now one level deeper
- Nothing else in the notes changed, including the sol-6.2 notes.

## Corrections recorded here (old notes left unchanged)

- The opus 1316 retro note's target table says the Mac mini 2018 runs macOS 26
  Tahoe. It doesn't. Its last official release is macOS 15 Sequoia.
  - Tahoe supports only four Intel models: the 2019 16-inch MacBook Pro, the
    2020 four-port 13-inch MacBook Pro, the 2020 iMac, and the 2019 Mac Pro.
  - macOS 27 Golden Gate (September 2026) is Apple-silicon-only.
  - Checked against Wikipedia's macOS Tahoe article on 2026-12-05.

## Notes in this bundle (navigation, added 17:44)

- [[log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1505-coronagraph-skill-opus-5.5|coronagraph skill]]
- [[log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1509-coronagraph-ideation-methods-opus-5.5/2026-12-05-1509-coronagraph-ideation-methods-opus-5.5|coronagraph run 1: ideation methods (dogfood)]]
- [[log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1638-coronagraph-dogfood-updates-opus-5.5|coronagraph dogfood updates]]
- [[log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5|coronagraph run 2: AI systems code]]
- [[log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1743-mayaz-17m-groundwork-opus-5.5|MayaZ-17M groundwork]]
- [[log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1845-interlinear-mayaz-prototype-opus-5.5/2026-12-05-1845-interlinear-mayaz-prototype-opus-5.5|Interlinear MayaZ-17M prototype]] (with notes on the notation under load and on opposing counsel)
  - [[log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1845-interlinear-mayaz-prototype-opus-5.5/2026-12-05-2047-agx-gpu-tier-opus-5.5|the GPU tier (agx)]]

## Open (the user's call)

- Forward-test the skill on the casebook, ideally with a scorer from a
  different lineage than the one that wrote it.
- Pick the first real pair of alternatives for the prototype to score.
