Source: [[00-frame]]

# s3 — Neighbors: bright stars borrowed from professions that do the same job

Region: methods that other fields use on the same kind of problem: recomputing a large, mostly unchanged state again and again until it converges. Each star names the neighbor practice, then gives its dLLM form in one line. "Exists" means there is a known dLLM, image-diffusion, or ML counterpart. Citations are from memory and give the paper or project name where I know it. "Cliché" means anyone would suggest it first. "Local canon" means it is already in this repo's notes or tiers (`.tasks/task-dllm*.md`, `proto/dllm.ilk`, the perf matrix).

## Compilers

1. **Incremental compilation (cache unchanged layers across steps).** Reuse each layer's K/V or hidden states from the previous denoising step for positions that did not change, and recompute only what is dirty. *Exists:* Fast-dLLM prefix and dual cache (NVIDIA 2025; there is a `fastdllm` pipeline in `_refs/dllm`), dKV-Cache, dLLM-Cache, Elastic-Cache. Also named in the task's mask list ("KV caching").
2. **Constant folding / partial evaluation of the prompt.** The prompt is constant for the whole generation, so evaluate its prefix once and freeze it. *Exists:* the Fast-dLLM prefix cache and the BD3LM block KV cache (`.tasks/task-dllm-bd3lm.md`).
3. **Dead-code elimination.** Do not compute work whose result is never read, for example the vocabulary head at already-committed positions or at positions outside the current block. *Local canon:* the head already runs only on the masked positions of the current block (frame, "Today's shape").
4. **Loop-invariant hoisting of the all-[MASK] tail.** Future blocks are identical mask tokens that differ only in position, so truncate them or summarize them instead of running the full row. *Exists:* DPad (diffusion "scratchpad", which prunes distant suffix masks, 2025). Block diffusion also never sees the tail.
5. **Operator fusion.** Fuse RMSNorm, RoPE, SwiGLU, and residual adds into the gemm and attention kernels to cut memory traffic and dispatch count. *Cliché* (XLA, TVM, FlashAttention). *Local canon* in Mayaz's engines.
6. **Autotuning / profile-guided specialization.** Search tile sizes and thread splits for the exact shapes (L×1024, 1024×3072, 151936×1024), then bake them in. *Cliché* (ATLAS, TVM AutoTVM, Triton autotune).

## Databases

7. **Incremental view maintenance (propagate deltas only).** Treat each layer's output as a materialized view, and when k tokens change, update only the rows and attention terms that those k tokens affect. *Exists:* token-wise sparse recompute in dLLM-Cache's adaptive refresh, FreeCache, and ToCa-style token caching in image DiTs.
8. **Cost-based query planner (choose an engine per operator).** For each column and step, pick CPU-AMX, NEON, agx, ANE, Vulkan, or Metal by a cost model and shape. *Local canon:* ILK tiers with per-platform overrides, and the perf matrix (`proto/notes/perf-matrix-2026-12-06.md`).
9. **Group commit.** Commit several tokens per transaction (step) instead of one. *Exists:* confidence-threshold parallel decoding in Fast-dLLM, the EB-sampler (entropy-bounded), and the dllm framework's own `steps < gen_length` setting. Also in the task's mask list ("dllm paper's own tricks").
10. **Optimistic concurrency with validation and rollback.** Commit tokens speculatively, check them on a later pass, and remask the conflicts. *Exists:* ReMDM remasking, self-speculative or draft-verify decoding for dLLMs (e.g. Spiffy, DiffuSpec), and the task's mask list ("speculative decoding").
11. **Buffer pool / working-set sizing.** Keep the hot weights resident in the fastest memory and halve bytes moved with fp16/bf16 storage. *Cliché.* fp32 weights (2.4 GB) are the known cost (frame).
12. **Result cache.** Memoize whole generations or block completions keyed on prompt hash. *Cliché* (serving caches, prompt caching).

## Video codecs

