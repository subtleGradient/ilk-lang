# Darkness report: ways to raise tokens/s of masked-diffusion text generation (dllm-hub Qwen3-0.6B MDLM and siblings) on gold, tosh, and cake

182 stars · 18 slices · 52 glimpses

## Slices (heads = lit side by convention)

| Slice | Razor | Heads | Tails | H | T | ? | Dark share | Edge |
|---|---|---|---|---|---|---|---|---|
| S1 | metric unit | tokens/s of one request | throughput summed over many requests | 170 | 11 | 1 | 6% | dim |
| S2 | work per step | full network over the whole row every step | a step computes only part of the layers, positions, or head | 134 | 47 | 1 | 26% |  |
| S3 | weight values | shipped fp32 weight values | weights altered (precision, pruning, factoring, retraining, other model) | 142 | 38 | 2 | 21% |  |
| S4 | output fidelity | output tokens may change | golden temperature-0 tokens kept | 120 | 59 | 3 | 33% |  |
| S5 | output space | full-vocabulary scoring at each scored position | approximate, reused, or re-tokenized output space | 160 | 22 | 0 | 12% |  |
| S6 | commitment | committed tokens final, blocks in reading order | tokens revised after commit or drafted then repaired | 159 | 22 | 1 | 12% |  |
| S7 | step clock | steps strictly sequential | steps overlapped, concurrent, or event-driven | 156 | 22 | 4 | 12% |  |
| S8 | prompt handling | prompt taken whole and re-encoded each step | prompt cached, compressed, or reshaped | 166 | 14 | 2 | 8% | dim |
| S9 | when work happens | all work inside the timed request | work moved before the request (load time, build time, precompute) | 143 | 39 | 0 | 21% |  |
| S10 | model instances | one model instance on one host | several models, replicas, or hosts | 163 | 17 | 2 | 9% | dim |
| S11 | cost attacked | arithmetic or weight traffic | overheads: launch, sync, memory system, thermals, counting | 159 | 21 | 2 | 12% |  |
| S12 | architecture | network graph fixed | network graph reshaped (depth, width, attention, family) | 160 | 21 | 1 | 12% |  |
| S13 | hardware use | hardware used as its vendor intends | off-label or reverse-engineered hardware use | 148 | 33 | 1 | 18% |  |
| S14 | answer length | length fixed up front in blocks | length or termination decided during generation | 163 | 19 | 0 | 10% |  |
| S15 | task contract | request and metric as given | request, answer, or metric redefined | 166 | 16 | 0 | 9% | dim |
| S16 | who makes it | code and policy hand-built by us | adopted from external software or made by search/training | 157 | 23 | 2 | 13% |  |
| S17 | input dependence | each activation treated as a function of the whole request | activations found to depend only on (token, position), then shared or tabulated | 173 | 6 | 3 | 3% | faint |
| S18 | commit selection | every masked position of the block is scored to pick the commit | positions ruled out or settled without being scored (certified bound, rank, or table) | 177 | 4 | 1 | 2% | faint |

## Least-visited dark sides (aim here; fish-water edges first)

