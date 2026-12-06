# Darkness report: ways to raise tokens/s of masked-diffusion text generation (dllm-hub Qwen3-0.6B MDLM and siblings) on gold, tosh, and cake

77 stars · 17 slices · 88 glimpses

## Slices (heads = lit side by convention)

| Slice | Razor | Heads | Tails | H | T | ? | Dark share | Edge |
|---|---|---|---|---|---|---|---|---|
| S1 | metric unit | tokens/s of one request | throughput summed over many requests | 72 | 5 | 0 | 6% | dim |
| S2 | work per step | full network over the whole row every step | a step computes only part of the layers, positions, or head | 59 | 18 | 0 | 23% |  |
| S3 | weight values | shipped fp32 weight values | weights altered (precision, pruning, factoring, retraining, other model) | 61 | 15 | 1 | 20% |  |
| S4 | output fidelity | output tokens may change | golden temperature-0 tokens kept | 41 | 34 | 2 | 45% |  |
| S5 | output space | full-vocabulary scoring at each scored position | approximate, reused, or re-tokenized output space | 73 | 4 | 0 | 5% | dim |
| S6 | commitment | committed tokens final, blocks in reading order | tokens revised after commit or drafted then repaired | 69 | 8 | 0 | 10% |  |
| S7 | step clock | steps strictly sequential | steps overlapped, concurrent, or event-driven | 74 | 3 | 0 | 4% | faint |
| S8 | prompt handling | prompt taken whole and re-encoded each step | prompt cached, compressed, or reshaped | 66 | 11 | 0 | 14% |  |
| S9 | when work happens | all work inside the timed request | work moved before the request (load time, build time, precompute) | 68 | 9 | 0 | 12% |  |
| S10 | model instances | one model instance on one host | several models, replicas, or hosts | 72 | 5 | 0 | 6% | dim |
| S11 | cost attacked | arithmetic or weight traffic | overheads: launch, sync, memory system, thermals, counting | 69 | 7 | 1 | 9% | dim |
| S12 | architecture | network graph fixed | network graph reshaped (depth, width, attention, family) | 70 | 7 | 0 | 9% | dim |
| S13 | hardware use | hardware used as its vendor intends | off-label or reverse-engineered hardware use | 71 | 6 | 0 | 8% | dim |
| S14 | answer length | length fixed up front in blocks | length or termination decided during generation | 74 | 3 | 0 | 4% | faint |
| S15 | task contract | request and metric as given | request, answer, or metric redefined | 74 | 3 | 0 | 4% | faint |
| S16 | who makes it | code and policy hand-built by us | adopted from external software or made by search/training | 68 | 9 | 0 | 12% |  |
| S17 | input dependence | each activation treated as a function of the whole request | activations found to depend only on (token, position), then shared or tabulated | 76 | 0 | 1 | 0% | **fish-water** |

## Least-visited dark sides (aim here; fish-water edges first)

| Slice | Dark side | Stars there | Share | Who lives there |
|---|---|---|---|---|
| S17 | activations found to depend only on (token, position), then shared or tabulated | 0 | 0% | — (fish-water) |
| S14 | length or termination decided during generation | 3 | 4% | #49 Early answer commit (Prophet), #50 Early stop at EOS, #51 Dynamic / learned answer length |
| S15 | request, answer, or metric redefined | 3 | 4% | #42 Shorter context / prompt compression, #74 Result / semantic cache, #75 Gaming the tokenizer / counting differently |
| S7 | steps overlapped, concurrent, or event-driven | 3 | 4% | #12 Pipelining / double buffering, #32 Incremental view maintenance / delta propagation, #55 Speculative / draft-verify decoding |
| S5 | approximate, reused, or re-tokenized output space | 4 | 5% | #38 Vocabulary-head shortcuts (MIPS/LSH/pruned argmax), #40 Reuse previous step's logits, #74 Result / semantic cache, #75 Gaming the tokenizer / counting differently |
| S1 | throughput summed over many requests | 5 | 6% | #67 Batching many requests, #68 Continuous batching, #69 N processes, one handle each, #71 auto routing by row length, #74 Result / semantic cache |

