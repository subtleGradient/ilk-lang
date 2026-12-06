# Glimpses already seen (r1), now part of the mask

Everything earlier rounds saw is bright now, candidates included. Don't rediscover these.

| Glimpse | Class | Reason |
|---|---|---|
| distant-organ: Brief Book | satellite | Multi-token phrase vocabulary: superword/phrase tokens and dynamic-vocabulary generation. |
| distant-organ: Chord Head | satellite | Binary-code output layers (binary code prediction for NMT, error-correcting output codes). |
| distant-organ: Untranslate Lane | satellite | Adaptive softmax: a frequent-word head plus tail-cluster rows; the escape is the cluster token. |
| distant-organ: Conflict Class | satellite | Class-based (two-level) softmax. |
| distant-organ: Cheater Squares | satellite | Grammar-FSM jump-forward / forced-token decoding. |
| distant-organ: Theme Wordlists | satellite | Lexical vocabulary shortlists (MT), compiled into the device program. |
| distant-organ: Rebus Squares | satellite | Copy mechanism / dynamic-vocabulary span copying (copy-is-all-you-need style). |
| distant-organ: Plain Hunt Peal | satellite | Planned unmasking schedule (#47) plus per-step graph capture (#5). |
| distant-organ: Ringing Up | **stacked candidate** | No prior art found for install-time tabulation of `[MASK]@pos` layer-0 activations; stacks with 19 and 75. |
| distant-organ: Place Notation | satellite | Prompt-lookup / reference-copy drafting (LLMA, prompt lookup decoding). |
| distant-organ: Filed Flight Plan | halo | #38 shortlist combined with #40 reuse; the drift trigger is cosmetic. |
| distant-organ: Slot Allocation | halo | #5 command buffer, pre-built further ahead. |
| distant-organ: Tax Table | satellite | LSH output layers (#38) used as a memo table. |
| distant-organ: Loss Carryforward | satellite | Multi-turn KV/prefix reuse; approximate for bidirectional models as in #27. |
| distant-organ: Pre-printed Forms | **candidate** | Cross-request caching exists for image diffusion (approximate caching of intermediate steps). A prompt-independent layer-stack prior for MDLM mask rows was not found. |
| distant-organ: Catchwords | **stacked candidate** | No certified exact-argmax fallback found (only statistical/conformal early exit). Stacks with 21. |
| distant-organ: Endpapers | satellite | System-prompt KV precompute; approximate under bidirectional attention (#27). |
| distant-organ: Bell Fire | halo | #49 Prophet early commit at a fixed step. |
| empty-cell: Mask Twins | **stacked candidate** | Same core as 9 and 75; distance 0 before S17 was added. |
| empty-cell: Liveness Backwards From the Head | satellite | Last-layer output-row pruning: llama.cpp trims the final layer to the output rows. |
| empty-cell: The Margin Notary | **stacked candidate** | Lipschitz certification exists for robustness, not for exact early exit; conformal early exit is statistical. Stacks with 16. |
| empty-cell: The CPU Auditor | satellite | Self-speculative decoding with an early-exit draft (LayerSkip-style); here the verifier runs async on the CPU. |
| empty-cell: Rows That Didn't Hear Anything | halo | #32 delta propagation, limited to the bit-exact case. |
| empty-cell: Low-Toggle Mantissas | satellite | Bit-toggle/bus-energy-aware weight encoding; GDDR5X already does data-bus inversion. |
| empty-cell: Softmax Without a Max | satellite | Unified/fixed max softmax (FlashDecoding++). |
| empty-cell: Bank-Aligned Permutation | satellite | Shared-memory swizzle/padding is standard; permuting weights also changes fp32 summation order. |
| empty-cell: Readback of Four Bytes | satellite | On-device argmax with a scalar readback (standard in GPU inference, #5); the "beacon row" does nothing. |
| empty-cell: Weights as Specialization Constants | satellite | Weight-specialized JIT kernels plus a pre-recorded command buffer (#5); bf16 rounding is not needed. |
| empty-cell: The Regret Table | halo | #48/#52 learned remasking policy as a lookup table. |
| empty-cell: The Empty-Prompt Ghost | satellite | #56 warm start from a draft; the draft is the empty-prompt answer. |
| empty-cell: Night Shift Trajectories | satellite | Approximate caching of diffusion trajectories across similar prompts (image-diffusion serving). |
| empty-cell: Compiled Remask Plan | halo | #47/#52 baked into the shader. |
| empty-cell: BPE Mender | satellite | Non-autoregressive MT post-processing (duplicate removal, repair rules). |
| empty-cell: Golden-Shadow Notarization Prebuilt | halo | Halo of 21. A sampled hull is not a proof, so it isn't exact. |
| empty-cell: Sixteen-Bit Ghost, Thirty-Two-Bit Commit | satellite | Quantized self-speculative decoding (QSpec-style) / #58. |
| fish-water-flip: Staircase Clock | satellite | Async/pipelined diffusion with stale activations (AsyncDiff, PipeFusion, StreamDiffusion stream batch). |
| fish-water-flip: Two-Block Relay | satellite | Discrete Diffusion Forcing (D2F) inter-block pipelined decoding. |
| fish-water-flip: Hogwild Sampler | satellite | Hogwild-style concurrent generation over a shared state. |
| fish-water-flip: Free-Running Encoder | satellite | #12 decoupled pipeline with #45 threshold commits. |
| fish-water-flip: Branch Predictor for Commits | halo | #55 lossless self-speculation (Spiffy-style); the draft is the runner-up. |
| fish-water-flip: Mid-Pass Commit | satellite | LayerSkip / draft-and-verify self-speculation split across clusters. |
| fish-water-flip: Last Word First | halo | #51 (DAEDAL-style length set early). |
| fish-water-flip: Accordion Row | satellite | Edit Flows insertion, DAEDAL mask expansion; MDLM can't insert without retraining. |
| fish-water-flip: Hedging Closes the Block | satellite | Semantic-aware dynamic block size (AdaBlock-style), #43. |
| fish-water-flip: Wall-Clock Thermostat | halo | #49 with a time trigger. |
| fish-water-flip: Tunnel From Both Ends | satellite | Synchronous bidirectional (L2R+R2L) decoding from NMT. |
| fish-water-flip: Length Tournament | halo | #51 with #67 batching. |
| fish-water-flip: EOS Watchman | satellite | #50 early stop at EOS; truncating at layer 28 saves almost nothing. |
| fish-water-flip: Backpressure Spigot | satellite | Abort on client disconnect is standard in serving. Same lane as 53, so it joins that cluster without stacking. |
| fish-water-flip: Tail Hibernation, Concurrent | satellite | Length from the tail's EOS confidence (DAEDAL-style), plus #35. |
| fish-water-flip: Sibling Swarm on the E-Cores | satellite | #56 small-model draft plus ensemble majority vote. |
| fish-water-flip: Lazy Ending | **stacked candidate** | Reader-paced generation: stacks with 63 and 81. |
| rorys-six: The Confidence Exchange | halo | #68 continuous batching with a #45 threshold ranked across rows. |
| rorys-six: Surge-Priced Threshold | satellite | Load-adaptive quality knobs (graceful degradation in serving). |
| rorys-six: Straggler Siding | satellite | Request migration between serving instances (live-migration schedulers). |
| rorys-six: The Three-Host Jury | hot pixel | Differently rounded copies of one model almost always agree, so the rule reduces to "commit everything". |
| rorys-six: Sommelier Sibling | satellite | Product-of-experts / two-model ensemble decoding. |
| rorys-six: Credit-Score Threshold | ghost | Glare: "personalized", plus gamified trust scores. |
| rorys-six: Remasking Auditor on tosh | satellite | #55 with lagged/async verification (PEARL-style). It converges with 22 (a cluster, not a stack). |
| rorys-six: Blindfolded Relay | satellite | Full-row parallel decoding without semi-AR blocks, plus D2F; patch parallelism across devices. |
| rorys-six: Racing Thresholds | satellite | Hedged requests (tail-at-scale) with a verifier check. |
| rorys-six: Tariff Book | satellite | Per-token learned thresholds (#48 learned parallel-decoding policies). |
| rorys-six: Pay-on-Read | **stacked candidate** | Stacks with 52 and 81. |
| rorys-six: Gossip Commits | satellite | Cross-request drafts from prior outputs (SuffixDecoding / REST), here unverified. |
| rorys-six: Night Shift Threshold Tuning | satellite | Offline per-class calibration / autotuning (#9). Not exact for unseen prompts. |
| rorys-six: Mask Timeshare | satellite | Sequence packing with block-diagonal attention / ragged batching. |
| rorys-six: Confidence Phone Tree | satellite | Model cascades / triage (cheap-first, escalate the uncertain band). |
| rorys-six: Golden Hour | satellite | Tiered QoS plus replay-based reproducibility attestation. |
| wrong-medium: Depth Buffer Election | satellite | Classic GPGPU depth-buffer min/argmin (Voronoi-by-depth era); sigmoid depth ties large logits. |
| wrong-medium: Minmax Sampler Ladder | satellite | Min/max reduction samplers and mip pyramids (Hi-Z). |
| wrong-medium: Weights in ASTC | satellite | ASTC compression of DNN weights (2017 GPU-vendor work); needs retraining around artifacts. |
| wrong-medium: Bilinear Accumulator | satellite | The linear-sampling trick (blur kernels); filter weights are 8-bit fixed point. |
| wrong-medium: Tile Memory Attention | halo | #7 in tile memory, which vendors intend (tile shaders / local read). |
| wrong-medium: Blend-Unit Split-K | satellite | Additive-blend reductions (GPGPU histograms). |
| wrong-medium: Aliased Masks | **stacked candidate** | Same core as 9 and 19. Page aliasing saves traffic, not FLOPs. |
| wrong-medium: Conditional Rendering Clock | satellite | Device-side conditional/while graph nodes (CUDA graph conditionals) for #5. |
| wrong-medium: Scanout Answer | ghost | Glare: "make it visual"; dLLM demos already show the row settling. |
| wrong-medium: PipeWire Metronome | satellite | Real-time scheduling (SCHED_FIFO) for the submit thread. |
| wrong-medium: Confidence Sonata | hot pixel (hallway) | A human ear in the commit loop runs slower than any step. |
| wrong-medium: Lazy Directory | **stacked candidate** | Stacks with 52 and 63. |
| wrong-medium: Prompt Baked into SPIR-V | satellite | Prefill while the user types. |
| wrong-medium: Page-Filling Typesetter | halo | `max_tokens` with a layout unit. |
| wrong-medium: Garden Rows | halo | #45 with temporal-stability and neighbour gating. |
| wrong-medium: Ligature Drafter | satellite | n-gram / retrieval drafting for #55 (REST, prompt lookup). The lane says so itself. |
| wrong-medium: Round for Eight Cores | satellite | AsyncDiff/PipeFusion-style layer pipeline with rewind. Converges with 36 and 41 (an attractor). |
| wrong-medium: Occlusion Census | satellite | GPU-driven indirect dispatch from a device-written count. |
| wrong-medium: Mask as Fog | satellite | ToMe proportional attention (one key plus a log-size bias), #35/#36. |
| wrong-medium: Teletext Answer | hot pixel | Raster order is reading order for a text grid, and "pages per carousel" raises nothing. |
