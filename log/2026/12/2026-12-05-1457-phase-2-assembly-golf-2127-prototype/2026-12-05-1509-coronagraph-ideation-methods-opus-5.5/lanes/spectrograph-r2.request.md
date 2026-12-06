You are the spectrograph again, preparing the round-2 mask. The round-1
spectroscopist found two problems with the star side of /home/tom/Work/tries/2026-12-05-assembly-code/log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1509-coronagraph-ideation-methods-opus-5.5/sky.json (see
"Biases revealed" items 2 and 8 in /home/tom/Work/tries/2026-12-05-assembly-code/log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1509-coronagraph-ideation-methods-opus-5.5/06-decay-r1.md; read only that section
and the "New slices" section):
  (a) a bright region was never surveyed: service design, UX and market
      research, and civic participation and deliberation methods;
  (b) stars with many "?" placements act as wildcards and deflate distances.
Do three things, touching ONLY "stars" and "slices" in sky.json. Do not edit,
add, or remove anything under "glimpses".
1. Spot survey: catalog 15-30 bright stars from region (a), as different
   from one another as possible, each with a name, one line, and a citation
   (or "cliché"). Skip anything already in /home/tom/Work/tries/2026-12-05-assembly-code/log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1509-coronagraph-ideation-methods-opus-5.5/02-catalog.md, and skip
   anything the round-1 classification table already names as a satellite's
   nearest known neighbor unless it isn't yet a star. Write them to
   /home/tom/Work/tries/2026-12-05-assembly-code/log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1509-coronagraph-ideation-methods-opus-5.5/02a-spot-survey.md (start it with: Source: [[log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1509-coronagraph-ideation-methods-opus-5.5/2026-12-05-1509-coronagraph-ideation-methods-opus-5.5|coronagraph: ideation methods]]) and add each one to
   "stars" with a placement on all 18 slices (S1-S18).
2. Resolve "?" placements on existing stars to H or T wherever a defensible
   call exists; leave "?" only where the star genuinely spans both sides. List
   every change in a "Resolved placements" section of 02a-spot-survey.md.
3. Add rows for S17 and S18 (from the New slices section of 06-decay-r1.md),
   plus "of course" items O23 and O24, to /home/tom/Work/tries/2026-12-05-assembly-code/log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1509-coronagraph-ideation-methods-opus-5.5/03-slices.md.
Then run: python3 /home/tom/Work/tries/2026-12-05-assembly-code/.agents/skills/coronagraph/scripts/darkness.py /home/tom/Work/tries/2026-12-05-assembly-code/log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1509-coronagraph-ideation-methods-opus-5.5/sky.json and make sure it runs
cleanly. Return only the changed file paths and a one-line status.
