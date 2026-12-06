Source: [[00-frame]]

# s4 · glare: bright stars for "raise dllm tokens per second on our hosts"

Region: glare. These are the ideas any assistant reaches for first when asked to be "novel" here. They come from
three sources: the filter file's printed examples, the user's local canon (task files, READMEs, notes, the
dllm framework and paper), and the stock moves a brainstormer would offer. Status says whether the idea exists
(with a citation where I know one) or is a cliché.

## Stars

### The task file's own masked list (`.tasks/task-dllm-max-tokens-per-second.md`)

1. **Per-kernel tuning.** Hand-tune gemm, attention, and the head per tier. *Exists:* the aarch64_amx `gemm.s` loop
   reorder gave about 2× (`impl/aarch64_amx/README.md`), and the AVX2 `vocab_top1` went from 1.40 s to 0.50 s
   (`impl/x86_64_v3/README.md`).
2. **More threads / worker pool.** Split each stage across cores. *Exists:* `_pool.c` with 4 workers, about 1.3× on
   gold because the shared AMX unit limits it, and 3.2× on tosh (`impl/c99/README.md`). It is UNRATIFIED.
3. **Quantize the weights** (bf16, fp16, int8, Q4_0). *Exists:* bf16 was measured as 7–18% slower on M1's AMX
   (`impl/aarch64_amx/README.md`). A third-party `qwen3-bd3lm-q4_0.gguf` is noted (`task-dllm-bd3lm.md`). Cliché.
4. **KV / prefix caching.** Cache the K/V of the prompt and the finished blocks. *Exists:* Fast-dLLM's
   `use_cache=prefix|dual` (arXiv:2505.22618; `_refs/dllm/examples/fastdllm`). It is native to BD3LM
   (`task-dllm-bd3lm.md`).
5. **Speculative decoding.** A draft model proposes tokens and the big model verifies them. Cliché carried over
   from AR decoding. Diffusion variants exist in the literature (e.g. self-speculative dLLM papers, 2025).
6. **Bigger batches.** Run several prompts per pass so each weight is read once for many rows. *Exists as a need:*
   the Mayaz perf-matrix finding 3, "a batched `decide` … is the largest throughput gain available"
   (`proto/notes/perf-matrix-2026-12-06.md`).
7. **The dllm paper's / framework's own tricks.** Remasking choice (`low_confidence` / `random`), the step schedule,
   and the block size (`_refs/dllm/dllm/core/samplers/mdlm.py`, `bd3lm.py`). *Exists.*

### Fast-dLLM and the dLLM-acceleration canon (via the framework README)

8. **Confidence-threshold parallel decoding.** Commit every masked position whose confidence is above τ (0.9) in one
   step, not just one token. *Exists:* Fast-dLLM, `threshold=0.9`, `factor=` (`examples/fastdllm/llada/sample.py`).
9. **Fewer steps than tokens.** Use `--steps < --max-new` to commit k tokens per step. *Exists:* the demo's `--steps`
   flag (`demo/README.md`) and the paper's speed-quality Pareto frontier (arXiv:2602.15014, Fig. 1).
10. **Entropy / margin-based unmasking order.** Pick which positions to commit by entropy or top-2 margin.
    *Exists:* Dream's `alg="entropy"` (`examples/fastdllm/dream/sample.py`). Cliché.
11. **Early stop at end-of-sequence.** Stop after the block that holds `<|im_end|>`. *Exists:* `demo/README.md`
    ("The answer stops after the block that holds the first `<|im_end|>`").
