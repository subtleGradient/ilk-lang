# Darkness report: ways to raise tokens/s of masked-diffusion text generation (dllm-hub Qwen3-0.6B MDLM and siblings) on gold, tosh, and cake

77 stars · 16 slices · 0 glimpses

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

## Least-visited dark sides (aim here; fish-water edges first)

| Slice | Dark side | Stars there | Share | Who lives there |
|---|---|---|---|---|
| S14 | length or termination decided during generation | 3 | 4% | #49 Early answer commit (Prophet), #50 Early stop at EOS, #51 Dynamic / learned answer length |
| S15 | request, answer, or metric redefined | 3 | 4% | #42 Shorter context / prompt compression, #74 Result / semantic cache, #75 Gaming the tokenizer / counting differently |
| S7 | steps overlapped, concurrent, or event-driven | 3 | 4% | #12 Pipelining / double buffering, #32 Incremental view maintenance / delta propagation, #55 Speculative / draft-verify decoding |
| S5 | approximate, reused, or re-tokenized output space | 4 | 5% | #38 Vocabulary-head shortcuts (MIPS/LSH/pruned argmax), #40 Reuse previous step's logits, #74 Result / semantic cache, #75 Gaming the tokenizer / counting differently |
| S1 | throughput summed over many requests | 5 | 6% | #67 Batching many requests, #68 Continuous batching, #69 N processes, one handle each, #71 auto routing by row length, #74 Result / semantic cache |
| S10 | several models, replicas, or hosts | 5 | 6% | #55 Speculative / draft-verify decoding, #56 AR-assisted unmasking / warm start from draft, #69 N processes, one handle each, #71 auto routing by row length, #73 Pool the house's machines |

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

