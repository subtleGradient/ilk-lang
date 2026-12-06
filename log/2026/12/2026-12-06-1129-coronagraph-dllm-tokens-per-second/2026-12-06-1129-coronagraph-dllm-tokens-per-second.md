Source: [[.tasks/task-dllm-max-tokens-per-second|task-dllm-max-tokens-per-second]] · report: [[proto/notes/2026-12-06-dllm-tokens-per-second|dllm tokens per second]]

# Coronagraph: ways to raise tokens/s of masked-diffusion text generation on our hardware

Frame: unit = one change to how a generation is computed, scheduled, stored, sampled, or served that raises committed
answer tokens/s on gold, tosh, or cake · boundary = no longer text from a masked-diffusion LM, or hardware we lack ·
size Standard · 2 rounds · isolation **full** (every lane a separate `claude -p` process, Opus 5.5) · [[00-frame]]

Sky: 77 catalog stars + 17 spot-survey stars · 16 slices, then S17 (input dependence) and S18 (commit selection) added
by spectroscopy · fish-water edges: S17 after round 1 (no star on its dark side), S18 after round 2 (2 %) ·
darkest sides aimed at: S7, S14, S5, S9, S13, S15, S1, S10 (round 1); S17, S8, S3×S4 (round 2) · 12 surprising cells,
3 used · 140 glimpses (88 + 52) · lane lineage: **one model lineage**, so every stack is "same weights" evidence.

Files: [[02-catalog]] · [[02a-spot-survey]] · [[02b-seen-r1]] · [[03-slices]] · `sky.toml` · `sky-r2.toml` ·
[[04-mask-r1]] · [[04-mask-r2]] · [[04-mask-r1-glimpses]] · [[04-mask-r2-glimpses]] · [[06-decay-r1]] · [[06-decay-r2]] ·
`lanes/` (every request and verbatim response).

Test-beds, one per observer lane: gold CPU (AMX+NEON) · tosh GTX 1080 Vulkan · gold M1 ANE · gold agx GPU · cake M4
(round 1); cake AMX/SME · gold AMX alone · tosh i7-7700K + GTX 1080 (round 2).

## Candidates (ordered by darkness, not value)

| # | Glimpse | Dark region | Nearest star (distance) | Seen by | Class · fidelity |
|---|---|---|---|---|---|
| 1 | **Stack A: `[MASK]` rows are (token, position) functions at layer 0** (Ringing Up · Aliased Masks · Mask Twins) | S17 tails (new fish-water edge), S9/S2 tails | #34 dead-code elimination, #36 ToMe (0.5–2.5) | distant-organ, wrong-medium, empty-cell | stacked candidate · EXACT |
| 2 | **Pre-printed Forms**: a prompt-independent activation prior for mask rows, cross-request | S9 × S17 tails | spot cross-request caching (2) | distant-organ (Empty-Prompt Ghost rhymes) | candidate · CONTRACT |
| 3 | **Stack B: reader-paced generation** (Lazy Ending · Pay-on-Read · Lazy Directory) | S14 × S15 tails | #50 early stop at EOS, #51 dynamic length (1–2) | fish-water-flip, rorys-six, wrong-medium | stacked candidate · CONTRACT (metric) |
| 4 | **Horizon Constant**: a certified bound rules positions out of the commit ranking, so their head scan is skipped | S18 tails (new, faintest side), S17 | #39 head only on likely positions, #40 logit reuse (1) | binary-star | candidate · EXACT |
| 5 | **Stack C: margin certificates license cheaper compute** (Margin Notary · Catchwords) | S2/S3 × S4 tails | #41 early exit, #58 mixed-precision refinement (1) | empty-cell, distant-organ | stacked candidate · EXACT\* (only if the bound is a proof and covers the position choice) |

### 1 · Stack A (EXACT)
Every answer position starts as the same `[MASK]` embedding, so layer 0's RMSNorm and its q/k/v projection are the
same for every prompt; only RoPE separates them. Computed once (or tabulated per position), they are bit-exact.
```
step 12  row=291  masks=227
L0 qkv gemm: M=64 distinct rows + 1 twin row  (was M=291)
rope: 227 views of row #twin, rotated by pos
```
Residue: "find more (token, position)-only work". Round 2 showed it stops at layer 0: from layer 1 on, every row hears
every commit. Honest size: about 1 % of a step (layer 0 is 1/28 of the encoder; the q/k/v gemm is a quarter of it).

### 2 · Pre-printed Forms (CONTRACT)
For each row-length bucket, store the answer region's activations from an empty-prompt run; a request starts its mask
rows from them and runs only the upper layers fresh.
```
forms/len320.f16   : masked-row activations, layers 0..13, empty prompt
request (prompt 227 toks): prompt rows full 28 layers; masked rows layer 14..27
```
The specimen's agreement figure was invented. Round 2's "Tide Tables" adds: far-from-frontier masks may be nearly
context-free, which is measurable.

