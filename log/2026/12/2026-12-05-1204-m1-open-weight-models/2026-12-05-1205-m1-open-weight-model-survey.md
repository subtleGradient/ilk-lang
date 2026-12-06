Machine: MacBook Air M1 (2020), Apple Silicon, Linux (Arch, Omarchy), aarch64.\
CPU: 8 cores (4 performance + 4 efficiency).\
RAM: 16 GB unified, shared with the GPU. About 15 GiB visible.\
Swap: 7.6 GiB zram (compressed RAM, not disk).\
GPU: Apple integrated GPU, Asahi "aurora" driver, Mesa 26.3. No CUDA, no ROCm.\
Bandwidth: \~68 GB/s (published spec). Decode speed is bandwidth-bound.\
Inference target: llama.cpp or Ollama on Vulkan (unverified) or CPU/NEON AND my own custom hand rolled inference code.

find me all the different latest and greatest models that'll actually work here. all types. LLM, systemOne, diffusion, whatever.

the big idea is that I want a fun project. I want to stress test my new secret custom programming language. I want to try to use it to make an inference engine or whatever that beats everything else on earth on this exact device only. just for fun. But I want to run it with existing weights and probably also do some runtime weight tuning or other fancy tricks for fun.

I'm mostly interested in the smallest models that aren't useless toys. Especially hunting for the sweet spot between certainty and novelty

@Web search &#x20;

I'm double especially interested stuff where people have done cool Frankenstein hijinx with existing open weights models like turned an LLM into a system one model and other wacky shenanigans

---

# **🧭 The M1 AI laboratory**

I would treat your M1 MacBook Air as a **fixed silicon ecosystem in which to evolve an inference architecture**, rather than as a relatively underpowered computer on which to run conventional AI.

You have an unusually interesting set of constraints:

- Fixed instruction set, cache topology, GPU architecture and memory bandwidth.
- Unified memory: CPU and GPU can potentially cooperate without discrete-device memory transfers.
- Passive cooling: sustained computational efficiency matters more than peak throughput.
- Freedom to specialize the programming language, compiler, weight representation and execution engine together.
- No requirement to preserve conventional token generation, model APIs or inference semantics.

The particularly fertile terrain is **models between 50 million and 4 billion parameters**, with larger models acting as teachers, reference implementations and quality ceilings.

## **1. Map of the model terrain**

Primary experimentation terrain

High-novelty research terrain

Conceptual map of research opportunities, not measured model performance.

The key distinction is between optimizing **how fast a model generates tokens** and optimizing **how little computation a system needs to produce a useful result**.

Your language could potentially attack both simultaneously.

## **2. The first major discovery: open System One models**

This landscape has expanded considerably since Jev appeared. As of December 5, 2026, there are multiple open-weight implementations, including projects that repurpose existing LLM weights without retraining.

**This is probably the highest-value region for your particular research program.** You could build a useful semantic instruction set rather than another chat engine.

