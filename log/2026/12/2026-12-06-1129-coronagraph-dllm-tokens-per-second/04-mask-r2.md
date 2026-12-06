# Darkness report: ways to raise tokens/s of masked-diffusion text generation (dllm-hub Qwen3-0.6B MDLM and siblings) on gold, tosh, and cake

182 stars · 17 slices · 0 glimpses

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

## Least-visited dark sides (aim here; fish-water edges first)

| Slice | Dark side | Stars there | Share | Who lives there |
|---|---|---|---|---|
| S17 | activations found to depend only on (token, position), then shared or tabulated | 6 | 3% | r1 distant-organ: Ringing Up, r1 distant-organ: Pre-printed Forms, r1 empty-cell: Mask Twins, r1 wrong-medium: Aliased Masks, r1 wrong-medium: Prompt Baked into SPIR-V (+1) |
| S1 | throughput summed over many requests | 11 | 6% | #67 Batching many requests, #68 Continuous batching, #69 N processes, one handle each, #71 auto routing by row length, #74 Result / semantic cache (+6) |
| S8 | prompt cached, compressed, or reshaped | 14 | 8% | #27 Prefix KV cache, #28 Dual cache (prefix + suffix), #29 Delayed / adaptive feature caching, #30 Feature caching from image diffusion, #31 I/P-frame refresh (+9) |
| S15 | request, answer, or metric redefined | 16 | 9% | #42 Shorter context / prompt compression, #74 Result / semantic cache, #75 Gaming the tokenizer / counting differently, r1 fish-water-flip: Wall-Clock Thermostat, r1 fish-water-flip: Backpressure Spigot (+11) |
| S10 | several models, replicas, or hosts | 17 | 9% | #55 Speculative / draft-verify decoding, #56 AR-assisted unmasking / warm start from draft, #69 N processes, one handle each, #71 auto routing by row length, #73 Pool the house's machines (+12) |
| S14 | length or termination decided during generation | 19 | 10% | #49 Early answer commit (Prophet), #50 Early stop at EOS, #51 Dynamic / learned answer length, r1 fish-water-flip: Last Word First, r1 fish-water-flip: Accordion Row (+14) |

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

38 more surprising cells (use --top or --per-slice).