| Slice | Dark side | Stars there | Share | Who lives there |
|---|---|---|---|---|
| S18 | positions ruled out or settled without being scored (certified bound, rank, or table) | 4 | 2% | #39 Head only on likely-to-commit positions, #40 Reuse previous step's logits, r1 distant-organ: Cheater Squares, spot Checkerboard Steps |
| S17 | activations found to depend only on (token, position), then shared or tabulated | 6 | 3% | r1 distant-organ: Ringing Up, r1 distant-organ: Pre-printed Forms, r1 empty-cell: Mask Twins, r1 wrong-medium: Aliased Masks, r1 wrong-medium: Prompt Baked into SPIR-V (+1) |
| S1 | throughput summed over many requests | 11 | 6% | #67 Batching many requests, #68 Continuous batching, #69 N processes, one handle each, #71 auto routing by row length, #74 Result / semantic cache (+6) |
| S8 | prompt cached, compressed, or reshaped | 14 | 8% | #27 Prefix KV cache, #28 Dual cache (prefix + suffix), #29 Delayed / adaptive feature caching, #30 Feature caching from image diffusion, #31 I/P-frame refresh (+9) |
| S15 | request, answer, or metric redefined | 16 | 9% | #42 Shorter context / prompt compression, #74 Result / semantic cache, #75 Gaming the tokenizer / counting differently, r1 fish-water-flip: Wall-Clock Thermostat, r1 fish-water-flip: Backpressure Spigot (+11) |
| S10 | several models, replicas, or hosts | 17 | 9% | #55 Speculative / draft-verify decoding, #56 AR-assisted unmasking / warm start from draft, #69 N processes, one handle each, #71 auto routing by row length, #73 Pool the house's machines (+12) |

## Surprising cells (empty, or thin versus independence)

| Cell | Means | Kind | Observed | Expected |
|---|---|---|---|---|
| S3=T × S4=T | weights altered (precision, pruning, factoring, retraining, other model) AND golden temperature-0 tokens kept | thin | 3 | 12.1 |
| S2=H × S8=T | full network over the whole row every step AND prompt cached, compressed, or reshaped | thin | 2 | 10.3 |
| S4=T × S12=T | golden temperature-0 tokens kept AND network graph reshaped (depth, width, attention, family) | empty | 0 | 7.0 |
| S2=T × S11=T | a step computes only part of the layers, positions, or head AND overheads: launch, sync, memory system, thermals, counting | empty | 0 | 5.5 |
| S7=T × S9=T | steps overlapped, concurrent, or event-driven AND work moved before the request (load time, build time, precompute) | empty | 0 | 4.8 |
| S13=T × S16=T | off-label or reverse-engineered hardware use AND adopted from external software or made by search/training | empty | 0 | 4.2 |
| S9=T × S14=T | work moved before the request (load time, build time, precompute) AND length or termination decided during generation | empty | 0 | 4.1 |
| S6=T × S13=T | tokens revised after commit or drafted then repaired AND off-label or reverse-engineered hardware use | empty | 0 | 4.0 |
| S3=T × S7=T | weights altered (precision, pruning, factoring, retraining, other model) AND steps overlapped, concurrent, or event-driven | thin | 1 | 4.5 |
| S11=T × S16=T | overheads: launch, sync, memory system, thermals, counting AND adopted from external software or made by search/training | empty | 0 | 2.7 |
| S5=T × S10=T | approximate, reused, or re-tokenized output space AND several models, replicas, or hosts | empty | 0 | 2.1 |
| S12=T × S15=T | network graph reshaped (depth, width, attention, family) AND request, answer, or metric redefined | empty | 0 | 1.9 |

53 more surprising cells (use --top or --per-slice).

## Glimpses (ordered by darkness, not value)