13. **I/P frames (periodic full refresh with cheap deltas between).** Do a full forward every N steps and cached or partial forwards in between. *Exists:* dLLM-Cache's long-interval prompt refresh and short-interval response refresh, and Fast-dLLM's per-block cache refresh.
14. **Motion compensation plus residual coding.** Predict this step's activations from the last step's and compute only a small correction. *Exists* in image and video diffusion: Δ-DiT, FORA, TeaCache, and DeepCache (reusing high-level features).
15. **B-frames / bidirectional interpolation of features.** Forecast intermediate steps' features from keyframe steps on both sides, or by extrapolation. *Exists:* TaylorSeer (feature forecasting for DiT caching) and Learning-to-Cache.
16. **Macroblock skip.** Skip whole layers for tokens whose hidden state barely moved since the last step. *Exists:* ToCa / token-level caching, and layer-skip variants in dLLM caching papers.
17. **Rate control / adaptive quantization.** Use different bit widths for different layers or tensors (head versus MLP versus attention). *Cliché* (mixed-precision quantization, GPTQ, AWQ, k-quants in llama.cpp). Also in the task's mask list ("quantization").

## Game engines

18. **Dirty rectangles.** Recompute only a window of positions around the newly committed tokens and leave the rest of the row as it was. *Exists:* locality-windowed refresh in dLLM caching work, and block diffusion's bounded active window.
19. **Level of detail.** Use a cheaper model or fewer layers for "easy" positions or steps, and the full model only where it is needed. *Exists:* early exit and layer skipping, SlowFast sampling (alternating cheap and careful phases), and sibling small checkpoints as drafters.
20. **Temporal reprojection / TAA history buffer.** Carry the previous step's logits or confidence forward and refresh them only when the context nearby changed. *Exists* in spirit within dLLM-Cache's reuse of response features. Reusing logits on their own is a near neighbor.
21. **Frustum / occlusion culling.** Drop attention to positions that cannot affect the current block, such as far masked tokens or low-attention keys. *Exists:* Sparse-dLLM (dynamic attention-cache eviction), and sparse or sliding-window attention generally.
22. **Double buffering / frame pipelining.** Overlap the sampler and host work on step t with the device forward on step t+1, or the head with the next step's layers. *Cliché* (async CUDA streams, dInfer-style pipelining).

## Numerical PDE / iterative solvers

