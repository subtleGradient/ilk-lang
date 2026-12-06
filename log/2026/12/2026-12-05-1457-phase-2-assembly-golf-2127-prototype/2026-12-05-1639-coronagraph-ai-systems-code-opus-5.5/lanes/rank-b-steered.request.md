Ranker lane b, steered re-rank. Same skill, same frame, same rules as your
first pass (rank-b.request.md). Keep your own calibration. You still must not
open any file of the other rater (rank-a/rank-b, 07-rank-*, .rank-*.json other
than your own) or 07-rank-agreement.md.

Controls (the previous winners, tied at the top across two raters):
- C1 = "empty-cell: Δ-ISA Phylogeny"
- C2 = "rorys-six: Lemma Bounty Board"
Copy YOUR OWN scores, bites, ob and vetoes for these two from your
.rank-b.json unchanged. Do not re-score them.

Alternatives: the "Stacks" and "Candidates" sections of /home/tom/Work/tries/2026-12-05-assembly-code/log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5/06-decay-r3s.md.
Everything there is from a STEERED round: the observers saw the leaders, the
axes they were strong on, their gaps, and each axis's par line. Each candidate
carries the observer's own "Beats the leaders on:" line. That line is a claim,
not evidence. Score the specimen, as you did before. A stacked candidate is ONE
alternative ("stack s-<letter>: <core>", scored on its strongest member). Take
them in REVERSE order (last candidate first, stacks last), to dampen order effects. Read only those sections; do not read observer response files.

Outputs (inside /home/tom/Work/tries/2026-12-05-assembly-code/log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5):
1. .rank-b-steered.json in orient.py's format (controls C1, C2; candidates
   S01, S02, ...), all 12 axes scored and bitten (under 15 words each).
2. python3 /home/tom/Work/tries/2026-12-05-assembly-code/.agents/skills/assembly-golf-2127/scripts/orient.py /home/tom/Work/tries/2026-12-05-assembly-code/log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5/.rank-b-steered.json > /home/tom/Work/tries/2026-12-05-assembly-code/log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5/07-rank-b-steered.orient.txt
3. 07-rank-b-steered.md, starting with: Source: [[log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5|coronagraph: AI systems code]]
   Sections: envelope (any OB and its nearest in-bounds mutation); firewall;
   ranking table (rank, id, alternative, pairwise wins, strong-tier strokes,
   total, vetoes); for EVERY candidate that beats both controls (or the top
   three if none does): the full 12-axis table against C1 and against C2 in
   the skill's output contract, hinge axes, won on, remaining gaps, and one
   in-bounds mutation; then which "Beats the leaders on" claims held up and
   which didn't (one line each); release decision line.
Return only the path of 07-rank-b-steered.md and a one-line status naming
your top three and whether anything beat both controls.
