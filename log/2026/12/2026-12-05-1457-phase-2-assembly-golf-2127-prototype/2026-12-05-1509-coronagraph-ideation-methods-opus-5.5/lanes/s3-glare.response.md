Source: [[log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1509-coronagraph-ideation-methods-opus-5.5/2026-12-05-1509-coronagraph-ideation-methods-opus-5.5|coronagraph: ideation methods]]

# Surveyor s3: glare

Category: methods for generating genuinely novel ideas within a category (ideation instruments).
Unit: one ideation method, meaning a repeatable procedure that a person, a group, or a set of agent lanes can follow to take a category and return candidate ideas inside it.
Sky region: **glare**, which covers three things:

- the user's local canon (the coronagraph skill and its sibling skills, plus the Rory Sutherland index)
- the filters printed in `coronagraph/references/01-filters.md`
- the moves any assistant reaches for when asked for a "novel ideation method"

Paths in the table are short forms:

- `coronagraph/` = `/home/tom/Work/tries/2026-12-05-assembly-code/.agents/skills/coronagraph/`
- `~/.agents/skills/<name>/SKILL.md` = the user-level skills
- `rory-index` = `/home/tom/Work/work/ytdltxt/RorySutherland-UK/rorysutherland-creative-risk-irrational-ideas.index.md`

Where one method shows up in two local files (a filter and its parent skill, say), it's merged into one star and both sources are cited.

## Bright stars (40)

### A. Local canon: the coronagraph machinery

| # | Star | One line | Status / where |
|---|---|---|---|
| 1 | **Coronagraph (mask before you look)** | Isolated surveyors catalog the known, a spectrograph slices it, a script masks the crowded regions, isolated observers each look into the dark through one filter, and their decayed glimpses grow the mask before the next exposure. | Exists: `coronagraph/SKILL.md` |
| 2 | **Fish-water Flip** | A script finds a property that every known idea shares; you then work on its never-visited side, one flip at a time and then two at once. | Exists: `coronagraph/scripts/darkness.py` §2, `01-filters.md` §1. It mechanizes hyperslice's "fish can't see water". |
| 3 | **Empty Cell / mirror quad** | Rank property pairs that never co-occur even though independence predicts they should, force each pair together, then fill the diagonally opposite cell. | Exists: `darkness.py` §3, `01-filters.md` §2 |
| 4 | **Decay-as-instrument (embers relight)** | Classify each failed glimpse (satellite, halo, ghost, hot pixel, hallway, new slice) and fold it into the mask. The still-glowing "residue" goes to one lane in the next round to relight. | Exists: `coronagraph/references/03-decay-and-glare.md`, SKILL.md step 8 |
| 5 | **Whimsy Contract** | Generation comes quota first. Every idea carries a concrete specimen and is written as if it were already ordinary somewhere, and the generator never hedges, ranks, or checks its own output. | Exists: `coronagraph/SKILL.md`. It descends from Osborn's deferred judgment (1953). |

### B. Local canon: the filter catalog (`coronagraph/references/01-filters.md`)

