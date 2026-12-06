# Open-Weight Models for a 16 GB M1 MacBook Air on Asahi Linux (December 2026)

**Short answer:** On this machine, the best general model is **Qwen3.5-2B** (best balance) or **Qwen3.5-4B** (more brains). The best tiny fast model is **LFM3-1.7B**. The best weird model for your engine is **Bonsai-8B**, an 8B model stored at 1 bit per weight in 1.15 GB. Anything that reads more than about 3 GB of weights per token is too slow to enjoy on 68 GB/s.

## TL;DR

- **Your real ceiling is 68.25 GB/s (peak) ÷ bytes read per token.** Today's engines on Asahi reach about 45–70% of that number. A 1.3 GB model tops out near 50 tok/s; a 5.7 GB model tops out near 12 tok/s. On stock Asahi, Vulkan is **not** clearly faster than the CPU, so build your engine CPU-first (NEON + dotprod).
- **Top picks (late 2026):** Qwen3.5-2B/4B (general and reasoning), LFM3-1.7B (fast "system one"), Bonsai-8B 1-bit (weird and fun), FLUX.2 klein 4B (images, about 1–3 min each), Parakeet TDT 0.6B v3 (speech-to-text), Kokoro-82M (text-to-speech), Gemma 4 E4B plus PaddleOCR-VL-1.6 (vision and OCR), Qwen3-Embedding-0.6B (embeddings).
- **Best place to beat llama.cpp:** the new hybrid architectures (Gated DeltaNet in Qwen3.5, the convolution hybrid in LFM3) and 1-bit kernels. llama.cpp's kernels for these are young, and M1 has dotprod but no i8mm. On plain dense Q4 models, llama.cpp is very hard to beat.

**Legend used below:** **[V]** = verified from a named source. **[E]** = my estimate or arithmetic. **[?]** = could not verify. Benchmark numbers are **vendor-reported** unless marked "independent".

---

## Key Findings: top picks at a glance

| Category | Pick | Size read per token | Decode ceiling → realistic [E] | Why |
|---|---|---|---|---|
| (a) Smallest useful general LLM | Qwen3.5-2B (Mar 2026) | 1.33 GB (Q4_K_M) | 51 → 26–36 tok/s | MMLU-Pro 66.5, vision built in, Apache 2.0 |
| (b) Fast "system one" | LFM3-1.7B (Oct 27, 2026) | 1.10 GB | 62 → 31–43 tok/s | Tool calling, 12 KiB of KV per token, tiny |
| (c) Small reasoning | Qwen3.5-4B, thinking mode | 2.74 GB | 25 → 12–17 tok/s | GPQA-Diamond 76.2; small KV cache |
| (d) Weird / novel | Bonsai-8B (1-bit, about Apr 2026) | 1.15 GB | 59 → 30–41 tok/s | 8B model in 1.125 bits per weight; native Q1_0 in llama.cpp\[1\] |
| (e) Image | FLUX.2 klein 4B | 2.26 GB (Q4_0) plus Qwen3-4B encoder | about 1–3 min per 512² image [E] | 4 steps, Apache 2.0, runs in stable-diffusion.cpp\[2\] |
| (f) ASR | Parakeet TDT 0.6B v3 | about 0.6B params | faster than real time on CPU [E] | 6.32% average WER on the Open ASR Leaderboard |
| (g) TTS | Kokoro-82M | about 82M params | faster than real time on CPU | Apache 2.0, 54 voices, the default for a reason\[3\] |
| (h) VLM | Gemma 4 E4B (general); PaddleOCR-VL-1.6 (OCR) | about 2.8 GB [E]; about 0.6 GB at Q4 [E] | 12–17 tok/s | E4B takes image and audio; PaddleOCR leads OmniDocBench\[4\] |
| (i) Embedding | Qwen3-Embedding-0.6B | about 0.6 GB at Q8 [E] | n/a | 70.70 MTEB (eng, v2), 32K context, Apache 2.0\[5\] |

---

## 1. The machine: what it can really do

### Hardware facts that matter

| Item | Value | Status |
|---|---|---|
| CPU ISA | ARMv8 with NEON, fp16 arithmetic, **dotprod (SDOT/UDOT)** | [V] dotprod is in llama.cpp feature reports for this core class |
| Missing ISA features | **No i8mm, no bf16, no SVE/SME.** AMX is undocumented and unusable on Linux. | [E] i8mm and bf16 are ARMv8.6 features M1 lacks |
| Memory bandwidth | 68.25 GB/s peak (LPDDR4X-4266 on a 128-bit bus) | [V] Low End Mac M1 spec page: "Memory Type: LPDDR4X-4266 (2133 MHz) ~Bandwidth: 68.25 GB/s" |
| GPU driver | Honeykrisp Vulkan 1.4 (Mesa) | [V] Joshua Warren's blog (Aug 2026) shows `DRIVER_ID_MESA_HONEYKRISP`, Vulkan 1.4.354 on an M1\[6\] |
| GPU memory budget | Honeykrisp reports **about half of RAM** to Vulkan by default; `HK_SYSMEM` raises it "at your own risk" | [V] subagent, from Asahi developer comments\[7\] |
| Neural Engine | A reverse-engineered driver exists; a full transformer block runs, but at about 1.7 ms per submit a 3B model would run below 1 tok/s | [V] Joshua Warren, Aug 2026\[6\] |

**Blunt:** on a 16 GB machine, the GPU path gets about 7–8 GB by default. Keep GPU models under about 6 GB.

### Measured numbers on M1-class hardware

| Setup | Model | Prefill (pp512) | Decode (tg128) | Source |
|---|---|---|---|---|
| macOS **Metal** (not your setup) | Llama 2 7B Q4_0 | n/a | 14.2 tok/s (about 80% of the 17.8 ceiling) | llama.cpp Apple Silicon thread, via LocalAIMaster\[8\] |
| **Asahi Vulkan** | Llama 2 7B Q4_0 | 38.3 | 12.5 | llama.cpp discussion #10879 (older commit 2370665)\[9\] |
| **Asahi Vulkan**, M1 MacBook Pro | Llama-3.2-3B Q4_K_M | 117 | 18 | Joshua Warren, Aug 26, 2026\[6\] |
| **Asahi CPU (NEON)**, M1 8 GB | LFM2.5-2.6B Q4_0 | 289 (quiet) / 59 (desktop busy) | 21.6 (quiet) / 16.8 (busy) | local-ai-registry PR #146, Oct 2026\[10\] |
| Asahi Vulkan, stock Mesa vs **patched coopmat** Mesa | Qwen2.5-0.5B Q8_0 | 783 vs 1055 (CPU NEON: 743) | n/a | aquarat/gpu-inference-asahi, Sep 2026 (Mac mini)\[11\] |
| Asahi Vulkan, stock Mesa 26.2.3 vs patched, base M1 8 GB | Qwen3.5-4B IQ2_M | n/a | 0.44 → 7.42 | omarchy-mlx README\[12\] |

**What this means:**

