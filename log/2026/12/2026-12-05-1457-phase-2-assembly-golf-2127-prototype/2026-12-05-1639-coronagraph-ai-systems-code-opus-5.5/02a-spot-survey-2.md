Source: [[log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5|coronagraph: AI systems code]]

# Spot survey 2: LLM-inference efficiency research, 2023-2026

Region: activation sparsity, bit-plane and any-precision weights, dynamic and mixed-precision decoding, speculative decoding variants, runtime weight repacking, MIPS and top-k screening, KV-cache compression, verifiable inference, CPU encoder inference, and self-optimizing inference kernels.

This survey lists 30 stars. Star names are the keys in `spot-2.toml`. Prior art that [`02-catalog.md`](02-catalog.md) or [`02b-seen-r1.md`](02b-seen-r1.md) already names was skipped; see "Skipped" below. "Near" points to the closest existing catalog star or seen glimpse, for the controller's merge pass.

## Stars

| # | Star | One line | Citation | Near |
|---|---|---|---|---|
| 1 | Lookahead Jacobi decoding | Decode many future positions in parallel as a fixed-point iteration, harvest n-grams from the trajectory, and verify them, with no draft model. | Santilli et al. 2023; Fu et al., Lookahead Decoding, ICML 2024; CLLMs (Kou et al. 2024) | #95 Change the execution contract |
| 2 | Token-tree verification with feature-level drafter | A light head drafts from the target's own hidden features and grows a confidence-shaped token tree; the target verifies the whole tree in one pass under a tree attention mask. | SpecInfer (ASPLOS 2024); EAGLE, EAGLE-2, EAGLE-3 (Li et al. 2024-25) | #95 |
| 3 | Self-speculative layer skipping | The model drafts for itself by skipping layers, then verifies with the full stack; there's no second model. | Draft & Verify (Zhang et al., ACL 2024); LayerSkip (Elhoushi et al., ACL 2024); SWIFT (Xia et al., ICLR 2025) | #95 |
| 4 | Calibrated per-token early exit | Stop computing layers for a token once a calibrated confidence test says the full model would agree, under a stated consistency risk. | CALM (Schuster et al., NeurIPS 2022) | |
| 5 | Diffusion language model decoding | Replace left-to-right decoding with iterative parallel denoising of many tokens per step. | LLaDA (Nie et al. 2025); Inception Labs Mercury (2025) | |
| 6 | Model cascades and query routing | Send each query to the cheapest model likely to answer it, and escalate on failure or low score. | FrugalGPT (Chen et al. 2023); RouteLLM (Ong et al. 2024) | |
| 7 | Asymmetric KV-cache quantization | Quantize keys per channel and values per token to 2-4 bits, and keep a small full-precision residual window. | KIVI (Liu et al., ICML 2024); KVQuant (Hooper et al., NeurIPS 2024) | |
| 8 | Attention-mass KV eviction and sinks | Keep a fixed-size cache of heavy-hitter tokens plus a few initial "sink" tokens, and drop the rest. | H2O (Zhang et al., NeurIPS 2023); StreamingLLM (Xiao et al., ICLR 2024); SnapKV (Li et al. 2024) | |
| 9 | Top-k screening for attention and vocabulary | Use cheap per-block bounds or a learned candidate set to choose which KV pages or vocabulary rows can reach the top k, and compute exact scores only for those. | Quest (Tang et al., ICML 2024); L2S (Chen et al., ICLR 2019) | Tide Layout (seen; LEMP, FEXIPRO) |
| 10 | Paged and prefix-shared KV memory | Manage the KV cache as fixed-size pages behind a block table, and reuse shared prompt prefixes across requests through a radix tree. | vLLM PagedAttention (Kwon et al., SOSP 2023); SGLang RadixAttention (Zheng et al. 2024) | |
| 11 | Prefill-decode disaggregation | On top of iteration-level batching, run compute-bound prefill and memory-bound decode on separate pools, even separate GPU SKUs, sized for latency SLOs, power, and cost. | Orca (Yu et al., OSDI 2022); DistServe (Zhong et al., OSDI 2024); Splitwise (Patel et al., ISCA 2024) | |
| 12 | Latent KV with matrix absorption | Cache a low-rank latent instead of per-head K and V, and fold the up-projections into the query and output matrices at inference. | DeepSeek-V2 MLA (2024) | |
| 13 | Lookup-table low-bit GEMM | Precompute small tables of activation partial sums and index them with packed weight bits, so table lookups replace multiply-accumulate. | LUT-GEMM (Park et al., ICLR 2024); T-MAC (Wei et al., EuroSys 2025); bitnet.cpp (2024-25) | |
| 14 | Equivalence transforms before quantization | Apply exact rescalings or orthogonal rotations (random, Hadamard, or learned) so that outliers spread out, then quantize, and fuse the inverse into the kernel. | SmoothQuant (Xiao et al., ICML 2023); QuaRot (Ashkboos et al., NeurIPS 2024); SpinQuant (Liu et al., ICLR 2025) | #109 Weight surgery |
| 15 | Codebook and trellis weights decoded in-kernel | Store weights as indices into learned or lattice codebooks or trellis codes, and decode them in registers during GEMV, trading ALU work for bandwidth. | AQLM (Egiazarian et al., ICML 2024); QuIP# E8P (Tseng et al., ICML 2024); QTIP (Tseng et al., NeurIPS 2024) | #109; Format Descriptors (seen) |
| 16 | Kernel-cost-aware quantization co-design | Choose the quantization scheme by what the GEMM main loop can afford; two-level group scales, for example, keep dequantization inside the tensor-core pipeline. | QServe W4A8KV4 (Lin et al., MLSys 2025) | |
| 17 | Microscaling block formats co-designed with silicon | A vendor-consortium standard for narrow numbers with one shared scale per small block, implemented directly in hardware. | OCP Microscaling spec (2023); Rouhani et al. 2023; NVIDIA NVFP4 (Blackwell) | |
| 18 | LP-planned offloading | Solve a linear program for where weights, KV cache, and activations live across GPU, CPU, and disk, then run a zig-zag block schedule for throughput. | FlexGen (Sheng et al., ICML 2023) | |
| 19 | Flash-resident weights with bundled layout | Keep the weights on flash, load only the rows predicted active using row-column bundling, and reuse a sliding window of recent neurons. | LLM in a flash (Alizadeh et al., ACL 2024) | Its predictor is Deja Vu-style (seen), but the flash layout isn't. |
| 20 | Whole-model megakernel | Fuse the whole forward pass into one persistent kernel that runs a per-model instruction schedule, which removes launch bubbles. | Hazy Research, "No Bubbles" megakernel (2025); Mirage Persistent Kernel (2025) | |
| 21 | Tensor-program superoptimizer with probabilistic equivalence | Enumerate kernel-, block-, and thread-level graphs together, and accept those that match the reference under random finite-field tests. | Mirage (Wu et al., OSDI 2025) | #4 Superoptimization |
| 22 | Polynomial exp on FMA pipes | When the special-function unit is the bottleneck, compute some of the exponentials with a cubic polynomial on the FMA units, balancing the pipes. | FlashAttention-4 (Dao, 2025); Modal's FA4 reverse-engineering write-up (2025) | #21 Hardware-aware algorithm redesign |
| 23 | RL-trained kernel writer | Fine-tune a code model with reinforcement learning on measured speedup plus correctness, over multi-turn refinement. | Kevin-32B (Cognition, 2025); CUDA-L1 (2025) | #7 Agentic kernel loop; #43 PIE |
| 24 | Compiled grammar masks with jump-forward | Precompile a grammar into token masks (cache the context-independent tokens and check the rest against a pushdown stack), and emit forced spans without calling the model. | Outlines (Willard & Louf 2023); XGrammar (Dong et al., MLSys 2025); SGLang compressed FSM (2024) | |
| 25 | Zero-knowledge proof of inference | Prove that a committed model produced an output, without revealing the weights, using arithmetic circuits and lookup arguments. | zkLLM (Sun et al., CCS 2024); EZKL | Head Lottery Audit (seen; TOPLOC) |
| 26 | Optimistic fraud-proof inference | Run natively, publish a commitment, and let any challenger bisect a disputed run on a deterministic VM. | opML (Conway et al. 2024) | |
| 27 | Sparse-quantized CPU encoder runtime | Prune and quantize an encoder, then run it depth-first through cache-sized tensor columns on a CPU. | Neural Magic DeepSparse; Optimal BERT Surgeon (Kurtic et al., EMNLP 2022) | #109 |
| 28 | Static embedding distillation | Distill a sentence encoder into a per-token embedding table, so that inference is a lookup and a mean. | Model2Vec (MinishLab 2024); sentence-transformers static embeddings (2025) | |
| 29 | Compiler-scheduled deterministic accelerator | Remove caches, arbiters, and dynamic scheduling so that the compiler places every operation in time and space. | Groq TSP (Abts et al., ISCA 2020); Groq LPU inference (2024) | |
| 30 | Model hardwired into silicon | Bake one model's architecture, or even its weights, into a dedicated chip. | Etched Sohu (2024); Taalas (2025-26) | Deserved Machine (seen, hallway) |