| # | Star | One line | Status / where |
|---|---|---|---|
| 6 | **Upside-down Sky / value inversion** | Swap the good and bad labels, so the flaw the category works to suppress becomes the point. | Exists: `01-filters.md` §3, hyperslice principle 7, hyperslice-jr's label-orientation note |
| 7 | **Alien Eye** | Redesign the thing for a distant reader, user, or survivor (a dog, a court stenographer, a far-future archaeologist, the hardware), and let everyone else cope. | Exists: `01-filters.md` §4 |
| 8 | **Wrong Medium** | Move the category into another sense or material (sound, textile, choreography, a garden) and work out its grammar there. | Exists: `01-filters.md` §5 |
| 9 | **Distant Organ** | Borrow the organizing principle of an unrelated domain (sheet music, tax forms, liturgy, heraldry, chess notation). Biomimicry ("how would nature solve it") is the instance assistants reach for first. | Exists: `01-filters.md` §6. Biomimicry: Benyus 1997, AskNature. |
| 10 | **Narrowband** | Impose an absurd constraint (palindromic, one line, it must rhyme, it must fit on a tombstone) and see what the constraint makes possible. | Exists: `01-filters.md` §7. Famous-fringe ancestor: Oulipo (1960). |
| 11 | **Wide Field** | Delete one "of course" assumption entirely and put nothing in its place. | Exists: `01-filters.md` §8 |
| 12 | **Zoom** | Push one scale to an absurd extreme: unit size, time horizon (a nanosecond to a millennium), audience (one person to all of humanity), or read frequency (once to a billion times). | Exists: `01-filters.md` §9. Compare Eames, *Powers of Ten* (1977). |
| 13 | **Lookback Time** | Do it with a specific era's actual materials and fears: 1890 telegraphy, a scriptorium, a punch-card shop, 10,000 AD. | Exists: `01-filters.md` §10 |
| 14 | **Binary Star / Anti-hyperslice** | Take two known ideas that feel opposite, infer the dimension that joins them, then look for whatever mirrors both on another dimension. This is periodic-table-style inference of missing kinds from known points. | Exists: `01-filters.md` §11, `~/.agents/skills/hyperslice/SKILL.md` ("Anti-Hyperslice") |
| 15 | **Occultation** | Write ten "it is not…" lines drawn from the crowded sides, then build whatever satisfies all ten. | Exists: `01-filters.md` §12. Ancestor: apophatic (via negativa) theology. |
| 16 | **Role Reversal** | Invert who acts on whom: the data writes the program, the reader authors, the tool uses the person, the output specifies the input. | Exists: `01-filters.md` §13 |
| 17 | **Rory's Six (irrational-ideas loop)** | Start from the sensible default and generate its opposite, sideways, comic, premium, lazy, and status-shifting versions. Find the second-order human logic, test cheaply, and explain only after behavior changes. The repair variant is "three wrong-sounding alternatives". | Exists: `01-filters.md` §14, `rory-index` (Operating Loop, repair procedure) |

### C. Local canon: sibling skills

| # | Star | One line | Status / where |
|---|---|---|---|
| 18 | **Hyperslice** | Cut a "hyperblob" along invented binary razors again and again until you reach something unsliceable, which implies an orthogonal hallway. Then attack each slice adversarially. | Exists: `~/.agents/skills/hyperslice/SKILL.md` |
| 19 | **Hyperslice-jr greedy diversity** | Grow a pile by always adding the item most different from everything already in it. Then add slices, each most different from all previous slices, and tabulate heads and tails. | Exists: `~/.agents/skills/hyperslice-jr/SKILL.md`. It's also the instruction this survey runs under. |
| 20 | **Punnett completion** | Cross any two binary razors into a 2×2 grid (2^n for more) and treat unfilled cells as predicted ideas nobody has found yet. | Exists: hyperslice principle 6 and Phase 4, the consult-advisers post-results audit, cognitive-cartography squares |
| 21 | **Past-boredom quota** | Keep generating until you're bored, then do at least that many more. | Exists: hyperslice Phase 2 and "Stopping Too Early" |
| 22 | **Quads-PREP Variable Injection** | Write down the constants, then attack them with absurd what-ifs to find where the model breaks, using falsification as a generator. | Exists: `~/.agents/skills/quads-prep/SKILL.md` Phase 2 step 5 |
| 23 | **SDEE role-casting mutation** | Treat the thing as a habitat. Generate candidate mutations by changing the role it forces its entrant or operator to play, simulate trajectories, and never pick the winner. | Exists: `~/.agents/skills/sdee/SKILL.md` (rules 1, 5, 6; Language Emergence and Trajectory Simulation SOPs) |
| 24 | **Cognitive cartography** | Collect many probes and assemble them into a terrain with home and enemy territory, attractors, repulsors, and open gaps. The gaps become candidate routes. | Exists: `~/.agents/skills/cognitive-cartography/SKILL.md` |
| 25 | **Consult-advisers fan-out** | Send raw context to isolated expert-lens lanes. Each discovers options in its own wording from no pre-seeded list, and the union is re-sliced afterward. | Exists: `~/.agents/skills/consult-advisers/SKILL.md` |
| 26 | **Anti-decision enumeration** | Run a fixed checklist over any option: default drift, wait, shrink, split, reverse, sequence, delegate, refuse the premise, gather evidence, probe, repair first, exit. | Exists: consult-advisers "Post-Adviser Option Expansion". It's a SCAMPER-shaped list for decisions. |
| 27 | **Sutherland alchemy context-shift** | Hold the substance fixed and generate options by changing context, frame, signal, comparison set, or choice architecture, repairing the highest-debt axis first. | Exists: `~/.agents/skills/sutherland-alchemy/SKILL.md` |