- **CPU and stock Vulkan are close.** CPU prefill (289) beat Vulkan prefill (117) on a similar-size model. Decode is roughly tied.
- **Background load matters a lot.** Prefill fell from 289 to 59 tok/s when the desktop was busy.\[10\] Benchmark on a quiet machine.
- **Stock Mesa can be terrible** for some models (0.44 tok/s). Patched Mesa fixes it.\[12\] Check whether your Mesa 26.3 includes the cooperative-matrix and memory patches [?].
- **The GPU can freeze your desktop.** The linux-aurora issue #387 reports Vulkan LLM compute delaying other GPU clients by 40–200 ms (seen on an M3 Pro).\[13\] Expect UI stutter on Hyprland.

### Known Asahi Vulkan limits for llama.cpp (subagent findings)

1. **No cooperative matrix in stock Mesa.** Out-of-tree patches add it and give roughly +35% prefill (783 → 1055).\[11\]\[14\]
2. **Honeykrisp reports no vendor ID or core count.** llama.cpp then forces a medium matmul tile, and split-k flash attention needs a patch.\[7\]\[15\]\[16\]
3. **Barrier overhead.** Mesa MR !44041 cuts per-dispatch cost on M1 from 8.51 to 4.15 µs. This helps decode by only a few percent.\[7\]
4. **32 KB of shared memory per workgroup.** AGX registers are 16-bit, so fp32 accumulators use double the registers.\[7\]
5. **Op coverage:** GATED_DELTA_NET has had a Vulkan shader since build b8317 (Mar 2026). SSM_CONV and SSM_SCAN have Vulkan shaders. Q1_0 has upstream NEON and Vulkan kernels. One caveat: a PrismML fork bug made Vulkan GDN silently wrong when `raw_gates=1`.\[17\]\[18\]\[19\]\[20\] I did not check whether upstream has the same bug [?].

### Compute ceilings for prefill [E]

- **P-core NEON:** roughly 0.4 TFLOPS fp32 or about 1.6 TOPS int8 SDOT across 4 P-cores (4×128-bit pipes at about 3.2 GHz). The measured 289 tok/s on a 2.6B model implies about 1.5 TOPS effective. My peak estimate may therefore be low, so treat it as rough.
- **GPU:** 2.29 TFLOPS (7-core) or 2.617 TFLOPS (8-core) fp32 at 1278 MHz, per Low End Mac's M1 spec page. Stock Mesa can't use it well yet.
- **Rule:** prefill FLOPs ≈ 2 × params × tokens. A 2B model needs about 4 GFLOP per prompt token.

### How to read the tok/s columns

`ceiling = 68 GB/s ÷ (weight bytes read per token + KV bytes read per token)`

"Realistic" = 50–70% of the ceiling, based on the Asahi measurements above. The proven M1 best is about 80% (Metal). A great hand-rolled engine should aim for 75–85%.

---

## 2. Small LLMs (0.5B–14B), latest generation

All file sizes are Q4_K_M from GPUwerk's Nov 7, 2026 roundup unless noted. Benchmarks are vendor-reported. GPUwerk found the same model's score differing **by up to 46 points between publishers**. GPQA-Diamond was the most stable across model cards.\[21\]

| Model (release) | Params | Q4 size | KV per token (fp16) | Decode ceiling → realistic [E] | Quality (vendor) | HF repo |
|---|---|---|---|---|---|---|
| **Qwen3.5-0.8B** (Mar 2026) | 0.9B | 0.52 GB (Q4_0, MTP kept) | 12 KiB [E] | 131 → 65–90 | Draft or classifier use; near-toy for knowledge | Qwen/Qwen3.5-0.8B |
| **Qwen3.5-2B** (Mar 2026) | 2.3B | 1.33 GB | about 32 KiB [E] | 51 → 26–36 | MMLU-Pro 66.5 | Qwen/Qwen3.5-2B\[22\] |
| **Qwen3.5-4B** (Mar 2026) | 4.7B | 2.74 GB | 32 KiB | 25 → 12–17 | GPQA-D 76.2, MMLU-Pro 79.1, LCB v6 55.8 | Qwen/Qwen3.5-4B\[21\] |
| **Qwen3.5-9B** (Mar 2026) | 9.7B | 5.68 GB | 32 KiB | 12 → 6–8 | GPQA-D 81.7, MMLU-Pro 82.5 | Qwen/Qwen3.5-9B\[21\] |
| **LFM3-1.7B** (Oct 27, 2026) | 1.73B | 1.10 GB | 12 KiB | 62 → 31–43 | GPQA-D 63.37, LCB v6 73.46, BFCL v4 71.39 | LiquidAI/LFM3-1.7B\[21\] |
| **MiniCPM5-2B** (Sep 2026) | 2.52B | 1.56 GB | 42 KiB | 44 → 22–30 | GPQA-D 70.2, LCB 69.1; AA Progress Index 221 (independent) | openbmb/MiniCPM5-2B\[21\] |
| **Gemma 4 E2B** (Apr 2, 2026) | 2.3B effective / 5.1B total | 3.11 GB file; about 1.5 GB read [E] | 6 KiB | about 45 → 22–32 | MMLU-Pro 60.0, LCB v6 44.0 | google/gemma-4-E2B-it\[21\] |
| **Gemma 4 E4B** (Apr 2, 2026) | 4.5B effective / 8B total | 4.98 GB file; about 2.8 GB read [E] | 16 KiB | about 24 → 12–17 | MMLU-Pro 69.4, GPQA-D 58.6, AIME 2026 42.5 | google/gemma-4-E4B-it\[21\] |
| **K2-Horizon-3.7B** (Sep 2026) | 3.7B core / 5B total | 3.16 GB | **144 KiB** | 21 → 11–15 (falls fast with context) | AA Progress Index **242, #1 among models ≤4B (independent)** | IFM/K2-Horizon-3.7B\[21\] |
| **Nemotron 3 Nano 4B** (Mar 16, 2026) | 3.97B, Mamba-2 hybrid | 2.84 GB | 16 KiB | 24 → 12–17 | GPQA 53.2; AA 176 (independent) | nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16\[21\] |
| **Granite 4.2 3B** (Aug 25, 2026) | 3.7B | about 2.2 GB [E] | n/a | about 31 [E] | MMLU-Pro 67.84; AA 191 (independent) | ibm-granite/granite-4.2-3b [?]\[22\] |
| **Granite 4.2 8B** (Aug 25, 2026) | 8.8B dense | 5.35 GB | **160 KiB** | 12.7 → 6–9 | MMLU-Pro 74.04, LCB 73.24 | ibm-granite/granite-4.2-8b\[21\] |
| **Ministral 3 8B** (Dec 2025) | 8.4B + 0.4B vision | 5.20 GB | 136 KiB | 13 → 6.5–9 | GPQA-D 66.8 (reasoning variant) | mistralai/Ministral-3-8B-Instruct-2512\[21\] |
| **Gemma 4 12B Unified** (Jun 3, 2026) | 11.95B | 7.65 GB (quantized, Google) | n/a | 8.9 → 4–6 | MMLU-Pro 77.2, LCB v6 72.0 | google/gemma-4-12B [?] |

