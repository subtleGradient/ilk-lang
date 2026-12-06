You are the spectroscopist for the STEERED round. You did not write these
glimpses, so check them honestly and briskly, without shame and without
lectures. Everything from this round is labeled "steered".
Read /home/tom/Work/tries/2026-12-05-assembly-code/log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5/02-catalog.md, /home/tom/Work/tries/2026-12-05-assembly-code/log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5/02a-spot-survey-1.md, /home/tom/Work/tries/2026-12-05-assembly-code/log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5/02a-spot-survey-2.md,
/home/tom/Work/tries/2026-12-05-assembly-code/log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5/02b-seen-r1.md, /home/tom/Work/tries/2026-12-05-assembly-code/log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5/02b-seen-r2.md, /home/tom/Work/tries/2026-12-05-assembly-code/log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5/03-slices.md (S1-S20), /home/tom/Work/tries/2026-12-05-assembly-code/log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5/sky-r3.toml,
/home/tom/Work/tries/2026-12-05-assembly-code/log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5/04-mask-r3.md, the STEERED ROUND block at the end of any
/home/tom/Work/tries/2026-12-05-assembly-code/log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5/lanes/r3s-*.request.md (the three leaders), and the three steered responses:
/home/tom/Work/tries/2026-12-05-assembly-code/log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5/lanes/r3s-binary-star.response.md, r3s-alien-eye.response.md,
r3s-narrowband.response.md. In sky-r3.toml every round-1 and round-2 glimpse is
already a star ("r1 <lane>: <name>", "r2 <lane>: <name>").
1. Place every steered glimpse on all 20 slices (H, T, ?) under [glimpses] in
   /home/tom/Work/tries/2026-12-05-assembly-code/log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5/sky-r3.toml, quoted key "<lane>: <glimpse name>". Keep it valid TOML.
2. Run: python3 /home/tom/Work/tries/2026-12-05-assembly-code/.agents/skills/coronagraph/scripts/darkness.py /home/tom/Work/tries/2026-12-05-assembly-code/log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5/sky-r3.toml --top 20
   and save its output to /home/tom/Work/tries/2026-12-05-assembly-code/log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5/05-darkness-r3s.md.
3. Classify each glimpse using /home/tom/Work/tries/2026-12-05-assembly-code/.agents/skills/coronagraph/references/03-decay-and-glare.md. Check prior
   art FIRST; distance only points. A near copy of one of the three leaders is a
   halo. Flag an "echo" when a glimpse re-finds an earlier glimpse.
   One line of reason, one line of RESIDUE.
4. Stacking: different filters AND different aims (aims are in each lane's
   request file). The shared steering block does not count as a shared aim, but
   say so when convergence looks steering-driven.
5. Copy each lane's "Beats the leaders on:" line verbatim into the candidate
   entry. Do NOT judge those claims; someone else scores them.
6. Biases revealed: what did steering do to the observers (did they chase the
   par lines, re-derive the leaders, or go somewhere new)?
Write /home/tom/Work/tries/2026-12-05-assembly-code/log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5/06-decay-r3s.md with sections: classification table (columns: #,
Glimpse, Distance, Nearest, Class, Stack, Reason, Residue), stacks, candidates
(sketch and specimen copied verbatim, plus the Beats line), biases revealed,
new slices (if any; add them to sky-r3.toml and place everything), favorite hot
pixels. Start it with: Source: [[log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5|coronagraph: AI systems code]]
Return only the file path and a one-line status.
