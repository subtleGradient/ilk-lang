Source: [[log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1457-phase-2-assembly-golf-2127-prototype|phase 2: assembly-golf-2127 prototype]]

# MayaZ-17M groundwork for the semantic-decision prototype

This note covers ground that holds whichever approach wins the ranking. The notation and language come later, from
the coronagraph run ([[log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5|coronagraph: AI systems code]]).
Files live in `proto/` at the project root.

## The model, read from the graph

- Weights: `/var/lib/shared-models/decision/MayaZ-17M/mayaz_fp32.onnx`, 17,684,480 parameters, MIT. The source is
  the pinned MayaZ tarball in `decision/_refs/`, unpacked to `proto/refs/mayaz-src/`.
- Input row: `[CLS] state [SEP] question [SEP] [OPT] opt1 [/OPT] … [OPT] optK [/OPT]`.
  - Every option's position ids restart at the same P0.
  - Segment ids are 0 for shared tokens, k+1 for option k, and -1 for padding.
- Mask: row i sees column j when i == j, or when both segment ids are ≥ 0 and (seg_i == 0 or seg_j == 0 or
  seg_i == seg_j).
  - Local layers also require |pos_i − pos_j| ≤ 64. The window is on **position ids, not row indices**.
  - Global layers are 0, 3, 6 and the head layer; local layers are 1, 2, 4, 5.
- Encoder: 7 ModernBERT layers, d = 256, 4 heads of 64.
  - Layer 0 has no attn_norm. The encoder LayerNorms have no bias.
  - Attention uses rotate-half RoPE at θ = 160000 (one table) and scale 1/8.
  - The MLP is GeGLU, 256→768 split into two halves of 384: erf-GELU on the first half times the second, then
    384→256.
- Head:
  1. `final_norm`, then one more transformer layer (global mask), then `head_norm` (with bias) gives h.
  2. q = LN_q(W_q [h[CLS] ; mean h[question]] + b), with a bias on LN_q.
  3. v_k = LN_v(W_v [h[OPT_k] ; h[/OPT_k]] + b), with no bias on LN_v.
  4. logit_k = q·B·v_k / 16, then softmax at the calibrated temperature `temperatures.json[type|bucket(K)]`.
- The spec in `proto/ref/spec.py` (numpy, float64, from the weights) matches onnxruntime fp32 to **7e-6 max |Δlogit|
  on all 22 golden items, with 0 argmax flips**. Two mistakes were caught by running it: LN_v has no bias, and
  head_norm does.

## Golden set

- `proto/golden/items.jsonl`: the 22 upstream hand-written fixtures. They cover every type and bucket, a 64-option
  item and a truncated long state, at 23 to 565 tokens. Each line holds the rendered ids, positions, segments and
  spans, plus the onnxruntime logits and probabilities. Argmax matches the hand-written gold on 14 of 22. The
  fidelity target is onnxruntime, not gold.
- `proto/golden/taps.npz`: intermediates for item 0 (every layer, the head, q, v, the einsum).
- `proto/golden/weights.f32` + `weights.toml`: one f32 blob, 60 tensors, matrices stored (in, out).

## Status-quo latency (onnxruntime 1.32 CPU, fp32, median of 20)

| tokens / options | 1 thread | 4 threads |
|---|---|---|
| 23 / 2 | 4.12 ms | 1.96 ms |
| 71 / 5 | 11.21 ms | 4.23 ms |
| 565 / 6 | 124.7 ms | 42.0 ms |

## Substrate facts on this M1 (Linux 7.3 Asahi-family)

- **AMX works from userspace**: `apple_amx` is in `/proc/cpuinfo`, and `proto/probes/amx_peak.c` uses the corsix/amx
  encodings. On one P-core: fp32 ≈ 1.49 TFLOP/s, fp16 ≈ 2.99 TFLOP/s, fp16 with fp32 accumulation ≈ 1.49 TFLOP/s.
  On an E-core it is about 0.26, 0.52 and 0.26.
- GPU: the Asahi Vulkan ICD (mesa-aurora 26.3-devel) and `/dev/dri/renderD128` are present, and glslc and
  spirv-as are installed.
- ANE: the `ane` kernel module is loaded and `/dev/accel/accel0` is world-rw. No userspace runtime or compiler is
  installed, and `/var/lib/shared-models/REFERENCE-SPECS.md` records "No working ANE runtime established".
- Weights each decision streams, embeddings excluded: about 4.5M parameters, which is 18 MB in fp32 or 9 MB in
  fp16. 9 MB fits the P-cluster's 12 MB L2. 12.9M of the 17.7M parameters are the embedding table, and a decision
  reads only the rows for its own tokens.
- Work per decision: about 9 MFLOP per token plus attention. 71 tokens is about 0.7 GFLOP, roughly 0.5 ms at AMX
  fp32 peak.
- Tokenizer: byte-level BPE, 50,280 vocab and 50,009 merges, with an NFC normalizer and the GPT-2 regex pre-split.
  It also has 116 added tokens, including whitespace runs of 2–24 spaces that match before BPE. A text-in
  primitive must reproduce this exactly or take ids at its boundary.

## Open

- Which approach and notation: waiting on the ranking.
- Tokenizer at the boundary: undecided.
- Precision: fp16 weights resident in L2 with fp32 accumulation are the obvious first try. Their fidelity against
  the golden logits is not yet measured.
