Source: [[2026-12-06-1129-coronagraph-dllm-tokens-per-second|coronagraph dllm tokens per second]]

# r1 · Empty Cell: glimpses on tosh's GTX 1080 (Vulkan)

Cells aimed at:
(a) S2=T × S4=T: a step does only part of the work, and the golden tokens stay bit-exact
(b) S3=T × S11=T: the weights are altered, and the cost attacked is overhead
(c) S6=T × S9=T: tokens are revised after commit, and the work happens before the request

---

## Mask Twins

**Sketch:** At layer 0, every `[MASK]` position has the same embedding, so its RMSNorm and Q/K/V projections are computed once and broadcast before RoPE. The masks diverge only when RoPE rotates them, so the output is bit-exact by construction.

**Specimen:**
```
step 12  row=291  masks=227
L0 qkv gemm: M=64 distinct rows + 1 twin row  (was M=291)
rope: 227 views of row #twin, rotated by pos
golden diff: 0 / 256 tokens   L0 time 1.9 ms -> 0.6 ms
```

**Aimed at:** (a) S2=T × S4=T. Only part of the positions is computed, and the result is exact. It is not ToMe-style merging: nothing is approximated, because the twins really are identical until RoPE.

## Liveness Backwards From the Head

**Sketch:** The head reads only the masked positions of the current block, so a backward liveness pass trims layer 28 to K/V for all positions plus queries, o-proj and SwiGLU for at most 64 rows. Layer 27 keeps everything, because layer 28's keys need it.

**Specimen:** A Vulkan pipeline with two specializations of `layer.comp`, where `LIVE_ROWS=291` serves layers 0–27 and `LIVE_ROWS=active_masks` serves layer 28:
```
vkCmdDispatch(mlp_L28, ceil(41/16), 192, 1)   // 41 live rows, not 291
```

