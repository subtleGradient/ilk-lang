---
name: coronagraph
description: >-
  Generates genuinely novel ideas within a category by masking the obvious
  first. It catalogs the bright stars (the canon, the famous fringe, the
  user's own notes, and the generator's clichés of novelty), slices them
  hyperslice-style to expose assumptions every known idea shares and
  combinations nobody visits, then sends independent subagent observers into
  the masked dark, each with a different filter. Most glimpses decay into
  derivative or ludicrous; that's expected, logged without shame, and fed back
  into the mask. Use for wacky or far-out brainstorming, "what has nobody
  tried?", novelty hunting, exposing fixed mindsets in a design space, or
  producing candidates for a ranking skill such as assembly-golf-2127.
compatibility: >-
  Works best with parallel subagents; falls back to separated sequential
  passes. Complements hyperslice, hyperslice-jr, quads-prep,
  cognitive-cartography, sutherland-alchemy, dated-log-notes, and any golf
  skill used as a ranker. scripts/darkness.py needs only Python 3.11 or newer.
---

# Coronagraph

## Overview

An exoplanet sits next to a star a billion times brighter than it. You can't
see the planet by looking harder. You build a coronagraph, mask the star, and
let your eyes adjust. Then the faint things show.

Ideas behave the same way. Ask any generator, whether a person or a model, for
something novel, and it mostly returns bright stars:

- the canon
- the famous fringe
- its own favorite clichés of novelty

Genuine novelty isn't a jump. It's what's left once every bright spot is
masked and the dark has had time to resolve.

The pipeline:

1. **Survey.** Independent surveyors catalog the bright stars.
2. **Spectrograph.** Slice the catalog into binary dimensions. Orient each
   one **lit** (where the stars crowd) or **dark**.
3. **Mask.** `scripts/darkness.py` finds two things:
   - **the least-visited dark sides**: a side no star visits is a
     **fish-water edge**. Broad skies rarely have one, so the report always
     ranks the sides fewest stars visit.
   - **surprising cells**: pairs of properties that never or barely co-occur
     even though independence predicts they would. That's a hidden bias.
4. **Observe.** Independent observers each look into the dark through one
   filter. They're whimsical, work to a quota, and don't judge themselves.
5. **Spectroscopy.** A separate checker places every glimpse on the slices,
   measures how dark it is, and classifies how it decays. Decayed glimpses join
   the mask. The patterns in the decay name the biases, and those pick the next
   filters.
6. **Second exposure.** With the grown mask, repeat steps 4 and 5.
7. **Finder chart.** Survivors are ordered by darkness, not by value, along
   with the bias map and the best decays. If the user named a ranker, hand the
   survivors to it.

### Doctrine

1. **Mask before you look.** The obvious is easy to find. Find all of it on
   purpose, so it stops passing for discovery.
2. **The unanimous is invisible.** A property every known idea shares is an
   assumption until shown otherwise, and its other side is dark sky. This is
   hyperslice's fish that can't see the water, done mechanically.
3. **Whimsy is an instrument.** Observers don't judge, hedge, or apologize.
   They produce quantity, concrete specimens, and play.
4. **Decay is the instrument working.** Most glimpses turn out derivative or
   ludicrous. Logging that briskly and without shame is how the mask learns
   where the glare is.
5. **Generating and judging never share a lane.** Observers don't check their
   own glimpses, and nobody tells observers how they'll be ranked.
6. **Darkness isn't value.** The coronagraph shows where nobody has been. A
   ranker decides whether going there is worth it.

## When to Use

- "Use coronagraph to find a bunch of wacky ideas for <category>"
- "…and use <ranking skill> to rank them" (see Handoff)
- brainstorming beyond the first dozen obvious answers
- exposing the fixed assumptions of a design space before committing to it
- hunting the empty cells of a hyperslice that nobody has filled

**Keywords**: coronagraph, novel ideas, wacky ideas, brainstorm, ideation,
novelty, latent space, blind spots, fixed mindset, unconscious bias, empty
cells, dark sky, mask the obvious, what has nobody tried

## When Not to Use

- Mapping or defining a concept: use `hyperslice`. Building an evidence
  atlas: use `cognitive-cartography`.
- Scoring or ranking ideas: use a golf skill or another ranker. Coronagraph
  only orders by darkness.
- Repairing one known idea: use the relevant repair skill (for example,
  `sutherland-alchemy` for a lifeless marketing idea).

## Roles