### 3 · Stack B (CONTRACT, metric)
The consumer's reads drive which positions get firmed and when the answer stops; nobody computes tokens nobody reads.
```
agent> read lines 1-4 of answer#12      → cake spends 3 steps firming pos 0..41
agent> grep "fn main" answer#12          → pos 120..131 firmed, 2 steps
agent> done (never read 42..119)         → 78 positions never firmed, 0 steps
```
It does not raise committed tokens/s; it redefines "done". It owns that openly, which is why it survived.

### 4 · Horizon Constant (EXACT)
The head is linear: with Lmax = max‖e_v‖ and r = ‖h_p − h_ref‖, conf_p ≤ exp(zl_ref − lse_ref + 2·Lmax·r). A position
whose ceiling is below the best confidence already scored this step can never commit, so its 151936-row scan is dead.
```
step 3: masks 61; inside ball 48 -> head skipped (ceiling 0.0042 < current best 0.37)
head rows 61 -> 13
```
The certificate covers the cross-position ranking (the gap round 1 found in every other "exact" glimpse). Priced by
the prototype `proto/bench/dllm_toks/hz.py`: **dead**. A masked position's final state moves ‖Δh‖ ≈ 4.5–7.9 per
step (Lmax = 1.39), 12–22 nats of slack, so 27 of 8064 head rows were certifiably skippable.

### 5 · Stack C (EXACT\*)
```
pos 143  margin 9.81  remaining-bound(L22..L27) 3.07  -> NOTARIZED at L21, token 'return'
pos 233  top1 " value" top2 " val"  margin 0.08 < bound 0.31 -> CPU fp32 replay
```
Exact only with a rigorous bound; transformer Lipschitz bounds are loose by orders of magnitude, so it likely never
fires. Kept for the idea that the certificate must cover *which position commits*.

## What the mask taught us about our own eyes

- **Fish-water edges.** S17 (activations that depend only on (token, position)) had no star; Stack A broke it, and
  round 2 showed the edge is narrow (layer 0 only). S18 (positions settled without scoring) is the faintest side left.
- **Biases revealed by decay:**
  - "Of course a second engine is idle": cross-step overlap on one compute-bound host buys nothing; on gold the
    P-cluster shares one AMX (the profile confirms: gemm time is flat from 1 to 4 threads).
  - Draft-then-verify (#55) is an attractor: every quality-keeping "revise after commit" glimpse decayed into it.
  - "Exact" meant per-position argmax: low-confidence remasking also ranks positions by max probability, which needs
    the whole partition function. Only Horizon Constant bounds both.
  - Classic large-vocabulary NLP (class/adaptive softmax, shortlists, copy) and 2000s GPGPU folklore were invisible to
    the catalog (spot-surveyed between rounds).
  - "Of course mask rows stay context-free" above layer 0: false under bidirectional attention.
  - "Passing the golden corpus means exact": a corpus is evidence, not proof.
  - Invented numbers in specimens read as measurements; none of them were.
- **New slices:** S17 · input dependence; S18 · commit selection.

## Decay log (brief, unashamed)

Round 1: 59 satellites, 15 halos, 2 ghosts, 3 hot pixels, 9 candidates. Round 2: 33 satellites (19 ECHOes), 15
halos, 3 hot pixels, 1 candidate. Satellites clustered in Fast-dLLM/dKV-style caching, draft-verify, classic output
layers, GPGPU folklore, async image-diffusion serving, and PTQ reparameterization folklore.
Favorite hot pixels: **The Three-Host Jury** ("green-green-green clicks like a turnstile"), **Confidence Sonata** (a
human ear in the commit loop: the category's edge), **Weights' Own Answer** (subtracting a constant from a linear map),
**Zero Lanes for Turbo** (dodging an AVX licence by zeroing operands).
Hallways: Confidence Sonata (no commit policy can wait on a person).

## Ranking handoff

No independent ranker lane: the task's own sort (expected speedup per unit of effort, split into implementation-only,
contract change, model change) was applied by the controller **after** the finder chart, over the bright stars and
these candidates together, with the profile and prototype timings as evidence. The round-2 spectroscopist's honest
read agrees with it: nothing that survived two rounds is larger than the bright stars (#45 threshold parallel
decoding, #27/#28 caches, #65 BD3LM, #67 batching); the dark sky yielded few-percent EXACT trims and one certified
idea. Shortlist, timings and follow-up tasks: [[proto/notes/2026-12-06-dllm-tokens-per-second|the report]].

| darkness order | task-sort position | quadrant |
|---|---|---|
| 1 Stack A | small EXACT trim (~1 %) | dark, low |
| 2 Pre-printed Forms | contract; unmeasured; its family (dual cache) measured 2.3–3.2× | dark, unknown |
| 3 Stack B | metric change; not tokens/s | dark, out of frame |
| 4 Horizon Constant | dead (0.3 % of head rows skippable) | dark, low |
| 5 Stack C | unlikely to fire | dark, low |
| control: #45 threshold parallel decoding | contract; k = 2 measured 2.0× with worse text | lit, high |
| (bright) #28 dual cache | top contract lever: 2.3–3.2× measured | lit, high |
