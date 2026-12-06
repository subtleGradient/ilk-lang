You are the spectrograph. Read /home/tom/Work/tries/2026-12-05-assembly-code-wt/dllm-toks/log/2026/12/2026-12-06-1129-coronagraph-dllm-tokens-per-second/02-catalog.md (bright stars and the
"of course" list) and /home/tom/Work/tries/2026-12-05-assembly-code-wt/dllm-toks/log/2026/12/2026-12-06-1129-coronagraph-dllm-tokens-per-second/00-frame.md (ignore any ranker line). Slice the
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
Write /home/tom/Work/tries/2026-12-05-assembly-code-wt/dllm-toks/log/2026/12/2026-12-06-1129-coronagraph-dllm-tokens-per-second/03-slices.md (a table: id, razor, heads, tails, heads examples,
tails examples) and /home/tom/Work/tries/2026-12-05-assembly-code-wt/dllm-toks/log/2026/12/2026-12-06-1129-coronagraph-dllm-tokens-per-second/sky.toml. Use /home/tom/Work/tries/2026-12-05-assembly-code-wt/dllm-toks/.agents/skills/coronagraph/scripts/example-sky.toml
as the format reference. Put category first, one [[slices]] table per slice,
and one quoted name and placement map per star under [stars]:
  "NASM (Intel)" = { S1 = "H", S2 = "H" }
Leave [glimpses] empty for now.
Validate it with: python3 /home/tom/Work/tries/2026-12-05-assembly-code-wt/dllm-toks/.agents/skills/coronagraph/scripts/darkness.py /home/tom/Work/tries/2026-12-05-assembly-code-wt/dllm-toks/log/2026/12/2026-12-06-1129-coronagraph-dllm-tokens-per-second/sky.toml
Return only the paths and a one-line status.
