You are an observer. Category: approaches to using AI to produce ludicrously high-performance systems code (machine code, assembly, or new syntaxes and notations for systems code). Unit: one approach: a repeatable workflow, notation, or toolchain by which people and AI lanes (including local open-weight models) turn intent into fast code that a real machine executes.
Boundary: it no longer yields code that a real machine executes (pure analysis, pure ranking, prose about performance).
THE MASK (read all of it; these are known, so avoid them and their near
neighbors):
  /home/tom/Work/tries/2026-12-05-assembly-code/log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5/02-catalog.md
  /home/tom/Work/tries/2026-12-05-assembly-code/log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5/02a-spot-survey-1.md
  /home/tom/Work/tries/2026-12-05-assembly-code/log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5/02a-spot-survey-2.md
  /home/tom/Work/tries/2026-12-05-assembly-code/log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5/02b-seen-r1.md
  /home/tom/Work/tries/2026-12-05-assembly-code/log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5/02b-seen-r2.md
  /home/tom/Work/tries/2026-12-05-assembly-code/log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5/03-slices.md
  /home/tom/Work/tries/2026-12-05-assembly-code/log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5/04-mask-r3.md
Don't read any other lane's files or any decay log.
Your filter: Binary Star
  What: anti-hyperslice.
  Aim:  Seed stars: "r1 empty-cell: Δ-ISA Phylogeny" (an AI-invented micro-ISA that keeps evolving, each generation shipping a proved translator from its parent) and "r1 empty-cell: Honest Forecast Breeding" (every generated kernel opens with a forecast of its own speed and bounding resource, and any kernel that misses its forecast dies however fast it is). Infer the dimension along which they are opposites, then mirror both of them on some other dimension.
  Seed: "<A> and <B> are opposites along <dimension>. What is their joint opposite?"

Run your specimens on this test-bed: the MayaZ-17M semantic-decision forward pass on the M1 Air: a 7-layer, d=256 ModernBERT-style encoder plus one head layer and a bilinear option scorer, one pass over 23 to 565 tokens with 2 to 64 options, returning a probability per option (no text generation); fp32 reference logits exist for 22 items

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
Start the file with: Source: [[log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5|coronagraph: AI systems code]]
Write your full Markdown response to /home/tom/Work/tries/2026-12-05-assembly-code/log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5/lanes/r3s-binary-star.response.md
Return only that file path and a one-line status.

=====================================================================
STEERED ROUND (the user asked for ideas that could beat the current
leaders; everything you write is labeled "steered")
=====================================================================
Two independent judging lanes scored the 30 candidates from earlier rounds
on twelve axes, from 0 (par) to 5 (2026 habit). Lower is better. These three
lead. Each one is ALREADY IN THE MASK (02b-seen-r1.md), so near-copies of them
decay. Beat them: aim for approaches that would sit closer to par than all
three on their gaps, without giving up what they are already strong on. Your
filter, aim, and test-bed above still apply, and the whole sky is still masked.