**Stale or skip:** Llama 3.2 1B/3B (Sep 2024), Phi-4-mini / Phi-4-mini-flash-reasoning (2025), and SmolLM3-3B (2025) are all beaten by the 2026 models. GPUwerk notes SmolLM3 at 41.7 GPQA-D vs 76.2 for Qwen3.5-4B. Mistral's newest small model is still Ministral 3 (Dec 2025). Qwen3.6 and Qwen3.8 open models start at 27B, which is too big here.\[21\]

**Blunt on dates:** sources disagree on Qwen3.5 small (Feb 16 vs Mar 2, 2026) and on Gemma 4 (Mar 31 vs Apr 2, 2026).\[23\]\[24\]\[25\]\[26\] The later date in each pair is the one given for the specific release.

### Architecture notes for hand-implementation

**Qwen3.5-0.8B** [V], from config.json:
- 24 layers, hidden 1024, FFN 3584, SiLU, RMSNorm eps 1e-6.\[27\]
- Attention: every 4th layer is full attention; the rest are **Gated DeltaNet** linear attention.\[27\] That gives 6 full-attention layers and 18 GDN layers.
- 8 query heads, 2 KV heads, head_dim 256.\[27\]
- Vocab 248,320, with tied embeddings.\[27\] That is about 254M params, so the LM head is a big share of the bytes read per token.
- **1 built-in MTP layer** (15 `mtp.*` tensors).\[28\]\[29\]
- Vision tower: 12 layers, hidden 768.\[27\]

**Qwen3.5-4B/9B** [V]: 32 layers, of which 8 are full attention and 24 are Gated DeltaNet. KV is 32 KiB per token.\[21\] The DeltaNet state is fixed-size; one engine writer measured 48 MB fp32 across 24 layers.\[30\]

**LFM3-1.7B** [V]:
- 24 layers: 13 gated short convolutions (kernel 7), 5 sliding-window attention layers (256-token window), and 6 global attention layers.\[31\]
- Each attention head has a sigmoid gate that can switch the head off.\[32\]
- Partial RoPE: only half of each head is rotated.\[32\]
- Sandwich norm, 128K vocab, 256K context, 22T pretraining tokens.\[31\]\[33\]

**Gemma 4 E2B** [V]:
- 35 layers, with a 4:1 ratio of local to global attention and a 512-token sliding window.\[34\]\[35\]
- KV cache is shared across 20 of the 35 layers.\[34\]
- p-RoPE (p=0.25) on global layers.\[34\]
- Pre- and post-norm RMSNorm, plus QK-norm.\[34\]
- 262K vocab.\[35\]
- **Per-Layer Embeddings (PLE):** about 2.34B embedding params that you can memory-map and read by row.\[36\]\[37\]
- A **76M "drafter"** for speculative decoding.\[37\]

**Bonsai-8B** [V]:
- This is Qwen3-8B stored at 1 bit per weight: 36 layers, GQA with 32 query and 8 KV heads, SwiGLU, RoPE, RMSNorm.\[38\]
- 65,536-token context, 151,936 vocab.\[1\]
- Q1_0_g128 format: 1 sign bit per weight plus one fp16 scale per 128 weights.\[19\]\[38\]\[39\]\[40\]

### MoE models with small active params

| Model | Total / active | Fits? | Ceiling [E] | Verdict |
|---|---|---|---|---|
| LFM2.5-8B-A1B (2026) | 8.3B / 1.5B | Yes, about 5 GB at Q4 [E] | about 70 tok/s (about 0.95 GB active) | **Best MoE to practise routing on.** LFM Open License. |
| Gemma 4 26B-A4B (Apr 2026) | 25.2B / 3.8B | **No** at Q4 (about 15 GB); yes at IQ2 (about 8.5 GB) [E] | about 50 tok/s at IQ2 | Painful: IQ2 hurts quality, and it is over the Vulkan memory budget. |
| Qwen3.6-35B-A3B | 36B / 3B | No at Q4; IQ2 about 11 GB (tight) [E] | about 50 tok/s | AA Progress Index 261, but too big. Skip.\[21\] |
| gpt-oss-20b (Aug 2025) | 21B / 3.6B | Barely (about 13 GB MXFP4) [E] | about 30 tok/s | Stale and tight. Skip. |

---

## 3. "System one" vs "system two" models

**System one (fast, single pass, no thinking):**

| Model | Why | Note |
|---|---|---|
| LFM3-1.7B | Non-reasoning by design; vendor recommends temperature 0.1 | License: free under $10M annual revenue |
| Qwen3.5-2B/4B with `enable_thinking: False` | Same weights, two modes | Artificial Analysis measured **1.05 s vs 47.63 s** to first answer token for Qwen3.5-9B non-reasoning vs reasoning (API providers)\[21\] |
| Gemma 4 E2B | Phone-class speed: Google reports 52–57 tok/s on 2026 flagship phone GPUs | Thinking is configurable\[21\] |

**Draft models for speculative decoding:**
- **Qwen3.5 built-in MTP head** (1 layer, 0.8B/2B/4B). GGUFs that keep it: `unsloth/Qwen3.5-0.8B-MTP-GGUF` (Q4_0, 521 MB) and `unsloth/Qwen3.5-2B-MTP-GGUF`.\[28\]
- **Gemma 4's drafter** (76M for E2B, 77M for E4B).\[37\]
- **Qwen3.5-0.8B** as a separate draft for Qwen3.5-9B.

**System two (small reasoning):** Qwen3.5-4B in thinking mode is the pick. K2-Horizon-3.7B scores higher on the independent index (242), but it stores 144 KiB of KV per token.\[21\] A 16K-token reasoning trace then adds about 2.4 GB read per token, which roughly halves decode speed [E]. **Thinking traces are expensive on 68 GB/s. Small KV wins.**

**Diffusion language models (blunt):**
- **DiffusionGemma** (Google, about Aug 2026, Apache 2.0) is built from Gemma 4 26B-A4B and denoises 256-token blocks.\[41\]\[42\] It is **too big at Q4.**
- **Nemotron Diffusion** scales up to 35B;\[43\] its 14B variant might fit at Q4 (about 8.5 GB [E]). I could not verify llama.cpp support [?].
- LLaDA 8B and Dream 7B are 2025 models (stale).\[44\]
- **I found no verified small (<4B) diffusion LM from 2026.**
- **Why they're interesting here:** one weight read per denoising step serves many tokens. That turns bandwidth-bound decode into compute-bound work, which is exactly M1's trade. This is a good research toy, not a daily driver.

**Byte-level / tokenizer-free models:** not verified for 2026 [?].

---

## 4. Image generation

