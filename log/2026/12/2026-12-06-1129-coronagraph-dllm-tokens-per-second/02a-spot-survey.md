Source: [[00-frame]]

# Spot survey (r2): NLP output layers, GPGPU folklore, distributed image diffusion

| # | star | one line | citation |
|---|---|---|---|
| 1 | spot Devlin Precompute | Tabulate rmsnorm(E[w])·W_qkv for every vocab word once (RoPE applied per position), so layer 0's QKV gemm becomes a row lookup. | Devlin et al. 2014, "Fast and Robust Neural Network Joint Models for SMT" (precomputed first hidden layer) |
| 2 | spot Self-Normalized Confidence | Fine-tune the head to be self-normalizing so the confidence is the raw max logit and the 151936-wide logsumexp is never computed. | Devlin et al. 2014; Andreas & Klein 2015, "When and why are log-linear models self-normalizing?" |
| 3 | spot Vocabulary Trimming | Permanently drop head rows for scripts and tokens the deployment never emits, shrinking the tied head and its 0.6 GB read. | Ushio et al. 2023, "An Efficient Multilingual LM Compression through Vocabulary Trimming" |
| 4 | spot Differentiated Softmax | Give frequent words full-width head rows and rare words narrow low-rank rows, partitioned by frequency band. | Chen, Grangier & Auli 2016, "Strategies for Training Large Vocabulary Neural Language Models" |
| 5 | spot Hierarchical Softmax Descent | Retrain the head as a binary (Huffman) tree so argmax is a log2(V)≈18-node greedy descent, not a 151936-row scan. | Morin & Bengio 2005; Mnih & Hinton 2009 (cliché) |
| 6 | spot Sequence-Level KD Corpus | Fine-tune the MDLM on an AR teacher's outputs to cut multimodality, so threshold decoding commits more tokens per step. | Kim & Rush 2016; Gu et al. 2018, "Non-Autoregressive Neural Machine Translation" |
| 7 | spot CTC Blank Lanes | Add a blank token and decode an upsampled row in one or a few passes with CTC collapse, so the length is decided during generation. | Libovický & Helcl 2018; Saharia et al. 2020 (Imputer) |
| 8 | spot Z-Cull Kill Switch | Write committed positions and finished vocab tiles into a depth/stencil buffer so hierarchical early-z drops their fragments before the shader runs. | Harris & Buck 2005, GPU Gems 2 ch. 34, "GPU Flow-Control Idioms" |
| 9 | spot HistoPyramid Compaction | Compact the still-masked positions into a dense list on the GPU with a histogram pyramid, so the head dispatch never needs a CPU round trip. | Ziegler, Tevs, Theobalt & Seidel 2006, "GPU Point List Generation through Histogram Pyramids" |
| 10 | spot Sampler Dequant | Store int8 weights in UNORM/SNORM textures so the texture units dequantize to float on fetch, at no ALU cost. | GL/Vulkan normalized formats; TFLite GPU delegate texture storage (cliché) |
| 11 | spot Float-Float on Half Hardware | Split each fp32 weight and activation into hi+lo fp16 halves so the ANE and fp16 GPUs reach near-fp32 sums with 3 half-rate products. | Da Graça & Defour 2006, "Implementation of float-float operators on graphics hardware"; Ootomo & Yokota 2022 |
| 12 | spot Checkerboard Steps | Re-encode only alternating halves of the answer positions each step and take the other half's logits from the previous step. | El Mansouri 2016, GDC "Rendering Rainbow Six Siege" (checkerboard rendering) |
| 13 | spot Bitonic Top-k Commit | Rank per-position confidences with a fixed 64-wide bitonic network on the device so k-per-step commits need no readback or branchy sort. | Purcell et al. 2003; Govindaraju et al. 2006, "GPUTeraSort" |
| 14 | spot T-Stitch | Run a small MDLM for each block's early high-mask steps and switch to the 0.6B for the late steps that pin down the tokens. | Pan et al. 2024, "T-Stitch: Accelerating Sampling in Pre-trained Diffusion Models with Trajectory Stitching"; Liu et al. 2023 (OMS-DPM) |
| 15 | spot ParaDiGMS Steps | Guess the next N rows, run all N steps concurrently on the idle units, and Picard-iterate to the fixed point the sequential sampler would reach. | Shih et al. 2023, "Parallel Sampling of Diffusion Models" |
| 16 | spot Clockwork Adaptor | On most steps, replace the middle layers with a small trained adaptor that carries their last full output forward. | Habibian et al. 2024, "Clockwork Diffusion: Efficient Generation With Model-Step Distillation" |
| 17 | spot Mipmapped Keys | Attend to distant positions through a mip pyramid of averaged K/V (one sampler LOD per distance band) instead of every key. | Zhu & Soricut 2021, "H-Transformer-1D"; GPU mip pyramids (cliché) |