### D. Assistant glare: what gets proposed when someone asks for a "novel ideation method"

| # | Star | One line | Status / where |
|---|---|---|---|
| 28 | **Generate-N-and-cull** | Ask a model for 50–200 ideas, cluster and deduplicate them, then vote or score down to the top few. | Exists and is a cliché: Girotra, Meincke, Terwiesch & Ulrich 2023, "Ideas Are Dimes a Dozen" |
| 29 | **Temperature cranking** | Raise the sampling temperature or top-p, or add "be wild, be weird" to the prompt, to get stranger output. | Cliché (a standard LLM sampling knob) |
| 30 | **Persona channeling** | Ask how Steve Jobs, a five-year-old, an alien, or da Vinci would approach it. | Exists and is a cliché: rolestorming (Rick Griggs), "What would X do?" |
| 31 | **Multi-agent debate swarm** | Spawn several AI personas that argue with and build on each other to push divergence. | Exists: Liang et al. 2023, "Encouraging Divergent Thinking in LLMs through Multi-Agent Debate". Cliché in agent tooling. |
| 32 | **Tree-of-Thoughts branching** | Expand ideas as a search tree, score partial branches, and backtrack. | Exists: Yao et al. 2023 |
| 33 | **Evolutionary ideation** | Mutate and cross over idea "genomes", select by fitness, and iterate over generations. | Exists: Holland 1975 (genetic algorithms); Lehman et al. 2022, "Evolution through Large Models"; FunSearch (Romera-Paredes et al. 2023) |
| 34 | **Novelty search / latent-space sparsity** | Embed ideas and move deliberately toward sparse regions, or reward behavioral novelty instead of an objective (quality-diversity archives). | Exists: Lehman & Stanley 2011; MAP-Elites (Mouret & Clune 2015). "Explore the latent space" is a cliché, and "latent space" appears among coronagraph's own keywords. |
| 35 | **Oracle deck / random stimulus** | Draw a card, a random word, a die roll, a tarot card, or an I Ching hexagram, and force a connection to the problem. | Exists: Oblique Strategies (Eno & Schmidt 1975); de Bono's random entry (*Lateral Thinking*, 1970) |
| 36 | **Forced mashup** | Use "X meets Y" or "Uber for X": collide two unrelated frames and read off the hybrid. | Exists and is a cliché: Koestler's bisociation (*The Act of Creation*, 1964); conceptual blending (Fauconnier & Turner 2002). House glare: "like X but for Y". |
| 37 | **Reverse brainstorming** | Brainstorm how to cause or worsen the problem (or the worst possible idea), then invert each answer. | Exists and is a cliché: a staple of workshop and design-thinking toolkits |
| 38 | **First-principles teardown** | Strip everything down to bedrock truths and rebuild from scratch, with no analogy. | Cliché: Aristotle's *archai*, popularized in Elon Musk interviews |
| 39 | **Design fiction** | Make a prop (an ad, a manual, a news clipping) from a future where the idea is normal, then work backward to the idea. | Exists: Sterling 2005 (*Shaping Things*), Bleecker 2009 ("Design Fiction"), Dunne & Raby 2013 (*Speculative Everything*). Generic futurism is house glare per `03-decay-and-glare.md`. |
| 40 | **Incubation / hypnagogia** | Load the problem, step away (sleep, walk, or nap holding a steel ball), and capture whatever surfaces. | Exists: Wallas 1926 (*The Art of Thought*); the Edison and Dalí "slumber with a key" anecdotes; Lacaux et al. 2021, *Science Advances* ("sleep onset is a creative sweet spot"); MIT Dormio targeted dream incubation (Haar Horowitz et al.) |