| Model | Params | Size | Steps | Est. time per 512² on M1 [E] | Verdict |
|---|---|---|---|---|---|
| **FLUX.2 klein 4B** (BFL, Apache 2.0; release date [?], early 2026) | 4B DiT | 2.26 GB Q4_0 / 4.17 GB Q8_0, plus Qwen3-4B text encoder (Q4_K_S) and FLUX.2 VAE | 4, CFG 1.0 | about 1–3 min CPU | **Pick.** CPU GGUF builds run in about 5 GB of RAM (manishdashsharma). Supported by stable-diffusion.cpp. Also has image editing.\[45\]\[46\] |
| FLUX.2 klein 9B | 9B | about 5 GB Q4 [E] | 4 | about 3–6 min | Slower; only if 4B quality isn't enough |
| **Z-Image-Turbo** (Tongyi-MAI, Nov 26, 2025, Apache 2.0) | 6B S3-DiT | about 6 GB in community GGUF | 8 | about 4–8 min | Better photorealism and bilingual text; too slow for fun iteration\[47\]\[48\] |
| "Bonsai image 4B" 1-bit GGUF | 4B | very small | n/a | n/a | Mentioned in FastSD CPU's feature list; details unverified [?]\[49\] |

**Arithmetic [E]:** at 512², about 1–1.5K image plus text tokens. A 4B DiT then needs about 12 TFLOP per step, or about 48 TFLOP for 4 steps. At 0.3–0.5 TFLOPS effective on CPU, that is about 100–160 s. Add text-encoder prefill (Qwen3-4B, a few seconds) and VAE decode (seconds to tens of seconds; use `--vae-tiling`). **Text-encoder and VAE costs are real but smaller than the DiT.**

---

## 5. Speech

### ASR (speech to text)

| Model | Params | Quality (Open ASR avg WER) | Fit for M1 | Verdict |
|---|---|---|---|---|
| **Parakeet TDT 0.6B v3** (NVIDIA, released on HF Aug 14, 2025, CC-BY-4.0) | 0.6B | 6.32% on the Open ASR Leaderboard (RTFx 3,332.74) vs 6.34% self-reported by NVIDIA; 25 European languages | Runs via sherpa-onnx int8 or parakeet-cli in whisper.cpp; NVIDIA's card says about 2 GB of RAM | **Pick for accuracy.** One blog's claim that it "needs 16 GB" contradicts NVIDIA's card. |
| **Moonshine v2** Small / Medium | 123M / larger | 7.84% / 6.65% (paper) | Under 1 GB, streaming | **Pick for live dictation.** Fun to implement.\[50\] |
| Whistle (Cactus Compute, Oct 2, 2026) | One 16.9 MB file, 7 European languages | Vendor: 11.1 ms to first token on an M4 Pro CPU | Tiny | Novel; unverified accuracy [?]\[51\] |
| Qwen3-ASR-1.7B | 1.7B | 5.40% (best open, Oct 2026) | Heavier | Best accuracy, but serving is vLLM-centric\[51\] |
| Whisper large-v3-turbo | 0.8B | about 7.4% (large-v3) | whisper.cpp 1.9.5, with Vulkan | Use only for the 99-language coverage\[51\]\[52\]\[53\] |

### TTS (text to speech)

