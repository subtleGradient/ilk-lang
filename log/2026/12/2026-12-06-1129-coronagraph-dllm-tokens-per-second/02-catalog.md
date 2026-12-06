Source: [[00-frame]] · merged from `lanes/s1-canon`, `s2-fringe`, `s3-neighbors`, `s4-glare` (responses verbatim there)

# Catalog: bright stars for "raise dllm tokens/s on our hosts"

Deduplicated; nothing pruned. `found` = which surveyors listed it (c canon, f fringe, n neighbors, g glare).
Stars found by 3–4 surveyors are the brightest.

## Compute faster (same work)

| # | star | one line | found |
|---|---|---|---|
| 1 | Kernel tuning / tiling | hand-tune gemm, attention, head per tier (BLIS-style packing; AMX weight-outer gemm.s; AVX2 head) | c g n |
| 2 | Multithreading / worker pool | split stages over cores (4 workers, 1.3× on gold, shared AMX) | c g |
| 3 | GPU offload | agx / Vulkan GTX 1080 / Metal tiers (task-dllm-gpu-tiers) | c g |
| 4 | NPU offload (ANE, fp16) | encoder on the Neural Engine (Mayaz ane tier, M1 ANE proof) | c g f |
| 5 | One command buffer per step / whole block on GPU | graph capture, block resident on device, CPU sees finished blocks | c g |
| 6 | Operator fusion | fuse norm/rope/swiglu/residual into gemm & attention | c g n |
| 7 | FlashAttention-style tiled attention | no materialized L×L scores | c |
| 8 | Weight pre-packing / layout at load (mmap, GGUF) | tile-ordered weights, no per-step repack | c g n |
| 9 | Autotuning / compiler codegen (TVM, Ansor, Halide, MLIR, torch.compile) | search schedules per host | c f n |
| 10 | Superoptimization / AI-written kernels (STOKE, AlphaDev, KernelBench) | search or LLM-generated kernels | f |
| 11 | Heterogeneous split on one SoC | CPU + GPU + ANE at once, by layer/op/vocab slice | c f g n |
| 12 | Pipelining / double buffering | overlap sampler/host with next step's device work | c n |
| 13 | Lower-precision compute (fp16/bf16 activations) | half-rate hardware (ANE, SME, GPU fp16) | c |
| 14 | Reverse-engineered matrix units (corsix/amx, tinygrad ANE) | drive AMX/ANE directly | f |
| 15 | Single-file C inference (llama2.c, llm.c) | tiny fused forward | f |
| 16 | GPGPU via graphics shaders (WebGL/WebGPU) | for GL/Vulkan-only drivers | f |
| 17 | Pascal DP4A int8 path | GTX 1080 int8 instead of crippled fp16 | f |
| 18 | Huge pages / mlock / mmap | cut TLB misses on 2.4 GB weights | f |
| 19 | Thermal mods / overclock | stop M1 Air throttling, OC the 7700K/1080 | f |
| 20 | Use llama.cpp / ggml / MLX / ORT / Core ML instead | someone else's kernels | g |
| 21 | Fold constants into weights | 1/sqrt(hd) into q-norm (exists) | g |
| 22 | NEON cells for small columns (+ rewrite as .s) | rmsnorm/qknorm/swiglu/transpose | g |
| 23 | Move weight-outer AMX gemm into common.ilk | follow-up | g |
| 24 | AMX head without NEON transpose (pre-transposed E) | 45 of 75 ms; contract change + 0.6 GB | g |
| 25 | x86 gemm swapped roles on idle tosh | tried, dropped | g |
| 26 | Profile first / roofline / Amdahl | measure, then the hottest | c g n |

## Less work per step (same steps)

| # | star | one line | found |
|---|---|---|---|
| 27 | Prefix KV cache (approximate for bidirectional) | Fast-dLLM prefix cache | c g n |
| 28 | Dual cache (prefix + suffix) | Fast-dLLM DualCache | c n |
| 29 | Delayed / adaptive feature caching | dKV-Cache, dLLM-Cache, Elastic-Cache, FreeCache | c f g n |
| 30 | Feature caching from image diffusion | DeepCache, FORA, Δ-DiT, TeaCache, ToCa, Learning-to-Cache, TaylorSeer forecasting | c f n |
| 31 | I/P-frame refresh | full pass every N steps, cheap deltas between | n |
| 32 | Incremental view maintenance / delta propagation / event-driven | recompute only what the changed tokens affect; delta networks, CBInfer | n |
| 33 | Dirty rectangles / bounded active window | recompute a window around new tokens | n |
| 34 | Dead-code elimination | head only on masked positions of the current block (exists) | c n |
| 35 | Truncate / summarize the all-mask tail | DPad scratchpad pruning | n |
| 36 | Token merging (ToMe) of identical masks | merge runs of [MASK] | f |
| 37 | Token eviction / sparse attention / culling | Sparse-dLLM, sliding window | c f n |
| 38 | Vocabulary-head shortcuts: MIPS / LSH / bound-pruned argmax / shortlist | SVD-softmax, SLIDE, WAND-style | c f g n |
| 39 | Head only on likely-to-commit positions | rank by last step's confidence | n |
| 40 | Reuse previous step's logits (temporal reprojection) | refresh only when nearby context changed | n |
| 41 | Early exit / layer skip / mixture-of-depths / LOD | CALM, LayerSkip, SlowFast | c f g n |
| 42 | Shorter context / prompt compression | drop system prompt, LLMLingua | f g |
| 43 | Smaller / dynamic block size | --block knob | c g |

