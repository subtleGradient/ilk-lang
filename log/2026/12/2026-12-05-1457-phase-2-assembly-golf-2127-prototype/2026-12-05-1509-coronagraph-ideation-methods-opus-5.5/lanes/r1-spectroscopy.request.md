You are the spectroscopist for round 1. You did not write these glimpses, so
check them honestly and briskly, without shame and without lectures.
Read /home/tom/Work/tries/2026-12-05-assembly-code/log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1509-coronagraph-ideation-methods-opus-5.5/02-catalog.md, /home/tom/Work/tries/2026-12-05-assembly-code/log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1509-coronagraph-ideation-methods-opus-5.5/03-slices.md, /home/tom/Work/tries/2026-12-05-assembly-code/log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1509-coronagraph-ideation-methods-opus-5.5/sky.json, /home/tom/Work/tries/2026-12-05-assembly-code/log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1509-coronagraph-ideation-methods-opus-5.5/04-mask-r1.md, and
every /home/tom/Work/tries/2026-12-05-assembly-code/log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1509-coronagraph-ideation-methods-opus-5.5/lanes/r1-*.response.md other than your own (there are five:
fish-water-flip, empty-cell, distant-organ, wrong-medium, rorys-six).
1. Place every glimpse on every slice (H, T, ?) under "glimpses" in
   /home/tom/Work/tries/2026-12-05-assembly-code/log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1509-coronagraph-ideation-methods-opus-5.5/sky.json. Use the name "<lane>: <glimpse name>", where <lane> is the
   filter part of the file name (e.g. "empty-cell: Foo"). Leave "stars" as is.
2. Run: python3 /home/tom/Work/tries/2026-12-05-assembly-code/.agents/skills/coronagraph/scripts/darkness.py /home/tom/Work/tries/2026-12-05-assembly-code/log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1509-coronagraph-ideation-methods-opus-5.5/sky.json --top 20
   Save its output to /home/tom/Work/tries/2026-12-05-assembly-code/log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1509-coronagraph-ideation-methods-opus-5.5/05-darkness-r1.md.
3. Classify each glimpse using /home/tom/Work/tries/2026-12-05-assembly-code/.agents/skills/coronagraph/references/03-decay-and-glare.md as
   one of: satellite, halo, ghost, hot pixel, new slice, candidate, or stacked
   candidate. Give one line of reason and one line of RESIDUE (what still
   glows; "none" is fine). You may search the web for prior art, using generic
   terms only.
4. Stacking: mark glimpses that two or more lanes reached independently through
   different filters.
5. New slices: if a glimpse is clearly different from its nearest star but sits
   at distance 0, name the missing dimension (id, razor, heads, tails), add it
   to sky.json, and place all stars on it.
6. Biases revealed: describe the patterns across the decays (the "of course"
   items that nobody had said out loud).
7. Next filters: propose 3 filters from /home/tom/Work/tries/2026-12-05-assembly-code/.agents/skills/coronagraph/references/01-filters.md,
   each aimed at a revealed bias, with its aim filled in. Say which ONE of them
   (if any) should receive the residue list as embers.
Write /home/tom/Work/tries/2026-12-05-assembly-code/log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1509-coronagraph-ideation-methods-opus-5.5/06-decay-r1.md with these sections: classification table,
candidates (with specimens copied verbatim), biases revealed, new slices, next
filters, and favorite hot pixels. Start it with: Source: [[log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1509-coronagraph-ideation-methods-opus-5.5/2026-12-05-1509-coronagraph-ideation-methods-opus-5.5|coronagraph: ideation methods]]
Return only the file path and a one-line status.
