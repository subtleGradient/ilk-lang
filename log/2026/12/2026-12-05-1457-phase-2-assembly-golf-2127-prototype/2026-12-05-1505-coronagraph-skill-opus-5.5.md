Source: [[log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1457-phase-2-assembly-golf-2127-prototype|2026-12-05-1457-phase-2-assembly-golf-2127-prototype]]

# Coronagraph: a novelty generator to pair with assembly-golf-2127 (opus-5.5)

- Date: 2026-12-05 15:05
- Model: claude-opus-5-5 (suffix `opus-5.5`)
- Seed (user, abridged): "a new skill to generate novel ideas within a
  category … use a hyperslice inspired process to identify what's easy to
  identify and then organize those slices in different ways to expose
  unconscious biases and fixed mindsets … like how they hunt for new planets
  by first identifying all the known bright spots … and masking them all out
  … once our eyes adjust to the darkness we begin to see glimpses of what
  mysteries reside in the deepest shadows"

## What exists

The skill lives in the project at `.agents/skills/coronagraph/`:

- [SKILL.md](../../../../.agents/skills/coronagraph/SKILL.md)
- [01-filters.md](../../../../.agents/skills/coronagraph/references/01-filters.md)
- [02-lane-prompts.md](../../../../.agents/skills/coronagraph/references/02-lane-prompts.md)
- [03-decay-and-glare.md](../../../../.agents/skills/coronagraph/references/03-decay-and-glare.md)
- [04-handoff.md](../../../../.agents/skills/coronagraph/references/04-handoff.md)
- [05-casebook.md](../../../../.agents/skills/coronagraph/references/05-casebook.md)
- [darkness.py](../../../../.agents/skills/coronagraph/scripts/darkness.py)

Invocation: "Use coronagraph to figure out a bunch of wacky ideas for assembly
language syntaxes, and use assembly-golf-2127 to rank them."

## Shape

The pipeline runs survey → spectrograph → mask → observe → spectroscopy →
second exposure → finder chart → ranker handoff.

- **Three surveyors** catalog the bright stars of three sky regions:
  - canon
  - fringe (the famous fringe is bright too)
  - glare: assistant clichés of "novelty", plus the user's own notes. Phase 1
    is the brightest local canon here.
- **The mask is mechanical.** `darkness.py` finds:
  - fish-water edges: properties every known star shares
  - surprising empty cells: pairs of properties that never co-occur even
    though independence predicts they would. That's a hidden bias.
  - each glimpse's Hamming distance to its nearest star

  On the example sky, no known syntax is "not text" or "shows effects".
  Emoji opcodes sit at distance 0 from glyph-golfed asm, which is glare.
- **Observers are isolated, whimsical, and quota-driven.** Each one looks
  through a single filter, chosen from 14. They follow a verbatim whimsy
  contract and must give each glimpse a concrete specimen.
- **Generating and judging are separate lanes.** An independent spectroscopist
  classifies how each glimpse decays: satellite, halo, ghost, hot pixel,
  hallway, new slice, candidate, or stacked candidate. It writes the log
  without shame, records each glimpse's residue, and names the biases the
  decay reveals. Those pick the next round's filters. Decayed glimpses join
  the mask, which is how the eyes adapt.
- **Darkness isn't value.** The ranker runs only after the finder chart, in
  its own lane, with the brightest star as a control. Observers never learn
  the ranking criteria, unless the user asks for a labeled "steered" round.
  The darkness order and the ranker's order are reported side by side.

## Inspirations

- `hyperslice`: fish-water, unsliceable walls as hallways, value inversion
- `hyperslice-jr`: a maximally different pile, consistently oriented slices
- `quads-prep`: pairing a generator with a falsifier
- `sdee`: "never pick the winner"
- `cognitive-cartography`: falsifiers and the sense that a snapshot isn't the
  territory
- `consult-advisers`: a thin controller, isolated lanes, raw request and
  response files on disk
- the Rory Sutherland creative-risk index: the opposite, sideways, comic,
  premium, lazy, and status-shifting versions of the sensible default, with
  rationalizing only after behavior is observed

## Not yet done

No real run yet. The casebook's F1 prompt is the natural first test.