### Notes for the catalog merge

These are pointers, not extra stars.

- **Canon methods that also act as glare:** an assistant asked about ideation usually lists these first, so the canon surveyor probably has them too. Count them as glare overlap when tallying how many surveyors found each one:
  - SCAMPER (Eberle 1971, after Osborn)
  - Six Thinking Hats (de Bono 1985)
  - Osborn brainstorming (1953)
  - Zwicky's morphological box
  - TRIZ (Altshuller)
  - mind mapping (Buzan)
  - Crazy 8s
  - "How Might We"
  - the Blue Ocean ERRC grid
- **House-glare skins:** these can be applied to any star above and are already listed in `03-decay-and-glare.md`. Gamified ideation (points, badges, streaks), social or multiplayer ideation, "AI-adaptive ideation that learns from you", VR brainstorming rooms, "quantum" ideation, and token-incentivized idea markets all reskin an existing method rather than adding a new one.
- **Out of unit, so not cataloged as stars:**
  - The assembly-syntax examples printed in `01-filters.md`: an effect-ledger syntax, an ambiguity syntax where one line denotes a set of encodings, and knitting charts.
  - The assembly local-canon list in `03-decay-and-glare.md`: lens store, hosted canonical subset, iform names, effect views, Hexagon/eBPF algebraic syntax, glyph syntax, information residence, tree vs sequence lenses.
  - The evaluation-side pieces of the local canon: darkness ordering, the ranker handoff with a control, the steered-round label, the RoryAlchemyDebt and CreativeRiskDebt scores, the consult-advisers temptation callout, and the optionality ledger. These judge ideas rather than generate them.

## "Of course" assumptions

Every star above takes these for granted (in a few cases, nearly every star; noted where so):

1. **The category is given and stays put.** The method searches inside a frame it was handed. Crossing the boundary is flagged as a deviation, and no method produces a new category as its output.
2. **An idea is a discrete unit.** It can be named, listed, counted, and separated from its neighbors.
3. **Ideas live in language.** Methods run on prompts, names, one-line sketches, and Markdown, and the output is text even when the idea concerns another medium.
4. **Novelty is distance from a reference point.** Nearly every method starts from something known (a default, a star, an assumption, a persona, a seed, the problem itself) and perturbs, flips, crosses, or escapes it.
5. **The known can be surveyed.** What already exists can be roughly enumerated, so "new" is checkable against a list.
6. **Generation and judgment are separate phases.** You diverge first and converge later, and the judging happens afterward or somewhere else.
7. **Quantity is cheap and most of it is waste.** You overproduce and discard, and discarding costs nothing.
8. **The generator is a mind being steered by instructions.** That mind is a person, a model, or a panel of either. The material, the world, or the eventual users don't generate candidates on their own.
9. **Ideation is a bounded session.** It starts, runs a few rounds, and ends with a deliverable, rather than running ambiently and indefinitely.
10. **A sketch is enough.** An idea can be held and handed over before anything is built, tried, or lived with. Testing, where it appears at all, comes after generation.
11. **The procedure is ideator-agnostic.** The same steps apply whatever the ideator's body, mood, history, or expertise.
12. **The idea space has a navigable geometry.** It has axes, distances, neighbors, sparse regions, and edges.
13. **The raw material is recombined prior knowledge.** It's already in the ideators' heads or training data, and no fresh observation of the world is needed while generating.
14. **Looking is harmless.** Seeing or voicing an idea doesn't change the ideator, the category, or the people in it. Observation doesn't disturb the sky.
15. **The method stops at the handoff.** Candidates go to a separate decider (a human, a ranker, or a committee), and the method never acts on them itself.