**Aimed at:** (a). This takes dead-code elimination (#34) one layer deeper into the network, and it stays exact.

## The Margin Notary

**Sketch:** Each layer ships with an fp32 Lipschitz bound, computed offline from operator norms. A masked position whose top-1 margin exceeds the bound on how far the remaining layers could move its logit skips those layers and is committed with a certificate. A position without a certificate gets the full pass.

**Specimen:** The notary prints, per position:
```
pos 143  margin 9.81  remaining-bound(L22..L27) 3.07  -> NOTARIZED at L21, token 'return'
pos 144  margin 0.42  remaining-bound 3.07             -> full pass
```
The GTX 1080 runs the bound check as a 64-thread reduction after each layer. Notarized rows drop out of the next dispatch's M.

**Aimed at:** (a). A partial pass per position, with the golden argmax guaranteed by proof instead of a threshold.

## The CPU Auditor

**Sketch:** The 1080 runs ahead with 14-layer half-passes and commits provisionally. The idle i7-7700K re-runs each committed step in full in the background. A mismatch rewinds the GPU to the auditor's step, so the final transcript is golden and the GPU never waits.

**Specimen:**
```
gpu   step 40 committed 'i'   (provisional)
cpu   audit step 33 ... ok
cpu   audit step 34 ... MISMATCH ('=' vs '==')  -> rewind gpu to 34
final: 256/256 golden
```

**Aimed at:** (a) with S6 drafted-then-repaired. The partial compute is tolerated because a slow exact clerk follows behind it.

## Rows That Didn't Hear Anything

**Sketch:** Attention is bidirectional, but when a step commits only one token, the change in that token's key and value bounds how far any other row can move. Rows whose post-attention delta rounds to zero in fp32 at layer *l* reuse their layer *l* outputs bit-for-bit. The check compares the bits, not a tolerance.

**Specimen:**
```
layer 3: delta-ulp histogram  0 ulp: 212 rows   >0 ulp: 79 rows
layer 3 MLP dispatched on 79 rows; 212 rows memcpy'd from step k-1
```

**Aimed at:** (a). Delta propagation (#32), restricted to the case that is exact to the bit: a bitwise zero delta.

## Low-Toggle Mantissas

**Sketch:** The weights are rewritten by rounding the low 9 mantissa bits to the value nearest the previous weight's bits in streaming order. GDDR5X bus toggling drops, the card draws less power, and the 1080 holds 1911 MHz boost instead of sagging to 1733 MHz over a long generation.

**Specimen:**
```
nvidia-smi dmon   (gen256, Coder prompt)
before:  pwr 178W  sm 1733MHz  tok/s 31.0
after:   pwr 151W  sm 1911MHz  tok/s 34.2
weights: fp32, sha changed, max |Δ| 2^-15 relative
```

**Aimed at:** (b) S3=T × S11=T. The weights are altered to attack a thermal and power overhead, not arithmetic.

## Softmax Without a Max

**Sketch:** The q-norm and k-norm gammas are clamped offline so that every attention score is provably within ±80. The attention shader then drops the running-max pass and its workgroup barrier, leaving one sync point per head instead of two.

**Specimen:** The diff to `attn.comp`:
```
-   m = subgroupMax(s); barrier(); s = exp(s - m);
+   s = exp(s);              // |s| <= 80 by weight contract
```
Over 28 layers × 16 heads, that is 448 fewer barriers per step.

**Aimed at:** (b). The weights are altered to delete a synchronization.

## Bank-Aligned Permutation

**Sketch:** Hidden channels are permuted, and the permutation is folded into every weight matrix and the embedding. The network computes the same function, but each warp's shared-memory tile now has no bank conflicts in the 1080's 32-bank layout.

**Specimen:** A floor plan of shared memory before and after, for one 32×32 tile:
```
before: lanes 0,8,16,24 -> bank 3  (4-way)
after:  lane i -> bank i           (perm π baked into W_q, W_k, W_v, W_o, W_up, W_gate, W_down, E)
```

**Aimed at:** (b). The weights are moved, not rounded, to fix the memory system.

## Readback of Four Bytes

**Sketch:** The tied vocabulary is reordered by frequency, and a 2 KB "argmax beacon" row is appended to E. That lets the GPU reduce the confidence comparison on-device, so PCIe carries one token id and one float per step instead of a logits slab. The fence wait drops from 0.9 ms to 0.03 ms.

**Specimen:**
```
vkCmdCopyBuffer(head_out -> host_visible, size=8)   // id u32 + conf f32
vocab file: qwen3-0.6b.freqperm.E  (151936 rows reordered, id map 600 KB)
```

**Aimed at:** (b). The head weights are altered (reordered and extended) to remove transfer and sync overhead.

## Weights as Specialization Constants

**Sketch:** All 57 RMSNorm gamma vectors are rounded to the nearest bf16 and compiled into the SPIR-V as specialization constants. That removes 57 descriptor bindings and lets the whole step be recorded as one pre-baked command buffer with no updates per layer.

**Specimen:**
```
$ glslc -DGAMMA_L17="$(ilk gammas --layer 17 --bf16)" norm.comp
descriptor sets per step: 85 -> 28
vkQueueSubmit: 1 per step, recorded once at load
```

**Aimed at:** (b). The weights are altered (bf16 gammas) to make them small enough to live in the instruction stream, which attacks launch and bind overhead.

## The Regret Table

**Sketch:** At build time, tosh runs ten thousand Coder prompts with full remasking and records which committed tokens the model would later have changed, keyed by (token, left-neighbor, block offset). At request time it commits 8 tokens per step and re-masks only the positions the table flags as historically regretted.

**Specimen:**
```
regret.tbl  (built 2026-12-04, 3.1 MB)
  ('  ', ':', *)        regret 0.31
  (')', 'return', 0-7)  regret 0.02
step 5: commit 8, table flags pos 21 (' :' after 'if x') -> remask 1
```

**Aimed at:** (c) S6=T × S9=T. Post-commit revision, aimed by an offline table.

## The Empty-Prompt Ghost

**Sketch:** At model load, the 1080 denoises a full 256-token answer to the empty prompt and keeps all 28 layers of activations resident. Each real request starts from that ghost's tokens as a committed draft. Its first passes are repair passes that remask whatever the real prompt disagrees with.

**Specimen:**
```
[load] ghost generated in 7.8 s, 28×291×1024 activations pinned (33 MB)
[req]  prompt "write fizzbuzz"   ghost tokens agreeing after 1 pass: 61/256
       remask 195, repair in 24 steps (was 256)
```

**Aimed at:** (c). The draft is built before any request exists and is revised after commit.

## Night Shift Trajectories

**Sketch:** While tosh is idle, the GPU walks likely next prompts (mined from shell history and open editor buffers) and stores the whole denoising trajectory, not the answer. When a request arrives, it finds the trajectory whose prompt diverges latest and resumes from that step, unmasking the tokens that were committed after the divergence point.

**Specimen:**
```
~/.cache/dllm/night/2026-12-06/  412 trajectories, 9.4 GB on NVMe
req "parse a csv in python"  nearest: "parse a tsv in python"  divergence step 3
resume at step 3, revise 17 committed tokens, 41 new steps
```

**Aimed at:** (c). Work moved before the request, with commits revised. A semantic cache (#74) would store answers; this stores the path and rewinds it.

## Compiled Remask Plan

**Sketch:** An offline search over the dev set chooses, for each step index, which already-committed positions to reopen. The plan is baked into the sampler shader as a constant bitmask table, so revision costs nothing at runtime: no host round-trip, and no confidence sort for the remask choice.

**Specimen:**
```glsl
const uint REOPEN[64][2] = uint[][](/* step 0 */ 0x0u,0x0u, ... /* step 31 */ 0x00010420u,0x0u, ...);
if ((REOPEN[step][pos>>5] >> (pos&31)) & 1u) tok[pos] = MASK;
```

**Aimed at:** (c). The revision schedule is fixed at build time and lives in the binary.

## BPE Mender

**Sketch:** At build time, a finite-state transducer is mined from the tokenizer and the training corpus. It fixes the typical errors of aggressive parallel commits: doubled spaces, split `==`, unbalanced brackets, and broken indentation. The sampler commits 16 tokens per step, and the FST rewrites committed tokens in place with no extra model pass.

**Specimen:**
```
committed:  [' if', ' x', ' =', '=', ' 3', ':', ':']
mender:     [' if', ' x', ' ==', ' 3', ':']   (2 tokens revised, 0 GPU passes)
fst: bpe-mend.qwen3.fst  (build: 40 min on tosh, 1.2 MB)
```

**Aimed at:** (c). Post-commit repair by a machine compiled before the request. Repair moves the output off the golden tokens, so it changes S4.

## Golden-Shadow Notarization Prebuilt

**Sketch:** The Margin Notary's per-layer bounds are tightened at build time by sampling the 1080's actual activation ranges over a corpus, but they are signed only for prompts whose layer-0 statistics fall inside the sampled hull. Prompts outside the hull run the plain full pass. Prompts inside skip deep layers for most positions and keep the golden tokens.

**Specimen:**
```
hull.bin  (8 KB, 28 layers × {min,max,opnorm})
req: L0 stats inside hull -> notary active; 71% of masked rows exit by L19
golden diff 0/256
```

**Aimed at:** (a) × S9=T. Partial compute with exact output, licensed by precomputation.

## Sixteen-Bit Ghost, Thirty-Two-Bit Commit

**Sketch:** The weights live twice on the 1080: once as int8 DP4A tiles and once as fp32. Drafting passes run int8 at 4× throughput and commit freely. Every fourth step, a single fp32 pass revisits every committed token and reopens the ones that differ, so the draft weights never need to be right, only cheap.

**Specimen:**
```
step  1-3  int8  commit 6 each
step  4    fp32  verify 18 committed -> reopen 2
VRAM: fp32 2.4 GB + int8 0.6 GB
```

**Aimed at:** (b) × (c) seam: S3=T weights with S6=T revision. It is pushed past mixed-precision refinement (#58), because the cheap copy is never trusted at all.
