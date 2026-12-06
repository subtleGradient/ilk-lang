Source: [[00-frame]]

# s2 — fringe sky: bright stars

Region: esoteric, artistic, hobbyist, academic-oddity, and esolang examples.
These are known stars, cataloged without judgment. "Exists" means there is a
public artifact. "Cliché" means it is the reflex answer, whether or not a
canonical artifact exists. Citations are from memory. Anything marked "(?)"
needs checking before anyone relies on it.

## Stars

1. **Esoteric Language Models (Eso-LM)**: hybrid of AR and masked diffusion. One model runs MDM steps for a draft and then AR steps, which gives it a KV cache that bidirectional MDLMs lack. Exists (Sahoo et al., 2025, "Esoteric Language Models"). It is literally the famous "esoteric" one.
2. **Self-distillation through time (SDTT)**: distill a masked-diffusion LM into a student that needs 8–32× fewer steps. Exists (Deschenaux & Gulcehre, 2024). A model change.
3. **Discrete consistency distillation (Duo / Di[M]O)**: one-step or few-step generators for discrete diffusion, borrowed from image consistency models. Exists (Sahoo et al. 2025 "The Diffusion Duality"; Zhu et al. 2025 "Di[M]O").
4. **Early answer commit ("Prophet")**: once the top-1/top-2 gap is large enough everywhere, stop denoising and commit all remaining tokens in one shot. Exists (2025 dLLM early-commit papers, e.g. "Diffusion LMs know the answer before decoding").
5. **Entropy-bounded parallel unmasking**: commit every masked token whose entropy fits under a budget, not a fixed one per step. Exists (EB-Sampler, 2025). Fast-dLLM's threshold version is glare.
6. **Dilated / planned unmasking schedules**: unmask non-adjacent positions together, because adjacent ones are dependent. Exists (DUS, "dilated unmasking scheduler", 2025).
7. **Learned unmasking policy**: a small RL-trained planner chooses which positions to commit and how many. Exists (2025 "learning to unmask" / path-planning papers, e.g. P2 "Path Planning for MDMs").
8. **Dynamic answer length**: predict or grow the answer length, so steps aren't spent on positions that end up as padding EOS. Exists (DAEDAL and similar 2025 variable-length dLLM work).
9. **Feature caching across denoising steps (DeepCache / Δ-DiT / Learning-to-Cache)**: image-diffusion trick that reuses deep-layer activations between adjacent steps. Exists for images; dLLM-Cache and dKV-Cache carried it over to text (these border on glare).
10. **Token eviction / sparse dLLM attention**: drop prompt or masked positions that receive little attention from the per-step row. Exists (Sparse-dLLM, 2025).
11. **Token merging (ToMe)**: merge redundant tokens (e.g. runs of identical [MASK] embeddings) before the encoder and unmerge them after. Exists for ViT and Stable Diffusion (Bolya et al.). The many-identical-masks case is the obvious text analogue.
12. **Lookahead / Jacobi decoding**: AR models decoding in parallel by fixed-point iteration. This is the AR sibling of MDLM parallel commit. Exists (Lookahead Decoding, CLLMs, 2024).
13. **llama.cpp / ggml k-quants**: hobbyist block quantization (Q4_K, Q5_K, Q8_0) with hand-written NEON and AVX2 dot products. Exists. It is the brightest hobbyist star.
14. **Ternary weights (BitNet b1.58 / bitnet.cpp)**: {-1, 0, +1} weights where adds replace multiplies. Exists (Microsoft, 2024–25). A model change.
15. **Lookup-table GEMM (T-MAC)**: low-bit matmul done with precomputed table lookups (TBL/PSHUFB) and no multiplies on CPU. Exists (Wei et al., 2024).
16. **XNOR / popcount nets**: binary activations and weights where dot products become XNOR plus popcount. Exists (XNOR-Net, 2016). An academic oddity for transformers.
17. **SLIDE / LSH-sparse layers**: hash the activations to pick the few output neurons worth computing, which lets a CPU beat a GPU. Exists (Chen et al., 2020, SLIDE). The applied form is the 151936-word vocab head.
18. **Approximate top-1 vocab head (MIPS)**: at temperature 0 only the argmax matters, so search the tied embedding with a FAISS/ScaNN index. Exists (SVD-softmax, sparse/doubly-sparse softmax, "fast softmax via MIPS").
19. **Prompt compression (LLMLingua)**: drop low-information prompt tokens so every full-row step is shorter. Exists (Microsoft, 2023).
20. **Unstructured / 2:4 pruning (SparseGPT, Wanda)**: one-shot weight pruning without retraining. Exists. 2:4 sparse kernels exist only on newer NVIDIA GPUs, so on our hosts it is a CPU sparse-kernel oddity.
21. **Pascal DP4A int8 path**: the GTX 1080 has crippled fp16 (1/64 rate) but fast int8 DP4A, so hobbyists run int8 MMQ kernels on it rather than fp16. Exists (llama.cpp CUDA/Vulkan MMQ, Pascal folklore).
22. **Reverse-engineered matrix units (corsix/amx, tinygrad ANE)**: drive Apple's undocumented AMX and ANE directly. Exists (corsix/amx docs; geohot's tinygrad ANE work; Asahi ANE driver). Also local canon, so it is glare here too.
23. **Single-file C inference (llama2.c, llm.c, picoGPT)**: a tiny, fused, dependency-free forward pass, often faster than a framework at small model sizes. Exists (Karpathy; Jay Mody). Hobbyist canon.
24. **GPGPU through graphics shaders**: run the transformer as fragment or compute shaders (WebGL/WebGPU GPT-2 demos, pre-CUDA texture tricks). This fits drivers that expose only GL or Vulkan, such as agx. Exists (several WebGL GPT-2 demos, WebLLM/MLC).
25. **Spreadsheet / esolang LLMs**: GPT-2 in Excel ("Spreadsheets are all you need"), transformers in Minecraft redstone, or written in esolangs. Exists. It speeds nothing up, but it is the famous fringe that marks the edge of "any substrate computes".
26. **Pool the house's machines (exo / distributed-llama)**: hobbyists pipeline layers across several Macs and PCs over LAN or Thunderbolt. Exists (exo labs; b4rtaz/distributed-llama). The applied form is gold + cake + tosh as one pipeline.
27. **Heterogeneous split on one SoC**: layers or ops spread across CPU, GPU, and ANE at once (Apple "ANE + GPU" demos, MLC/ExecuTorch delegates). Exists. Partly local canon.
28. **Thermal mods and overclocking**: M1 Air thermal-pad mod to stop throttling under sustained load, 7700K delid and overclock, GTX 1080 overclock or undervolt. Exists (hobbyist forums). Cliché among PC hobbyists.
29. **Huge pages / mlock / mmap weights**: OS-level hobbyist flags that cut TLB misses and page faults on a 2.4 GB weight set. Exists (llama.cpp `--mlock`, `--no-mmap`, hugepage patches).
30. **Superoptimization and evolved kernels**: STOKE-style stochastic search, AlphaDev, LLM-written kernels (KernelBench, "AI CUDA Engineer"). Exists. Partly glare ("let an AI write it").
31. **Autotuned schedules (Halide / TVM Ansor)**: search tile sizes and loop orders per host instead of hand-tuning. Exists. Borders on canon.
32. **Low-rank / SVD factorization of weights**: replace W with UV of low rank, so the GEMMs shrink. Exists (many compression papers, ASVD, SVD-LLM). A model change.
33. **Mixture-of-depths / early-exit layers (CALM, LayerSkip)**: easy positions or easy steps leave the stack early. Exists for AR. Applying it per denoising step is the obvious transfer.
34. **Speculative diffusion with a tiny draft MDLM**: a small masked model proposes many tokens and the 0.6B model verifies them in one pass. Exists (2025 "speculative diffusion decoding" / self-speculative dLLM papers). Borders on glare.
35. **Gaming the tokenizer**: a bigger-vocab or BPE-merged tokenizer means more text per token, or count tokens differently. A cliché and Goodhart's joke; noted because it inflates the stated unit.
36. **Answer memoization / semantic cache**: serve repeated prompts from a cache of past generations (GPTCache). Exists. A cliché serving trick.
37. **Analog / optical / in-memory compute**: crossbar or photonic matmul. Exists in labs. `boundary`: needs hardware we don't have.