23. **Larger time steps / higher-order integrators.** Take fewer denoising steps with a better discrete-time solver. *Exists:* τ-leaping and higher-order samplers for discrete diffusion, and the task's "fewer steps" model change.
24. **Adaptive step-size control.** Spend steps where error or uncertainty is high and stride where it is low. *Exists:* Fast-dLLM's threshold rule, the EB-sampler, and learned step schedules (e.g. Learn2PD).
25. **Convergence test / early termination.** Stop iterating once the answer is stable and commit everything left. *Exists:* Prophet ("diffusion LMs know the answer before decoding", 2025) and early-commit heuristics.
26. **Jacobi / Gauss-Seidel fixed-point iteration.** Treat decoding as solving for a fixed point in which all positions update in parallel each sweep. *Exists:* Jacobi decoding and CLLMs (on the AR side), and parallel decoding in MDLMs.
27. **Warm start from a good initial guess.** Initialize the masked answer from a cheap draft (a small model, n-gram, or retrieval) and let diffusion repair it. *Exists:* AR-drafter-plus-dLLM-verifier hybrids, and the task's mask list ("speculative decoding").
28. **Multigrid / coarse-to-fine.** Solve a coarse version first (blocks, a sketch, or a smaller model), then refine. *Exists:* semi-autoregressive block diffusion (BD3LM, block size 64 in today's shape) and hierarchical drafts.
29. **Mixed-precision iterative refinement.** Run most sweeps in low precision and verify or commit in fp32. *Exists* in HPC (LAPACK mixed-precision solvers). In dLLMs it shows up as quantized drafting with full-precision verification.

## HPC

30. **Roofline-guided batching.** Batch several rows or requests per step so the memory-bound gemm becomes compute-bound. *Cliché* (also in the task's mask list as "bigger batches").
31. **Heterogeneous pipeline / work splitting.** Split layers or columns across AMX, the agx GPU, and the ANE (or CPU plus GTX 1080) so the units run at the same time. *Local canon:* `.tasks/task-dllm-gpu-tiers.md`, the M1 ANE note, and Mayaz's per-engine READMEs.
32. **Cache blocking / weight pre-packing.** Repack weights once into the AMX or NEON tile layout, and tile for L1/L2. *Cliché.* *Local canon* in the aarch64_amx tier.
33. **Continuous batching (serving).** Interleave several generations so idle units fill with another request's step. *Exists:* vLLM-style continuous batching, and dInfer (a dLLM inference framework, 2025).

## Signal processing

34. **Low-rank / transform-domain approximation.** Replace full attention or projections with low-rank or FFT approximations. *Cliché* (Linformer, Performer, LoRA-style factorization). Flagged `boundary` when it changes the model.
35. **Streaming overlap-add / block processing.** Emit finished blocks as soon as they are done and keep only a bounded active window. *Exists:* BD3LM streaming, and blockwise semi-AR decoding.

## Search engines

36. **Top-k pruning / WAND / MIPS for the vocabulary head.** At temperature 0 only the argmax and its confidence are needed, so skip most of the 151936 rows of the head with upper bounds (norms or clustering) or approximate maximum inner product search. *Exists:* MIPS / LSH softmax, adaptive softmax, and bound-pruned argmax.
37. **Early-termination of the posting list / candidate filtering.** Run the expensive head only on positions likely to be committed this step, chosen by the last step's confidence ranking. *Exists* in spirit in confidence-ordered decoding. It is a common first suggestion.

## Chip design / logic simulation

38. **Event-driven simulation / delta networks.** Propagate a change only when an activation moves more than a threshold, and leave everything else as it was. *Exists:* delta networks (Neil et al. 2017), CBInfer (change-based inference for video CNNs), and dLLM threshold-based feature reuse.
39. **Approximate computing / structured sparsity.** Use 2:4 pruning, int8/int4 weights, and lower "voltage" (precision). *Cliché.*

## Testing / engineering practice

40. **Measure first: profile, then fix the critical path.** Use per-column timing, roofline ceilings, and Amdahl accounting before optimizing. *Local canon:* the "Measure first" bullet of `.tasks/task-dllm-max-tokens-per-second.md` and `task-mayaz-performance-matrix`.

## "Of course" assumptions (taken for granted by every star above)

1. Each step's result is recomputed from the token row. Nobody stores the generation as anything other than "tokens plus maybe cached activations".
2. The model's weights are fixed for the whole generation and identical at every step and position.
3. One generation is one prompt producing one answer row. Speed is measured per request, not over a population of related requests.
4. Committed tokens are final, or at most remasked. The answer only grows monotonically toward a single output.
5. Throughput is limited by the forward pass (gemm, attention, head). Tokenization, sampling, and I/O are noise.
6. The full vocabulary is the output space at every masked position. The answer is assembled from 151936-way choices, one per position.
7. Steps run sequentially and in lockstep across all positions. A "step" is a global clock tick shared by the whole row.
8. The reference (fp32, one token per step, temperature 0) output is the yardstick, and "faster" means approaching it at lower cost.
9. The hardware runs one model instance at a time, and the host's units are partitioned by operator, not by step, position, or request.
10. Bidirectional attention over the full current row is the definition of the model, and any windowing is an approximation of it.
11. Wall-clock time starts when the prompt arrives. No work is done before the request (no precomputation keyed on likely prompts).
12. "Tokens" are the tokenizer's subwords. The unit being committed and counted is fixed by the tokenizer.