## Skipped because the catalog or seen-r1 already names them

| Prior art | Already covered by |
|---|---|
| Contextual activation sparsity: Deja Vu, PowerInfer, TEAL, GRIFFIN | seen: Conversation Fingerprint Bitmap; Registrant at the Console |
| Bit-plane any-precision weights (Any-Precision LLM); progressive mixed-precision decoding | seen: Bit-Plane Squint |
| Per-group mixed bit-widths (SliM-LLM) | seen: Tag-Bit Superblocks |
| Speculative decoding in general; MTP and Medusa heads | catalog #95 Change the execution contract |
| Relaxed or typical acceptance (Medusa) | seen: Certified Sloppiness |
| llama.cpp runtime repack; BLIS packing; Marlin-style offline weight shuffle | seen: Hymn Loop, Imposition Sheet; catalog #100 |
| Exact MIPS with norm bounds (LEMP, FEXIPRO) | seen: Tide Layout |
| Sampled verifiable inference (TOPLOC); Freivalds checks | seen: Head Lottery Audit |
| Batch-invariant and fixed-order reproducible kernels | seen: Superblock Market; catalog #113 |
| AlphaEvolve and ShinkaEvolve kernel self-optimization | catalog #6; seen: Verifier Drafts Itself, Mason's Marks |
| Pruning (SparseGPT, Wanda), ternary BitNet, linear attention, GPTQ and AWQ post-training quantization | catalog #109 Weight surgery (GPTQ and AWQ were judged to fall inside it) |
| FlashAttention 1-3 and Flash-Decoding | catalog #21 |
| Triton, ThunderKittens, TileLang; tinygrad; DeepEP; KernelBench and the Sakana CUDA Engineer | catalog #14, #71, #66, #7 |
| QAT for the target integer path; mixed-precision accumulation | seen: Chip-Bound Weights; Well-Tempered Accumulation |
| llamafile and tinyBLAS | catalog #70 |

## Placement notes

- `?` is used three times. In Self-speculative layer skipping (S5), Draft & Verify picks the skipped layers offline while SWIFT adapts them during the run. In Top-k screening (S15), Quest's bounds are hand-derived while L2S learns its candidate sets. In Kernel-cost-aware quantization co-design (S17), the format and the kernel are edited together.
- The two new razors split this region sharply. S17 is tails for most stars that touch the KV cache or weight formats, while the speculative-decoding and kernel stars stay heads. S18 is tails only for Lookup-table low-bit GEMM (bitnet.cpp reports energy), Prefill-decode disaggregation (Splitwise budgets power and cost), Microscaling formats, and Model hardwired into silicon.
- Speculative-decoding stars sit on the generate-then-filter side of S4 because their drafts are candidates checked by verification.