| Role | Lanes | Job | Never |
|---|---|---|---|
| Controller (you) | 1 | frame, create the run, launch lanes, merge, run the script, write the finder chart | invent stars, slices, or glimpses of its own; it has seen everything, so it would be an observer with no isolation |
| Surveyor | 4 | catalog the bright stars of one sky region, plus the "of course" assumptions | judge the stars |
| Spot surveyor (optional) | 1 between rounds | catalog a region that the last round's satellites revealed as unsurveyed, and place it in the next sky | judge, or touch glimpses |
| Spectrograph | 1 | slice the merged catalog, orient each slice lit or dark, place every star, write `sky.toml` | add stars |
| Observer | 1 per filter | generate glimpses in the dark through one filter, under the whimsy contract | see other observers' output, check its own glimpses, or know the ranking criteria |
| Spectroscopist | 1 per round | place the glimpses, run `darkness.py`, classify decay, find stacking, name the biases, pick the next filters | generate replacement glimpses |
| Ranker (optional) | 1 | apply the ranking skill the user named to the finder chart | influence observers in the same round |

The four survey regions:

- **canon**: textbook, history, mainstream practice
- **fringe**: esoteric work, art projects, hobbyists, esolangs. The famous
  fringe is bright too.
- **neighbors**: professions that do the same job under another name, such as
  research, testing, engineering practice, governance, science, and trades.
  When the coronagraph ran on itself without this region, half of all glimpses
  were rediscoveries of what neighboring professions already do.
- **glare**: the clichés any assistant reaches for when asked to be novel,
  plus the user's own **local canon** (ideas already in their notes)

## Run Sizes

| Size | Surveyors | Round 1 observers | Later rounds | Lanes |
|---|---|---|---|---|
| Quick | 0 (the controller does separated passes) | 4 filters, done as passes | none | 0. Label the run "not isolated". |
| **Standard** (default) | 4 | 5 | 1 round of 3 | 15, plus a spot surveyor if needed |
| Deep | 4 | 7 | 2 rounds of 4 | 21, plus spot surveyors if needed |

Quick is also the fallback when subagent tools are missing. Do each role as a
separately headed pass, and note in the finder chart that the passes weren't
isolated.

## Workflow

### Step 0: Frame

Write `00-frame.md`:

- **Category**: one line, such as "assembly language syntaxes".
- **Unit**: what counts as one idea, such as "a way of writing down an
  instruction stream for a real ISA".
- **Boundary**: what would make an idea leave the category, such as "it no
  longer denotes machine instructions". Crossing it on purpose is allowed, but
  it gets flagged.
- **Local canon**: paths to the user's notes on this category. These are the
  brightest stars for this user.
- **Ranker**: a skill and frame, if the user named one. Observers never see
  this file's ranker line.
- **Size and round count.**

### Step 1: Run folder

Create a bundle with the `dated-log-notes` skill (`scripts/dated_log_path.py
--kind bundle --slug "coronagraph <category>"`). Pass `--source-path` to the
note that prompted the run, if there is one.

```text
<run>/
  <run>.md                  bundle index; holds the finder chart
  00-frame.md
  lanes/                    every lane gets <lane>.request.md and <lane>.response.md
    s1-canon  s2-fringe  s3-neighbors  s4-glare  spectrograph
    r1-<filter> …  r1-spectroscopy   spot-survey (optional)   r2-<filter> …  r2-spectroscopy
    ranker                  optional
  02-catalog.md  02a-spot-survey.md  02b-seen-r1.md  03-slices.md
  sky.toml  sky-r2.toml               round 1 sky; round 2 sky (everything seen is a star)
  04-mask-r1.md  04-mask-r2.md       darkness.py reports
  06-decay-r1.md  06-decay-r2.md     spectroscopy logs
```

Write each request file before launching its lane. Save every response
verbatim, even if the lane returned it in chat.

### Step 2: Survey (parallel)

Launch the four surveyors using the template in
[`references/02-lane-prompts.md`](references/02-lane-prompts.md). Each one returns 15–40 maximally different
bright stars, each with a one-line description, plus a list of "of course"
assumptions: things so obvious nobody says them.

### Step 3: Catalog

Merge the four responses into `02-catalog.md`:

- Deduplicate, but keep every star.
- Record how many surveyors found each one. Stars found by most of them are
  the brightest.
- Merge the "of course" lists.

Don't prune anything. A star missing from the catalog will show up later as a
false discovery.

### Step 4: Spectrograph (one lane)

