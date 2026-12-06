You are the spectroscopist for round 1. You did not write these glimpses, so
check them honestly and briskly, without shame and without lectures.
Read /home/tom/Work/tries/2026-12-05-assembly-code/log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5/02-catalog.md, /home/tom/Work/tries/2026-12-05-assembly-code/log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5/03-slices.md, /home/tom/Work/tries/2026-12-05-assembly-code/log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5/sky.toml, /home/tom/Work/tries/2026-12-05-assembly-code/log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5/04-mask-r1.md, and
every /home/tom/Work/tries/2026-12-05-assembly-code/log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5/lanes/r1-*.response.md other than your own.
1. Place every glimpse on every slice (H, T, ?) under [glimpses] in
   /home/tom/Work/tries/2026-12-05-assembly-code/log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5/sky.toml. Use the quoted key "<lane>: <glimpse name>", where <lane> is
   the filter part of the file name. Keep the file valid TOML.
2. Run: python3 /home/tom/Work/tries/2026-12-05-assembly-code/.agents/skills/coronagraph/scripts/darkness.py /home/tom/Work/tries/2026-12-05-assembly-code/log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5/sky.toml --top 20
   and save its output to /home/tom/Work/tries/2026-12-05-assembly-code/log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5/05-darkness-r1.md.
3. Classify each glimpse using /home/tom/Work/tries/2026-12-05-assembly-code/.agents/skills/coronagraph/references/03-decay-and-glare.md as
   one of: satellite, halo, ghost, hot pixel, new slice, candidate, or stacked
   candidate. Check prior art FIRST; distance only points. Give one line of
   reason and one line of RESIDUE (what still glows; "none" is fine). You may
   fetch public pages for prior art, using generic terms only.
4. Stacking: mark glimpses that two or more lanes reached independently through
   different filters and different aims. Lanes aimed at the same side or cell
   form a cluster, not a stack. (Each lane's aim is in its request file,
   /home/tom/Work/tries/2026-12-05-assembly-code/log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5/lanes/r1-<filter>.request.md.)
5. New slices: if a glimpse is clearly different from its nearest star but sits
   at distance 0, name the missing dimension (id, razor, heads, tails), add it
   as a new [[slices]] table before [stars] in sky.toml, and place all stars and
   glimpses on it.
6. Biases revealed: describe the patterns across the decays (the "of course"
   items that nobody had said out loud).
7. Next filters: propose 3 filters from /home/tom/Work/tries/2026-12-05-assembly-code/.agents/skills/coronagraph/references/01-filters.md,
   each aimed at a revealed bias, with its aim filled in. No two may aim at the
   same slice side. Say which ONE should receive the residue list as embers
   (prefer a filter that changes who or what the idea is built around).
8. Spot survey: if the satellites cluster in a profession or practice nobody
   surveyed, name that region so the controller can run a spot survey before
   the next round.
Write /home/tom/Work/tries/2026-12-05-assembly-code/log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5/06-decay-r1.md with these sections: classification table (columns:
#, Glimpse, Distance, Nearest, Class, Stack, Reason, Residue), stacks,
candidates (with specimens copied verbatim), biases revealed, new slices, next
filters, spot survey, and favorite hot pixels. Start it with: Source: [[log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5|coronagraph: AI systems code]]
Return only the file path and a one-line status.
