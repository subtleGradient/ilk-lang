# Decay and glare

## Attitude

Most glimpses that feel new at first turn out, on a second look, to be a known
star in a costume, a cliché, or nonsense. That isn't failure. Every decayed
glimpse shows exactly where the glare is, and it joins the mask for the next
round. Logging decay is how your eyes adapt to the dark.

Log decay briskly and without shame:

- one line of reason and one line of residue per glimpse
- no apology words ("unfortunately", "fails to", "merely")
- no lecture about why it was wrong

Keep the funniest hot pixels on the finder chart. They're the joy of the run.

## Decay classes

| Class | Meaning | Test | Goes to |
|---|---|---|---|
| **Satellite** | It already exists. | You can name or cite it. Check this first: distance doesn't detect it, and satellites have sat at distance 5. | mask (as a star) |
| **Echo** (a flag on a satellite or halo) | It re-finds an earlier round's glimpse. | Name the earlier glimpse it re-finds. | mask; and a note when one region keeps being re-found (an attractor) |
| **Halo** | A near-derivative of a masked star, such as a cosmetic variation. | `darkness.py` distance ≤ 1, and the difference is cosmetic. | mask |
| **Ghost** | A house-glare cliché in disguise. | It matches an entry in the glare list below. | mask, and the glare list for this category |
| **Hot pixel** | Ludicrous: incoherent, self-contradictory, or impossible within the unit. | The specimen can't be read as what it claims to be. | decay log; favorites go on the finder chart |
| **Hallway** (a flag on a hot pixel) | It crossed the category boundary and shows where the edge is. | It leaves the unit, but the leaving is informative. | finder chart: "what the mask taught us" |
| **New slice** | Clearly different from its nearest star, yet at distance 0. The slices are missing a dimension. | A human can state the difference, but no current slice captures it. | add the slice; place every star on it |
| **Candidate** | Still dark after an honest check. | None of the above applies. | finder chart |
| **Stacked candidate** | A candidate reached independently by two or more lanes through different filters **and different aims**. | The same core idea, in different words, from lanes that weren't pointed at the same side or cell. | finder chart, at the top of its darkness tier |

**Residue** is the part of a decayed glimpse that still glows: a sub-mechanism,
a phrase, a constraint. Residue can relight as embers in the next round. Give
the embers to a lane whose filter changes *who or what the idea is built
around* (Alien Eye, Role Reversal). In the self-run, embers survived that and
fell straight back into their source glimpse when the new filter only changed
the trigger.

**Discount convergence that the instrument caused.** When several lanes were
aimed at the same side or cell, their agreement is a cluster, not a stack. When
every lane shares one model lineage, a stack is "same weights" evidence. Say so
on the finder chart.

**Distance points; prior art decides.** `darkness.py` measures difference on
the current slices, not novelty. Check for prior art before trusting any
distance.

### Ordering by darkness (never by value)

Order candidates by these keys, in turn:

1. distance to the nearest star
2. rare dark sides occupied (fish-water edges count here)
3. surprising cells occupied
4. stacking

## House glare (for every category)

These are the reflexive "novel" moves generators make in any category. Treat
them as bright stars unless a glimpse truly transforms them. Avoid the generic
*phrase*, not the substrate. "AI-powered X" is glare, but a method run by agent
lanes, a model's logs, or a machine reader isn't, and ducking the phrase must
not empty the sky of everything agent-run.

- emoji or glyph versions; "make it visual / block-based / drag-and-drop"
- "natural-language version"; "AI-powered / adaptive / learns from you"
- blockchain, NFT, or token anything; gamified with points, badges, and streaks
- VR/AR or "in 3D"; voice-controlled
- "quantum"
- "like <popular language or framework>, but for X"; "Lisp-ify it"; "JSON / YAML-ify it"
- "social / collaborative / multiplayer version"; "personalized"
- "the opposite of X", when it is only negated and not rethought
- "a marketplace for X"; "X as a service"
- generic futurism: chrome, holograms, "neural"

## Category glare

The glare surveyor adds glare specific to the category, along with:

- the examples printed in [`01-filters.md`](01-filters.md)
- the user's local canon

For assembly syntaxes in this project, the local canon includes everything in
the phase 1 syntax notes:

- the lens store
- the hosted canonical subset
- iform-named encodings
- verified effect views
- algebraic syntax in the Hexagon/eBPF style
- token-golfed glyph syntax
- information residence (line / file / spec / prior)
- tree vs sequence lenses