| Model / project                                                                      | Size     | Mechanism                                     | Novelty   |
| ------------------------------------------------------------------------------------ | -------- | --------------------------------------------- | --------- |
| [Laya](https://github.com/NandhaKishorM/laya?utm_source=chatgpt.com)                 | 322–421M | ModernBERT-based decision encoder             | High      |
| [Kev](https://huggingface.co/models?search=Kev\&utm_source=chatgpt.com)              | 0.8B–27B | Qwen converted to decision models             | High      |
| NanoJev                                                                              | 0.6B     | Small typed-decision model                    | High      |
| Strands Decider                                                                      | 1.9B     | Typed semantic decisions                      | High      |
| Decider                                                                              | 2B–35B   | Fine-tuned Qwen3.5                            | High      |
| Tev1                                                                                 | 4B       | Jev-inspired Qwen3.5 fine-tune                | Medium    |
| [SemIf / OpenJev](https://github.com/TheoLeeCJ/SemIf-OpenJev?utm_source=chatgpt.com) | 0.6B+    | Direct option logits from unmodified LLMs     | Very high |
| CLM-8B                                                                               | 8B       | Frozen Qwen3 with projection heads            | High      |
| Plumb-4B                                                                             | 4B       | One-pass decisions, published training rounds | High      |
| Bespoke Nimble                                                                       | —        | Open model, training data and recipe          | High      |
| Von                                                                                  | —        | Non-autoregressive decision model             | High      |

The most useful discovery resource is [awesome-decision-models](https://github.com/sfmqrb/awesome-decision-models?utm_source=chatgpt.com), which collects the weights, implementations, runtimes and related research.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://github.com\&sz=32)

GitHub+2



Jev itself remains closed-weight, so it is a reference competitor rather than a model you can directly run.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://jevstation.com\&sz=32)

JevStation



### **🧬 SemIf: exactly the kind of Frankenstein hijinks you want**

SemIf doesn't necessarily train a decision model. Instead, it reads the logits of existing LLMs directly, eliminating autoregressive generation for semantic decisions.

It has experimented with:

- Qwen3-0.6B
- MiniCPM5-2B
- Qwen3.5-4B
- Qwen3-Reranker-4B

It also has a llama.cpp CPU backend.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://github.com\&sz=32)

GitHub



Same underlying weights, radically different execution contract. Illustrative probabilities, not measured calibration.

Imagine native instructions in your language:

```
Semantic.Choose(State, CandidateSet)
Semantic.Rank(State, CandidateSet)
Semantic.Score(State, Rubric)
Semantic.Matches(State, Proposition)
Semantic.Locate(State, Description)
```

None of these inherently needs to generate text.

You could go further by extracting multiple decisions from intermediate representations, attaching specialized projection heads, eliminating unnecessary vocabulary projections, and sharing the same backbone weights across dozens of semantic operations.

**One resident model. Many semantic instructions. Potentially no generated tokens.**

That is a particularly interesting fit for your deterministic-code-first philosophy and subjective golfing scorers.

## **3. Modern small general-purpose LLMs**

These are the useful contemporary baselines, not merely the smallest models that happen to exist.

| Model                                                                            | Parameters | Approx. Q4 weight footprint¹ | Interesting property            |
| -------------------------------------------------------------------------------- | ---------- | ---------------------------- | ------------------------------- |
| Qwen3-0.6B                                                                       | 0.6B       | 0.35 GB                      | Small conversion substrate      |
| [Qwen3.5-0.8B](https://huggingface.co/Qwen/Qwen3.5-0.8B?utm_source=chatgpt.com)  | 0.8B       | 0.46 GB                      | Hybrid recurrent attention      |
| [MiniCPM5-1B](https://huggingface.co/openbmb/MiniCPM5-1B?utm_source=chatgpt.com) | \~1B class | \~0.6 GB                     | Modern compact reasoning        |
| LFM2-1.2B                                                                        | 1.2B       | 0.69 GB                      | Edge-oriented hybrid            |
| LFM3-1.7B                                                                        | 1.73B      | 0.99 GB                      | New agent-oriented architecture |
| Youtu-LLM-2B                                                                     | 1.96B      | 1.13 GB                      | Multi-head latent attention     |
| [Qwen3.5-2B](https://huggingface.co/Qwen/Qwen3.5-2B?utm_source=chatgpt.com)      | 2B         | 1.15 GB                      | Hybrid multimodal               |
| [MiniCPM5-2B](https://huggingface.co/openbmb/MiniCPM5-2B?utm_source=chatgpt.com) | 2.52B      | 1.45 GB                      | Coding, reasoning, tool use     |
| LFM2.5-2.6B                                                                      | 2.6B       | 1.50 GB                      | Edge inference                  |
| Granite 4.2 3B                                                                   | 3B         | 1.73 GB                      | Enterprise-oriented baseline    |
| [Qwen3.5-4B](https://huggingface.co/Qwen/Qwen3.5-4B?utm_source=chatgpt.com)      | 4B         | 2.30 GB                      | Strong small-model reference    |
| Nemotron 3 Nano 4B                                                               | 3.97B      | 2.28 GB                      | Mamba-2 hybrid                  |
| Gemma 4 E2B                                                                      | 5.1B total | 2.93 GB                      | 2.3B effective parameters       |
| Gemma 4 E4B                                                                      | 8B total   | 4.60 GB                      | 4.5B effective parameters       |
| Qwen3.5-9B                                                                       | 9B         | 5.18 GB                      | Larger reference model          |

¹ Estimated at 4.6 effective bits per weight, before runtime state, buffers, architecture-specific tensor storage and multimodal components. Not measured file sizes.

Sources: current model inventories, official model cards and published model metadata.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://gpuwerk.com\&sz=32)

GPUwerk+3



### **The three most interesting contemporary LLMs**

**LFM3-1.7B — Liquid AI**

October 27, 2026

Designed for efficient agentic applications. Its published evaluations report competitiveness with substantially larger models on tool-oriented workflows.

Particularly attractive for custom kernels and specialized local agents.

[GGUF weights](https://huggingface.co/Mungert/LFM3-1.7B-GGUF?utm_source=chatgpt.com)

Priority

**MiniCPM5-2B — OpenBMB**

Standard Llama-style architecture, 42 layers, 16 query heads, only two key/value heads. Its publisher reports strong coding and agentic results.

A good conventional reference because its architecture does not require you to implement exotic operations first.

[Model weights](https://huggingface.co/openbmb/MiniCPM5-2B?utm_source=chatgpt.com)

**Qwen3.5-0.8B — Alibaba**

Probably the most interesting small substrate for repeated weight surgery, specialized heads, quantization experiments and on-device fine-tuning.

[Model weights](https://huggingface.co/Qwen/Qwen3.5-0.8B?utm_source=chatgpt.com)

I would use MiniCPM as the conventional control, LFM as the architectural competitor, and Qwen as the experimental organism.

## **4. Diffusion, flow and recurrent language models**

This is where optimizing the inference engine could become substantially more interesting than implementing conventional matrix multiplication.

### **🌀 Non-autoregressive language generation**

| Model                                                                                                                                  | Size             | Architecture                                  | M1 feasibility                  |
| -------------------------------------------------------------------------------------------------------------------------------------- | ---------------- | --------------------------------------------- | ------------------------------- |
| [MDLM LM1B](https://huggingface.co/ArsenyIvanov/mdlm-lm1b?utm_source=chatgpt.com)                                                      | 139M             | Masked diffusion                              | Excellent research substrate    |
| [Latent-space language diffusion](https://huggingface.co/brianschwabauer/latent-space-language-diffusion-model?utm_source=chatgpt.com) | 183M             | Masked diffusion                              | Fits easily; weak quality       |
| SEDD                                                                                                                                   | 170–420M class   | Discrete score-based diffusion                | Custom implementation           |
| DFlash                                                                                                                                 | Target-dependent | Block-diffusion speculative decoding          | Custom implementation           |
| LLaDA                                                                                                                                  | 8B               | Masked diffusion                              | Quantization required           |
| Dream                                                                                                                                  | 7B               | Diffusion adapted from autoregressive weights | Quantization required           |
| Nemotron-Labs-Diffusion                                                                                                                | 8B               | Diffusion language model                      | Quantization required           |
| FLUNG                                                                                                                                  | 9B total         | Continuous language flow                      | Quantization and custom runtime |

The tiny diffusion models are useful primarily as executable research references. I wouldn't expect them to provide competitive general programming intelligence.

### **🌲 FLUNG — released two days ago**

Black Forest Labs · December 3, 2026

The people behind FLUX image generation have released their first language flow model.

Instead of independently selecting a discrete token at each position, FLUNG progressively refines noisy token representations in blocks of 128.

Block size

# **128**

Tokens

Peak reported

# **6.5**

Tokens/forward pass

Training

# **1T**

Tokens

Their experiments suggest language flow may preserve quality better than discrete diffusion as parallel decoding increases. The weights are available under a noncommercial research license.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://huggingface.co\&sz=32)

Hugging Face+1



[Research announcement](https://bfl.ai/research/flung?utm_source=chatgpt.com) · [Download weights](https://huggingface.co/black-forest-labs/flung-8b?utm_source=chatgpt.com)

This is especially interesting for your previous ideas about **progressively reconciling an existing program structure instead of generating a program from left to right**.

The published checkpoint is large for your machine, but the execution semantics could be worth reproducing at a much smaller scale.

### **Recurrent and hybrid models**

These models attack the growing inference-state problem rather than abandoning autoregressive generation entirely.

| Model family    | Small useful sizes     | Architectural hold                          |
| --------------- | ---------------------- | ------------------------------------------- |
| RWKV-7          | 168M, 421M, 1.5B, 2.9B | Recurrent fixed-size inference state        |
| LFM             | 350M–2.6B+             | Short convolution and attention hybrids     |
| Mamba / Mamba-2 | 130M–2.8B              | Selective state-space recurrence            |
| Qwen3.5         | 0.8B–4B                | Gated DeltaNet and attention                |
| Falcon-H1       | 0.5B–3B                | Hybrid Mamba and transformer                |
| Nemotron 3 Nano | 4B                     | Mamba-2 hybrid                              |
| RecurrentGemma  | 2B                     | Gated linear recurrence and local attention |

**RWKV is particularly interesting right now.** New G1m checkpoints were released on November 30, 2026, including 1.5B and 2.9B variants. There are also older sub-500M checkpoints suitable for smaller experiments.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://huggingface.co\&sz=32)

Models



[All RWKV weights](https://huggingface.co/RWKV/models?utm_source=chatgpt.com)

For a custom inference language, recurrent models provide an opportunity to make model state a first-class, persistent, clonable runtime object rather than treating every invocation as a new conversation.

## **5. BitNet: change the arithmetic itself**

[Microsoft BitNet b1.58 2B4T](https://huggingface.co/microsoft/BitNet-b1.58-2B-4T?utm_source=chatgpt.com) is a fundamentally different optimization opportunity.

Its weights are trained to occupy three possible values:

# **−1**

Subtract

# **0**

Skip

# **+1**

Add

Instead of taking an ordinary model and compressing its weights after training, it is trained around ternary weights.

This opens up a different implementation space:

- Lookup-table-based matrix operations.
- Packed ternary representations.
- Integer arithmetic and SIMD.
- Elimination of many ordinary weight multiplications.
- Architecture-specific code generation.

The official implementation already supports ARM CPU kernels and reports substantial speed and energy improvements on ARM processors. It gives you a serious competitor against which to benchmark your language.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://github.com\&sz=32)

GitHub+1



| Model              | Parameters  | Role                                                               |
| ------------------ | ----------- | ------------------------------------------------------------------ |
| BitNet b1.58 2B4T  | 2.4B        | Primary ternary baseline                                           |
| bitnet_b1_58-large | 700M        | Smaller experimental substrate                                     |
| Falcon-E family    | 1–3B        | Alternative low-bit weights                                        |
| BitNet Embedding   | 270M / 600M | Semantic operations; ARM kernels not currently listed as supported |

[Reference implementation: bitnet.cpp](https://github.com/microsoft/BitNet?utm_source=chatgpt.com)

At 2.4B parameters, a theoretical densely packed ternary weight representation occupies approximately 475 MB, excluding higher-precision tensors, metadata and practical packing overhead.

That is an interesting amount of intelligence to attempt to move through 68 GB/s of memory bandwidth.

## **6. Semantic specialists that aren't toys**

Don't overlook models that already achieve genuinely useful intelligence without generating language.

| Model                    | Size | Native operation                |
| ------------------------ | ---- | ------------------------------- |
| all-MiniLM-L6-v2         | 22M  | Semantic similarity             |
| BGE-small-en-v1.5        | 33M  | Retrieval                       |
| BGE-base-en-v1.5         | 109M | Retrieval                       |
| ModernBERT-base          | 149M | Classification backbone         |
| ModernBERT-large         | 395M | Classification backbone         |
| Nomic Embed Text v1.5    | 137M | Variable-dimensional embeddings |
| Jina Code Embeddings     | 500M | Code similarity and retrieval   |
| Qwen3-Embedding          | 600M | Instruction-aware embeddings    |
| Qwen3-Reranker           | 600M | Semantic relevance scoring      |
| Jina Reranker v3         | 600M | Joint candidate ranking         |
| Jina Embeddings v5 Small | 677M | Task-targeted embeddings        |

### **Particularly interesting: Jina Reranker v3**

[Model card](https://huggingface.co/jinaai/jina-reranker-v3?utm_source=chatgpt.com)

This is another actual Frankenmodel.

It takes Qwen3-0.6B and adds a lightweight projection network. Rather than independently judging each candidate, it jointly processes multiple candidates in a common context.

The published model supports ranking up to 64 documents together. Its successor, v3.5, is also available.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://huggingface.co\&sz=32)

jinaai/jina-reranker-v3 at main+2



The application to your subjective golfing research is obvious:

```
Rank(
    criterion = "Local complexity justified by global simplification",
    candidates = [
        ImplementationA,
        ImplementationB,
        ImplementationC,
        ImplementationD
    ]
)
```

You could train individual criterion adapters against a shared backbone and investigate whether joint ranking, pairwise ranking or independent scoring produces the most stable representation of your taste.

No need to generate an essay explaining why B is better than A.

## **7. Other modalities — a zoo of small useful neural machines**

If the real objective is to stress-test the expressiveness of your language, diversity of computational graphs matters more than collecting 20 nearly identical transformers.

| Model                        | Parameters         | Operation                 | New runtime terrain           |
| ---------------------------- | ------------------ | ------------------------- | ----------------------------- |
| Moonshine Tiny               | 27M                | Speech recognition        | Streaming audio               |
| Moonshine Base               | 61M                | Speech recognition        | Encoder-decoder               |
| Kokoro                       | 82M                | Speech synthesis          | Waveform generation           |
| Whisper Tiny                 | 39M                | Speech recognition        | Spectrogram processing        |
| Silero VAD                   | \~2M               | Voice activity detection  | Continuous event detection    |
| SmolVLM                      | 256M               | Visual understanding      | Multimodal projection         |
| LFM2.5-VL                    | 450M               | Visual understanding      | Hybrid multimodal             |
| VisionPsy2                   | 490M / 850M        | Visual reasoning          | Pruned multimodal transformer |
| FastVLM                      | 0.5B+              | Visual understanding      | Efficient visual encoder      |
| Depth Anything V2 Small      | 25M                | Depth estimation          | Dense spatial prediction      |
| MobileSAM                    | \~10M              | Image segmentation        | Spatial masks                 |
| MusicGen Small               | 300M               | Music generation          | Audio token generation        |
| Stable Audio Open Small      | 341M               | Audio generation          | Latent diffusion              |
| Stable Diffusion Turbo       | \~1B class         | Image generation          | Low-step diffusion            |
| Tiny Recursive Model         | 7M shared network² | Structured puzzle solving | Recursive latent reasoning    |
| Hierarchical Reasoning Model | 27M class²         | Structured puzzle solving | Multiscale recurrence         |

² Actual total parameter counts can include substantially larger task-specific embedding tables.

For audio, vision and spatial models, native CPU implementations, ONNX Runtime and custom Vulkan implementations are relevant alternatives to llama.cpp. These are architectural-fit candidates, not all verified deployments on Asahi.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://github.com\&sz=32)

GitHub+2



### **Another brand-new Frankenstein model: VisionPsy2-490M**

Released December 3, 2026, alongside FLUNG.

Tether AI took a Qwen3.5-0.8B-derived vision-language model and aggressively modified it using:

- Geometric depth pruning.
- Feed-forward network width pruning.
- Vocabulary surgery.
- Post-training to recover capability.

The result is a 490M-parameter multimodal model with released Q4 and Q8 GGUF weights. The publisher reports substantial performance relative to much larger models.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://huggingface.co\&sz=32)

Hugging Face



[VisionPsy2 research and weights](https://huggingface.co/blog/qvac/visionpsy2-blog?utm_source=chatgpt.com)

**Very much worth dissecting.** It is a recent demonstration that the weight topology itself is mutable terrain.

## **8. 🧬 The Frankenstein research map**

Here are actual research projects where people have changed what pretrained weights fundamentally do, rather than just fine-tuning their conversational behavior.

| Research                                                                                  | Starting organism | Result                                | Retraining             |
| ----------------------------------------------------------------------------------------- | ----------------- | ------------------------------------- | ---------------------- |
| [SemIf](https://github.com/TheoLeeCJ/SemIf-OpenJev?utm_source=chatgpt.com)                | Ordinary LLM      | Typed semantic decisions              | None required          |
| [LLM2Vec](https://github.com/mcgill-nlp/llm2vec?utm_source=chatgpt.com)                   | Decoder-only LLM  | Bidirectional semantic encoder        | Yes                    |
| [Jina Reranker v3](https://huggingface.co/jinaai/jina-reranker-v3?utm_source=chatgpt.com) | Qwen3-0.6B        | Joint candidate ranker                | Yes                    |
| [DiffusionLLM](https://github.com/lamm-mit/DiffusionLLM?utm_source=chatgpt.com)           | Qwen / Llama      | Masked diffusion model                | Yes                    |
| [LoLCATs](https://github.com/hazyresearch/lolcats?utm_source=chatgpt.com)                 | Transformer       | Linear-attention model                | Lightweight adaptation |
| [Liger](https://proceedings.mlr.press/v267/lan25b.html?utm_source=chatgpt.com)            | Transformer       | Gated recurrent model                 | LoRA                   |
| [LayerSkip](https://github.com/facebookresearch/LayerSkip?utm_source=chatgpt.com)         | Llama             | Variable-depth self-speculating model | Continued training     |
| VisionPsy2                                                                                | Qwen-based VLM    | Structurally pruned VLM               | Recovery training      |

[image](https://www.google.com/s2/favicons?domain=https://github.com\&sz=32)

GitHub+5

Three of these deserve particular attention.

### **Liger — turn attention into recurrence**

Liger repurposes pretrained key-matrix weights to construct gated recurrent structures without introducing additional model parameters.

The researchers report recovering 93% of the original transformer performance in their hybrid configuration using a training-token budget equivalent to just 0.02% of the original pretraining tokens. They tested models between 1B and 8B parameters.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://proceedings.mlr.press\&sz=32)

Proceedings of Machine Learning Research



### **LayerSkip — a model that does not always need its entire brain**

A specially trained model can use its early layers to draft tokens, then its later layers to verify the draft. It reuses the same weight hierarchy rather than requiring an entirely separate draft model.

Meta published a [1B Llama 3.2 checkpoint](https://huggingface.co/facebook/layerskip-llama3.2-1B?utm_source=chatgpt.com) specifically for this.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://github.com\&sz=32)

GitHub



### **DiffusionLLM — retrofit bidirectional generation**

This project provides a relatively approachable implementation for converting ordinary Qwen and Llama models into masked diffusion models.

It removes causal attention restrictions, retains the pretrained weights, and trains the resulting model using a diffusion objective.

Removing the causal mask alone is not enough. The weights need adaptation to the new information flow.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://github.com\&sz=32)

GitHub



## **9. The whole Frankenstein possibility space**

There is no fundamental requirement that these transformations be mutually exclusive.

An experimental organism could be a:

> Structurally pruned, partially ternary, recurrent hybrid, variable-depth semantic decision model with runtime criterion-specific adapters.

The question is how much useful behavior survives each transformation and which transformations compose constructively.

That's a much more interesting optimization space than selecting Q4 versus Q8.

## **10. Your actual hardware has more unexplored terrain than expected**

I found an entire active research ecosystem specifically targeting **Omarchy Linux on Apple Silicon**.

### **Existing execution engines**

| Engine                                                                             | Execution path                   | Status                   |
| ---------------------------------------------------------------------------------- | -------------------------------- | ------------------------ |
| [llama.cpp](https://github.com/ggml-org/llama.cpp?utm_source=chatgpt.com)          | CPU / NEON                       | Established              |
| llama.cpp                                                                          | Honeykrisp Vulkan                | Demonstrated on M1       |
| [bitnet.cpp](https://github.com/microsoft/BitNet?utm_source=chatgpt.com)           | ARM optimized ternary arithmetic | ARM supported            |
| [omarchy-mlx](https://github.com/joshuaswarren/omarchy-mlx?utm_source=chatgpt.com) | MLX-compatible Vulkan            | Tested on M1             |
| oMLX                                                                               | Vulkan through omarchy-mlx       | Demonstrated             |
| ONNX Runtime                                                                       | ARM64 CPU                        | Established              |
| PyTorch                                                                            | ARM64 CPU                        | Reference implementation |
| [omarchy-ane](https://github.com/joshuaswarren/omarchy-ane?utm_source=chatgpt.com) | Apple Neural Engine              | Experimental             |
| Your language                                                                      | All available silicon            | Unexplored               |

The omarchy-mlx project is particularly relevant. It implements an MLX-compatible backend for Apple Silicon Linux using Vulkan rather than Metal. It also has its own patched Honeykrisp driver.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://github.com\&sz=32)

GitHub+1



The developer maintains several adjacent projects worth studying:

| Project                                                                                                | Relevance                                     |
| ------------------------------------------------------------------------------------------------------ | --------------------------------------------- |
| [omarchy-mlx](https://github.com/joshuaswarren/omarchy-mlx?utm_source=chatgpt.com)                     | Existing GPU inference implementation to beat |
| [omarchy-ane](https://github.com/joshuaswarren/omarchy-ane?utm_source=chatgpt.com)                     | Access to otherwise unused silicon            |
| [ane-linux-experiments](https://github.com/joshuaswarren/ane-linux-experiments?utm_source=chatgpt.com) | Reverse-engineered accelerator primitives     |
| [mil-hwx-compiler](https://github.com/joshuaswarren/mil-hwx-compiler?utm_source=chatgpt.com)           | Compiling for the Neural Engine               |
| [metal2vk](https://github.com/joshuaswarren/metal2vk?utm_source=chatgpt.com)                           | Metal compute → Vulkan translation            |
| [coreglass](https://github.com/joshuaswarren/coreglass?utm_source=chatgpt.com)                         | Apple Silicon inference profiling             |

[image](https://www.google.com/s2/favicons?domain=https://github.com\&sz=32)

GitHub

### **Measured M1 Linux inference**

One developer measured the following on a 2020 M1 MacBook Pro running Omarchy:

Prompt processing

# **117 t/s**

Token generation

# **18 t/s**

Llama 3.2 3B Instruct, Q4_K_M, full GPU offload through llama.cpp Vulkan.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://joshuawarren.com\&sz=32)

Joshua Warren



Another experiment showed that merely changing the Vulkan driver implementation could dramatically alter performance:

Qwen3.5-9B IQ2_M · M1 · decode tokens/second

System Mesa 26.2.3

**0.34**

Patched Honeykrisp

**4.28**

12.6× measured improvement on the same hardware and weights.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://github.com\&sz=32)

GitHub

These results are not direct benchmarks of your fanless Air. But they indicate substantial slack in the current Linux software stack.

### **The Neural Engine rabbit hole**

Researchers have now executed transformer-block arithmetic on Apple's Neural Engine under Linux, including implementing operations not directly exposed by the hardware.

The experimental implementation built softmax using polynomial approximations and Newton–Raphson iteration from more primitive arithmetic instructions.

The bottleneck was submission overhead and driver stability, not the mathematical expressiveness of the hardware.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://joshuawarren.com\&sz=32)

Joshua Warren



That sounds like an excellent playground for a new programming language.

## **11. Your physical performance ceiling**

For batch-one, bandwidth-bound inference, you can establish a rough roofline from weight traffic.

### **Interactive M1 inference roofline**

Billions of parameters read per pass

Effective bits per weight4.6-bit effective Q4

Memory bandwidth (GB/s)

Achieved bandwidth: 55%

Weight traffic per pass

# **0.46 GB**

Estimated passes/sec

# **81.3**

Ideal bandwidth ceiling

## **147.8 passes/s**

Estimated weight-read latency

## **12.3 ms**

Weight-streaming model only. Excludes activation traffic, attention state, kernel overhead, arithmetic bottlenecks and thermal throttling. Not a measured throughput prediction.

At 68 GB/s and an assumed 65% bandwidth utilization:

| Model size | Q4 effective | 8-bit | 16-bit |
| ---------- | ------------ | ----- | ------ |
| 100M       | 769          | 442   | 221    |
| 350M       | 220          | 126   | 63     |
| 600M       | 128          | 74    | 37     |
| 800M       | 96           | 55    | 28     |
| 1.7B       | 45           | 26    | 13     |
| 2.5B       | 31           | 18    | 9      |
| 4B         | 19           | 11    | 6      |
| 9B         | 9            | 5     | 2.5    |

*Illustrative weight-streaming passes per second, not guaranteed inference speeds.*

A forward pass might represent:

- One autoregressive token.
- One semantic decision.
- Multiple candidate scores.
- One diffusion refinement.
- Several speculatively verified tokens.
- One latent reasoning iteration.

That semantic difference is where much of your potential advantage lives.

## **12. Runtime weight tuning**

I would distinguish six levels of model mutability, progressively increasing the amount of carried weight.

| Level | Mechanism                                 | Persistent weight mutation? | Cost        |
| ----- | ----------------------------------------- | --------------------------- | ----------- |
| 0     | Change sampling and execution             | No                          | Minimal     |
| 1     | Activation steering                       | No                          | Very low    |
| 2     | Train a semantic projection head          | Head only                   | Low         |
| 3     | Runtime-selectable LoRA adapters          | Adapters only               | Low–medium  |
| 4     | Test-time gradient updates                | Selected parameters         | Medium–high |
| 5     | Structural mutation and recovery training | Architecture and weights    | High        |

An especially attractive first experiment is level 2.

Freeze a 600M-parameter backbone. Extract intermediate activations. Train tiny heads for individual subjective golfing criteria.

A single linear head over a 1,024-dimensional hidden representation, producing eight scores, needs only 8,192 weights.

You could plausibly carry hundreds of these specialized heads alongside one resident model, although whether the backbone exposes sufficient information for each criterion is an empirical question.

Your runtime could treat weights as immutable base terrain with composable overlays:

```
ImmutableBaseWeights
    + CriterionAdapter
    + DomainAdapter
    + TemporaryActivationSteering
    + SpecializedOutputHead
    = CurrentExecutionGraph
```

No requirement to materialize a complete new model for every combination.

## **13. My recommended experimental zoo**

This is the initial collection I would actually download rather than accumulating every model that fits.

The certainty and novelty ratings below are my qualitative assessments for your project, not published model scores.

### **Certainty × novelty**

**Qwen3.5-0.8B**

General-purpose experimental organism

Certainty

Novelty

**Laya**

Native semantic decision model

Certainty

Novelty

**BitNet 2B4T**

Alternative arithmetic

Certainty

Novelty

**MiniCPM5-1B / 2B**

Conventional reference

Certainty

Novelty

**LFM3-1.7B**

Efficient agentic architecture

Certainty

Novelty

**RWKV-7 421M**

Persistent recurrent state

Certainty

Novelty

**VisionPsy2-490M**

Structural pruning

Certainty

Novelty

**Jina Reranker v3**

Relative golfing

Certainty

Novelty

**MDLM 139M**

Diffusion execution semantics

Certainty

Novelty

**LayerSkip 1B**

Variable-depth execution

Certainty

Novelty

**FLUNG 8B**

Language flow research

Certainty

Novelty

**Tiny Recursive Model**

Latent iterative reasoning

Certainty

Novelty

## **14. Where could you actually beat everything else?**

### **Analysis of competing hypotheses**

| Hypothesis                         | Mechanism                                      | Hold                    | Strongest disconfirmer                          |
| ---------------------------------- | ---------------------------------------------- | ----------------------- | ----------------------------------------------- |
| H1: Better kernels                 | M1-specific arithmetic and memory layout       | High                    | Existing kernels already saturate bandwidth     |
| H2: Better execution graph         | Fusion, static scheduling, no generic dispatch | High                    | Profiling shows negligible dispatch overhead    |
| H3: Better weight topology         | Pruning, recurrence, ternary arithmetic        | Medium                  | Capability falls faster than compute cost       |
| H4: Better execution semantics     | Decisions instead of generated tokens          | High for narrow domains | Direct decisions lack necessary accuracy        |
| H5: Better adaptive computation    | Variable depth, confidence-driven escalation   | Medium                  | Confidence fails to predict errors              |
| H6: Better heterogeneous execution | CPU, GPU and Neural Engine cooperation         | Medium-low              | Synchronization consumes the gains              |
| H7: Better specialization          | Small heads and shared resident weights        | Medium-high             | Representations fail to encode desired criteria |

My current favorite is **H4 + H7 + H2**, followed by H1.

The largest opportunity may not be making the same model do the same thing faster. It may be eliminating most of the computation conventional inference engines assume is necessary.

## **15. Invent a new competitive benchmark**

I wouldn't crown a winner using tokens per second alone.

Instead, maintain a multidimensional unfitness vector:

| Dimension                             | Desired direction |
| ------------------------------------- | ----------------- |
| Wall-clock latency per correct result | ↓                 |
| Joules per correct result             | ↓                 |
| DRAM bytes transferred                | ↓                 |
| Peak resident memory                  | ↓                 |
| Persistent model footprint            | ↓                 |
| Semantic error rate                   | ↓                 |
| Probability miscalibration            | ↓                 |
| Compiler complexity                   | ↓                 |
| Runtime complexity                    | ↓                 |
| Model adaptation cost                 | ↓                 |
| Sustained thermal degradation         | ↓                 |
| Supported computational diversity     | ↑                 |

Keep two distinct competitive tracks.

**Track A — implementation parity:** Same weights, same input, equivalent outputs. Can your language beat llama.cpp, bitnet.cpp and omarchy-mlx?

**Track B — semantic parity:** Same desired result, arbitrary model architecture and execution mechanism. Can your system produce an equally useful result with dramatically less computation?

Track A tests your programming language. Track B tests your deeper AI architecture hypotheses.

## **16. The first crossing I would make**

\#chatgpt-mermaid-\_r_4tn\_{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;font-size:14px;fill:rgb(255, 255, 255);}@keyframes edge-animation-frame{from{stroke-dashoffset:0;}}@keyframes dash{to{stroke-dashoffset:0;}}#chatgpt-mermaid-\_r_4tn\_ .edge-animation-slow{stroke-dasharray:9,5!important;stroke-dashoffset:900;animation:dash 50s linear infinite;stroke-linecap:round;}#chatgpt-mermaid-\_r_4tn\_ .edge-animation-fast{stroke-dasharray:9,5!important;stroke-dashoffset:900;animation:dash 20s linear infinite;stroke-linecap:round;}#chatgpt-mermaid-\_r_4tn\_ .error-icon{fill:rgba(255, 255, 255, 0.03);}#chatgpt-mermaid-\_r_4tn\_ .error-text{fill:rgb(255, 255, 255);stroke:rgb(255, 255, 255);}#chatgpt-mermaid-\_r_4tn\_ .edge-thickness-normal{stroke-width:1px;}#chatgpt-mermaid-\_r_4tn\_ .edge-thickness-thick{stroke-width:3.5px;}#chatgpt-mermaid-\_r_4tn\_ .edge-pattern-solid{stroke-dasharray:0;}#chatgpt-mermaid-\_r_4tn\_ .edge-thickness-invisible{stroke-width:0;fill:none;}#chatgpt-mermaid-\_r_4tn\_ .edge-pattern-dashed{stroke-dasharray:3;}#chatgpt-mermaid-\_r_4tn\_ .edge-pattern-dotted{stroke-dasharray:2;}#chatgpt-mermaid-\_r_4tn\_ .marker{fill:rgba(255, 255, 255, 0.498);stroke:rgba(255, 255, 255, 0.498);}#chatgpt-mermaid-\_r_4tn\_ .marker.cross{stroke:rgba(255, 255, 255, 0.498);}#chatgpt-mermaid-\_r_4tn\_ svg{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;font-size:14px;}#chatgpt-mermaid-\_r_4tn\_ p{margin:0;}#chatgpt-mermaid-\_r_4tn\_ .label{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;color:rgb(255, 255, 255);}#chatgpt-mermaid-\_r_4tn\_ .cluster-label text{fill:rgb(255, 255, 255);}#chatgpt-mermaid-\_r_4tn\_ .cluster-label span{color:rgb(255, 255, 255);}#chatgpt-mermaid-\_r_4tn\_ .cluster-label span p{background-color:transparent;}#chatgpt-mermaid-\_r_4tn\_ .label text,#chatgpt-mermaid-\_r_4tn\_ span{fill:rgb(255, 255, 255);color:rgb(255, 255, 255);}#chatgpt-mermaid-\_r_4tn\_ .node rect,#chatgpt-mermaid-\_r_4tn\_ .node circle,#chatgpt-mermaid-\_r_4tn\_ .node ellipse,#chatgpt-mermaid-\_r_4tn\_ .node polygon,#chatgpt-mermaid-\_r_4tn\_ .node path{fill:rgb(53, 39, 80);stroke:rgb(120, 73, 209);stroke-width:1px;}#chatgpt-mermaid-\_r_4tn\_ .rough-node .label text,#chatgpt-mermaid-\_r_4tn\_ .node .label text,#chatgpt-mermaid-\_r_4tn\_ .image-shape .label,#chatgpt-mermaid-\_r_4tn\_ .icon-shape .label{text-anchor:middle;}#chatgpt-mermaid-\_r_4tn\_ .node .katex path{fill:#000;stroke:#000;stroke-width:1px;}#chatgpt-mermaid-\_r_4tn\_ .rough-node .label,#chatgpt-mermaid-\_r_4tn\_ .node .label,#chatgpt-mermaid-\_r_4tn\_ .image-shape .label,#chatgpt-mermaid-\_r_4tn\_ .icon-shape .label{text-align:center;}#chatgpt-mermaid-\_r_4tn\_ .node.clickable{cursor:pointer;}#chatgpt-mermaid-\_r_4tn\_ .root .anchor path{fill:rgba(255, 255, 255, 0.498)!important;stroke-width:0;stroke:rgba(255, 255, 255, 0.498);}#chatgpt-mermaid-\_r_4tn\_ .arrowheadPath{fill:rgba(255, 255, 255, 0.498);}#chatgpt-mermaid-\_r_4tn\_ .edgePath .path{stroke:rgba(255, 255, 255, 0.498);stroke-width:1px;}#chatgpt-mermaid-\_r_4tn\_ .flowchart-link{stroke:rgba(255, 255, 255, 0.498);fill:none;}#chatgpt-mermaid-\_r_4tn\_ .edgeLabel{background-color:rgb(24, 24, 24);text-align:center;}#chatgpt-mermaid-\_r_4tn\_ .edgeLabel p{background-color:rgb(24, 24, 24);}#chatgpt-mermaid-\_r_4tn\_ .edgeLabel rect{opacity:0.5;background-color:rgb(24, 24, 24);fill:rgb(24, 24, 24);}#chatgpt-mermaid-\_r_4tn\_ .labelBkg{background-color:rgba(24, 24, 24, 0.5);}#chatgpt-mermaid-\_r_4tn\_ .cluster rect{fill:rgba(255, 255, 255, 0.03);stroke:rgba(255, 255, 255, 0.082);stroke-width:1px;}#chatgpt-mermaid-\_r_4tn\_ .cluster text{fill:rgb(255, 255, 255);}#chatgpt-mermaid-\_r_4tn\_ .cluster span{color:rgb(255, 255, 255);}#chatgpt-mermaid-\_r_4tn\_ div.mermaidTooltip{position:absolute;text-align:center;max-width:200px;padding:2px;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;font-size:12px;background:rgba(255, 255, 255, 0.03);border:1px solid rgba(255, 255, 255, 0.082);border-radius:2px;pointer-events:none;z-index:100;}#chatgpt-mermaid-\_r_4tn\_ .flowchartTitleText{text-anchor:middle;font-size:18px;fill:rgb(255, 255, 255);}#chatgpt-mermaid-\_r_4tn\_ rect.text{fill:none;stroke-width:0;}#chatgpt-mermaid-\_r_4tn\_ .icon-shape,#chatgpt-mermaid-\_r_4tn\_ .image-shape{background-color:rgb(24, 24, 24);text-align:center;}#chatgpt-mermaid-\_r_4tn\_ .icon-shape p,#chatgpt-mermaid-\_r_4tn\_ .image-shape p{background-color:rgb(24, 24, 24);padding:2px;}#chatgpt-mermaid-\_r_4tn\_ .icon-shape .label rect,#chatgpt-mermaid-\_r_4tn\_ .image-shape .label rect{opacity:0.5;background-color:rgb(24, 24, 24);fill:rgb(24, 24, 24);}#chatgpt-mermaid-\_r_4tn\_ .label-icon{display:inline-block;height:1em;overflow:visible;vertical-align:-0.125em;}#chatgpt-mermaid-\_r_4tn\_ .node .label-icon path{fill:currentColor;stroke:revert;stroke-width:revert;}#chatgpt-mermaid-\_r_4tn\_ .node .neo-node{stroke:rgb(120, 73, 209);}#chatgpt-mermaid-\_r_4tn\_ [data-look="neo"].node rect,#chatgpt-mermaid-\_r_4tn\_ [data-look="neo"].cluster rect,#chatgpt-mermaid-\_r_4tn\_ [data-look="neo"].node polygon{stroke:url(#chatgpt-mermaid-\_r_4tn\_-gradient);filter:drop-shadow( 1px 2px 2px rgba(185,185,185,1));}#chatgpt-mermaid-\_r_4tn\_ [data-look="neo"].swimlane.cluster rect{filter:none;}#chatgpt-mermaid-\_r_4tn\_ [data-look="neo"].node path{stroke:url(#chatgpt-mermaid-\_r_4tn\_-gradient);stroke-width:1px;}#chatgpt-mermaid-\_r_4tn\_ [data-look="neo"].node .outer-path{filter:drop-shadow( 1px 2px 2px rgba(185,185,185,1));}#chatgpt-mermaid-\_r_4tn\_ [data-look="neo"].node .neo-line path{stroke:rgb(120, 73, 209);filter:none;}#chatgpt-mermaid-\_r_4tn\_ [data-look="neo"].node circle{stroke:url(#chatgpt-mermaid-\_r_4tn\_-gradient);filter:drop-shadow( 1px 2px 2px rgba(185,185,185,1));}#chatgpt-mermaid-\_r_4tn\_ [data-look="neo"].node circle .state-start{fill:#000000;}#chatgpt-mermaid-\_r_4tn\_ [data-look="neo"].icon-shape .icon{fill:url(#chatgpt-mermaid-\_r_4tn\_-gradient);filter:drop-shadow( 1px 2px 2px rgba(185,185,185,1));}#chatgpt-mermaid-\_r_4tn\_ [data-look="neo"].icon-shape .icon-neo path{stroke:url(#chatgpt-mermaid-\_r_4tn\_-gradient);filter:drop-shadow( 1px 2px 2px rgba(185,185,185,1));}#chatgpt-mermaid-\_r_4tn\_ .node text{font-size:14px;font-weight:600;letter-spacing:normal;fill:rgb(206, 176, 251);}#chatgpt-mermaid-\_r_4tn\_ .edgeLabels text{font-size:13px;font-weight:600;letter-spacing:-0.08px;fill:rgb(206, 176, 251);}#chatgpt-mermaid-\_r_4tn\_ .node tspan[font-weight="normal"],#chatgpt-mermaid-\_r_4tn\_ .edgeLabels tspan[font-weight="normal"]{font-weight:600;}#chatgpt-mermaid-\_r_4tn\_ .edgeLabel .label rect{opacity:1;rx:13px;ry:13px;fill:rgb(23, 12, 38);stroke:rgb(65, 47, 92);stroke-width:1px;}#chatgpt-mermaid-\_r_4tn\_ .node rect,#chatgpt-mermaid-\_r_4tn\_ .node circle,#chatgpt-mermaid-\_r_4tn\_ .node ellipse,#chatgpt-mermaid-\_r_4tn\_ .node polygon,#chatgpt-mermaid-\_r_4tn\_ .node path{fill:rgb(44, 24, 74);stroke:rgba(255, 255, 255, 0.1);stroke-width:1px;}#chatgpt-mermaid-\_r_4tn\_ .node rect{rx:16px;ry:16px;}#chatgpt-mermaid-\_r_4tn\_ .mermaid-decision .label-container{fill:rgb(23, 12, 38);stroke:rgb(65, 47, 92);stroke-dasharray:2,2;}#chatgpt-mermaid-\_r_4tn\_ .edgePaths .flowchart-link{stroke:rgba(255, 255, 255, 0.498);stroke-width:1px;stroke-linecap:round;stroke-linejoin:round;}#chatgpt-mermaid-\_r_4tn\_ .marker{fill:rgba(255, 255, 255, 0.498);stroke:rgba(255, 255, 255, 0.498);}#chatgpt-mermaid-\_r_4tn\_ :root{--mermaid-font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;}Qwen3-0.6B weightsReference inferenceCustom inference engineOrdinary token generationDirect option logitsSpecialized semantic headShared held-out evaluationsQuality / latency / energy /memoryRelative golfing

Start with **one pretrained Qwen3-0.6B checkpoint** rather than even Qwen3.5-0.8B. Its conventional architecture makes it easier to isolate language and runtime design defects before introducing recurrent operators.

Then attempt to reproduce SemIf without generating any text. Then attach your own trained decision head. Then start mutating the execution graph.

That gives you three different neural execution contracts from substantially the same weights.

### **Research boundaries**

I deliberately prioritized architectural diversity and experimental leverage over generic chatbot rankings. This is a broad research inventory, not an exhaustive catalog of every December 2026 checkpoint. I verified published weights, implementations and reported hardware results where available, but have not executed them on your particular machine. Vulkan compatibility, newer-model kernel coverage and diffusion quantization remain things to verify locally.

### **✅ First proof mark**

A single executable in your secret language that:

- Loads existing Qwen weights.
- Produces numerically comparable reference logits.
- Makes calibrated semantic decisions without autoregressive generation.
- Measures memory traffic and sustained execution latency.
- Beats at least one established implementation on a precisely defined operation.

Once that holds, you have a substrate on which to evolve the rest.

And potentially a much more interesting thing than another inference engine: **a programmable neural runtime in which the model's execution architecture is itself mutable.**