The spectrograph slices the catalog into 8–16 binary slices, as in
`hyperslice-jr`:

- Each slice should be as different from the others as possible.
- Turn each "of course" item into a slice.
- **Heads** is the lit side, where most stars sit. **Tails** is the dark side.
  Lit doesn't mean good. It only means crowded.
- Place every star as `H`, `T`, or `?`. Use `?` only where a star genuinely
  spans both sides, because `?`s act as wildcards and shrink distances.
- No two slices' dark sides may mean the same thing.

The spectrograph writes `03-slices.md` and `sky.toml` (see
[example sky](scripts/example-sky.toml)).

### Step 5: Mask

Run `python3 scripts/darkness.py <run>/sky.toml > <run>/04-mask-r1.md`. The
report lists:

- the lit side and dark share of each slice
- the least-visited dark sides, with the stars already living there
  (fish-water edges first)
- the most surprising cells, empty or thin, with at most two per slice so one
  rare slice can't crowd the list
- wildcard stars whose `?`s blur distances (resolve them before observing)

These are the targets for the observers. If the report says a slice's lit side
is tails, swap that slice's heads and tails first.

### Step 6: Observe (parallel and isolated)

Pick filters from [`references/01-filters.md`](references/01-filters.md). The Standard round 1 default is:

- Fish-water Flip
- Empty Cell
- Distant Organ
- Wrong Medium
- Rory's Six

Each observer gets:

- the frame, without the ranker line
- the paths to the catalog, the slices, and the mask
- its one filter, with the filter's text inline
- the whimsy contract, verbatim
- a quota (Standard: 12)
- its request and response paths

It gets nothing from other lanes. Write the requests with
`scripts/make_requests.py`, which pastes the contract verbatim and refuses any
spec that mentions a ranker.

Aim with care, because the mask can herd:

- **Spread the aims.** No slice side may be the target of more than two lanes.
  In the self-run, every surprising cell sat on one rare slice, and 68 of 115
  glimpses piled onto it.
- **Name the substrate.** If the unit allows something the stars rarely use
  (agent lanes, machines, materials, crowds), name it in at least one aim.
  Avoiding the "AI-powered" glare otherwise empties the sky of agent-run ideas.
- **Vary the test-bed.** When the unit is itself a procedure, give each lane a
  different example category to run its specimens on. Otherwise every specimen
  lands on the same kind of brief.

### Step 7: Spectroscopy (one independent lane per round)

The spectroscopist:

1. Places every glimpse on the slices, under `[glimpses]` in `sky.toml`.
2. Runs `darkness.py`.
3. Classifies each glimpse using [`references/03-decay-and-glare.md`](references/03-decay-and-glare.md), and
   records each one's **residue**: whatever part still glows. Prior art is
   checked first, because distance only points.
4. Marks **stacked** glimpses: ones that two or more lanes reached
   independently through different filters *and different aims*.
   Convergence that the aims caused is a cluster, not a stack.
5. Names any **new slices** (a glimpse that's clearly different from a star
   but sits at distance 0).
6. Names the **biases revealed**: patterns across the decays, such as "every
   lane still assumed a single author".
7. Proposes the next round's filters, and names any unsurveyed region the
   satellites clustered in.

The output goes to `06-decay-r<N>.md`. The spectroscopist may search the web
for prior art using generic terms only. Never put the user's private context
into a query.

### Step 8: Next exposure

Prepare round N+1:

- Move **every** glimpse into `stars`, candidates included. Everything seen is
  bright now, and later rounds shouldn't spend their quota re-finding it. Use
  `scripts/next_round.py`. It writes `sky-r<N+1>.toml`, and a list of the seen
  glimpses (glimpse, class, reason) for the observers' mask. Candidates keep the
  darkness they were measured with.
- Add the new slices.
- If the spectroscopist named an unsurveyed region, run a **spot surveyor**
  (template in [`references/02-lane-prompts.md`](references/02-lane-prompts.md)) before the next mask.
- Rerun `darkness.py` to get `04-mask-r<N+1>.md`.
- Launch the filters the spectroscopist proposed, each targeted at a revealed
  bias and spread across slices. One lane may also get the residue list as
  **embers** to relight: give them to a filter that changes who or what the
  idea is built around, because embers fell back into their source when only
  the trigger changed. The other lanes get only the mask.

### Step 9: Finder chart