## Surprising cells (empty, or thin versus independence)

| Cell | Means | Kind | Observed | Expected |
|---|---|---|---|---|
| S2=H × S8=T | full network over the whole row every step AND prompt cached, compressed, or reshaped | thin | 1 | 8.4 |
| S2=T × S4=T | a step computes only part of the layers, positions, or head AND golden temperature-0 tokens kept | thin | 2 | 8.2 |
| S3=T × S4=T | weights altered (precision, pruning, factoring, retraining, other model) AND golden temperature-0 tokens kept | thin | 1 | 6.8 |
| S3=T × S11=T | weights altered (precision, pruning, factoring, retraining, other model) AND overheads: launch, sync, memory system, thermals, counting | empty | 0 | 1.4 |
| S8=T × S16=T | prompt cached, compressed, or reshaped AND adopted from external software or made by search/training | empty | 0 | 1.3 |
| S6=T × S9=T | tokens revised after commit or drafted then repaired AND work moved before the request (load time, build time, precompute) | empty | 0 | 0.9 |
| S11=T × S16=T | overheads: launch, sync, memory system, thermals, counting AND adopted from external software or made by search/training | empty | 0 | 0.8 |
| S9=T × S12=T | work moved before the request (load time, build time, precompute) AND network graph reshaped (depth, width, attention, family) | empty | 0 | 0.8 |
| S6=T × S12=T | tokens revised after commit or drafted then repaired AND network graph reshaped (depth, width, attention, family) | empty | 0 | 0.7 |
| S1=T × S13=T | throughput summed over many requests AND off-label or reverse-engineered hardware use | empty | 0 | 0.4 |
| S10=T × S13=T | several models, replicas, or hosts AND off-label or reverse-engineered hardware use | empty | 0 | 0.4 |
| S5=T × S10=T | approximate, reused, or re-tokenized output space AND several models, replicas, or hosts | empty | 0 | 0.3 |

57 more surprising cells (use --top or --per-slice).

## Glimpses (ordered by darkness, not value)