| Glimpse | Nearest star | Distance | Rare sides | Cells | ? | Label |
|---|---|---|---|---|---|---|
| binary-star: Second Opinion from the Future | r1 wrong-medium: Prompt Baked into SPIR-V | 2.5 | S8, S17 | 5 | 1 | dark |
| binary-star: Fixed-Point Shrine | r1 distant-organ: Pre-printed Forms | 2.5 | S10, S17 | 4 | 1 | dark |
| binary-star: Weights' Own Answer | #8 Weight pre-packing / layout at load, #24 AMX head without NEON transpose, #72 Cost-based planner: engine per operator (+5) | 2.5 | S17 | 2 | 1 | dark |
| role-reversal: Delayed Class Resolution by Renumbering | #13 Lower-precision compute (fp16/bf16), #17 Pascal DP4A int8 path, #58 Mixed-precision iterative refinement (+3) | 2.5 | — | 0 | 3 | dark |
| binary-star: Rumor Mill | r1 rorys-six: Straggler Siding | 2 | S1, S10, S17 | 4 | 0 | dark |
| binary-star: Ballast Channels | #61 Pruning / smaller model, #62 Low-rank / SVD factorization, spot Vocabulary Trimming | 2 | S17 | 4 | 0 | dark |
| binary-star: Sleeping Masks | r1 distant-organ: Pre-printed Forms | 2 | S17 | 3 | 0 | dark |
| role-reversal: Parallel Blocks by Consent | #64 Switch family (Duo, Eso-LM), #66 A2D: convert AR models, #73 Pool the house's machines | 2 | — | 0 | 2 | dark |
| narrowband: Quiet Hours Prompt | #42 Shorter context / prompt compression | 1.5 | S8, S15 | 2 | 1 | dark |
| narrowband: Context-Distilled Weights | spot Sequence-Level KD Corpus | 1.5 | S8 | 2 | 0 | dark |
| narrowband: Prompt in the Z Register | #5 One command buffer per step / block on GPU | 1.5 | S8 | 2 | 1 | dark |
| role-reversal: A Mask Embedding Fitted to the Hardware | #13 Lower-precision compute (fp16/bf16), #17 Pascal DP4A int8 path, #59 Weight quantization (+1) | 1.5 | S17 | 2 | 1 | dark |
| binary-star: Ledger of Absent Influence | r1 distant-organ: Pre-printed Forms, spot Devlin Precompute | 1.5 | S17 | 1 | 1 | dark |
| role-reversal: Canonical Order Treaty | #8 Weight pre-packing / layout at load, #21 Fold constants into weights, #24 AMX head without NEON transpose (+1) | 1.5 | S15 | 1 | 1 | dark |
| role-reversal: Stale Mantissa | #13 Lower-precision compute (fp16/bf16), #17 Pascal DP4A int8 path, #59 Weight quantization (+4) | 1.5 | — | 1 | 1 | dark |
| role-reversal: Zero Lanes for Turbo | #61 Pruning / smaller model, #62 Low-rank / SVD factorization, r1 empty-cell: Softmax Without a Max (+1) | 1.5 | — | 1 | 1 | dark |
| role-reversal: Golden CI on the Idle Cores | spot Sequence-Level KD Corpus | 1.5 | — | 0 | 2 | dark |
| role-reversal: Neuron Fission | #21 Fold constants into weights, #61 Pruning / smaller model, #62 Low-rank / SVD factorization (+1) | 1.5 | — | 0 | 1 | dark |
| role-reversal: Warp-Shaped Pruning | #21 Fold constants into weights, #61 Pruning / smaller model, #62 Low-rank / SVD factorization (+1) | 1.5 | — | 0 | 1 | dark |
| binary-star: Unconditional Tokens | r1 distant-organ: Cheater Squares | 1 | S17, S18 | 3 | 0 | dark |
| binary-star: Horizon Constant | spot Devlin Precompute | 1 | S17, S18 | 2 | 0 | dark |
| narrowband: Phrasebook Lengths | #18 Huge pages / mlock / mmap, #70 Resident server / preload | 1 | S8 | 3 | 0 | dark |
| binary-star: Clean Pages Don't Compute | r1 distant-organ: Ringing Up | 1 | S17 | 2 | 0 | dark |
| binary-star: Silent Neuron Register | r1 distant-organ: Pre-printed Forms | 1 | S17 | 2 | 0 | dark |
| narrowband: Answer-First Row | #1 Kernel tuning / tiling, #2 Multithreading / worker pool, #3 GPU offload (+6) | 1 | S8 | 2 | 0 | dark |
| narrowband: Left Margin | #1 Kernel tuning / tiling, #2 Multithreading / worker pool, #3 GPU offload (+6) | 1 | S8 | 2 | 0 | dark |
| binary-star: Hull Over All Prompts | spot Devlin Precompute | 1 | S17 | 1 | 0 | dark |
| binary-star: Post-Mortem Linker | spot Devlin Precompute | 1 | S17 | 1 | 0 | dark |
| narrowband: Prompt Sandwich | #27 Prefix KV cache, #28 Dual cache (prefix + suffix), #29 Delayed / adaptive feature caching (+10) | 1 | S8 | 1 | 0 | dark |
| narrowband: Two-Tone Row | #13 Lower-precision compute (fp16/bf16), #17 Pascal DP4A int8 path, #59 Weight quantization (+1) | 1 | S8 | 1 | 0 | dark |
| role-reversal: Forced-Position Rows Removed | r1 distant-organ: Cheater Squares | 1 | S18 | 0 | 2 | dark |
| role-reversal: Golden-Aligned Basis | #21 Fold constants into weights | 1 | — | 2 | 0 | halo? |
| role-reversal: Tie-Break Passport | #21 Fold constants into weights | 1 | — | 2 | 0 | halo? |
| role-reversal: The Attic | #8 Weight pre-packing / layout at load, #24 AMX head without NEON transpose, #72 Cost-based planner: engine per operator | 1 | — | 1 | 0 | halo? |
| narrowband: Self-Paraphrase Handoff | #42 Shorter context / prompt compression | 0.5 | S8, S15 | 1 | 1 | dark |
| narrowband: The Cloze Desk | #42 Shorter context / prompt compression | 0.5 | S8, S15 | 0 | 1 | dark |
| narrowband: Bag Row | #42 Shorter context / prompt compression | 0.5 | S8 | 1 | 1 | dark |
| narrowband: Alternating Halves | #27 Prefix KV cache, #28 Dual cache (prefix + suffix), #29 Delayed / adaptive feature caching (+4) | 0.5 | S8 | 0 | 1 | dark |
| binary-star: Canary Layer | #35 Truncate / summarize the all-mask tail | 0.5 | — | 0 | 1 | halo? |
| role-reversal: Base-Two Treaty | #21 Fold constants into weights | 0.5 | — | 0 | 1 | halo? |
| role-reversal: KV Head Pooling by Consent | #64 Switch family (Duo, Eso-LM), #66 A2D: convert AR models | 0.5 | — | 0 | 1 | halo? |
| role-reversal: Outlier Lodge | #21 Fold constants into weights | 0.5 | — | 0 | 1 | halo? |
| role-reversal: Tolerance Bond | #21 Fold constants into weights | 0.5 | — | 0 | 1 | halo? |
| narrowband: Hanzi Brief | #42 Shorter context / prompt compression | 0 | S8, S15 | 1 | 0 | glare: halo, or a missing slice |
| narrowband: Hemmed to the Tile Line | #42 Shorter context / prompt compression | 0 | S8, S15 | 1 | 0 | glare: halo, or a missing slice |
| narrowband: Prompt Auction | #42 Shorter context / prompt compression | 0 | S8, S15 | 1 | 0 | glare: halo, or a missing slice |
| narrowband: Tab Recompressor | #42 Shorter context / prompt compression | 0 | S8, S15 | 1 | 0 | glare: halo, or a missing slice |
| binary-star: Tide Tables | r1 distant-organ: Pre-printed Forms | 0 | S17 | 1 | 0 | glare: halo, or a missing slice |
| binary-star: Twin Offsets | r1 distant-organ: Pre-printed Forms | 0 | S17 | 1 | 0 | glare: halo, or a missing slice |
| narrowband: Few-Shot Eviction Lottery | #27 Prefix KV cache, #28 Dual cache (prefix + suffix), #29 Delayed / adaptive feature caching (+3) | 0 | S8 | 0 | 0 | glare: halo, or a missing slice |
| role-reversal: Gauge-Fixed Weights | #21 Fold constants into weights | 0 | — | 1 | 0 | glare: halo, or a missing slice |
| role-reversal: RoPE Pairs Interleaved | #21 Fold constants into weights | 0 | — | 1 | 0 | glare: halo, or a missing slice |
