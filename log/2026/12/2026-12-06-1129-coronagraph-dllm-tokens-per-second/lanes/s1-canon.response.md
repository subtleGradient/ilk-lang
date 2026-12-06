Source: [[00-frame]]

# Surveyor s1 — canon (textbook, historical, mainstream)

Bright stars: speedups for masked-diffusion LM generation that already exist or that anyone would suggest first. "exists" means a published or shipped method (with a citation where I know it). "cliché" means the obvious first move, which usually has no single source. Some stars are masked on purpose: kernel tuning, threading, quantization, KV/dual caches, speculative decoding, batching, and the dllm/Fast-dLLM tricks.

## Stars

1. **Kernel tuning (GEMM tiling/blocking).** Tile and pack the 28-layer encoder's matmuls for AMX/NEON/AVX2 register files and caches (BLIS/GotoBLAS style). Cliché. Exists in BLIS, OpenBLAS, Accelerate, and this repo's `aarch64_amx` and `x86_64_v3` tiers.
2. **Multithreading across cores.** Split GEMM rows or heads over P and E cores, or over 4C/8T on tosh. Cliché. Exists in the repo's 4-worker tiers, which give about 1.3× on gold because the P cluster shares one AMX unit.
3. **Weight quantization (int8/int4/fp16/bf16).** Shrink the 2.4 GB fp32 weights so a step moves fewer bytes. Exists: GPTQ, AWQ, llama.cpp k-quants, and bitsandbytes.
4. **Offload to the GPU.** Run the step on agx, the GTX 1080 through Vulkan, or Metal on the M4. Cliché. Exists in the repo's planned `task-dllm-gpu-tiers`, and in llama.cpp and MLC-LLM backends.
5. **Offload to the NPU (ANE / Core ML).** Compile the encoder for the Neural Engine in fp16. Exists: Apple `ml-ane-transformers`, Core ML LLM ports, and the repo's M1 ANE proof (`proto/notes/2026-12-06-m1-ane-native-linux.md`, Mayaz `ane` tier).
6. **Whole-step graph capture / one command buffer.** Record a step, or a whole block of steps, as a single GPU submission so per-call overhead disappears. Exists: CUDA Graphs, Metal ICBs, and `task-dllm-gpu-tiers` ("record a whole block's steps on the GPU").
7. **Operator fusion.** Fuse RMSNorm+matmul, SwiGLU gate·up, RoPE+QK, and bias/residual adds into fewer passes over memory. Exists: TensorRT, XLA, TVM, and the FlashAttention lineage.
8. **FlashAttention-style tiled attention.** Compute bidirectional attention in tiles without materialising L×L scores. Exists: Dao et al. 2022, 2023, and 2024.
9. **Prefix KV cache for the prompt (approximate in diffusion LMs).** Reuse prompt K/V across steps even though bidirectional attention makes them drift slightly. Exists: Fast-dLLM "prefix cache" (Wu et al. 2025, arXiv 2505.22618), shipped in dllm `examples/fastdllm` (`--use_cache prefix`).
10. **Dual cache (prefix + suffix).** Also cache the K/V of the still-masked suffix blocks and recompute only the active block. Exists: Fast-dLLM DualCache.
11. **Delayed / adaptive KV cache.** Cache a token's K/V only once it is decoded and stable, and refresh on a schedule. Exists: dKV-Cache (Ma et al. 2025); also dLLM-Cache and Sparse-dLLM (adaptive feature caching).
12. **Confidence-threshold parallel decoding.** Commit every masked position whose confidence is above a threshold in one step, not just one token per step. Exists: Fast-dLLM `--threshold 0.9`, and the dllm README.
13. **Fixed k-tokens-per-step schedule (fewer steps than tokens).** Set steps < new tokens, for example 256 tokens in 64 steps. Exists as the standard MDLM/LLaDA `steps` knob (Sahoo et al. 2024, MDLM, arXiv 2406.07524; Nie et al. 2025, LLaDA), and as `steps` in the dllm MDLMSampler.
14. **Block (semi-autoregressive) diffusion with an exact KV cache.** BD3LM generates block by block with causal attention between blocks, so earlier blocks are cached exactly. Exists: Arriola et al. 2025 (arXiv 2503.09573), dllm `BD3LMSampler`, and the repo's `task-dllm-bd3lm`.
15. **Block-size tuning.** Pick a block length (this repo uses 64) that trades parallelism against quality and cache reuse. Exists in the LLaDA, Fast-dLLM, and dllm samplers.
16. **Early exit when EOS or padding fills the tail.** Stop the generation, or skip computing trailing blocks, once the model has committed EOS. Exists: LLaDA `<|eot|>` handling and "early commit" variants in the Fast-dLLM follow-ups. Cliché.
17. **Speculative decoding.** A cheap drafter proposes tokens and the full model verifies them in one pass. Exists for AR models (Leviathan et al. 2023; Chen et al. 2023). Diffusion versions: self-speculative / "Spiffy", and DiffuSpec.
18. **Step distillation (fewer denoising steps).** Train a student that does in 1–8 steps what the teacher does in N. Exists: progressive distillation (Salimans & Ho 2022), consistency models, and for dLLMs SDTT (Deschenaux & Gulcehre 2024), Di[M]O, and DLM-One.
19. **Smaller or pruned model.** Use fewer layers, fewer heads, or a narrower FFN (layer pruning, structured sparsity). Cliché. Exists: Sheared-LLaMA, LLM-Pruner, and 2:4 sparsity.
20. **Vocabulary-head shortcuts.** Compute the 151936-way head only at masked positions (already done), or prune or shortlist the vocabulary, or use top-k via partial GEMM. Exists: adaptive softmax, vocabulary trimming, and the dllm samplers' masked-only logits.
21. **Batching many requests.** Denoise several prompts per pass so the weights are read once for B rows. Cliché. Exists: vLLM continuous batching and the dllm samplers' batch dimension.
22. **Pipelining host↔device and overlapping compute.** Double-buffer, so the sampler and argmax for step t overlap with step t+1 dispatch. Cliché. Exists as CUDA streams, async compute, and prefetching.
23. **Memory layout / weight pre-packing at load time.** Store the weights already in the tile order the kernel wants (and mmap them) so no per-step repacking happens. Exists: oneDNN blocked formats, llama.cpp GGUF, and Mayaz's packed weights.
24. **Lower-precision activations and accumulation (fp16/bf16 compute).** Run the GEMMs in half precision on hardware that doubles throughput there (ANE, M4 SME, GPU fp16). Exists in mixed-precision inference everywhere, and in the repo's npu tier with a 5e-2 tolerance.
25. **Attention sparsity / windowing for long rows.** Restrict which positions attend to which, so the cost per step falls below L². Exists: sliding-window attention (Mistral, Longformer) and Sparse-dLLM.
26. **Skip the recompute of unchanged layers or features across steps.** Reuse hidden states of layers whose inputs barely changed between steps (feature caching). Exists: DeepCache and FORA for image diffusion; dLLM-Cache and Elastic-Cache for dLLMs.
27. **Remasking strategy choice.** Use low-confidence, margin, entropy, or random remasking, chosen so more tokens can be committed safely per step. Exists: LLaDA low-confidence remasking, Dream entropy ordering, and ReMDM (Wang et al. 2025).
28. **Guided or AR-assisted unmasking.** A small AR model or the dLLM's own left-to-right bias proposes the order or the tokens. Exists: "Free Draft-and-Verification", "DAEDAL", and AR-guided diffusion hybrids.
29. **Learned variable-length generation.** Predict the answer length (or grow it) so no steps are wasted on padding masks. Exists: DAEDAL, Edit Flows insertion/deletion (arXiv 2506.09018, in dllm `examples/editflow`), and dynamic-length LLaDA variants.
30. **Compiler-based codegen.** Use TVM, MLIR/IREE, or `torch.compile` to autotune the whole graph per device. Exists: MLC-LLM, IREE, and TVM Ansor.
31. **Profile-guided tuning.** Measure, then remove the hottest cost first, against a roofline ceiling. Cliché. Exists in roofline analysis (Williams et al. 2009) and in this repo's `perf-matrix-2026-12-06` and the max-tok/s task's "Measure first".
32. **Using all engines at once (heterogeneous split).** Split layers or rows across CPU, GPU, and ANE on the same host. Exists: llama.cpp layer offload, Apple "split" Core ML models, and PowerInfer.
33. **Persistent resident server / preload.** Keep the weights, device buffers, and pipelines warm so no request pays open or upload cost. Exists: `mayaz_resident.Resident.preload()`, ollama keep-alive, and every inference server.
34. **Convert an AR model into a diffusion model (A2D) and reuse AR tricks.** Fine-tune AR checkpoints into MDLM/BD3LM so that the efficient architectures and caches carry over. Exists: dllm `examples/a2d`, DiffuLLaMA, and Dream (initialised from Qwen2.5).

## "Of course" assumptions (what every star takes for granted)

1. Each step is a whole forward pass of the same full network, and speed comes from making that pass cheaper or doing fewer of them.
2. The weights are fixed at inference time and read in full every step; the model is a dense transformer.
3. Tokens come from a fixed vocabulary of subword ids and are committed by argmax or sampling over a softmax at each position.
4. A committed token is never revisited (or is revisited only through remasking, which the sampler controls).
5. One generation serves one user's prompt. The answer is a single left-to-right string, and blocks are filled in reading order.
6. "Tokens per second" is measured on the final committed answer, counted after generation finishes, at temperature 0 or a fixed sampler.
7. The hardware runs one model replica; speedups come from the same host rather than from changing what work is requested.
8. Numbers are floating point and arithmetic is the expensive part (or memory traffic for the weights is).
9. The prompt is given in full before generation starts and does not change during it.
10. The golden output, or approximate quality on benchmarks, is the judge of whether a speedup is acceptable.
11. The model's architecture (28 layers, width 1024, bidirectional attention) is a given that the runtime must work around, not a variable.
12. Each host is used alone. Work is not split across gold, tosh, and cake over the network.