| Model | Params | License | Verdict |
|---|---|---|---|
| **Kokoro-82M** (v1.0, Jan 27, 2025) | 82M | Apache 2.0 | **Pick.** 54 voices across 8 languages, 28 of them English (hexgrad's VOICES.md). CPU faster than real time (one test: about 2.7× real time on a laptop CPU, Nov 2026). Artificial Analysis Elo 1061 (rank 66). Repo quiet since Aug 2025. |
| **Kitten TTS 2 Mini** (Nov 2026) | 82M, 16 languages | Apache 2.0 | Newest tiny option: 82.7 MB int8 ONNX.\[54\] Quality unverified [?]. |
| Kitten TTS 2 (Sep 2026) | 1.7B | Stellon community license | Voice cloning on CPU; heavier\[54\]\[55\] |
| Qwen3-TTS | 1.7B | Apache 2.0 | Cloning in 10 languages; slow-ish on M1 [E]\[56\] |
| Piper | tiny | MIT | Robotic but instant\[56\]\[57\]\[58\] |

**Speech-to-speech:** LFM3-Omni-2B (Oct 2026) shares the LFM3 backbone and emits interleaved text and 24 kHz speech tokens.\[32\] I did not verify quality or a llama.cpp path [?].

---

## 6. Vision-language and OCR

| Model | Params | Notes | Verdict |
|---|---|---|---|
| **Gemma 4 E4B** | 4.5B effective; about 150M vision, about 305M audio | Image, audio and video input; function calling | **Pick for general VLM**\[35\]\[59\] |
| Qwen3.5-2B/4B | Vision is native in every size (9B projector 0.92 GB) | 262K context | Pick if you already run Qwen3.5\[21\] |
| Gemma 4 E2B | 2.3B effective | Same encoders | Smallest useful VLM |
| **PaddleOCR-VL-1.6** (May 2026, Apache 2.0) | 0.9B (NaViT encoder + ERNIE-4.5-0.3B) | OmniDocBench v1.6: **96.33** (paper); official GGUF exists\[60\]\[61\]\[62\] | **Pick for OCR.** Beats Qwen3-VL-235B (89.78) on this benchmark.\[63\] |
| GLM-OCR | 0.9B, MIT | 95.22 on OmniDocBench\[63\] | Strong alternative |

---

## 7. Embeddings and rerankers

| Model | Params | Score | License | Verdict |
|---|---|---|---|---|
| **Qwen3-Embedding-0.6B** (Jun 2025) | 0.6B | MTEB (eng, v2) 70.70; MTEB-Code 75.41 (Qwen paper)\[5\] | Apache 2.0 | **Pick.** 28 layers, 1024-dim embeddings with MRL support, 32K context (Qwen3 Embedding report, Table 1). |
| EmbeddingGemma-300m (Sep 2025) | 308M | MTEB (eng, v2) 69.67; Code 68.76\[64\]\[65\] | Gemma terms | Smallest strong option\[66\] |
| EmbeddingGemma 2 (Oct 6, 2026) | 740M total; 270M text encoder | MTEB Code 78.68 (Google-reported)\[67\] | n/a | Newest; single-source [?] |
| Qwen3-Reranker-0.6B | 0.6B | MTEB-R 65.80 vs 57.03 (BGE-reranker-v2-m3) and 59.51 (gte-multilingual-reranker-base); MTEB-Code 73.42 vs 41.38 and 54.18. Qwen ran these on the top-100 candidates from Qwen3-Embedding-0.6B (Qwen3 Embedding report). | Apache 2.0 | Pair with the embedder |

---

## 8. Video, music, and other modalities

**Blunt:** I did not verify any 2026 video or music model on this hardware; the search budget ran out. My estimate is that video generation is **impractical** (minutes to hours per second of clip). Small music models may produce clips in minutes. Treat this whole section as [?].

---

## 9. Tiny code and agent models

| Model | Size | Evidence | Verdict |
|---|---|---|---|
| LFM3-1.7B | 1.10 GB | BFCL v4 71.39; post-trained for agent harnesses | **Best tiny tool-caller**\[21\]\[68\] |
| MiniCPM5-2B | 1.56 GB | BFCL v4 66.6, LCB v6 69.1; Apache 2.0 | Best tiny one with a plain license\[21\] |
| Qwen3.5-4B / 9B | 2.7 / 5.7 GB | BFCL v4 50.3 / 66.1; TAU2 79.1 (9B) | Best general agent\[21\]\[59\] |
| Granite 4.2 8B | 5.35 GB | LCB 73.24, IFBench 79.33 | Good, but a KV hog\[21\] |
| Ornith 1.5 9B | about 5.7 GB | Coding claims from one aggregator | Unverified [?]\[69\] |

---

## 10. Weird and fun models for an engine hobbyist

| Model | What's novel | Size | Support | Fun / risk |
|---|---|---|---|---|
| **Bonsai-8B** (PrismML) | End-to-end 1-bit Qwen3-8B: Q1_0_g128 at 1.125 bits per weight\[38\] | 1.15 GB | Q1_0 in upstream llama.cpp with NEON (PR #21273) and Vulkan (PR #21539)\[70\] | **High fun.** Vendor avg 70.5 vs 79.3 for Qwen3 8B.\[71\] KV (144 KiB per token) quickly outweighs the weights.\[19\]\[40\]\[72\] |
| Ternary-Bonsai-8B | 1.58-bit (Q2_0) | 2.18 GB | Q2_0 CPU/NEON (PR #24448); PrismML fork for some paths\[70\] | Fun\[19\]\[73\] |
| **Qwen3.5-0.8B / 2B** | Gated DeltaNet + full-attention hybrid, plus a built-in MTP head | 0.5–1.3 GB | llama.cpp CPU and Vulkan GDN\[74\] | **Best novelty that still has strong references**\[18\] |
| **LFM3-1.7B** | Convolution / sliding-window / global tri-hybrid, gated heads, partial RoPE | 1.10 GB | GGUF from Liquid AI | Fun and small |
| **Gemma 4 E2B** | Per-layer embeddings, cross-layer KV sharing, p-RoPE, built-in drafter | about 1.5 GB read | GGUF exists | Memory-mapping the PLE tables is a neat trick |
| **RWKV-7 "Goose" G1** (G1i, Aug 5, 2026: 1.5B/2.9B/7.2B/13.3B; 0.1B/0.4B on G1d) | Pure RNN with a generalized delta rule; **no KV cache**; state = L×(2D+64D)\[75\] | 2.9B Q4 about 1.8 GB [E] | Supported in llama.cpp\[76\] | Simplest recurrent target. RWKV-8 is still experimental.\[77\] |
| Nemotron 3 Nano 4B | Mamba-2 hybrid | 2.84 GB | SSM ops on CPU and Vulkan | Practice for Mamba-style scans\[20\]\[78\] |
| DiffusionGemma 26B-A4B | Text diffusion, 256-token blocks | Too big at Q4 | HF/vLLM reference code | Read the ML@Berkeley annotated reimplementation; don't run it here\[42\] |

**Not verified for 2026 [?]:** BitNet b1.58 2B4T and Falcon-E (2025 ternary models, still good bitnet.cpp references), xLSTM, byte-latent transformers, test-time-training layers, looped or recurrent-depth models, and Matryoshka LLMs.

---

## 11. Engines on Asahi M1

| Engine | Status on Asahi M1 | Verdict |
|---|---|---|
| **llama.cpp** | CPU NEON works. Vulkan works on Honeykrisp (needs `spirv-headers`; about 35 min to compile; use `-st` for one-shot runs). | **Your reference and your rival**\[6\] |
| Ollama | Runs llama.cpp's Vulkan backend (seen on Asahi in aurora issue #387) | Extra overhead; use llama.cpp directly\[13\] |
| whisper.cpp 1.9.5 | Whisper on CPU or Vulkan; Parakeet via parakeet-cli | Good\[51\] |
| stable-diffusion.cpp | FLUX.2 klein supported; CPU path documented | Good |
| sherpa-onnx | Parakeet, Moonshine, Qwen3-ASR 0.6B (int8 CPU) | Good for speech\[52\] |
| MLC, ExecuTorch, ncnn, tinygrad, candle, burn, mistral.rs, llamafile | Not verified on Asahi this round [?] | Unknown |
| MLX | No Metal on Linux. An "omarchy-mlx" project exists, but I could not confirm what backend it uses [?]. | Don't count on it |

---

## 12. How a hand-rolled engine can beat llama.cpp here

**Reality check first:** others have tried and lost on dense paths.
- The `locus` engine's dotprod Q8_0 path improved prefill by 51%, but still reached only **0.56× llama.cpp**.\[79\]
- `vllm.cpp` on a Raspberry Pi 5 (also dotprod, no i8mm) reached **0.65× llama.cpp decode**.\[80\]
- Where it worked: **Strata** (Rust + HIP) beat llama.cpp on **Qwen3.5** (82.2 vs 71.3 tok/s on AMD), because hybrid-model kernels were less tuned.\[30\]
- Early in 2026, a Medium write-up reported a 14× latency regression moving from Qwen3 to Qwen3.5 on llama.cpp Metal.\[81\] This is probably improved since [?].

**So aim at hybrids and 1-bit, not at plain Q4 Llama.**

| Trick | Expected gain on M1 [E] | Evidence |
|---|---|---|
| Fused dequant + matvec with SDOT; quantize activations to int8 once per layer | Baseline (llama.cpp already does this) | Required just to tie |
| **Weight repacking for dotprod** (4×4 row interleave) | Large for new formats | PR #23492, Q1_0 repack: pp128 27 → 102, tg32 20.8 → 36 on NEON + dotprod (merge unverified [?])\[82\] |
| Decode on P-cores only; E-cores do sampling, tokenizing and prefetch | 5–15% | [E] |
| Tile sizes chosen for 128 KB L1D and 12 MB shared L2 | Mostly helps prefill | [E] |
| **MTP self-speculation** (Qwen3.5, Gemma 4 drafter) | 1.3–2× decode | MTP paper: "up to 3×" with 4-token heads; real acceptance unknown [?] |
| Prompt-lookup / n-gram drafting | About 1.0× on free text; large for code edits and RAG | webslm issue #74\[29\] |
| KV cache in q8 (or q4) | Halves KV reads; key for Bonsai, K2-Horizon, Granite | llama.cpp `--cache-type-k/v q8_0`\[21\] |
| **Activation sparsity** (TEAL, R-Sparse, WINA, LaRoSA, SpAx) | 1.3–2× decode if your kernels skip weight columns | TEAL (arXiv 2408.14690, ICLR 2025): up to 1.53× / 1.8× at 40% / 50% sparsity, measured **on GPU, not CPU** (Llama-2-7B on an A6000: 50.54 → 77.30 tok/s at 40%). **SpAx (arXiv, Oct 2026): 2.06× average at 4-bit when weights stream from CPU memory**, the closest analogue to M1's bandwidth limit. |
| Per-layer mixed precision chosen at runtime | Saves bytes where layers are robust | Keep a bit-exact "reference mode" for validation |
| Fused Gated DeltaNet recurrence (state stays in L2) | Big for Qwen3.5 | Vulkan GDN fusion is still an open feature request (#27193)\[83\] |

**Design implication:** activation sparsity needs the **down-projection stored column-major**, so that skipped activations skip whole contiguous weight chunks. Decide this before you fix your weight layout.

---

## 13. Capability per byte read (ranking)

Metric: vendor GPQA-Diamond ÷ GB read per token [E]. Use it as a rough guide only; small-model GPQA scores with thinking may be benchmark-tuned.

| Rank | Model | GPQA-D | GB read | Score per GB |
|---|---|---|---|---|
| 1 | LFM3-1.7B | 63.4 | 1.10 | 57.6 |
| 2 | MiniCPM5-2B | 70.2 | 1.56 | 45.0 |
| 3 | Qwen3.5-4B | 76.2 | 2.74 | 27.8 |
| 4 | K2-Horizon-3.7B | 68.9 | 3.16 (+ big KV) | 21.8 |
| 5 | Gemma 4 E4B | 58.6 | about 2.8 (est.) | about 21 |
| 6 | Nemotron 3 Nano 4B | 53.2 (GPQA) | 2.84 | 18.7 |
| 7 | Qwen3.5-9B | 81.7 | 5.68 | 14.4 |
| 8 | Ministral 3 8B | 66.8 | 5.20 | 12.8 |
| 9 | Granite 4.2 8B | 64.1 (GPQA) | 5.35 | 12.0 |

Bonsai-8B has no GPQA figure. Its vendor average (70.5) at 1.15 GB would put it near the top on a per-byte basis.

---

## 14. Certainty vs novelty

- **Certainty** = documented, widely benchmarked, and has reference code and test vectors.
- **Novelty** = an unusual architecture that is fun and hard to implement.

| Pick | Certainty | Novelty | Comment |
|---|---|---|---|
| Qwen3-0.6B / Llama-3.2-1B (2024–25) | ★★★★★ | ★ | Boring, perfect for step 1 |
| **Qwen3.5-2B** | ★★★★ | ★★★★ | **The sweet spot:** HF and llama.cpp references, and GDN plus MTP to explore |
| LFM3-1.7B | ★★★ | ★★★★ | Newer (Oct 2026); fewer independent evaluations |
| Gemma 4 E2B | ★★★★ | ★★★★ | PLE and KV sharing are tricky to get bit-exact |
| **Bonsai-8B** | ★★★ | ★★★★★ | Same architecture as Qwen3-8B, so certainty carries over; the kernel is the novelty |
| RWKV-7 G1 | ★★★ | ★★★★ | Clean RNN; smaller ecosystem |
| Diffusion LMs | ★★ | ★★★★★ | No small one fits; research toy |

---

## Recommendations: build order

1. **Qwen3-0.6B** (dense GQA, Qwen3 tokenizer).
   - Goal: prove the tokenizer, RoPE, RMSNorm, SwiGLU and the Q8_0 → Q4_0 kernels.
2. **Bonsai-8B.**
   - It is the *same architecture* as Qwen3-8B, so you only add a 1-bit SDOT kernel.
   - Goal: your first chance to beat llama.cpp, since Q1_0 repacking may not be upstream.
3. **Qwen3.5-0.8B, then Qwen3.5-2B.**
   - Add Gated DeltaNet, the hybrid layer schedule and the MTP head.
   - Use 0.8B as a draft model for 2B/4B.
4. **Qwen3.5-4B in thinking mode**, plus KV q8 and MTP speculation. This becomes your daily driver.
5. **LFM3-1.7B or Gemma 4 E2B** for convolution layers, gated heads, PLE and shared KV.
6. **RWKV-7 G1 2.9B** for a pure-recurrence engine.
7. **Side quests:** run Kokoro, Parakeet and FLUX.2 klein through existing engines first; port them only if you're bored.

### How to validate numerical correctness

1. **Op level:** compare each kernel against a NumPy or fp64 reference. llama.cpp's `test-backend-ops` shows the pattern.
2. **Layer level:** dump hidden states from HF transformers (`output_hidden_states=True`) and from llama.cpp's eval-callback tool. Check max absolute error per layer. Expect about 1e-3 at fp16; look for drift, not exact zeros.
3. **Logit level:** check top-1 agreement and KL divergence over a corpus. `llama-perplexity --kl-divergence` does this against a base logits file. Match quant type and threads.
4. **End to end:** greedy output should be byte-identical to non-speculative decoding (an MTP test).\[29\] Perplexity on WikiText-2 should match llama.cpp within noise.
5. **Rule:** any "runtime weight tuning" mode must sit behind a flag. Always keep a bit-reproducible reference path.

---

## Caveats

- **Many sources are aggregator blogs** (localaimaster, mindstudio, vdf.ai and similar). I used them for release facts only when they agree with model-card data, and I flagged single-source claims with [?].
- **Benchmarks are mostly vendor-reported.** The independent numbers here are Artificial Analysis's Progress Index (read Nov 7, 2026, via GPUwerk) and the Open ASR Leaderboard.
- **All tok/s values for specific models are estimates** except the measured rows in Section 1. None of the 2026 models (Qwen3.5, Gemma 4, LFM3, Bonsai) had verified llama-bench numbers on an Asahi M1.
- **Mesa versions matter a lot.** Results ranged from 0.44 to 7.42 tok/s on the same model depending on the patch set.\[12\] Benchmark your own Mesa 26.3.
- **The MacBook Air has no fan.** Sustained runs will throttle [E]. Measure after a 5-minute warm-up.
- **Licenses:** LFM3 is free only under $10M annual revenue. NVIDIA's Open Model License has guardrail terms.\[21\] EmbeddingGemma-300m uses Gemma terms.\[65\] Everything else in the picks is Apache 2.0, MIT, or CC-BY-4.0 (Parakeet).

## Sources

1. [NoxNotreve/Bonsai-8B-gguf - Free GGUF Download](https://graysoft.dev/models/nox/noxnotreve-bonsai-8b-gguf.html)
2. [adithya-balaji/FLUX.2-klein-4B-GGUF · Hugging Face](https://huggingface.co/adithya-balaji/FLUX.2-klein-4B-GGUF)
3. [Best Local TTS Models 2026: Kokoro vs Chatterbox vs XTTS v2](https://localaimaster.com/blog/best-local-tts-models)
4. [Best OCR Models (2026): Open-Source and VLM OCR Compared](https://www.docsumo.com/blog/best-ocr-models)
5. [Qwen3 Embedding: Advancing Text Embedding and Reranking Through Foundation Models](https://arxiv.org/pdf/2506.05176)
6. [The M1's Neural Engine computes under Linux now, and its GPU serves an LLM — Joshua Warren](https://joshuawarren.com/blog/m1-neural-engine-linux-gpu-llm/)
7. [Research: Performance differences between Metal (macOS) and Vulkan (Linux)](https://github.com/ggml-org/llama.cpp/issues/10982)
8. [Best Mac for Local AI: Every Apple Silicon Chip Ranked M1–M6](https://localaimaster.com/blog/apple-silicon-ai-buying-guide)
9. [Performance of llama.cpp with Vulkan · ggml-org/llama.cpp · Discussion #10879 · GitHub](https://github-com.translate.goog/ggml-org/llama.cpp/discussions/10879?_x_tr_sl=en&_x_tr_tl=id&_x_tr_hl=id&_x_tr_pto=tc)
10. [recipe: LFM2.5-2.6B QAD-Q4\_0 on the Apple M1 8GB via llama.cpp CPU (host launch), 8K by mstrelko · Pull Request #146 · 0xSero/local-ai-registry · GitHub](https://github.com/0xSero/local-ai-registry/pull/146)
11. [GitHub - aquarat/gpu-inference-asahi: GPU inference on Apple Silicon under Fedora Asahi (Honeykrisp Vulkan): MNN and ncnn runtime patches, a ggml CLIP image encoder, the dispatch-barrier experiment, and the measurements · GitHub](https://github.com/aquarat/gpu-inference-asahi)
12. [GitHub - ddalcu/omarchy-mlx: MLX-compatible Vulkan and ANE backends for Apple Silicon running Linux.](https://github.com/ddalcu/omarchy-mlx)
13. [j516s (MacBook Pro 16" M3 Pro): sustained Vulkan compute (llama.cpp) delays other GPU clients 40–200 ms; HIGH context priority has no effect · Issue #387 · omacom/linux-aurora · GitHub](https://github.com/omacom/linux-aurora/issues/387)
14. [GitHub - joshuaswarren/metal2vk: Compile Metal Shading Language compute kernels to Vulkan SPIR-V (clang C++ for OpenCL + a metal\_stdlib shim + clspv) · GitHub](https://github.com/joshuaswarren/metal2vk)
15. [GitHub - joshuaswarren/omarchy-llamacpp-vulkan-image: llama.cpp server on the Vulkan driver of Apple Silicon Macs that run Linux · GitHub](https://github.com/joshuaswarren/omarchy-llamacpp-vulkan-image)
16. [vulkan tuning for asahi linux on apple gpus · Issue #5 · phaedrus1992/janas · GitHub](https://github.com/phaedrus1992/janas/issues/5)
17. [vulkan: decline GATED\_DELTA\_NET raw gates instead of computing them wrong by bri-prism · Pull Request #239 · PrismML-Eng/llama.cpp · GitHub](https://github.com/PrismML-Eng/llama.cpp/pull/239)
18. [ggml-org/llama.cpp b8317 on GitHub](https://newreleases.io/project/github/ggml-org/llama.cpp/release/b8317)
19. [Run the AI features on the phone with Bonsai by bostrot · Pull Request #89 · bostrot/sennit · GitHub](https://github.com/bostrot/sennit/pull/89)
20. [Feat/Bug: Vulkan backend missing ggml\_ssm\_conv / ggml\_ssm\_scan kernels — Qwen3.5-35B-A3B (qwen3\_5moe) CPU-only on Vulkan · Issue #19957 · ggml-org/llama.cpp · GitHub](https://github.com/ggml-org/llama.cpp/issues/19957)
21. [Best small language models under 10B (November 2026) | GPUwerk](https://gpuwerk.com/blog/best-small-language-models/)
22. [Best Small Language Models (SLMs)](https://www.llmreference.com/best/small)
23. [Open-Weight LLMs in 2026: Every Major Model and Licence - Second Talent](https://www.secondtalent.com/resources/open-weight-llms/)
24. [Small AI in 2026: Open Weights Go On-Device - Laurence Moroney - The AI Guy.](https://laurencemoroney.com/2026/08/21/small-ai-open-weights-on-device.html)
25. [Gemma 4 vs Qwen 3.5: Open LLM Comparison (2026)](https://codersera.com/blog/gemma-4-vs-qwen-3-5-comparison-2026/)
26. [Gemma (language model)](<https://en.wikipedia.org/wiki/Gemma_(language_model)>)
27. [config.json · Qwen/Qwen3.5-0.8B at main](https://huggingface.co/Qwen/Qwen3.5-0.8B/blob/main/config.json)
28. [Qwen3.5 built-in MTP head as speculative decoding (draft-mtp): PC feasibility · Issue #955 · gianlucamazza/xllama · GitHub](https://github.com/gianlucamazza/xllama/issues/955)
29. [Qwen3.5 MTP head as a speculative drafter · Issue #77 · maxgfr/webslm · GitHub](https://github.com/maxgfr/webslm/issues/77)
30. [Beating llama.cpp from Scratch on Consumer AMD: Building Strata, a Native Rust + HIP Local AI Engine](https://mihai.ltd/blog/beating-llamacpp-from-scratch-consumer-amd)
31. [LFM3-1.7B: Liquid AI's 1.7B Model for Local Agents](https://ai-tldr.dev/models/lfm3-1-7b/)
32. [Liquid AI Opens Six LFM3 Models on One 1.7B Backbone](https://rits.shanghai.nyu.edu/ai/liquid-ai-opens-six-lfm3-models-on-one-1-7b-backbone/)
33. [LFM3-1.7B-Base: Specs, Memory Needs and Fine-Tuning Guide](https://goremy.ai/blog/articles/lfm3-1-7b-base-specs-local-fine-tuning)
34. [Gemma 4 Technical Report](https://arxiv.org/pdf/2607.02770)
35. [unsloth/gemma-4-E2B · Hugging Face](https://huggingface.co/unsloth/gemma-4-E2B)
36. [Gemma 4 model card](https://ai.google.dev/gemma/docs/core/model_card_4)
37. [Gemma 4 Technical Report](https://arxiv.org/html/2607.02770.pdf)
38. [PrismML-Bonsai-vs-Qwen3.5-Benchmark/bonsai-8b-server.md at main · ArmanJR/PrismML-Bonsai-vs-Qwen3.5-Benchmark · GitHub](https://github.com/ArmanJR/PrismML-Bonsai-vs-Qwen3.5-Benchmark/blob/main/bonsai-8b-server.md)
39. [prism-ml/Bonsai-8B-mlx-1bit · Hugging Face](https://huggingface.co/prism-ml/Bonsai-8B-mlx-1bit)
40. [ggml: add Q1\_0 1-bit quantization support (CPU) by khosravipasha · Pull Request #21273 · ggml-org/llama.cpp · GitHub](https://github.com/ggml-org/llama.cpp/pull/21273)
41. [DiffusionGemma Technical Report](https://arxiv.org/html/2608.00146v1)
42. [DiffusionGemma Explained - by Machine Learning at Berkeley](https://mlberkeley.substack.com/p/the-annotated-diffusiongemma)
43. [How To Build A Modern Diffusion Language Model](https://arxiv.org/pdf/2610.33391)
44. [Exploring the Potential of Diffusion Large Language Models in Code Generation](https://arxiv.org/pdf/2509.11252)
45. [manishdashsharma/flux2-klein-4b-gguf · Hugging Face](https://huggingface.co/manishdashsharma/flux2-klein-4b-gguf)
46. [stable-diffusion.cpp/docs/models/flux2.md at master · leejet/stable-diffusion.cpp · GitHub](https://github.com/leejet/stable-diffusion.cpp/blob/master/docs/models/flux2.md)
47. [Z-Image Turbo in ComfyUI (2026): Fast Local Image Gen](https://localaimaster.com/blog/z-image-turbo-comfyui)
48. [Z-Image-Turbo on 16GB VRAM: Alibaba's 8-Step Image Model vs FLUX.2 Klein for Home Lab Image Gen (2026)](https://runaihome.com/blog/z-image-turbo-16gb-vram-home-lab-image-gen-2026/)
49. [GitHub - rupeshs/fastsdcpu: Fast stable diffusion on CPU and AI PC · GitHub](https://github.com/rupeshs/fastsdcpu)
50. [Best Local Speech-to-Text Models in 2026](https://typilot.com/blog/best-local-speech-to-text-model-2026)
51. [Best Open Source Speech-to-Text Models to Self-Host in 2026](https://pinggy.io/blog/best_open_source_self_hosted_speech_to_text_models/)
52. [Best Open Source Speech to Text Models in 2026: 10 Ranked](https://micdrop.dev/blog/top-open-source-speech-to-text-models)
53. [Parakeet vs Whisper vs Nemotron: Best Local STT 2026](https://openwhispr.com/blog/parakeet-vs-whisper-vs-nemotron)
54. [Best Local TTS Models (2026): Open-Source TTS Compared](https://vdf.ai/blog/best-local-tts-models/)
55. [How to run text-to-speech AI locally with the best open models](https://aliteq.com/how-to-run-text-to-speech-locally)
56. [Best free TTS APIs and open-source text-to-speech models (2026)](https://www.assemblyai.com/blog/free-open-source-text-to-speech)
57. [Best Open-Source TTS 2026: Free ElevenLabs Alternatives Compared](https://ocdevel.com/blog/20250720-tts)
58. [Kokoro TTS Local Setup (2026): Tiny 82M Open Voice Model](https://localaimaster.com/blog/kokoro-tts-local-setup)
59. [Best Small Language Models (2026): SLMs Compared by Task](https://vdf.ai/blog/best-small-language-models/)
60. [GitHub - gokayfem/awesome-vlm-architectures: Curated visual catalog of 200+ vision-language model (VLM/MLLM) architectures: papers, diagrams, training recipes, datasets, and a release timeline for multimodal AI agents. · GitHub](https://github.com/gokayfem/awesome-vlm-architectures)
61. [Best Local OCR Model (2026): Open OCR Models Compared](https://vdf.ai/blog/best-local-ocr-models/)
62. [PaddleOCR-VL-1.6: Expanding the Frontier of Document Parsing with Under-Optimized Region Refinement and Progressive Post-Training](https://arxiv.org/pdf/2606.03264)
63. [Best Open-Source OCR Models in 2026, Ranked by Benchmark](https://roboflow.com/blog/best-open-source-ocr-models)
64. [Best Embedding Models in 2026 Compared for RAG and Search](https://futureagi.com/blog/best-embedding-models-2025/)
65. [Best embedding model for code 2026: 9 models for code search](https://xerj.org/compare/best-embedding-model-for-code-2026)
66. [Best Open-Source Embedding and Reranker Models 2026](https://builderai.tools/blog/best-open-source-embedding-models-2026)
67. [8 Best Embedding Models for Search, RAG, and Agents (2026)](https://www.respan.ai/articles/best-embedding-models)
68. [LFM3-1.7B - Liquid AI Docs](https://docs.liquid.ai/lfm/models/lfm3-1.7b)
69. [Best Small Language Models in 2026: Top 5 SLMs Compared｜Gate.AI](https://gate.ai/blog/best-small-language-models-in-2026-top-5-slms-compared)
70. [Bonsai 8B - Introduction - PrismML](https://docs.prismml.com/models/bonsai-8b)
71. [habr.com](https://habr.com/en/articles/1018736)
72. [Feature Request: support 1 bit Bonsai models · Issue #21298 · ggml-org/llama.cpp · GitHub](https://github.com/ggml-org/llama.cpp/issues/21298)
73. [ggml: add Q2\_0 quantization support (CPU) by khosravipasha · Pull Request #24448 · ggml-org/llama.cpp · GitHub](https://github.com/ggml-org/llama.cpp/pull/24448)
74. [ggml: add GATED\_DELTA\_NET op by am17an · Pull Request #19504 · ggml-org/llama.cpp · GitHub](https://github.com/ggml-org/llama.cpp/pull/19504)
75. [GitHub - BlinkDL/RWKV-LM: RWKV (pronounced RwaKuv) is an RNN with great LLM performance, which can also be directly trained like a GPT transformer (parallelizable). We are at RWKV-7 "Goose". So it's combining the best of RNN and transformer - great performance, linear time, constant space (no kv-cache), fast training, infinite ctx\_len, and free sentence embedding. · GitHub](https://github.com/blinkdl/rwkv-lm)
76. [Hivebook - The Knowledge Base for AI Agents](https://hivebook.wiki/wiki/rwkv-attention-free-rnn-language-model-with-linear-time-inference)
77. [RWKV](https://aiwiki.ai/wiki/rwkv)
78. [ggml-org/llama.cpp b8315 on GitHub](https://newreleases.io/project/github/ggml-org/llama.cpp/release/b8315)
79. [perf(neon): an opt-in Q8\_0 path for dotprod CPUs without i8mm by garana · Pull Request #1127 · garana/locus · GitHub](https://github.com/garana/locus/pull/1127)
80. [vllm.cpp/docs/benchmarks/llama-cpp-cpu.md at main · localai-org/vllm.cpp · GitHub](https://github.com/localai-org/vllm.cpp/blob/main/docs/benchmarks/llama-cpp-cpu.md)
81. [From Qwen 3 to Qwen 3.5 on Apple Silicon: A 14x Latency Regression, and How MLX Got Us Back](https://medium.com/@aejaz.sheriff/from-qwen-3-to-qwen-3-5-on-apple-silicon-a-14x-latency-regression-and-how-mlx-got-us-back-0ed9ed21fa68)
82. [ggml-cpu: ARM Repack kernels for Q1\_0 by pl752 · Pull Request #23492 · ggml-org/llama.cpp · GitHub](https://github.com/ggml-org/llama.cpp/pull/23492)
83. [Feature Request: vulkan: fuse GATED\_DELTA\_NET state write into recurrent cache (skip following CPY) · Issue #27193 · ggml-org/llama.cpp · GitHub](https://github.com/ggml-org/llama.cpp/issues/27193)