12. **Distill to few-step generation.** Consistency / step distillation of the diffusion model. *Exists in the
    literature* (e.g. Duo's few-step regime, Sahoo et al. 2025a, cited in 2602.15014). It is a model change.
13. **Switch diffusion family** (uniform-state Duo, Eso-LM). These sit at higher throughput on the paper's frontier.
    *Exists:* arXiv:2602.15014. It is a model change.

### Local canon: dllm tasks and READMEs

14. **GPU tier: one command buffer per step.** Run one denoising step as one submission, as Mayaz's `decide_gpu`
    does. *Exists as a plan:* `task-dllm-gpu-tiers.md` (agx on gold, vulkan on tosh, metal on cake).
15. **A whole block resident on the GPU.** Record all of a block's steps on the device, with ids, masks, and
    confidences kept resident, so the CPU sees only finished blocks. *Exists as a plan:* `task-dllm-gpu-tiers.md`.
16. **BD3LM staircase attention with a cache of finished blocks.** Each step costs only the active block plus the
    cached keys. *Exists:* `task-dllm-bd3lm.md`, `_refs/dllm/.../samplers/bd3lm.py`.
17. **AMX head without the NEON transpose.** Pre-transpose E at open: costs 0.6 GB and is a contract change.
    *Exists as a follow-up:* `task-dllm-cpu-tiers.md`, `impl/aarch64_amx/README.md` (the transpose is 45 of 75 ms).
18. **Move the weight-outer AMX gemm into common.ilk.** *Exists as a follow-up:* `task-dllm-cpu-tiers.md`. It would
    stale Mayaz's evidence.
19. **NEON cells for rmsnorm, qknorm, swiglu, and transpose** (and rewriting them as `.s`). *Exists:*
    `impl/aarch64/README.md` (rmsnorm 394 → 22 ms, and so on).
20. **x86 gemm with swapped roles, measured on an idle tosh.** *Exists, tried and dropped under load:*
    `impl/x86_64_v3/README.md`.
21. **Pack the weights into 32-wide panels at open.** *Exists:* `dllm_open` (`impl/c99/README.md`, about 5× for c99).
22. **Fold constants into the weights.** Put 1/sqrt(head_dim) into the q-norm weights. *Exists:* `impl/c99/README.md`.
23. **Resident worker (`dllm serve`).** Keep the 2.4 GB of packed weights loaded across calls. *Exists:*
    `demo/README.md`, following Mayaz's resident pattern.

### Local canon: Mayaz engines, the perf matrix, and the ANE note

24. **ANE tier (fp16).** It was the fastest Mayaz path on cake (1094/s, 1.7× the GPU). On gold it is reachable via
    `ane.ko` and libane. *Exists:* `perf-matrix-2026-12-06.md`, `proto/notes/2026-12-06-m1-ane-native-linux.md`
    (next step: a resident C dispatcher over libane).
25. **`auto` routing by row length.** CPU for short rows, GPU above a crossover that differs per host. *Exists:*
    Mayaz `auto` (perf-matrix finding 7).
26. **N processes, one handle each.** Concurrency instead of batching: 4 × native-cpu reached 41–69% of the ceiling.
    *Exists:* perf-matrix `parallel` row.
27. **Pre-packed, memory-mapped weights plus a cached device context.** Removes the cost of the first load.
    *Exists as a proposal:* perf-matrix finding 6.
28. **Cut per-call submit and sync overhead** on the GPU and ANE. *Exists as a finding:* perf-matrix finding 2.
29. **Roofline / ceiling-first measurement.** Profile per column, then estimate the compute, bandwidth, and
    fixed-cost ceilings before optimizing. *Exists:* the perf-matrix method, and the task's "Measure first".

### Stock brainstormer reaches (clichés)

30. **Use CPU + GPU + ANE at once** (heterogeneous split: layers or vocab slices per unit). Cliché. The perf matrix
    notes that it was not measured.
31. **Fuse kernels** (rmsnorm into gemm, a FlashAttention-style fused softmax). Cliché. *Exists:* FlashAttention
    (Dao 2022).
32. **Prune / shrink the vocabulary head.** Top-k candidate vocabulary, a vocabulary restricted to likely tokens, or
    an approximate MIPS search for argmax. Cliché.
33. **Sparse or structured-pruned weights / early exit** (stop the layers early when the token is confident).
    Cliché. Adaptive computation exists (CALM, Schuster 2022).
34. **Use llama.cpp / ggml / MLX / ONNX Runtime / Core ML** instead of our own kernels. Cliché. ORT is already the
    Mayaz reference (perf matrix).
35. **Shorter context.** Drop the system prompt or the chat template, and pad less. Cliché. Note: the template is
    required for quality (`demo/README.md`).
36. **Smaller block size** (attend over fewer masked positions) or **dynamic block length.** Cliché. `--block` is a
    flag.
37. **Reuse the previous step's activations.** Between steps only one token changes, so recompute only what changed
    (delta / approximate caching across denoising steps). *Exists:* dKV-Cache, dLLM-Cache (2025). The dual cache in
    Fast-dLLM is a form of it.

### Printed in the filter file (`01-filters.md`), as bright for any lane

38. **Effect-ledger syntax** (Fish-water example): a form where every line *is* its effect ledger. Printed example.
39. **Ambiguity as the feature** (Upside-down example): a line deliberately denotes a *set* of encodings. Printed
    example.
40. **Knitting-chart medium** (Wrong Medium example): stitches for instructions, rows for cycles. Printed example.

## "Of course" assumptions

1. A generation is one prompt producing one answer; throughput is measured per single request.
2. Every step runs the same 28-layer network at full width; depth and width do not vary per step or per position.
3. The vocabulary head scores all 151,936 words exactly at every masked position.
4. The tokenizer and vocabulary are fixed; a "token" is a Qwen BPE token.
5. Blocks fill left to right, and a committed token is never revisited.
6. The answer length is chosen up front (`--max-new`), as a whole number of 64-token blocks of masks.
7. The prompt (chat template, system message) is re-encoded with the answer at every step.
8. One host and one process serve one generation; machines don't cooperate on a single answer.
9. The weights are the dllm-hub checkpoint as shipped, in fp32 or a narrower float, held entirely in memory.
10. Wall-clock time starts when the request arrives; nothing is computed before a prompt exists.
11. Speed is bought from the hardware or the sampler. The text the user wants, and what "done" means, are given.
12. The oracle's golden tokens (temperature 0, low-confidence) define correctness, and a faster method is judged by
    how close it stays to them.