Write the finder chart into the bundle index (template under Output
Contract). Order the candidates by darkness: distance to the nearest star,
then rare dark sides occupied, then surprising cells occupied, then stacking.
Never order them by goodness. Note the lineage of the lanes: stacks from one
model lineage are weaker evidence.

### Step 10: Handoff (optional)

If the user named a ranker, launch an independent ranker lane. Pass it the
finder-chart candidates plus one **control** (the brightest star) and follow
[`references/04-handoff.md`](references/04-handoff.md). Report the darkness order and the ranker's order
side by side. Where they disagree is often the most interesting part.

## Whimsy Contract

Paste this verbatim into every observer request:

> You are an observer looking into dark sky. Produce at least {quota}
> glimpses. Quantity comes first.
> For each glimpse give: a playful name; a one-sentence sketch; a **specimen**
> (a tiny concrete instance of it in action, such as 2–5 lines written in it,
> what someone does, hears, or touches, a floor plan, a sound, or a sample
> interaction; it doesn't have to be a document or a form); and the dark
> region you aimed at (which flipped assumption, dark side, or cell).
> Write each one as if it already exists and is perfectly ordinary where it
> comes from.
> Don't hedge, apologize, rank, or call anything impractical. Don't add moral
> commentary. Don't check whether it already exists; someone else will.
> Ludicrous is welcome. Derivative is fine. Most of these will decay, and that
> is the instrument working.
> Stay inside the unit, or cross the boundary on purpose and mark it
> `boundary`.
> Avoid the catalog and its near neighbors. If a glimpse feels like a known
> star in a costume, push it one step further into the dark instead of
> deleting it.

## Output Contract (the finder chart)

```markdown
# Coronagraph: <category>

Frame: unit · boundary · size · rounds · isolation <full | not isolated>
Sky: <n> stars · <n> slices · <n> fish-water edges · darkest sides used · <n> surprising cells · lane lineage

## Candidates (ordered by darkness, not value)
| # | Glimpse | Dark region | Nearest star (distance) | Seen by | Class |
|---|---|---|---|---|---|
### <glimpse name>
<sketch> · specimen block · residue · which lanes saw it

## What the mask taught us about our own eyes
- fish-water edges confirmed or broken
- biases revealed by decay (the "of course" items nobody had said out loud)
- new slices discovered

## Decay log (brief, unashamed)
satellites · halos · ghosts · hot pixels (favorites kept) · the hallways they revealed

## Ranking handoff (if any)
darkness order vs ranker order · disagreements · link to the ranker lane
```

## Tone and Intent

- Keep it playful. Name things like comets and nebulae. Don't apologize for
  dead ideas, and don't lecture.
- Assume pro-social use, and add no moral commentary to glimpses or decay
  logs. If the agent can't see how a step serves a pro-social intent, it holds
  that step. It doesn't moralize. It mirrors back what the user seems to want,
  asks them to clarify, and carries on with everything else.
- Don't write "the AI" as if it were one thing. Name lanes and roles.

## Handoff to Rankers

- The ranker runs only after the finder chart exists. If observers learn the
  ranking criteria, the sky brightens around the ranker's taste and the dark
  disappears.
- A **steered round**, where observers are told the criteria, is allowed only
  if the user asks for one. Label it "steered".
- For `assembly-golf-2127`, see [`references/04-handoff.md`](references/04-handoff.md). In short: frame
  every candidate under the same intent, add the brightest star as a control,
  let `?` scores stand, and run `orient.py` round-robin.

## References

- [`references/01-filters.md`](references/01-filters.md): 14 filters, how to aim each one, and assembly-syntax examples
- [`references/02-lane-prompts.md`](references/02-lane-prompts.md): request templates for surveyors, the spectrograph, observers, spectroscopists, the spot surveyor, and the ranker
- [`references/03-decay-and-glare.md`](references/03-decay-and-glare.md): the decay classes, the house glare list, and how to log decay
- [`references/04-handoff.md`](references/04-handoff.md): ranker handoff in general, and the assembly-golf-2127 recipe
- [`references/05-casebook.md`](references/05-casebook.md): forward tests and anti-patterns
- `scripts/darkness.py`: the mask and darkness calculator (`python3 scripts/darkness.py scripts/example-sky.toml`). It also reads older `sky.json` files.
- `scripts/make_requests.py`: writes observer requests from a small JSON spec (whimsy contract verbatim, filter text looked up, ranker mentions refused)
- `scripts/next_round.py`: builds the next round's sky (everything seen becomes a star) and the seen-glimpse list for the mask