## Fewer steps (more tokens per step)

| # | star | one line | found |
|---|---|---|---|
| 44 | Fixed k tokens per step (steps < tokens) | the standard steps knob | c g |
| 45 | Confidence-threshold parallel decoding | Fast-dLLM threshold 0.9 | c f g n |
| 46 | Entropy-bounded / margin / entropy ordering | EB-Sampler, Dream entropy | c f g |
| 47 | Dilated / planned unmasking schedules | DUS; adjacent tokens dependent | f |
| 48 | Learned unmasking policy | P2 path planning, RL planners, Learn2PD | f n |
| 49 | Early answer commit (Prophet) | stop once margins are large; commit rest | f n |
| 50 | Early stop at EOS | stop after the <|im_end|> block (demo does) | c g |
| 51 | Dynamic / learned answer length | DAEDAL, Edit Flows | c f |
| 52 | Remasking strategy choice | low-conf, random, ReMDM | c g |
| 53 | Jacobi / Lookahead / fixed-point decoding | CLLMs | f n |
| 54 | Higher-order / τ-leaping samplers | discrete diffusion solvers | n |
| 55 | Speculative decoding / self-speculative / draft-verify | Spiffy, DiffuSpec; tiny draft MDLM | c f g n |
| 56 | AR-assisted / guided unmasking, warm start from a draft | AR drafter + dLLM repair | c n |
| 57 | Multigrid / coarse-to-fine | block hierarchies | n |
| 58 | Mixed-precision iterative refinement | low-precision sweeps, fp32 commit | n |

## Model changes

| # | star | one line | found |
|---|---|---|---|
| 59 | Weight quantization (int8/int4/k-quants/bf16) | bf16 measured 7–18% slower on AMX | c f g n |
| 60 | Ternary / binary / XNOR weights, LUT GEMM (BitNet, T-MAC) | multiply-free | f |
| 61 | Pruning (2:4, SparseGPT, Wanda), smaller model | | c f n |
| 62 | Low-rank / SVD factorization | | f n |
| 63 | Step distillation (SDTT, Di[M]O, DLM-One, consistency) | | c f g |
| 64 | Switch family (Duo, Eso-LM AR+MDM hybrid) | paper frontier | f g |
| 65 | Block diffusion BD3LM with exact cache | task-dllm-bd3lm | c g n |
| 66 | A2D: convert AR models, reuse AR tricks | dllm examples/a2d, Dream | c |

## Serving / system

| # | star | one line | found |
|---|---|---|---|
| 67 | Batching many requests | read weights once for B rows (Mayaz finding 3) | c g n |
| 68 | Continuous batching | vLLM, dInfer | n |
| 69 | N processes, one handle each | Mayaz parallel row | g |
| 70 | Resident server / preload / cached device context | dllm serve, Mayaz Resident | c g |
| 71 | auto routing by row length | Mayaz auto | g |
| 72 | Cost-based planner: engine per operator | ILK tiers per platform | n |
| 73 | Pool the house's machines (exo, distributed-llama) | gold + cake + tosh pipeline | f |
| 74 | Result / semantic cache | GPTCache | f n |
| 75 | Gaming the tokenizer / counting differently | Goodhart joke | f |
| 76 | Spreadsheet / redstone / esolang LLMs | edge of "any substrate" | f |
| 77 | Analog / optical compute | `boundary` (hardware we lack) | f |

## Printed filter examples (bright for any lane)

78 effect-ledger syntax · 79 ambiguity-as-feature (a line denotes a set of encodings) · 80 knitting-chart medium (g)

## "Of course" assumptions (merged)

1. One generation = one prompt → one answer; tokens/s is per request, not house throughput. (c f g n)
2. Every step runs the same full 28-layer dense network at full width over the whole row; speed = cheaper pass or fewer passes. (c g n)
3. Weights are fixed, read in full every step, identical at every step and position; changed only offline. (c f n)
4. Output space is the fixed 151936-word vocabulary at every masked position, argmax/softmax, Qwen BPE tokens. (c f g n)
5. Committed tokens are final (or remasked only by the sampler); the answer grows monotonically, blocks in reading order. (c f g n)
6. Steps are strictly sequential, a global clock tick for the whole row; step k+1 waits for step k. (f n)
7. The prompt is complete before generation, re-encoded every step, and can't be chosen or shaped. (c f g)
8. Wall clock starts at the request; nothing is precomputed before a prompt exists. (f g n)
9. One host and one model replica; units are partitioned by operator, not by step, position, or request. (c f g n)
10. Arithmetic (or weight traffic) is the cost; tokenization, sampling, I/O are noise. (c n)
11. Correctness = the golden fp32 temperature-0 tokens, or a benchmark score; never "acceptable to the reader". (c f g n)
12. The architecture is a given to work around, not a variable reshaped per step. (c f)
13. Each step is a pure function of the current row; state between steps is only a cache. (f)
14. Hardware is used as intended: matrix units for matmul, GPU for arithmetic, ANE for convolutions. (f)
15. The whole answer must exist before it counts; streaming/partial answers don't count. (f)
16. The answer length is chosen up front in whole 64-token blocks. (g)
17. Speed is bought from hardware or sampler; what the user wants and what "done" means are given. (g)
