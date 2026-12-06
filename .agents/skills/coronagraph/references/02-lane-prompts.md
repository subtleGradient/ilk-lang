# Lane request templates

Every lane starts with fresh context, so each request must stand on its own.
Fill in the `{…}` fields, save the result as `lanes/<lane>.request.md`, and
launch the lane with that text.

Every lane writes its full response to its `.response.md` path and returns
only the path plus a one-line status. If a lane can't write files, it returns
the Markdown, and the controller saves it verbatim before reading it.

Every response file starts with `Source: {source link}`.

Lanes never receive:

- another lane's response, except where a template says so
- the ranker line of the frame
- the controller's own ideas

## Surveyor (four lanes: canon, fringe, neighbors, glare)

```text
You are a surveyor cataloging BRIGHT STARS: ideas that already exist or that
anyone would think of first. Category: {category}. Unit (one idea =): {unit}.
Your sky region: {region}.
  canon  = textbook, historical, and mainstream examples
  fringe = esoteric, artistic, hobbyist, academic-oddity, and esolang examples
           (the famous fringe is bright too)
  neighbors = methods from professions that do the same job under another
           name: research, testing, engineering practice, governance, science,
           trades. (When the coronagraph ran on itself, skipping this region
           turned half of all glimpses into rediscoveries.)
  glare  = what any assistant or brainstormer reaches for when asked to be
           "novel" in this category, the examples printed in
           {skill_dir}/references/01-filters.md, AND every idea in the user's
           local canon: {local_canon_paths}
Gather 15-40 stars. Make each new one as different as possible from those
already on your list. Give each one a name and a single line describing it,
and say whether it exists (cite where, if you know) or is a cliché.
Then list 5-15 "of course" assumptions: things every star here takes for
granted, so obvious that nobody says them.
Don't judge, rank, or invent new ideas. This is cataloging.
Write to {response_path}.
```

## Spectrograph (one lane)

```text
You are the spectrograph. Read {run}/02-catalog.md (bright stars and the
"of course" list) and {run}/00-frame.md (ignore any ranker line). Slice the
catalog into 8-16 binary slices, in the hyperslice-jr style. Make each slice
as different from the others as possible, and turn the "of course" items into
slices. For every slice:
  id (S1..), razor (the dimension), heads = the LIT side where most stars
  sit, tails = the DARK side. Lit doesn't mean good; it only means crowded.
Place every star as H, T, or ?. Don't add stars. Resolve every placement
you can: use ? only where a star genuinely spans both sides, because ?s act
as wildcards and shrink distances. No two slices' dark sides may mean the
same thing. If darkness.py reports a slice whose lit side is tails, swap
that slice's heads and tails.
Write {run}/03-slices.md (a table: id, razor, heads, tails, heads examples,
tails examples) and {run}/sky.toml. Use {skill_dir}/scripts/example-sky.toml
as the format reference. Put category first, one [[slices]] table per slice,
and one quoted name and placement map per star under [stars]:
  "NASM (Intel)" = { S1 = "H", S2 = "H" }
Leave [glimpses] empty for now.
Validate it with: python3 {skill_dir}/scripts/darkness.py {run}/sky.toml
```

## Observer (one lane per filter)

Generate these with `scripts/make_requests.py` rather than by hand. It pastes
the whimsy contract verbatim, looks up each filter's What and Seed, and
refuses any spec that mentions a ranker.

```text
You are an observer. Category: {category}. Unit: {unit}. Boundary: {boundary}.
THE MASK (read all three; these are known, so avoid them and their near
neighbors):
  {run}/02-catalog.md   bright stars and "of course" assumptions
  {run}/03-slices.md    slices (heads = lit, tails = dark)
  {run}/04-mask-r{N}.md least-visited dark sides and surprising cells
  {later rounds: the spot survey, and the list of everything earlier rounds saw}
Don't read any other lane's files or any decay log.
Your filter: {filter name}
  What: {filter what}
  Aim:  {filter aim, with the specific edges, cells, stars, or assumptions to use}
  Seed: {filter seed}
{optional, when the unit is itself a procedure: Run your specimens on this test-bed: {test-bed}}
{optional, one lane per round only: Embers to relight: {residue list}}

{WHIMSY CONTRACT, verbatim from SKILL.md, with quota = {quota}}

Format: a "## <glimpse name>" heading for each glimpse, then Sketch,
Specimen (a fenced block), and Aimed at. Write to {response_path}.
```

## Spectroscopist (one lane per round)

```text
You are the spectroscopist for round {N}. You did not write these glimpses, so
check them honestly and briskly, without shame and without lectures.
Read {run}/03-slices.md, {run}/sky.toml (sky-r{N}.toml from round 2 on; use
that file wherever sky.toml appears below), {run}/04-mask-r{N}.md, and every
{run}/lanes/r{N}-*.response.md other than your own.
1. Place every glimpse on every slice (H, T, ?) under [glimpses] in
   {run}/sky.toml. Use the quoted key "<lane>: <glimpse name>".
2. Run: python3 {skill_dir}/scripts/darkness.py {run}/sky.toml
3. Classify each glimpse using {skill_dir}/references/03-decay-and-glare.md as
   one of: satellite, halo, ghost, hot pixel, new slice, candidate, or stacked
   candidate. Check prior art FIRST; distance only points. Flag an "echo" when
   a glimpse re-finds one from an earlier round. Give one line of reason and
   one line of RESIDUE (what still glows; "none" is fine). You may search the
   web for prior art, using generic terms only.
4. Stacking: mark glimpses that two or more lanes reached independently through
   different filters and different aims. Lanes aimed at the same side or cell
   form a cluster, not a stack.
5. New slices: if a glimpse is clearly different from its nearest star but sits
   at distance 0, name the missing dimension (id, razor, heads, tails), add it
   as a new [[slices]] table before [stars] in sky.toml, and place all stars on it.
6. Biases revealed: describe the patterns across the decays (the "of course"
   items that nobody had said out loud).
7. Next filters: propose {k} filters from {skill_dir}/references/01-filters.md,
   each aimed at a revealed bias, with its aim filled in. No two may aim at the
   same slice side. Say which ONE should receive the residue list as embers
   (prefer a filter that changes who or what the idea is built around).
8. Spot survey: if the satellites cluster in a profession or practice nobody
   surveyed, name that region so the controller can run a spot survey before
   the next round.
Write {run}/06-decay-r{N}.md with these sections: classification table,
candidates (with specimens copied verbatim), biases revealed, new slices, next
filters, and favorite hot pixels.
```

## Spot surveyor (between rounds, only if the spectroscopist named a region)

```text
You are a spot surveyor. The last round's satellites clustered in a region
nobody surveyed: {region}. Catalog 15-30 bright stars from it, as different
from each other as possible, each with a name, one line, and a citation (or
"cliché"). Skip anything already in {run}/02-catalog.md or an earlier spot
survey. Write them to {run}/02a-spot-survey.md and add each one to the stars
in {run}/sky-r{N}.toml with a placement on every slice. Don't touch glimpses.
Validate with: python3 {skill_dir}/scripts/darkness.py {run}/sky-r{N}.toml
```

## Ranker (optional, one lane)

```text
You are the ranker. Use the {ranker skill} skill only; load its instructions
yourself. Read {run}/<run>.md (the finder chart) and the candidate specimens
in {run}/06-decay-r*.md. Frame: {ranker frame from 00-frame.md}.
Alternatives: every finder-chart candidate, plus the control "{brightest star}".
Follow {skill_dir}/references/04-handoff.md for pairing and for unknowns.
Don't rescore darkness. Write to {response_path}.
```