## "Of course" assumptions

Every star above takes these for granted:

1. A generation is judged one prompt at a time. Tokens/s is a per-request latency figure, not house-wide throughput.
2. The weights are a fixed, given object. Whatever changes them (quantization, pruning, distillation) does so once, offline, before serving.
3. Every position in the row is a token from the same fixed 151936-word vocabulary, and "committed" means final and irreversible.
4. The answer is text for a human, so the whole answer must exist before it counts. Partial or streamed answers don't count.
5. Each denoising step is a pure function of the current row, so state carried between steps is an optimization or a cache, never part of the model.
6. The hardware is used as its vendor (or the reverse engineer) intended: matrix units for matmul, GPU for parallel arithmetic, ANE for convolutions.
7. Speed comes from doing less work or doing it faster. Nobody asks whether the wall clock could start earlier, for example before the prompt finishes arriving.
8. Exactness is measured against one golden run. "Correct" means the same tokens, or a quality score, never "acceptable to the reader".
9. One host runs one generation. Pooling machines is the exotic exception, not the default.
10. The model's architecture (28 layers, full bidirectional attention, tied head) is the thing being served. Ideas wrap around it rather than reshape it per step.
11. The prompt is given and the system can't choose or shape it.
12. Steps run strictly in sequence. Step k+1 cannot start until step k has fully finished and committed.