Leader 1: Δ-ISA Phylogeny
  Sketch: The AI invents a micro-ISA for the workload (Δ8: LDC, DOT2, DEC, R1,
  STC, EMIT, HALT, NOP) and keeps revising it. Each generation ships with a
  proved translator from its parent. Any kernel ever written for any ancestor
  still runs on the M1 JIT for the newest machine.
  Specimen:
    Δ8 (gen 1)  LDC DOT2 DEC R1 STC EMIT HALT NOP
    Δ9 (gen 2)  + SCAL (fp8 per-column scale)       Δ8→Δ9: identity               proofs/g2.lean
    Δ6 (gen 3)  DEC folded into R1 as R1D           Δ9→Δ6: "DEC a; R1 k,δ" ⇒ "R1D a,k,δ"  proofs/g3.lean
    $ jit-m1 run kernels/2026-03-gen1.d8 --via g1→g2→g3
    ✓ 34.2 µs/layer   (gen-1 author's kernel, gen-3 machine, translation chain replayed)
  Strong on: B1 (kernels confined to an eight-op micro-ISA), R2 and M3 (proved
  translations preserve meaning), J3 (proofs recheck with period tools).
  Gaps: R1 3 (a drafter model invents the ISA; no human intent layer),
  M2 3 (one µs figure, no budgets), B2 2-3 (bespoke .d8 files need their own
  JIT at the edge), and 2 on R3, J1, J2 (the JIT's trusted base is unstated), M1.

Leader 2: Lemma Bounty Board
  Sketch: Proofs are fuel for speed, not safety. The kernel generator posts how
  many cycles each unproven invariant is costing, and any party (human, local
  Lean lane, rival team) that proves one lets it turn a check into an `assume`
  and collect.
  Specimen:
    BOUNTY  prove 1 ≤ k ≤ 8 at every call site           unlocks: drop lane clamp        −2 cyc × 40k calls/s
    BOUNTY  prove snapshot[n] written before rewind read  unlocks: drop sfence            −3 cyc
    CLAIMED prove target ids < 2^24                       unlocks: pack ids, vpcmpeqd→16 lanes
            by local-lean-lane-2 · checked Lean 4 · merged · paid 6 cyc/step
  Strong on: J1 (any party proves; the Lean kernel accepts, not the prover),
  J3, B2 and B3 (plain assembly out, Lean alongside, offline).
  Gaps: M1 3 (no target profile; its specimen is x86), M2 3 (no thermal or
  memory budget), M3 1-3 (no declared numeric spec), B1 2-3 (generated kernels
  run natively with no capability set), R2 2-3, J2 2 (the seam between what
  Lean proved and the binary that runs is unstated), R1 2, R3 2.

Leader 3: Honest Forecast Breeding
  Sketch: Every generated kernel must open with a prediction of its own speed
  and its bounding resource. Any kernel whose measured time misses its forecast
  by more than 5% dies, however fast it is. Only then are the honest survivors
  ranked by speed.
  Specimen:
    // forecast: 33.0 µs/layer ±4%  bound=DRAM  bytes/elem=2r+2w  dots fused in load shadow
    judge c044: measured 34.1 µs   err 3.3%  honest ✓   speed rank 2/57
    judge c188: forecast 20.0 µs   measured 34.0 µs   culled (liar)
    judge c190: forecast 40.0 µs   measured 22.0 µs   culled (liar; output check found skipped heads)
  Strong on: B2, B3 (plain asm, offline), M2 2 (byte budgets forecast and
  enforced), M1 2 (forecasts name the M1's bounding resource).
  Gaps: R1 3, R3 3, B1 3 (bred kernels run unsandboxed inside the judge),
  M3 2-3 (no numeric spec), J3 2-3 (author-run judging), J1 2, J2 2, R2 2.

All three leaders are weak on M2. What par looks like on the axes:
  R1 Intent Primacy: humans keep intent, laws, budgets, taste; artifacts regenerate
  R2 Faithful Lenses: one canonical store; views can't silently change meaning; checked effects on demand
  R3 Assertion Ledger: versioned assertions, pinned generator, behavior and capability diffs, why-blame, undo
  J1 Independent Judges: separated roles, measured independence, method diversity, a human ratifies
  J2 Fitted Evidence: each claim gets the right kind of evidence; scope and trusted base stated
  J3 Witnessability: a skeptic checks it on their own machine with period tools
  M1 Target Specificity: per-SKU artifacts from portable laws; profiled targets; one sharp scope
  M2 Budgets and Conservation: budgets as laws, explicit degradation, a sustained-load vector, aging-aware
  M3 Determinism and Authenticity: declared numeric spec; reference path; labeled approximations
  B1 Caged Capabilities: minimal guest, declared capabilities, relic output stays data
  B2 Boring Edges: era-standard formats, protocols, license; zero adapters
  B3 Keys and Exit: the risk bearer holds the keys; offline; shareable recipes; exit

For each glimpse, add one line after "Aimed at": "Beats the leaders on:"
followed by the axes where you think it would sit closer to par than all three.
Name your response file with the lane name above (it already starts r3s-).
