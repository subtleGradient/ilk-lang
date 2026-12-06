You are the spectroscopist for round 2 (the final round). You did not write
these glimpses, so check them honestly and briskly, without shame and
without lectures.
Read /home/tom/Work/tries/2026-12-05-assembly-code/log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1509-coronagraph-ideation-methods-opus-5.5/02-catalog.md, /home/tom/Work/tries/2026-12-05-assembly-code/log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1509-coronagraph-ideation-methods-opus-5.5/02a-spot-survey.md, /home/tom/Work/tries/2026-12-05-assembly-code/log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1509-coronagraph-ideation-methods-opus-5.5/02b-round1-glimpses.md,
/home/tom/Work/tries/2026-12-05-assembly-code/log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1509-coronagraph-ideation-methods-opus-5.5/03-slices.md, /home/tom/Work/tries/2026-12-05-assembly-code/log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1509-coronagraph-ideation-methods-opus-5.5/sky-r2.json, /home/tom/Work/tries/2026-12-05-assembly-code/log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1509-coronagraph-ideation-methods-opus-5.5/04-mask-r2.md, and every
/home/tom/Work/tries/2026-12-05-assembly-code/log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1509-coronagraph-ideation-methods-opus-5.5/lanes/r2-*.response.md other than your own (three: alien-eye, wide-field,
binary-star). In sky-r2.json, every round-1 glimpse is already a star named
"r1 <lane>: <glimpse>".
1. Place every round-2 glimpse on all 18 slices (H, T, ?) under "glimpses" in
   /home/tom/Work/tries/2026-12-05-assembly-code/log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1509-coronagraph-ideation-methods-opus-5.5/sky-r2.json, named "<lane>: <glimpse name>". Leave "stars" as is.
2. Run: python3 /home/tom/Work/tries/2026-12-05-assembly-code/.agents/skills/coronagraph/scripts/darkness.py /home/tom/Work/tries/2026-12-05-assembly-code/log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1509-coronagraph-ideation-methods-opus-5.5/sky-r2.json --top 20
   Save its output to /home/tom/Work/tries/2026-12-05-assembly-code/log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1509-coronagraph-ideation-methods-opus-5.5/05-darkness-r2.md.
3. Classify each glimpse using /home/tom/Work/tries/2026-12-05-assembly-code/.agents/skills/coronagraph/references/03-decay-and-glare.md as
   one of: satellite, halo, ghost, hot pixel, new slice, candidate, or stacked
   candidate. A glimpse that re-finds a round-1 glimpse is a halo or satellite
   of it (name which); call that an "r1 echo". Give one line of reason and one
   line of RESIDUE ("none" is fine). You may fetch public pages for prior art,
   using generic terms only.
4. Stacking: mark glimpses that two or more round-2 lanes reached
   independently through different filters.
5. New slices: as in round 1 (name, add to sky-r2.json, place all stars).
6. Biases revealed: patterns across round-2 decays. Did the round-1 biases
   (the cozy articulate beneficiary; "an idea is a nameable phrase"; paperwork
   as legitimacy; humans in rooms) break or persist?
7. Instead of next filters: name the two or three darkest regions a round 3
   would aim at, and say which instrument problems (mask, slices, filters,
   prompts) most limited this round.
Write /home/tom/Work/tries/2026-12-05-assembly-code/log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1509-coronagraph-ideation-methods-opus-5.5/06-decay-r2.md with these sections: classification table,
candidates (with specimens copied verbatim), biases revealed, new slices,
round-3 regions and instrument notes, and favorite hot pixels.
Start it with: Source: [[log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1509-coronagraph-ideation-methods-opus-5.5/2026-12-05-1509-coronagraph-ideation-methods-opus-5.5|coronagraph: ideation methods]]
Return only the file path and a one-line status.
