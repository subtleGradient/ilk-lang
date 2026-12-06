Source: [[00-frame]] · [[02-catalog]] · [[03-slices]] · [[04-mask-r1]] · [[04-mask-r1-glimpses]]

# Decay, round 1

88 glimpses from 5 lanes: distant-organ 18, empty-cell 17, fish-water-flip 17, rorys-six 16, wrong-medium 20. All 88 are placed under `[glimpses]` in `sky.toml` on S1–S17. S17 is new this round; see "New slices". The darkness report is [`04-mask-r1-glimpses.md`](04-mask-r1-glimpses.md).

Totals: 59 satellites, 15 halos, 2 ghosts, 3 hot pixels, 9 candidates (8 of them in 3 stacks), and 1 new slice (S17).
All lanes are one model lineage (Opus 5.5), so a stack here counts as "same weights" evidence. It is not independent confirmation.

Fidelity: **EXACT** keeps the golden temperature-0 tokens bit-exact (implementation-only). **CONTRACT** changes numerics, sampling, or the metric. **MODEL** changes weights or the model. **BOUNDARY** leaves the frame's unit or hardware.

## Classification table

| # | Glimpse | d | Class | Fid. | Reason | Residue |
|---|---|---|---|---|---|---|
| 1 | distant-organ: Brief Book | 2 | satellite | MODEL | Multi-token phrase vocabulary: superword/phrase tokens and dynamic-vocabulary generation. | A per-host phrase alphabet mined from the model's own greedy outputs. |
| 2 | distant-organ: Chord Head | 2 | satellite | MODEL | Binary-code output layers (binary code prediction for NMT, error-correcting output codes). | none |
| 3 | distant-organ: Untranslate Lane | 1.5 | satellite | MODEL | Adaptive softmax: a frequent-word head plus tail-cluster rows; the escape is the cluster token. | The CPU "scopist" resolves tail tokens between ANE submits (a heterogeneous split by vocabulary frequency). |
| 4 | distant-organ: Conflict Class | 3 | satellite | MODEL | Class-based (two-level) softmax. | The member choice is **deferred** until the neighbours are committed; one batched resolve per block. |
| 5 | distant-organ: Cheater Squares | 1 | satellite | CONTRACT | Grammar-FSM jump-forward / forced-token decoding. | Forced positions are free commits in MDLM because their position in the row is arbitrary. |
| 6 | distant-organ: Theme Wordlists | 3 | satellite | CONTRACT | Lexical vocabulary shortlists (MT), compiled into the device program. | none |
| 7 | distant-organ: Rebus Squares | 2.5 | satellite | MODEL | Copy mechanism / dynamic-vocabulary span copying (copy-is-all-you-need style). | none |
| 8 | distant-organ: Plain Hunt Peal | 2 | satellite | CONTRACT | Planned unmasking schedule (#47) plus per-step graph capture (#5). | A fixed schedule makes every step's mask a compile-time constant. |
| 9 | distant-organ: Ringing Up | 2.5 | **stacked candidate** | EXACT | No prior art found for install-time tabulation of `[MASK]@pos` layer-0 activations; stacks with 19 and 75. | — |
| 10 | distant-organ: Place Notation | 1 | satellite | CONTRACT | Prompt-lookup / reference-copy drafting (LLMA, prompt lookup decoding). | none |
| 11 | distant-organ: Filed Flight Plan | 1 | halo | CONTRACT | #38 shortlist combined with #40 reuse; the drift trigger is cosmetic. | A per-position shortlist refreshed on hidden-state drift. |
| 12 | distant-organ: Slot Allocation | 1 | halo | EXACT | #5 command buffer, pre-built further ahead. | none |
| 13 | distant-organ: Tax Table | 2 | satellite | CONTRACT | LSH output layers (#38) used as a memo table. | none |
| 14 | distant-organ: Loss Carryforward | 1 | satellite | CONTRACT | Multi-turn KV/prefix reuse; approximate for bidirectional models as in #27. | none |
| 15 | distant-organ: Pre-printed Forms | 2 | **candidate** | CONTRACT | Cross-request caching exists for image diffusion (approximate caching of intermediate steps). A prompt-independent layer-stack prior for MDLM mask rows was not found. | — |
| 16 | distant-organ: Catchwords | 1 | **stacked candidate** | EXACT\* | No certified exact-argmax fallback found (only statistical/conformal early exit). Stacks with 21. | — |
| 17 | distant-organ: Endpapers | 1.5 | satellite | CONTRACT | System-prompt KV precompute; approximate under bidirectional attention (#27). | none |
| 18 | distant-organ: Bell Fire | 1 | halo | CONTRACT | #49 Prophet early commit at a fixed step. | none |
| 19 | empty-cell: Mask Twins | 0.5 | **stacked candidate** | EXACT | Same core as 9 and 75; distance 0 before S17 was added. | — |
| 20 | empty-cell: Liveness Backwards From the Head | 0 | satellite | EXACT | Last-layer output-row pruning: llama.cpp trims the final layer to the output rows. | It is exact and small (about 2% of a step); worth taking anyway. |
| 21 | empty-cell: The Margin Notary | 1 | **stacked candidate** | EXACT\* | Lipschitz certification exists for robustness, not for exact early exit; conformal early exit is statistical. Stacks with 16. | — |
| 22 | empty-cell: The CPU Auditor | 2 | satellite | EXACT | Self-speculative decoding with an early-exit draft (LayerSkip-style); here the verifier runs async on the CPU. | The idle 7700K becomes the verifier for the 1080. |
| 23 | empty-cell: Rows That Didn't Hear Anything | 0.5 | halo | EXACT | #32 delta propagation, limited to the bit-exact case. | Bidirectional softmax means every row hears every commit, so zero-ulp rows should be rare. |
| 24 | empty-cell: Low-Toggle Mantissas | 1 | satellite | CONTRACT | Bit-toggle/bus-energy-aware weight encoding; GDDR5X already does data-bus inversion. | Weights shaped to stay under a power cap and so hold boost clocks (S3×S11). |
| 25 | empty-cell: Softmax Without a Max | 1 | satellite | CONTRACT | Unified/fixed max softmax (FlashDecoding++). | Qwen3's QK-norm already bounds the scores, so the bound can be derived and the weights left as they are. |
| 26 | empty-cell: Bank-Aligned Permutation | 1.5 | satellite | CONTRACT | Shared-memory swizzle/padding is standard; permuting weights also changes fp32 summation order. | none |
| 27 | empty-cell: Readback of Four Bytes | 1 | satellite | EXACT | On-device argmax with a scalar readback (standard in GPU inference, #5); the "beacon row" does nothing. | none |
| 28 | empty-cell: Weights as Specialization Constants | 2 | satellite | CONTRACT | Weight-specialized JIT kernels plus a pre-recorded command buffer (#5); bf16 rounding is not needed. | none |
| 29 | empty-cell: The Regret Table | 1 | halo | CONTRACT | #48/#52 learned remasking policy as a lookup table. | none |
| 30 | empty-cell: The Empty-Prompt Ghost | 1.5 | satellite | CONTRACT | #56 warm start from a draft; the draft is the empty-prompt answer. | An **empty-prompt prior computed at load** (rhymes with 15). |
| 31 | empty-cell: Night Shift Trajectories | 1.5 | satellite | CONTRACT | Approximate caching of diffusion trajectories across similar prompts (image-diffusion serving). | The cache stores the path and rewinds it, not the answer. |
| 32 | empty-cell: Compiled Remask Plan | 1 | halo | CONTRACT | #47/#52 baked into the shader. | none |
| 33 | empty-cell: BPE Mender | 2 | satellite | CONTRACT | Non-autoregressive MT post-processing (duplicate removal, repair rules). | none |
| 34 | empty-cell: Golden-Shadow Notarization Prebuilt | 1 | halo | CONTRACT | Halo of 21. A sampled hull is not a proof, so it isn't exact. | none |
| 35 | empty-cell: Sixteen-Bit Ghost, Thirty-Two-Bit Commit | 0.5 | satellite | CONTRACT | Quantized self-speculative decoding (QSpec-style) / #58. | none |
| 36 | fish-water-flip: Staircase Clock | 1 | satellite | CONTRACT | Async/pipelined diffusion with stale activations (AsyncDiff, PipeFusion, StreamDiffusion stream batch). | On one host, a tick still costs a full pass; it pays only across engines. |
| 37 | fish-water-flip: Two-Block Relay | 1.5 | satellite | CONTRACT | Discrete Diffusion Forcing (D2F) inter-block pipelined decoding. | none |
| 38 | fish-water-flip: Hogwild Sampler | 1 | satellite | CONTRACT | Hogwild-style concurrent generation over a shared state. | none |
| 39 | fish-water-flip: Free-Running Encoder | 1.5 | satellite | CONTRACT | #12 decoupled pipeline with #45 threshold commits. | none |
| 40 | fish-water-flip: Branch Predictor for Commits | 1 | halo | EXACT | #55 lossless self-speculation (Spiffy-style); the draft is the runner-up. | **Runner-up as the next commit**, run as a batch of 2 rows with one weight read, with a flush on miss. |
| 41 | fish-water-flip: Mid-Pass Commit | 1 | satellite | EXACT | LayerSkip / draft-and-verify self-speculation split across clusters. | none |
| 42 | fish-water-flip: Last Word First | 1 | halo | CONTRACT | #51 (DAEDAL-style length set early). | none |
| 43 | fish-water-flip: Accordion Row | 1.5 | satellite | MODEL | Edit Flows insertion, DAEDAL mask expansion; MDLM can't insert without retraining. | none |
| 44 | fish-water-flip: Hedging Closes the Block | 0 | satellite | CONTRACT | Semantic-aware dynamic block size (AdaBlock-style), #43. | none |
| 45 | fish-water-flip: Wall-Clock Thermostat | 1 | halo | CONTRACT | #49 with a time trigger. | none |
| 46 | fish-water-flip: Tunnel From Both Ends | 1 | satellite | CONTRACT | Synchronous bidirectional (L2R+R2L) decoding from NMT. | none |
| 47 | fish-water-flip: Length Tournament | 1 | halo | CONTRACT | #51 with #67 batching. | none |
| 48 | fish-water-flip: EOS Watchman | 2 | satellite | CONTRACT | #50 early stop at EOS; truncating at layer 28 saves almost nothing. | none |
| 49 | fish-water-flip: Backpressure Spigot | 2 | satellite | CONTRACT | Abort on client disconnect is standard in serving. Same lane as 53, so it joins that cluster without stacking. | none |
| 50 | fish-water-flip: Tail Hibernation, Concurrent | 2 | satellite | CONTRACT | Length from the tail's EOS confidence (DAEDAL-style), plus #35. | none |
| 51 | fish-water-flip: Sibling Swarm on the E-Cores | 4 | satellite | MODEL | #56 small-model draft plus ensemble majority vote. | none |
| 52 | fish-water-flip: Lazy Ending | 2 | **stacked candidate** | CONTRACT | Reader-paced generation: stacks with 63 and 81. | — |
| 53 | rorys-six: The Confidence Exchange | 1 | halo | CONTRACT | #68 continuous batching with a #45 threshold ranked across rows. | none |
| 54 | rorys-six: Surge-Priced Threshold | 2 | satellite | CONTRACT | Load-adaptive quality knobs (graceful degradation in serving). | none |
| 55 | rorys-six: Straggler Siding | 1 | satellite | CONTRACT | Request migration between serving instances (live-migration schedulers). | none |
| 56 | rorys-six: The Three-Host Jury | 1.5 | hot pixel | CONTRACT | Differently rounded copies of one model almost always agree, so the rule reduces to "commit everything". | Rounding diversity as a confidence signal is empty here. |
| 57 | rorys-six: Sommelier Sibling | 1 | satellite | CONTRACT | Product-of-experts / two-model ensemble decoding. | none |
| 58 | rorys-six: Credit-Score Threshold | 2 | ghost | CONTRACT | Glare: "personalized", plus gamified trust scores. | none |
| 59 | rorys-six: Remasking Auditor on tosh | 1 | satellite | CONTRACT | #55 with lagged/async verification (PEARL-style). It converges with 22 (a cluster, not a stack). | none |
| 60 | rorys-six: Blindfolded Relay | 1 | satellite | CONTRACT | Full-row parallel decoding without semi-AR blocks, plus D2F; patch parallelism across devices. | none |
| 61 | rorys-six: Racing Thresholds | 2 | satellite | CONTRACT | Hedged requests (tail-at-scale) with a verifier check. | none |
| 62 | rorys-six: Tariff Book | 1.5 | satellite | CONTRACT | Per-token learned thresholds (#48 learned parallel-decoding policies). | none |
| 63 | rorys-six: Pay-on-Read | 1 | **stacked candidate** | CONTRACT | Stacks with 52 and 81. | — |
| 64 | rorys-six: Gossip Commits | 1.5 | satellite | CONTRACT | Cross-request drafts from prior outputs (SuffixDecoding / REST), here unverified. | none |
| 65 | rorys-six: Night Shift Threshold Tuning | 2 | satellite | CONTRACT | Offline per-class calibration / autotuning (#9). Not exact for unseen prompts. | none |
| 66 | rorys-six: Mask Timeshare | 0.5 | satellite | CONTRACT | Sequence packing with block-diagonal attention / ragged batching. | none |
| 67 | rorys-six: Confidence Phone Tree | 2 | satellite | CONTRACT | Model cascades / triage (cheap-first, escalate the uncertain band). | none |
| 68 | rorys-six: Golden Hour | 2 | satellite | CONTRACT | Tiered QoS plus replay-based reproducibility attestation. | Speed and certification become separate products. |
| 69 | wrong-medium: Depth Buffer Election | 1 | satellite | CONTRACT | Classic GPGPU depth-buffer min/argmin (Voronoi-by-depth era); sigmoid depth ties large logits. | none |
| 70 | wrong-medium: Minmax Sampler Ladder | 0 | satellite | EXACT | Min/max reduction samplers and mip pyramids (Hi-Z). | none |
| 71 | wrong-medium: Weights in ASTC | 0 | satellite | CONTRACT | ASTC compression of DNN weights (2017 GPU-vendor work); needs retraining around artifacts. | none |
| 72 | wrong-medium: Bilinear Accumulator | 1 | satellite | CONTRACT | The linear-sampling trick (blur kernels); filter weights are 8-bit fixed point. | none |
| 73 | wrong-medium: Tile Memory Attention | 0 | halo | EXACT | #7 in tile memory, which vendors intend (tile shaders / local read). | none |
| 74 | wrong-medium: Blend-Unit Split-K | 1 | satellite | CONTRACT | Additive-blend reductions (GPGPU histograms). | none |
| 75 | wrong-medium: Aliased Masks | 1.5 | **stacked candidate** | EXACT | Same core as 9 and 19. Page aliasing saves traffic, not FLOPs. | — |
| 76 | wrong-medium: Conditional Rendering Clock | 1 | satellite | EXACT | Device-side conditional/while graph nodes (CUDA graph conditionals) for #5. | A whole block as one submit with on-GPU EOS skip, done in Vulkan. |
| 77 | wrong-medium: Scanout Answer | 1 | ghost | CONTRACT | Glare: "make it visual"; dLLM demos already show the row settling. | none |
| 78 | wrong-medium: PipeWire Metronome | 0 | satellite | EXACT | Real-time scheduling (SCHED_FIFO) for the submit thread. | none |
| 79 | wrong-medium: Confidence Sonata | 1.5 | hot pixel (hallway) | BOUNDARY | A human ear in the commit loop runs slower than any step. | The edge: the commit policy can't wait on a person. |
| 80 | wrong-medium: Lazy Directory | 1 | **stacked candidate** | CONTRACT | Stacks with 52 and 63. | — |
| 81 | wrong-medium: Prompt Baked into SPIR-V | 3 | satellite | EXACT | Prefill while the user types. | Prompt rows' layer 0 depends only on (token, position) (feeds S17). |
| 82 | wrong-medium: Page-Filling Typesetter | 1 | halo | CONTRACT | `max_tokens` with a layout unit. | none |
| 83 | wrong-medium: Garden Rows | 1 | halo | CONTRACT | #45 with temporal-stability and neighbour gating. | none |
| 84 | wrong-medium: Ligature Drafter | 3 | satellite | EXACT | n-gram / retrieval drafting for #55 (REST, prompt lookup). The lane says so itself. | none |
| 85 | wrong-medium: Round for Eight Cores | 1 | satellite | EXACT | AsyncDiff/PipeFusion-style layer pipeline with rewind. Converges with 36 and 41 (an attractor). | none |
| 86 | wrong-medium: Occlusion Census | 1.5 | satellite | CONTRACT | GPU-driven indirect dispatch from a device-written count. | none |
| 87 | wrong-medium: Mask as Fog | 1 | satellite | CONTRACT | ToMe proportional attention (one key plus a log-size bias), #35/#36. | none |
| 88 | wrong-medium: Teletext Answer | 1 | hot pixel | CONTRACT | Raster order is reading order for a text grid, and "pages per carousel" raises nothing. | none |

\* EXACT only if the bound is a proof. A calibrated or sampled bound makes it CONTRACT. To keep the trajectory golden, the certificate must also cover the *choice of which position commits* (cross-position confidence ranking), not just each position's argmax.

## Candidates

Ordered by darkness: distance first, then rare sides, cells, and stacking. Stacks sit at the top of their tier.

### Stack A: `[MASK]` rows are a function of (token, position) only (S17 tails). EXACT.

Three lanes reached this independently: distant-organ (aimed S5/S9), empty-cell (aimed S2×S4), and wrong-medium (medium filter, landed on S13). The filters differ and so do the aims.
Honest size: it saves layer-0 RMSNorm+QKV for the mask rows, about 0.5–1% of a step. The slice it opened matters more than this trick. The same property holds for every unchanged row's layer-0 projections across steps, an exact cache that is also small. The ember to carry is "find more (token, position)-only work".

**distant-organ: Ringing Up** (d 2.5)
```
ringup.bin  : for pos 0..2047: q0,k0,v0 of [MASK]@pos   fp16, 25 MB
step 0, layer 0: prompt rows computed; answer rows memcpy from ringup.bin
saved per block-start step: 1/28 of the answer-row encoder work
```

**wrong-medium: Aliased Masks** (d 1.5)
```
vkQueueBindSparse: rows[71..290] of X0, QKV0_pre  ->  physical page P_mask
gemm dispatch over 291 rows touches 72 distinct physical rows
```

**empty-cell: Mask Twins** (d 0.5)
```
step 12  row=291  masks=227
L0 qkv gemm: M=64 distinct rows + 1 twin row  (was M=291)
rope: 227 views of row #twin, rotated by pos
golden diff: 0 / 256 tokens   L0 time 1.9 ms -> 0.6 ms
```

### Stack B: reader-paced generation, where the consumer's reads drive unmasking order and length (S14 × S15 tails). CONTRACT (metric).

Three lanes: fish-water-flip (aimed S7+S14), rorys-six (aimed S1/S10), wrong-medium (medium). Backpressure Spigot belongs to the same idea but comes from the fish-water lane, so it counts as cluster, not stack.
It doesn't raise committed tokens/s. It stops computing tokens nobody reads, and it uses MDLM's any-order property to firm up random-access reads first. The aim for round 2 is to price this honestly as a metric change.

**fish-water-flip: Lazy Ending** (d 2). Its specimen is prose only, reproduced verbatim:
> `dllm gen --pager` shows a viewport. Pressing ↓ triggers commits at the bottom edge ahead of the cursor, at about one pass per line. The process idles at 0% CPU between key presses.

**rorys-six: Pay-on-Read** (d 1)
```
agent> read lines 1-4 of answer#12      → cake spends 3 steps firming pos 0..41
agent> grep "fn main" answer#12          → pos 120..131 firmed, 2 steps
agent> done (never read 42..119)         → 78 positions never firmed, 0 steps
```

**wrong-medium: Lazy Directory** (d 1)
```
$ ls /answer            # instant: 256 files, all size 0, mode ----
$ cat /answer/00{0..9}  # blocks ~0.4 s each, then: "The function returns"
$ stat /answer/200      # still mode ----, never computed
```

### Candidate: a prompt-independent activation prior for mask rows, cross-request (S9 × S17). CONTRACT.

**distant-organ: Pre-printed Forms** (d 2). Empty-cell's Empty-Prompt Ghost reaches a related residue (an empty-prompt prior at load) as tokens, not activations. That makes it a rhyme, not a stack. The 96.4% figure is invented and needs measuring. The nearest prior art is cross-request approximate caching in image-diffusion serving.
```
forms/len320.f16   : masked-row activations, layers 0..13, empty prompt
request (prompt 227 toks): prompt rows full 28 layers; masked rows layer 14..27
token agreement vs golden on 20 prompts: 96.4%
```

### Stack C: a margin certificate licenses cheaper compute and keeps the golden tokens (S2/S3 × S4 tails). EXACT\*.

Two lanes: empty-cell (aimed S2×S4) and distant-organ (aimed S5/S9; came in through fp16 hardware). Golden-Shadow Notarization is a same-lane halo.
Prior-art check found Lipschitz certification for robustness and conformal early exit (statistical guarantee only), but no proof-carrying exact argmax for early exit or reduced precision.
What still glows: whether any bound that is actually rigorous is tight enough to fire. Attention's Lipschitz constant is large, so the per-layer bounds could be loose by orders of magnitude. The certificate must also cover which position commits.

**empty-cell: The Margin Notary** (d 1)
```
pos 143  margin 9.81  remaining-bound(L22..L27) 3.07  -> NOTARIZED at L21, token 'return'
pos 144  margin 0.42  remaining-bound 3.07             -> full pass
```

**distant-organ: Catchwords** (d 1)
```
pos 233  top1 " value" top2 " val"  margin 0.08 < bound 0.31 -> CPU fp32 replay
pos 234  top1 " ="     top2 " :"    margin 6.40 > bound 0.31 -> accept
fp32 replays per 256-token answer: 3
```

## Biases revealed

- **"Of course a second engine is idle."** Fish-water's S7 glimpses (Staircase, Hogwild, Tunnel, Mid-Pass) and Round for Eight Cores assume spare parallel compute. On gold the AMX is one unit shared by the P-cluster and the E-cores are far slower, so cross-step overlap on one compute-bound host buys nothing unless the rows share one weight read. Nobody said the overlap needs a second engine.
- **#55 is an attractor.** Every S6 "revise after commit" glimpse that kept quality (CPU Auditor, Remasking Auditor, Sixteen-Bit Ghost, Mid-Pass, Round for Eight, Blindfolded Relay, Ligature Drafter, Branch Predictor) decayed into draft-then-verify. The lanes reach for repair-after almost by reflex.
- **"Exact" checked only per-position argmax.** EXACT claims (Catchwords, Notary, Golden-Shadow) forgot that the golden trajectory also depends on *which* position wins the cross-position confidence ranking each step.
- **Classic large-vocabulary NLP was invisible to the catalog.** Distant-organ's S5 glimpses landed on the 1990s–2017 output-layer literature (class softmax, adaptive softmax, binary codes, copy, shortlists) without knowing it.
- **When S14/S15 got hard, the metric slid.** Teletext, Scanout, Page-Filling, Sonata, Wall-Clock, and the lazy stack raise "tokens/s" by computing fewer tokens or by redefining "done". Only Stack B owns this openly.
- **Invented numbers read as measurements.** Specimens print speedups, agreement rates, and watts (34.2 tok/s, 96.4%, 71% hit) that nobody ran. Read them as illustration only.
- **Hosts were assigned by lane, not chosen by idea.** Each lane took one test-bed. cake's AMX/SME and Metal appear only in Rory's, and tosh's CPU appears only as an auditor. The S2=H × S8=T thin cell (prompt reshaped while the full network still runs) went untouched.

## New slices

**S17 · input dependence.** Heads: "each activation treated as a function of the whole request". Tails: "activations found to depend only on (token, position), then shared or tabulated".
The trigger was Mask Twins at distance 0 from #34 Dead-code elimination and #36 Token merging. A human can state the difference: those stars skip or approximate work, while Mask Twins *proves* that some work has no request dependence and computes it once.
It sits as a `[[slices]]` table before `[stars]`. Every star is placed on it: all 77 are H except #36 (`?`, because merging identical masks touches it only approximately). It is now a **fish-water edge**: no star lives on its tails.
Glimpses on tails: Ringing Up, Mask Twins, Aliased Masks, Pre-printed Forms, Prompt Baked into SPIR-V. Endpapers and Empty-Prompt Ghost are `?`.

The other distance-0 glimpses (Liveness Backwards, Hedging Closes the Block, Minmax Sampler Ladder, Tile Memory Attention, Weights in ASTC, PipeWire Metronome) each have named prior art, so they need no slice.

## Next filters

No two of these aim at the same slice side.

1. **Binary Star**, aimed at **S17 tails** (the new fish-water edge). It answers the #55-attractor bias.
   Stars: #55 Speculative / draft-verify (check *after*, at run time, by a second pass) and #34 Dead-code elimination (prove *before*, statically, that work is unused). They share no mechanism.
   Seed: "#55 and #34 are opposites along *when correctness is established*. What is their joint opposite?" Point it at work whose result is fixed by (token, position, weights) alone and can be tabulated, shared, or proven invariant across steps or requests.
2. **Narrowband**, aimed at the **S8 tails** side through the thin cell S2=H × S8=T. It answers the "second engine is idle" bias.
   Constraint: "one engine only: gold's AMX on the P-cluster, no GPU, no ANE, no second host, no second clock".
   Seed: "Under one engine with the full network every step, what can be done to the *prompt*, by reshaping, reordering, or re-encoding it, that raises tokens/s?"
3. **Role Reversal**, aimed at **S3 tails** through the thin cell S3=T × S4=T (weights altered, golden kept). It answers the "exact means per-position argmax" bias and the hosts-by-lane bias.
   Seed: "The golden answer specifies the network: what exact reparameterization, such as permutation, folding, factoring, or reordering the vocabulary, does each host's hardware ask for, so that its arithmetic stays bit-identical?" Name the substrate: each host's own matrix unit (cake SME, tosh DP4A/AVX2, gold AMX) as the party making the request.
   **This lane receives the embers**, because it changes what the idea is built around: the golden tokens become the client, not the target.
   Embers (residue list): delayed class resolution after neighbours commit; QK-norm already bounds scores, so the max is provable; runner-up as next commit, batch-of-2 with flush; (token, position)-only work; margin certificates that cover the position choice; empty-prompt prior at load; weights shaped to hold boost clocks under a power cap; whole block as one submit with on-GPU EOS skip; the idle CPU as a verifier; forced positions as free commits in any-order MDLM.

### Spot survey

Satellites cluster in two regions that none of the four surveyors covered. Run a spot survey on both before round 2:
- **Pre-transformer large-vocabulary output layers in NLP/MT**: class-based and adaptive softmax, binary-code outputs, lexical shortlists, copy/pointer mechanisms, NAT post-processing. Five distant-organ glimpses and one empty-cell glimpse decayed here.
- **2000s GPGPU-through-the-graphics-pipeline folklore**: depth-buffer argmin, mip/min-max reductions, blend accumulation, linear-sampling arithmetic, texture-compressed weights. Six wrong-medium glimpses decayed here. Star #16 names only the entry point, not the folklore.
- A smaller third region: **distributed/async image-diffusion inference** (AsyncDiff, PipeFusion, DistriFusion, StreamDiffusion, approximate caching across requests). Three fish-water/wrong-medium glimpses and one empty-cell glimpse decayed here. The catalog had its feature caching but not its scheduling.

## Favorite hot pixels

- **The Three-Host Jury**: "green-green-green clicks like a turnstile". Three copies of one model voting is a turnstile that always opens.
- **Confidence Sonata**: "presses space when it 'sounds resolved'". The edge of the category: no commit policy can wait for a person's ear.
- **Teletext Answer**: "`P100  DLLM  06 Dec 11:42`". It fills cells in raster order, which for text is reading order with a carousel attached.
- An honourable mention from a satellite, Hogwild Sampler: "`committed 256  lost_races 3  wall 81 s`".

Prior-art pointers used: [D2F, inter-block pipelined decoding](https://arxiv.org/abs/2508.09192); [ASTC compression of DNN weights](https://community.arm.com/arm-community-blogs/b/mobile-graphics-and-gaming-blog/posts/high-performing-graphics-2017-compressing-deep-neural-networks-with-astc); [Lipschitz certification for transformers (robustness, not exact early exit)](https://ar5iv.labs.arxiv.org/html/2302.10287); [cross-request/affix caching for dLLMs](https://arxiv.org/pdf/2608.26140).