| Glimpse | Nearest star | Distance | Rare sides | Cells | ? | Label |
|---|---|---|---|---|---|---|
| fish-water-flip: Sibling Swarm on the E-Cores | #51 Dynamic / learned answer length, #55 Speculative / draft-verify decoding, #56 AR-assisted unmasking / warm start from draft (+3) | 4 | S7, S10, S12, S14 | 9 | 0 | dark |
| distant-organ: Conflict Class | #58 Mixed-precision iterative refinement, #61 Pruning / smaller model, #62 Low-rank / SVD factorization | 3 | S5, S12 | 7 | 0 | dark |
| wrong-medium: Ligature Drafter | #4 NPU offload (ANE, fp16), #8 Weight pre-packing / layout at load, #14 Reverse-engineered matrix units (+12) | 3 | S10, S13 | 4 | 0 | dark |
| wrong-medium: Prompt Baked into SPIR-V | #8 Weight pre-packing / layout at load, #14 Reverse-engineered matrix units, #16 GPGPU via graphics shaders (+3) | 3 | S13, S17 | 4 | 0 | dark |
| distant-organ: Theme Wordlists | #4 NPU offload (ANE, fp16), #8 Weight pre-packing / layout at load, #14 Reverse-engineered matrix units (+13) | 3 | S5, S13 | 3 | 0 | dark |
| distant-organ: Ringing Up | #36 Token merging of identical masks | 2.5 | S13, S17 | 3 | 0 | dark |
| distant-organ: Rebus Squares | #37 Token eviction / sparse attention, #38 Vocabulary-head shortcuts (MIPS/LSH/pruned argmax), #40 Reuse previous step's logits (+9) | 2.5 | S5, S12 | 1 | 1 | dark |
| fish-water-flip: Backpressure Spigot | #49 Early answer commit (Prophet) | 2 | S7, S14, S15 | 3 | 0 | dark |
| fish-water-flip: Lazy Ending | #49 Early answer commit (Prophet) | 2 | S7, S14, S15 | 3 | 0 | dark |
| distant-organ: Brief Book | #64 Switch family (Duo, Eso-LM), #66 A2D: convert AR models | 2 | S5, S12 | 5 | 0 | dark |
| distant-organ: Chord Head | #64 Switch family (Duo, Eso-LM), #66 A2D: convert AR models | 2 | S5, S12 | 5 | 0 | dark |
| rorys-six: Confidence Phone Tree | #4 NPU offload (ANE, fp16), #77 Analog / optical compute | 2 | S10, S13 | 4 | 0 | dark |
| distant-organ: Plain Hunt Peal | #18 Huge pages / mlock / mmap, #19 Thermal mods / overclock, #70 Resident server / preload | 2 | S11, S13 | 3 | 0 | dark |
| fish-water-flip: EOS Watchman | #32 Incremental view maintenance / delta propagation, #35 Truncate / summarize the all-mask tail, #39 Head only on likely-to-commit positions (+1) | 2 | S7, S14 | 2 | 0 | dark |
| fish-water-flip: Tail Hibernation, Concurrent | #32 Incremental view maintenance / delta propagation, #35 Truncate / summarize the all-mask tail, #39 Head only on likely-to-commit positions (+1) | 2 | S7, S14 | 2 | 0 | dark |
| rorys-six: Golden Hour | #42 Shorter context / prompt compression, #43 Smaller / dynamic block size, #44 Fixed k tokens per step (+5) | 2 | S10, S15 | 1 | 0 | dark |
| rorys-six: Racing Thresholds | #42 Shorter context / prompt compression, #43 Smaller / dynamic block size, #44 Fixed k tokens per step (+5) | 2 | S10, S15 | 1 | 0 | dark |
| rorys-six: Credit-Score Threshold | #42 Shorter context / prompt compression, #43 Smaller / dynamic block size, #44 Fixed k tokens per step (+6) | 2 | S1, S15 | 0 | 0 | dark |
| rorys-six: Surge-Priced Threshold | #42 Shorter context / prompt compression, #43 Smaller / dynamic block size, #44 Fixed k tokens per step (+6) | 2 | S1, S15 | 0 | 0 | dark |
| distant-organ: Tax Table | #38 Vocabulary-head shortcuts (MIPS/LSH/pruned argmax), #40 Reuse previous step's logits | 2 | S5 | 3 | 0 | dark |
| empty-cell: BPE Mender | #52 Remasking strategy choice | 2 | S5 | 3 | 0 | dark |
| empty-cell: Weights as Specialization Constants | #13 Lower-precision compute (fp16/bf16), #17 Pascal DP4A int8 path, #18 Huge pages / mlock / mmap (+4) | 2 | S11 | 3 | 0 | dark |
| rorys-six: Night Shift Threshold Tuning | #9 Autotuning / compiler codegen, #10 Superoptimization / AI-written kernels, #73 Pool the house's machines | 2 | S10 | 2 | 0 | dark |
| distant-organ: Pre-printed Forms | #35 Truncate / summarize the all-mask tail, #39 Head only on likely-to-commit positions | 2 | S17 | 1 | 0 | dark |
| empty-cell: The CPU Auditor | #34 Dead-code elimination (head on masked positions), #55 Speculative / draft-verify decoding, #57 Multigrid / coarse-to-fine | 2 | S7 | 1 | 0 | dark |
| distant-organ: Untranslate Lane | #64 Switch family (Duo, Eso-LM), #66 A2D: convert AR models | 1.5 | S5, S12 | 3 | 1 | dark |
| wrong-medium: Aliased Masks | #36 Token merging of identical masks | 1.5 | S13, S17 | 2 | 0 | dark |
| wrong-medium: Occlusion Census | #19 Thermal mods / overclock | 1.5 | S11, S13 | 1 | 1 | dark |
| empty-cell: Bank-Aligned Permutation | #18 Huge pages / mlock / mmap, #21 Fold constants into weights, #70 Resident server / preload | 1.5 | S11 | 1 | 1 | dark |
| fish-water-flip: Accordion Row | #35 Truncate / summarize the all-mask tail, #39 Head only on likely-to-commit positions, #41 Early exit / layer skip / mixture-of-depths (+1) | 1.5 | S14 | 1 | 1 | dark |
| fish-water-flip: Free-Running Encoder | #12 Pipelining / double buffering, #43 Smaller / dynamic block size, #44 Fixed k tokens per step (+4) | 1.5 | S7 | 0 | 1 | dark |
| fish-water-flip: Two-Block Relay | #43 Smaller / dynamic block size, #44 Fixed k tokens per step, #45 Confidence-threshold parallel decoding (+4) | 1.5 | S7 | 0 | 1 | dark |
| rorys-six: Gossip Commits | #43 Smaller / dynamic block size, #44 Fixed k tokens per step, #45 Confidence-threshold parallel decoding (+6) | 1.5 | S1 | 0 | 1 | dark |
| rorys-six: The Three-Host Jury | #43 Smaller / dynamic block size, #44 Fixed k tokens per step, #45 Confidence-threshold parallel decoding (+4) | 1.5 | S10 | 0 | 1 | dark |
| wrong-medium: Confidence Sonata | #42 Shorter context / prompt compression, #43 Smaller / dynamic block size, #44 Fixed k tokens per step (+4) | 1.5 | S15 | 0 | 1 | dark |
| empty-cell: Night Shift Trajectories | #52 Remasking strategy choice | 1.5 | — | 2 | 1 | dark |
| empty-cell: The Empty-Prompt Ghost | #52 Remasking strategy choice | 1.5 | — | 2 | 1 | dark |
| distant-organ: Endpapers | #27 Prefix KV cache, #28 Dual cache (prefix + suffix), #29 Delayed / adaptive feature caching (+3) | 1.5 | — | 1 | 1 | dark |
| rorys-six: Tariff Book | #9 Autotuning / compiler codegen, #10 Superoptimization / AI-written kernels | 1.5 | — | 1 | 1 | dark |
| distant-organ: Filed Flight Plan | #38 Vocabulary-head shortcuts (MIPS/LSH/pruned argmax), #40 Reuse previous step's logits | 1 | S5, S13 | 2 | 0 | dark |
| empty-cell: Low-Toggle Mantissas | #4 NPU offload (ANE, fp16), #77 Analog / optical compute | 1 | S11, S13 | 2 | 0 | dark |
| wrong-medium: Mask as Fog | #41 Early exit / layer skip / mixture-of-depths | 1 | S12, S13 | 2 | 0 | dark |
| distant-organ: Place Notation | #38 Vocabulary-head shortcuts (MIPS/LSH/pruned argmax), #40 Reuse previous step's logits, #41 Early exit / layer skip / mixture-of-depths | 1 | S5, S12 | 1 | 0 | dark |
| distant-organ: Slot Allocation | #18 Huge pages / mlock / mmap, #19 Thermal mods / overclock, #70 Resident server / preload | 1 | S11, S13 | 1 | 0 | dark |
| fish-water-flip: Length Tournament | #49 Early answer commit (Prophet) | 1 | S7, S14 | 1 | 0 | dark |
| fish-water-flip: Tunnel From Both Ends | #51 Dynamic / learned answer length | 1 | S7, S14 | 1 | 0 | dark |
| fish-water-flip: Wall-Clock Thermostat | #49 Early answer commit (Prophet) | 1 | S14, S15 | 1 | 0 | dark |
| rorys-six: Pay-on-Read | #49 Early answer commit (Prophet) | 1 | S14, S15 | 1 | 0 | dark |
| wrong-medium: Blend-Unit Split-K | #19 Thermal mods / overclock | 1 | S11, S13 | 1 | 0 | dark |
| wrong-medium: Conditional Rendering Clock | #5 One command buffer per step / block on GPU, #50 Early stop at EOS | 1 | S11, S14 | 1 | 0 | dark |
| wrong-medium: Lazy Directory | #49 Early answer commit (Prophet) | 1 | S14, S15 | 1 | 0 | dark |
| wrong-medium: Page-Filling Typesetter | #49 Early answer commit (Prophet) | 1 | S14, S15 | 1 | 0 | dark |
| wrong-medium: Round for Eight Cores | #14 Reverse-engineered matrix units, #16 GPGPU via graphics shaders, #76 Spreadsheet / redstone / esolang LLMs | 1 | S7, S13 | 1 | 0 | dark |
| rorys-six: Blindfolded Relay | #55 Speculative / draft-verify decoding, #56 AR-assisted unmasking / warm start from draft | 1 | S7, S10 | 0 | 0 | dark |
| rorys-six: Remasking Auditor on tosh | #55 Speculative / draft-verify decoding, #56 AR-assisted unmasking / warm start from draft | 1 | S7, S10 | 0 | 0 | dark |
| rorys-six: Straggler Siding | #69 N processes, one handle each | 1 | S1, S10 | 0 | 0 | dark |
| distant-organ: Catchwords | #21 Fold constants into weights | 1 | S13 | 2 | 0 | dark |
| empty-cell: Readback of Four Bytes | #5 One command buffer per step / block on GPU | 1 | S11 | 2 | 0 | dark |
| empty-cell: Softmax Without a Max | #13 Lower-precision compute (fp16/bf16), #17 Pascal DP4A int8 path, #59 Weight quantization (+1) | 1 | S11 | 2 | 0 | dark |
| distant-organ: Bell Fire | #38 Vocabulary-head shortcuts (MIPS/LSH/pruned argmax), #40 Reuse previous step's logits | 1 | S5 | 1 | 0 | dark |
| distant-organ: Cheater Squares | #38 Vocabulary-head shortcuts (MIPS/LSH/pruned argmax), #40 Reuse previous step's logits | 1 | S5 | 1 | 0 | dark |
| fish-water-flip: Last Word First | #35 Truncate / summarize the all-mask tail, #39 Head only on likely-to-commit positions, #49 Early answer commit (Prophet) | 1 | S14 | 1 | 0 | dark |
| fish-water-flip: Mid-Pass Commit | #34 Dead-code elimination (head on masked positions) | 1 | S7 | 1 | 0 | dark |
| wrong-medium: Teletext Answer | #52 Remasking strategy choice | 1 | S15 | 1 | 0 | dark |
| fish-water-flip: Branch Predictor for Commits | #1 Kernel tuning / tiling, #2 Multithreading / worker pool, #3 GPU offload (+7) | 1 | S7 | 0 | 0 | dark |
| fish-water-flip: Hogwild Sampler | #43 Smaller / dynamic block size, #44 Fixed k tokens per step, #45 Confidence-threshold parallel decoding (+3) | 1 | S7 | 0 | 0 | dark |
| fish-water-flip: Staircase Clock | #43 Smaller / dynamic block size, #44 Fixed k tokens per step, #45 Confidence-threshold parallel decoding (+3) | 1 | S7 | 0 | 0 | dark |
| rorys-six: Sommelier Sibling | #43 Smaller / dynamic block size, #44 Fixed k tokens per step, #45 Confidence-threshold parallel decoding (+4) | 1 | S10 | 0 | 0 | dark |
| rorys-six: The Confidence Exchange | #43 Smaller / dynamic block size, #44 Fixed k tokens per step, #45 Confidence-threshold parallel decoding (+5) | 1 | S1 | 0 | 0 | dark |
| wrong-medium: Bilinear Accumulator | #4 NPU offload (ANE, fp16), #14 Reverse-engineered matrix units, #16 GPGPU via graphics shaders (+8) | 1 | S13 | 0 | 0 | dark |
| wrong-medium: Depth Buffer Election | #4 NPU offload (ANE, fp16), #14 Reverse-engineered matrix units, #16 GPGPU via graphics shaders (+8) | 1 | S13 | 0 | 0 | dark |
| wrong-medium: Garden Rows | #43 Smaller / dynamic block size, #44 Fixed k tokens per step, #45 Confidence-threshold parallel decoding (+3) | 1 | S7 | 0 | 0 | dark |
| wrong-medium: Scanout Answer | #42 Shorter context / prompt compression, #43 Smaller / dynamic block size, #44 Fixed k tokens per step (+4) | 1 | S15 | 0 | 0 | dark |
| empty-cell: Compiled Remask Plan | #48 Learned unmasking policy | 1 | — | 2 | 0 | halo? |
| empty-cell: The Regret Table | #48 Learned unmasking policy | 1 | — | 2 | 0 | halo? |
| distant-organ: Loss Carryforward | #27 Prefix KV cache, #28 Dual cache (prefix + suffix), #29 Delayed / adaptive feature caching (+3) | 1 | — | 1 | 0 | halo? |
| empty-cell: Golden-Shadow Notarization Prebuilt | #8 Weight pre-packing / layout at load, #24 AMX head without NEON transpose, #34 Dead-code elimination (head on masked positions) (+1) | 1 | — | 1 | 0 | halo? |
| empty-cell: The Margin Notary | #8 Weight pre-packing / layout at load, #24 AMX head without NEON transpose, #34 Dead-code elimination (head on masked positions) (+1) | 1 | — | 1 | 0 | halo? |
| empty-cell: Mask Twins | #36 Token merging of identical masks | 0.5 | S17 | 1 | 0 | dark |
| rorys-six: Mask Timeshare | #67 Batching many requests, #68 Continuous batching | 0.5 | S1 | 0 | 1 | dark |
| empty-cell: Rows That Didn't Hear Anything | #34 Dead-code elimination (head on masked positions) | 0.5 | — | 1 | 1 | halo? |
| empty-cell: Sixteen-Bit Ghost, Thirty-Two-Bit Commit | #58 Mixed-precision iterative refinement | 0.5 | — | 0 | 1 | halo? |
| wrong-medium: PipeWire Metronome | #19 Thermal mods / overclock | 0 | S11, S13 | 0 | 0 | glare: halo, or a missing slice |
| fish-water-flip: Hedging Closes the Block | #49 Early answer commit (Prophet) | 0 | S14 | 0 | 0 | glare: halo, or a missing slice |
| wrong-medium: Minmax Sampler Ladder | #14 Reverse-engineered matrix units, #16 GPGPU via graphics shaders, #76 Spreadsheet / redstone / esolang LLMs | 0 | S13 | 0 | 0 | glare: halo, or a missing slice |
| wrong-medium: Tile Memory Attention | #14 Reverse-engineered matrix units, #16 GPGPU via graphics shaders, #76 Spreadsheet / redstone / esolang LLMs | 0 | S13 | 0 | 0 | glare: halo, or a missing slice |
| wrong-medium: Weights in ASTC | #4 NPU offload (ANE, fp16), #77 Analog / optical compute | 0 | S13 | 0 | 0 | glare: halo, or a missing slice |
| empty-cell: Liveness Backwards From the Head | #34 Dead-code elimination (head on masked positions) | 0 | — | 1 | 0 | glare: halo, or a missing slice |

