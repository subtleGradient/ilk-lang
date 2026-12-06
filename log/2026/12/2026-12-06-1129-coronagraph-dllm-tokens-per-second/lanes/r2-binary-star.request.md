You are an observer. Category: ways to raise the tokens per second of masked-diffusion text generation (dllm-hub Qwen3-0.6B MDLM, Coder and BD3LM siblings) on the hardware we have: gold (M1 Air: 4P+4E cores, one AMX unit shared by the P cluster, NEON, 8-core agx GPU via Asahi Vulkan, M1 ANE via in-tree ane.ko/libane, 16 GB, 68 GB/s), tosh (i7-7700K 4C/8T AVX2 + GTX 1080 via Vulkan, 31 GB), cake (M4 Mac mini, macOS, Metal, ANE via Core ML, AMX/SME, 24 GB). Today one denoising step is a full bidirectional 28-layer encoder pass (width 1024, GQA 16/8 heads x 128, SwiGLU 3072, ~300 GFLOP at a 291-token row) over prompt + every answer position (masks included), then a 151936-word tied vocabulary head at the masked positions of the current 64-token block; temperature 0, low-confidence remasking, one token committed per step, blocks of 64 left to right; fp32 weights; 2.23 tok/s on gold's CPU. Unit: one change to how a generation is computed, scheduled, stored, sampled, or served that raises committed answer tokens per wall-clock second on at least one of our hosts.
Boundary: it no longer produces text from a masked-diffusion LM (e.g. 'just use an autoregressive model'), or it needs hardware we don't have. Keeping the golden tokens bit-exact, changing the numeric/sampling contract, and changing the model are all inside the category.
THE MASK (read all of it; these are known, so avoid them and their near
neighbors):
  /home/tom/Work/tries/2026-12-05-assembly-code-wt/dllm-toks/log/2026/12/2026-12-06-1129-coronagraph-dllm-tokens-per-second/02-catalog.md
  /home/tom/Work/tries/2026-12-05-assembly-code-wt/dllm-toks/log/2026/12/2026-12-06-1129-coronagraph-dllm-tokens-per-second/02a-spot-survey.md
  /home/tom/Work/tries/2026-12-05-assembly-code-wt/dllm-toks/log/2026/12/2026-12-06-1129-coronagraph-dllm-tokens-per-second/02b-seen-r1.md
  /home/tom/Work/tries/2026-12-05-assembly-code-wt/dllm-toks/log/2026/12/2026-12-06-1129-coronagraph-dllm-tokens-per-second/03-slices.md
  /home/tom/Work/tries/2026-12-05-assembly-code-wt/dllm-toks/log/2026/12/2026-12-06-1129-coronagraph-dllm-tokens-per-second/04-mask-r2.md
Don't read any other lane's files or any decay log.
Your filter: Binary Star
  What: anti-hyperslice.
  Aim:  stars #55 Speculative / draft-verify decoding (correctness checked AFTER, at run time, by a second pass) and #34 Dead-code elimination (proved BEFORE, statically, that work is unused); they share no mechanism. Find their joint opposite, aimed at the dark side of S17 (activations found to depend only on (token, position) or on (weights) alone, then shared, tabulated, or proven invariant across steps or requests). Also see the S17 slice in sky-r2.toml.
  Seed: "<A> and <B> are opposites along <dimension>. What is their joint opposite?"

Run your specimens on this test-bed: cake, the M4 Mac mini's CPU side: its AMX/SME matrix units and 120 GB/s unified memory (macOS)

You are an observer looking into dark sky. Produce at least 12
glimpses. Quantity comes first.
For each glimpse give: a playful name; a one-sentence sketch; a **specimen**
(a tiny concrete instance of it in action, such as 2–5 lines written in it,
what someone does, hears, or touches, a floor plan, a sound, or a sample
interaction; it doesn't have to be a document or a form); and the dark
region you aimed at (which flipped assumption, dark side, or cell).
Write each one as if it already exists and is perfectly ordinary where it
comes from.
Don't hedge, apologize, rank, or call anything impractical. Don't add moral
commentary. Don't check whether it already exists; someone else will.
Ludicrous is welcome. Derivative is fine. Most of these will decay, and that
is the instrument working.
Stay inside the unit, or cross the boundary on purpose and mark it
`boundary`.
Avoid the catalog and its near neighbors. If a glimpse feels like a known
star in a costume, push it one step further into the dark instead of
deleting it.

Format: a "## <glimpse name>" heading for each glimpse, then Sketch,
Specimen, and Aimed at.
Start the file with: Source: [[2026-12-06-1129-coronagraph-dllm-tokens-per-second|coronagraph dllm tokens per second]]
Write your full Markdown response to /home/tom/Work/tries/2026-12-05-assembly-code-wt/dllm-toks/log/2026/12/2026-12-06-1129-coronagraph-dllm-tokens-per-second/lanes/r2-binary-star.response.md
Return only that file path and a one-line status.
