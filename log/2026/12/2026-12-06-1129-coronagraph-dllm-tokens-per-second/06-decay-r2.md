Source: [[00-frame]] · [[03-slices]] · [[04-mask-r2]] · [[04-mask-r2-glimpses]] · [[06-decay-r1]] · [[02b-seen-r1]] · [[02a-spot-survey]]

# Decay, round 2 (last round)

52 glimpses from 3 lanes: binary-star 16 (aimed at S17 tails), narrowband 17 (aimed at S8 tails through S2=H × S8=T), and role-reversal 19 (aimed at S3=T × S4=T, carrying round 1's embers). All 52 are placed under `[glimpses]` in `sky-r2.toml`. One new slice was added, **S18 · commit selection**; see "New slices". The darkness report is [`04-mask-r2-glimpses.md`](04-mask-r2-glimpses.md), rerun after S18 was added.

Totals: 33 satellites, 15 halos, 0 ghosts, 3 hot pixels, 1 candidate, 0 stacks, and 1 new slice. 19 glimpses are flagged **ECHO** because they re-find a round-1 glimpse.
Every lane is one model lineage (Opus 5.5), so agreement between lanes is "same weights" evidence.

Fidelity: **EXACT** keeps the golden temperature-0 tokens bit-exact (implementation-only). **CONTRACT** changes numerics, sampling, or the metric. **MODEL** changes the weights or the model. **BOUNDARY** leaves the frame's unit.
EXACT\* means exact only for the per-position argmax. Low-confidence remasking also ranks positions by max softmax probability, which needs the full 151936-word partition function or a certified bound on it.
A glimpse that only passes on the golden corpus is tagged CONTRACT, not EXACT. Passing a corpus is evidence, not a guarantee.

## Classification table

d = distance in [`04-mask-r2-glimpses.md`](04-mask-r2-glimpses.md), after S18 was added.

| # | Glimpse | d | Class | Fid. | Reason | Residue |
|---|---|---|---|---|---|---|
| 1 | binary-star: Clean Pages Don't Compute | 1 | halo · ECHO r1 Aliased Masks | EXACT | Page-level dirty tracking is used as a memo key (Stack A through the MMU). Bidirectional attention dirties every row from layer 1 up, so "L14 14 clean" can't happen. | Only layer-0 per-row tiles can stay clean. |
| 2 | binary-star: Post-Mortem Linker | 1 | satellite · ECHO Stack A | EXACT | Value profiling and profile-guided specialization. A trace is not a proof, and its "L1.attn == f(MASK,pos)" is false under bidirectional attention. | none |
| 3 | binary-star: Tide Tables | 0 | halo · ECHO r1 Pre-printed Forms | CONTRACT | An approximate prompt-independent mask prior, keyed by distance to the frontier. | Mask rows far from the frontier may be nearly context-free. This can be measured. |
| 4 | binary-star: Ballast Channels | 2 | satellite | CONTRACT | Massive activations act as fixed biases and can be replaced by constants (massive-activation literature). Dropping 2 of 1024 K rows saves 0.2%. | none |
| 5 | binary-star: Unconditional Tokens | 1 | satellite · ECHO r1 Cheater Squares | CONTRACT | Forced-token / jump-forward decoding, with a census in place of a grammar. The specimen's two "free" tokens are chat-template prompt tokens. | none |
| 6 | binary-star: Sleeping Masks | 2 | satellite | MODEL | Asymmetric encoders in which mask tokens skip the encoder (MAE). For dLLMs, E2D2's encoder over clean tokens plus a light decoder over noised tokens. | none |
| 7 | binary-star: Canary Layer | 0.5 | satellite · ECHO r1 Rows That Didn't Hear Anything | CONTRACT | A shallow-layer drift test that decides whether to refresh cached features (Elastic-Cache / dKV-Cache). A bit-equal L0 row does not make L1+ unchanged, because its keys changed. | none |
| 8 | binary-star: Twin Offsets | 0 | halo · ECHO r1 Mask Twins | CONTRACT | Mask Twins plus a position-delta table. Above layer 0 the deltas depend on context. | none |
| 9 | binary-star: Silent Neuron Register | 1 | satellite | CONTRACT | Activation-sparsity prediction (Deja Vu, PowerInfer hot/cold neurons). SiLU never gives exactly zero, and the register is learned from history, not proved. | none |
| 10 | binary-star: Horizon Constant | 1 | **candidate** | EXACT | No prior art found for a certified bound that excludes whole positions from the commit ranking. #39 does this heuristically, and dLLM skip rules use thresholds. | — |
| 11 | binary-star: Hull Over All Prompts | 1 | satellite · ECHO Stack A | EXACT | Abstract interpretation for network verification (zonotope/DeepPoly, transformer variants). Its own specimen shows the box blowing up after L0, which leaves Stack A. | none |
| 12 | binary-star: Rumor Mill | 2 | satellite · ECHO r1 Gossip Commits / Night Shift Trajectories | CONTRACT | Cross-request approximate activation caching. The widened key is exact only at layer 0. | none |
| 13 | binary-star: Weights' Own Answer | 2.5 | hot pixel · ECHO r1 Empty-Prompt Ghost | CONTRACT | The head is linear: E·h = E·h_prior + E·Δ, so subtracting the prior saves nothing. The residual's support can't be known without computing it. | none |
| 14 | binary-star: Ledger of Absent Influence | 1.5 | halo | CONTRACT | #37 attention-key eviction with an ulp argument. Many sub-ulp terms can still round the sum, and "max ever seen" is not a bound. | none |
| 15 | binary-star: Second Opinion from the Future | 2.5 | satellite · ECHO r1 Prompt Baked into SPIR-V | EXACT | Prefill while the user types. | none |
| 16 | binary-star: Fixed-Point Shrine | 2.5 | halo · ECHO r1 Pre-printed Forms | BOUNDARY | Pre-printed Forms plus a learned correction network (spot Clockwork Adaptor). | none |
| 17 | narrowband: Hemmed to the Tile Line | 0 | satellite | CONTRACT | Pad-to-multiple-of-tile, plus #42 trimming. | **The ragged tail tile is already paid for**: a step costs ceil(row/16) AMX tiles, so up to 15 rows are free. They could be filled with extra masks or a longer block. |
| 18 | narrowband: Hanzi Brief | 0 | halo | CONTRACT | #42 by translation. The translator costs more than the 1.4% it saves. | none |
| 19 | narrowband: Tab Recompressor | 0 | satellite | CONTRACT | Code-formatting and identifier minification to cut prompt tokens. | none |
| 20 | narrowband: Two-Tone Row | 1 | halo | CONTRACT | #13 split by row (precision for the prompt and for decode set separately, as in token-wise mixed-precision serving). | Precision as a property of a row's role (prompt / committed / far mask). |
| 21 | narrowband: Context-Distilled Weights | 1.5 | satellite | MODEL | Context distillation. | none |
| 22 | narrowband: Self-Paraphrase Handoff | 0.5 | satellite | CONTRACT | #42 by self-summarization, with rephrase-then-answer prompting and gist tokens as relatives. | none |
| 23 | narrowband: Bag Row | 0.5 | hot pixel | CONTRACT | Untrained mean-pooled rows are an input the model has never read. With training it becomes gist/ICAE soft-prompt compression. | none |
| 24 | narrowband: Prompt Sandwich | 1 | satellite | CONTRACT | Prompt repetition / re-reading, driving #45 threshold commits. | A longer row can be cheaper if it raises commits per step. Placing the instruction against confidence can be measured. |
| 25 | narrowband: The Cloze Desk | 0.5 | satellite | CONTRACT | MDLM infilling (FIM), plus #75 counting user-written text as generated. | none |
| 26 | narrowband: Phrasebook Lengths | 1 | satellite | EXACT | Shape bucketing with static kernels for each bucket (XLA/TensorRT profiles). | none |
| 27 | narrowband: Left Margin | 1 | satellite | EXACT | Left padding / alignment with preserved position ids. | none |
| 28 | narrowband: Alternating Halves | 0.5 | halo | CONTRACT | spot Checkerboard Steps applied to the prompt. | none |
| 29 | narrowband: Prompt Auction | 0 | halo | CONTRACT | Hemmed + #42, chosen among paraphrases. | none |
| 30 | narrowband: Answer-First Row | 1 | halo | EXACT | Gathering the active rows into contiguous memory (#34, spot HistoPyramid compaction). | **Storage order is free**: bidirectional attention with RoPE position ids lets rows be stored by role. The only cost is key-order rounding in softmax sums. |
| 31 | narrowband: Prompt in the Z Register | 1.5 | satellite | CONTRACT | GEMM with C-accumulate (β=1), a fused residual epilogue (#6). Seeding the accumulator changes the rounding order. | none |
| 32 | narrowband: Few-Shot Eviction Lottery | 0 | satellite | CONTRACT | Dynamic per-query demonstration selection and context pruning. | none |
| 33 | narrowband: Quiet Hours Prompt | 1.5 | satellite · ECHO r1 Surge-Priced Threshold | CONTRACT | Load-adaptive degradation. We own every AMX thread on gold, so the contention is our own. | none |
| 34 | role-reversal: Gauge-Fixed Weights | 0 | satellite | EXACT | Exact positive-scaling equivalence (cross-layer equalization), plus lossless exponent entropy coding (ZipNN, DFloat11). Row scaling can't equalize the exponents *within* a row, so the "lossless shared exponent" needs entropy coding. | Exact power-of-two gauge freedom (up/down, V/O) is a free knob for anything that likes uniform exponents. |
| 35 | role-reversal: Outlier Lodge | 0.5 | satellite | CONTRACT | Outlier dimensions kept in high precision (LLM.int8()), plus channel reordering (Atom/QuaRot-style). | none |
| 36 | role-reversal: Neuron Fission | 1.5 | satellite | CONTRACT | Outlier Channel Splitting. | none |
| 37 | role-reversal: Canonical Order Treaty | 1.5 | satellite | CONTRACT | Cross-platform reproducible summation (ReproBLAS, batch-invariant kernels). It re-mints the reference. | **The reference is a choice**: mint golden in the fastest host's order and make the others match it (fits the ILK ledger). |
| 38 | role-reversal: Parallel Blocks by Consent | 2 | satellite | CONTRACT | Parallel attention+FFN blocks (GPT-J/PaLM), plus post-hoc layer parallelization. A per-layer PCIe hop would cost more than it saves. | none |
| 39 | role-reversal: KV Head Pooling by Consent | 0.5 | satellite | MODEL | Mean-pooled KV heads (GQA uptraining) / KV-head merging. | none |
| 40 | role-reversal: Golden-Aligned Basis | 1 | satellite | EXACT\* | SVD-softmax preview, plus #38's tail bound. | none |
| 41 | role-reversal: Tie-Break Passport | 1 | satellite | EXACT\* | Norm-sorted exact MIPS with Cauchy–Schwarz early termination (LEMP/FEXIPRO family). | none |
| 42 | role-reversal: The Attic | 1 | halo · ECHO r1 Untranslate Lane | EXACT\* | #38 bound plus #11 split by vocabulary. | none |
| 43 | role-reversal: Base-Two Treaty | 0.5 | satellite · ECHO r1 Softmax Without a Max | CONTRACT | exp2 with log2e folded into the scale (FlashAttention), plus a fixed max (FlashDecoding++). `ex2.approx` is not exact. | none |
| 44 | role-reversal: Tolerance Bond | 0.5 | halo · ECHO r1 Stack C | CONTRACT | Stack C turned into a precision budget (sensitivity-based mixed precision, HAWQ). A minimum margin taken over the corpus does not cover unseen prompts. | none |
| 45 | role-reversal: Golden CI on the Idle Cores | 1.5 | satellite | CONTRACT | Genetic improvement with a test suite as the oracle / search-based compression. The golden set becomes a training set. | none |
| 46 | role-reversal: Warp-Shaped Pruning | 1.5 | satellite | CONTRACT | Hardware-aware structured pruning. | Per-host weight files that share one golden-token hash as their identity. |
| 47 | role-reversal: Zero Lanes for Turbo | 1.5 | hot pixel · ECHO r1 Low-Toggle Mantissas | CONTRACT | The AVX frequency licence depends on instruction class, not operand values. Zeroed lanes still issue the same FMAs. | Power-shaping only has a target on fanless, thermally capped gold. |
| 48 | role-reversal: A Mask Embedding Fitted to the Hardware | 1.5 | halo · ECHO Stack A | MODEL | Layer-0 mask rows are already computed once (Stack A), and DP4A still needs int8 weights. | none |
| 49 | role-reversal: Stale Mantissa | 1.5 | halo | CONTRACT | spot Float-Float split, with #58 and stale overlap (r1 Staircase Clock). The low part's effect through 28 nonlinear layers can't be separated out. | none |
| 50 | role-reversal: Delayed Class Resolution by Renumbering | 2.5 | halo · ECHO r1 Conflict Class | CONTRACT | Deferred class resolution, relit from an ember. In byte-level BPE a "word-final" piece can't be known from the piece itself. | none |
| 51 | role-reversal: RoPE Pairs Interleaved | 0 | satellite | EXACT | Model converters already permute q/k between rotate-half and interleaved RoPE layouts. V/O need no permutation. | none |
| 52 | role-reversal: Forced-Position Rows Removed | 1 | satellite · ECHO r1 Cheater Squares | CONTRACT | Forced-token commits, relit from an ember. It converges with #5 Unconditional Tokens; see Stacking. | none |

### Stacking

No stack this round. The single candidate came from one lane.
- Unconditional Tokens (binary-star) and Forced-Position Rows Removed (role-reversal) converge on "forced positions commit free". The two lanes had different filters and aims, but role-reversal got there through r1's ember. That makes it a re-find, not an independent stack, and both are satellites anyway.
- Golden-Aligned Basis, Tie-Break Passport, and The Attic are a same-lane cluster on bound-pruned head scans.
- Horizon Constant rhymes with r1's Stack C (margin certificates). It is the first glimpse whose certificate covers *which position commits*, as r1 asked.

## Candidates

### binary-star: Horizon Constant (d 1; it was 0 before S18). EXACT. Sides: S17 and S18 tails.

```
horizon.bin: h*[64 offsets], r_max = 0.031, conf_ceiling = 0.0042
step 3: masks 61; inside ball 48 -> head skipped (ceiling 0.0042 < current best 0.37)
head rows 61 -> 13   (cake head: 38 ms -> 8 ms)
```

Why it survives: the final hidden state h_p is computed anyway, and the head is linear. Let L = max_v‖e_v‖ and r = ‖h_p − h*[off]‖. Then max-logit(h_p) ≤ max-logit(h*) + L·r and logsumexp(h_p) ≥ logsumexp(h*) − L·r. So max-prob(h_p) ≤ max-prob(h*)·e^{2Lr}, which is a proof, not a calibration.
A position whose ceiling is strictly below the best confidence already computed this step can never be the one committed, so its 151936-row head scan is dead code. The golden trajectory is kept because the certificate covers the cross-position ranking, not just one argmax. Score the head first at the positions most likely to win (#39 order) to set the bar.
It doesn't need a fixed point. Any cheap reference state per offset will do, such as last step's h_p, whose logits are already known. That variant falls back to #40 reuse, but certified.

Honest size and risks:
- It only touches the head. The head is a few percent to about 10% of a step at row 291, and a larger share on short rows.
- It pays only if masked final states actually sit within roughly 0.1 nats/L of the reference, which no one has measured. The specimen's r_max and 61 → 13 are invented.
- It also needs a rule for ties at the bar.

Prior-art check: dLLM skip rules use thresholds, and #39 uses heuristic ranking. No certified exclusion of positions turned up. Sources are under "Prior-art pointers".

## Biases revealed

- **"Of course the mask rows stay context-free."** Six binary-star glimpses (Clean Pages, Post-Mortem Linker's L1, Tide Tables, Twin Offsets, Canary Layer, Rumor Mill) treat rows above layer 0 as (token, position) functions. In a bidirectional encoder, every row hears every commit from layer 1 on. S17 is real only for layer-0 per-row work, so Stack A's ceiling is about 1/28 of the mask-row projections. Round 1 caught this once (Rows That Didn't Hear Anything). Here it was systematic.
- **"Of course argmax is all the head computes."** Tie-Break Passport, Golden-Aligned Basis, The Attic, Delayed Class Resolution, and Weights' Own Answer prune the vocabulary scan. Low-confidence remasking needs each position's max *probability*, which takes the whole partition function. This is round 1's "exact = per-position argmax" bias moved from the layer stack to the vocabulary. Only Horizon Constant bounds both sides.
- **"Of course passing the golden corpus means exact."** Role-reversal wrote "golden 0 diffs → ACCEPT" as if a corpus were a proof. Only power-of-two gauge scaling and pure layout permutations are bit-identical by construction, and even a permutation is exact only if the kernel keeps its summation order. A merge gate on the golden set turns it into a training set.
- **"Of course the prompt is the big part of the row."** Narrowband shaved 1–4 prompt tokens with front-ends (translator, 8 paraphrases) that cost more than they save. In the frame's 291-row example, 227 rows are answer masks, so prompt shaping only pays on long prompts. The one structural insight is that AMX cost is quantized: ceil(row/16) tiles.
- **"Of course the host mechanism works the way the glimpse needs."** The AVX licence is keyed by instruction class (Zero Lanes). We own every AMX thread on gold (Quiet Hours). Darwin has no soft-dirty bit (Clean Pages admits this). A PCIe hop per layer (Parallel Blocks) costs more than it saves. Tagging hosts per lane again produced mechanisms nobody checked against the host.
- **Aiming at a candidate's side re-finds the candidate.** Binary-star was aimed at S17 tails, where Stack A lives, and 10 of its 16 glimpses decayed into Stack A or Pre-printed Forms. Embers also relit their sources: role-reversal's Base-Two, Tolerance Bond, Delayed Class, Forced-Position, and Zero Lanes are ECHOes of the r1 glimpses those embers came from. The decay reference predicts this when a filter only changes the trigger.
- **Invented numbers keep reading as measurements** (2.9 → 4.4 tok/s, "0 tokens changed / 31,744", 61 → 13 head rows).

## New slices

**S18 · commit selection.** Heads: "every masked position of the block is scored to pick the commit". Tails: "positions ruled out or settled without being scored (certified bound, rank, or table)".
Trigger: Horizon Constant sat at distance 0 from spot Devlin Precompute. A human can state the difference: Devlin tabulates a layer-0 activation, while Horizon Constant proves that some positions can't win this step's ranking and skips their head scan.
The table sits before `[stars]` in `sky-r2.toml`, and every star and glimpse is placed on it.
- Stars on tails: #39 Head only on likely-to-commit positions, #40 Reuse previous step's logits, spot Checkerboard Steps, and r1 distant-organ: Cheater Squares. r1 wrong-medium: Garden Rows is `?`.
- Glimpses on tails: Horizon Constant, Unconditional Tokens, and Forced-Position Rows Removed. Delayed Class Resolution is `?`.

S18 is now the faintest side (2%). All four of its stars are heuristic or table-driven, and only Horizon Constant is certified.

The other distance-0 glimpses (Hemmed, Hanzi, Tab Recompressor, Prompt Auction, Tide Tables, Twin Offsets, Few-Shot Eviction, Gauge-Fixed, RoPE Pairs) each have named prior art or a parent star, so they need no slice.

## Next filters

This was the last round, so it proposes 0 filters. The residue list below is the ember set, kept for any future hunt. It should go to a filter that changes who the idea is built around (Role Reversal or Alien Eye), and it should *not* be aimed at S17 again.
Embers:
- The ragged tail tile is already paid for.
- Storage order is free under bidirectional attention.
- The golden reference is a choice of summation order.
- Exact power-of-two gauge freedom.
- Far-from-frontier masks may be nearly context-free (measure this).
- Precision by row role.
- A longer row that raises commits per step.
- Power-shaping only on fanless gold.
- Per-host weights that share one golden hash.

### What to do next (for the controller)

1. **One measurement settles three ideas.** Dump final-layer and per-layer mask-row states from the c99/aarch64 tier for 20–50 golden prompts. Record their spread across prompts by layer and by distance to the frontier, and record ‖h_p − h_p(prev step)‖. This prices Pre-printed Forms (r1), Tide Tables, and Horizon Constant together, and it tests the bidirectional-attention bias directly.
2. **Prototype Horizon Constant as an EXACT tier change.** Use last step's h_p (or h\*) as the reference and Cauchy–Schwarz with max‖e_v‖ as the bound. Score the #39-ranked position first, and skip the head for every position whose ceiling is below the bar. Run `ilk check --col` on gold. It is exact by construction, so the golden check is a regression test. Report the head rows skipped per step.
3. **Take the small exact wins nobody needs to invent.** Stack A's layer-0 mask-row dedup, r1's Liveness Backwards, and filling the ragged AMX tail tile. Only take lossless exponent coding (Gauge-Fixed residue) if a profile shows gold is bandwidth-bound at the target row length. At row ~291 it is compute-bound.
4. **Rank honestly.** Nothing that survived two rounds is larger than the bright stars. #45 threshold parallel decoding and #27/#28 caches (CONTRACT), #65 BD3LM exact cache (MODEL), and #67 batching (S1) remain the levers worth multiples. The dark sky yielded few-percent EXACT trims and one certified idea. Apply the task's own sort (speedup per effort, in three kinds) to the bright stars first.

### Spot survey

Most role-reversal satellites decayed into **post-training quantization and exact reparameterization folklore**: cross-layer equalization, outlier channel splitting, LLM.int8 outlier dimensions, rotation/permutation (QuaRot-style), and lossless exponent coding. The catalog has only #59 as a bucket.
A second, smaller region: **program analysis applied to activations**, meaning value profiling, abstract interpretation, and dirty-bit memoization. Binary-star landed there.
Survey both before any future round.

## Favorite hot pixels

- **Weights' Own Answer**: `live logits = prior[off] + E · (h - h_prior[off])`. Subtracting a constant from a linear map, then searching the difference you'd have to compute to find.
- **Zero Lanes for Turbo**: `Bzy_MHz 4200 → 4500`. It tries to dodge an instruction-class licence by making the operands zero.
- **Bag Row**: `row 0: mean(E[You],E[ are],…,E[.])`. A sentence served as soup to a model that never learned to drink it.
- Honourable mention, **Hanzi Brief**: a translation round-trip to save 1.4% of a step, "forever".

Prior-art pointers used: [E2D2, encoder-decoder diffusion LMs](https://arxiv.org/abs/2510.22852); [DFloat11, lossless exponent coding](https://arxiv.org/abs/2504.11651); [lossless compression of NN weights/KV](https://arxiv.org/abs/2508.19263); [dilated scheduling skip rule for MDLMs](https://arxiv.org/pdf/2506.19037); [low-confidence remasking critique](https://neurips.cc/virtual/2026/168618).
