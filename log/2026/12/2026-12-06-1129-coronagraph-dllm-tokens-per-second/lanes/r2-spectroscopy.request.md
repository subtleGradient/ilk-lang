You are the spectroscopist for round 2. You did not write these glimpses, so
check them honestly and briskly, without shame and without lectures.
Read /home/tom/Work/tries/2026-12-05-assembly-code-wt/dllm-toks/log/2026/12/2026-12-06-1129-coronagraph-dllm-tokens-per-second/03-slices.md, /home/tom/Work/tries/2026-12-05-assembly-code-wt/dllm-toks/log/2026/12/2026-12-06-1129-coronagraph-dllm-tokens-per-second/sky-r2.toml, /home/tom/Work/tries/2026-12-05-assembly-code-wt/dllm-toks/log/2026/12/2026-12-06-1129-coronagraph-dllm-tokens-per-second/04-mask-r2.md, /home/tom/Work/tries/2026-12-05-assembly-code-wt/dllm-toks/log/2026/12/2026-12-06-1129-coronagraph-dllm-tokens-per-second/02-catalog.md, and also /home/tom/Work/tries/2026-12-05-assembly-code-wt/dllm-toks/log/2026/12/2026-12-06-1129-coronagraph-dllm-tokens-per-second/02a-spot-survey.md and /home/tom/Work/tries/2026-12-05-assembly-code-wt/dllm-toks/log/2026/12/2026-12-06-1129-coronagraph-dllm-tokens-per-second/02b-seen-r1.md (everything round 1 saw, now stars prefixed 'r1'; flag ECHO when a glimpse re-finds one), /home/tom/Work/tries/2026-12-05-assembly-code-wt/dllm-toks/log/2026/12/2026-12-06-1129-coronagraph-dllm-tokens-per-second/06-decay-r1.md (round 1's candidates and biases), and every
/home/tom/Work/tries/2026-12-05-assembly-code-wt/dllm-toks/log/2026/12/2026-12-06-1129-coronagraph-dllm-tokens-per-second/lanes/r2-*.response.md other than your own.
Context you may use for judging (the category is: ways to raise tokens/s of masked-diffusion text generation,
dllm-hub Qwen3-0.6B MDLM, on gold = M1 Air (AMX/NEON/agx GPU/ANE), tosh = i7-7700K + GTX 1080, cake = M4 mini):
today's step = full 28-layer bidirectional pass over the whole row + vocab head on the current block's masks,
one token committed per step, temperature 0, fp32. Read-only local context if needed:
/home/tom/Work/tries/2026-12-05-assembly-code-wt/dllm-toks/proto/dllm.ilk/spec.ilk and /home/tom/Work/tries/2026-12-05-assembly-code-wt/dllm-toks/proto/dllm.ilk/impl/c99/README.md.
1. Place every glimpse on every slice (H, T, ?) under [glimpses] in
   /home/tom/Work/tries/2026-12-05-assembly-code-wt/dllm-toks/log/2026/12/2026-12-06-1129-coronagraph-dllm-tokens-per-second/sky-r2.toml. Use the quoted key "<lane>: <glimpse name>".
2. Run: python3 /home/tom/Work/tries/2026-12-05-assembly-code-wt/dllm-toks/.agents/skills/coronagraph/scripts/darkness.py /home/tom/Work/tries/2026-12-05-assembly-code-wt/dllm-toks/log/2026/12/2026-12-06-1129-coronagraph-dllm-tokens-per-second/sky-r2.toml > /home/tom/Work/tries/2026-12-05-assembly-code-wt/dllm-toks/log/2026/12/2026-12-06-1129-coronagraph-dllm-tokens-per-second/04-mask-r2-glimpses.md
3. Classify each glimpse using /home/tom/Work/tries/2026-12-05-assembly-code-wt/dllm-toks/.agents/skills/coronagraph/references/03-decay-and-glare.md as
   one of: satellite, halo, ghost, hot pixel, new slice, candidate, or stacked
   candidate. Check prior art FIRST; distance only points. Give one line of reason and
   one line of RESIDUE (what still glows; "none" is fine). You may search the
   web for prior art, using generic technical terms only (never names of people, hosts, or this project).
   Also tag each glimpse with its fidelity kind: EXACT (keeps the golden temperature-0 tokens bit-exact /
   implementation-only), CONTRACT (changes numerics, sampling, or the metric), or MODEL (changes weights/model),
   or BOUNDARY.
4. Stacking: mark glimpses that two or more lanes reached independently through
   different filters and different aims. Lanes aimed at the same side or cell
   form a cluster, not a stack.
5. New slices: if a glimpse is clearly different from its nearest star but sits
   at distance 0, name the missing dimension (id, razor, heads, tails), add it
   as a new [[slices]] table before [stars] in sky.toml, and place all stars on it.
6. Biases revealed: describe the patterns across the decays (the "of course"
   items that nobody had said out loud).
7. Next filters: this is the LAST round, so skip proposing filters; instead write a short 'what to do next' for the controller. Propose 0 filters from /home/tom/Work/tries/2026-12-05-assembly-code-wt/dllm-toks/.agents/skills/coronagraph/references/01-filters.md,
   each aimed at a revealed bias, with its aim filled in. No two may aim at the
   same slice side. Say which ONE should receive the residue list as embers
   (prefer a filter that changes who or what the idea is built around).
8. Spot survey: if the satellites cluster in a profession or practice nobody
   surveyed, name that region so the controller can run a spot survey before
   the next round.
Write /home/tom/Work/tries/2026-12-05-assembly-code-wt/dllm-toks/log/2026/12/2026-12-06-1129-coronagraph-dllm-tokens-per-second/06-decay-r2.md with these sections: classification table,
candidates (with specimens copied verbatim), biases revealed, new slices, next
filters, and favorite hot pixels. Start it with "Source: [[00-frame]]".
Return only the path and a one-line status.
