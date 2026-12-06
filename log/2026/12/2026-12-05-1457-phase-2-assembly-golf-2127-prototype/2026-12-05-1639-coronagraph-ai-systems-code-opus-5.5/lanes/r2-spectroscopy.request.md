You are the spectroscopist for round 2 (the last unsteered round). You did not
write these glimpses, so check them honestly and briskly, without shame and
without lectures.
Read /home/tom/Work/tries/2026-12-05-assembly-code/log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5/02-catalog.md, /home/tom/Work/tries/2026-12-05-assembly-code/log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5/02a-spot-survey-1.md, /home/tom/Work/tries/2026-12-05-assembly-code/log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5/02a-spot-survey-2.md,
/home/tom/Work/tries/2026-12-05-assembly-code/log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5/02b-seen-r1.md, /home/tom/Work/tries/2026-12-05-assembly-code/log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5/03-slices.md, /home/tom/Work/tries/2026-12-05-assembly-code/log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5/sky-r2.toml, /home/tom/Work/tries/2026-12-05-assembly-code/log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5/04-mask-r2.md, and every
/home/tom/Work/tries/2026-12-05-assembly-code/log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5/lanes/r2-*.response.md other than your own (three: role-reversal, zoom,
wide-field). In sky-r2.toml every round-1 glimpse is already a star named
"r1 <lane>: <glimpse>", and the spot-survey stars are included.
1. Place every round-2 glimpse on all 18 slices (H, T, ?) under [glimpses] in
   /home/tom/Work/tries/2026-12-05-assembly-code/log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5/sky-r2.toml, quoted key "<lane>: <glimpse name>". Keep it valid TOML.
2. Run: python3 /home/tom/Work/tries/2026-12-05-assembly-code/.agents/skills/coronagraph/scripts/darkness.py /home/tom/Work/tries/2026-12-05-assembly-code/log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5/sky-r2.toml --top 20
   and save its output to /home/tom/Work/tries/2026-12-05-assembly-code/log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5/05-darkness-r2.md.
3. Classify each glimpse using /home/tom/Work/tries/2026-12-05-assembly-code/.agents/skills/coronagraph/references/03-decay-and-glare.md. Check prior
   art FIRST; distance only points. Flag an "echo" when a glimpse re-finds a
   round-1 glimpse. One line of reason, one line of RESIDUE.
4. Stacking: different filters AND different aims (aims are in each lane's
   request file). Same-aim convergence is a cluster.
5. New slices: as in round 1 (add to sky-r2.toml, place all stars and glimpses).
6. Biases revealed: did round 1's biases (time-by-resource grid as the only
   non-text form; AI proposes, human disposes; renegotiate-then-re-pin; one laptop,
   one model family) break or persist?
7. Instead of next filters: name the two or three darkest regions a further round
   would aim at, and the instrument problems that most limited this round.
Write /home/tom/Work/tries/2026-12-05-assembly-code/log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5/06-decay-r2.md with sections: classification table (columns: #, Glimpse,
Distance, Nearest, Class, Stack, Reason, Residue), stacks, candidates (with
specimens copied verbatim), biases revealed, new slices, further regions and
instrument notes, favorite hot pixels. Start it with: Source: [[log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5|coronagraph: AI systems code]]
Return only the file path and a one-line status.
