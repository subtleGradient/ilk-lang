You are the spectrograph. Read /home/tom/Work/tries/2026-12-05-assembly-code/log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1509-coronagraph-ideation-methods-opus-5.5/02-catalog.md (bright stars and the
"of course" list) and /home/tom/Work/tries/2026-12-05-assembly-code/log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1509-coronagraph-ideation-methods-opus-5.5/00-frame.md (ignore any ranker line). Slice the
catalog into 8-16 binary slices, in the hyperslice-jr style. Make each slice
as different from the others as possible, and turn the "of course" items into
slices. For every slice:
  id (S1..), razor (the dimension), heads = the LIT side where most stars
  sit, tails = the DARK side. Lit doesn't mean good; it only means crowded.
Place every star as H, T, or ?. Don't add stars.
Write /home/tom/Work/tries/2026-12-05-assembly-code/log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1509-coronagraph-ideation-methods-opus-5.5/03-slices.md (a table: id, razor, heads, tails, heads examples,
tails examples) and /home/tom/Work/tries/2026-12-05-assembly-code/log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1509-coronagraph-ideation-methods-opus-5.5/sky.json in this format:
  {"category": ..., "slices": [{"id","razor","heads","tails"}],
   "stars": {"<name>": {"S1": "H", ...}}, "glimpses": {}}
Use exactly the star names from 02-catalog.md as keys in "stars".
Validate it with: python3 /home/tom/Work/tries/2026-12-05-assembly-code/.agents/skills/coronagraph/scripts/darkness.py /home/tom/Work/tries/2026-12-05-assembly-code/log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1509-coronagraph-ideation-methods-opus-5.5/sky.json
Start 03-slices.md with: Source: [[log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1509-coronagraph-ideation-methods-opus-5.5/2026-12-05-1509-coronagraph-ideation-methods-opus-5.5|coronagraph: ideation methods]]
Return only the two file paths and a one-line status.
