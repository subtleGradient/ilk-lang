Source: [[2026-12-06-1129-coronagraph-dllm-tokens-per-second|coronagraph dllm tokens per second]]

# Wrong Medium: r1 glimpses

Filter: move the generation into another medium. Seed: "If this had to exist as <medium>, what would its grammar be?"
Test-bed: gold's 8-core agx GPU under Asahi Vulkan (unified memory, ~2.6 TFLOP/s fp32, 5-30 us submit).

## Depth Buffer Election

Sketch: The vocabulary head's argmax is done by the depth test: each of the 151936 words is drawn as an instanced point onto the pixel of every masked position, with `gl_FragDepth = 1 - sigmoid(logit)`, so the depth unit keeps the winner and the color attachment stores its token id.

Specimen:
```glsl
// vert: instance = word id, gl_Layer = masked position
gl_Position = vec4(pix(pos), 0, 1);
// frag
gl_FragDepth = depth_of(dot(h[pos], E[gl_InstanceIndex]));
out_tok = uint(gl_InstanceIndex);   // R32_UINT attachment
```
`vkCmdDraw(cmd, 1, 151936, 0, 0)` with `VK_COMPARE_OP_LESS`. The render target after one draw is a strip of 64 pixels, each the committed-word candidate; a second 1x64 draw with depth = confidence picks the one position to unmask. Nothing is read back to the CPU until the block is done.

Aimed at: S13 dark (fixed-function ROP and depth hardware used as the argmax and remasking selector), S5 kept exact.

## Minmax Sampler Ladder

Sketch: Logits are written into a 512x297 R32F texture per masked position, and the argmax value comes from sampling the top mip with a `VK_SAMPLER_REDUCTION_MODE_MAX` sampler, so the texture unit does the 151936-way max reduction while the shader units go on to the next layer.

Specimen:
```
logits[pos]  -> image 512x297 R32F, 10 mips, built by vkCmdBlitImage (MAX sampler)
max          = textureLod(maxSampler, uv, 9.0).r        // one fetch
winner_id    = first texel where texelFetch(...)==max    // walk down the ladder, 4 fetches per level
```
The ladder walk is 10 levels x 4 fetches = 40 fetches per position instead of a 151936-wide scan.

Aimed at: S13 dark (texture-sampler filter hardware used as a reduction tree).

## Weights in ASTC

Sketch: The 2.4 GB of fp32 weights live on the GPU as ASTC HDR or BC6H compressed textures, so the texture unit decodes them for free in the load path. "Quantization" becomes a texture codec the hardware already decodes, and the gemm reads weights with `texelFetch`.

Specimen:
```
$ ilk pack --as astc-hdr-6x6 mayaz/w_down.f32  ->  w_down.astc  (3.56 bpp, 9x smaller)
shader: vec4 w = texelFetch(sampler2D(Wdown, s), ivec2(k, n), 0);   // decoded in TMU
```
Each layer's weight traffic falls from 48 MB to about 5 MB, and the tokens differ from golden on 3 of 256 positions, which is recorded in the ledger as a new contract.

Aimed at: S13 dark (texture-compression decoder as a weight dequantizer) × S3 dark × S4 heads.

## Bilinear Accumulator

Sketch: The texture filter's lerp `a*(1-t) + b*t` is a free two-term multiply-add. The SwiGLU gate and the residual mix are done by placing the two operands in adjacent texels and sampling between them at a coordinate that encodes the weight.

Specimen:
```glsl
// residual: x + alpha*f(x) == lerp(x, x+f(x), alpha)
r = texture(linearSampler, vec2(col + alpha_frac, row)).r;  // texels [x, x+f]
```
The ALUs never see the residual add. Every "fused op" in the encoder is first asked whether it can be written as a sampler coordinate.

Aimed at: S13 dark (texture-unit interpolation as arithmetic). Near #6 fusion, pushed into fixed-function hardware.

## Tile Memory Attention

Sketch: On AGX's tile-based deferred renderer, one attention head is one render pass. Subpass 0 rasterizes a 32x32 tile of QKᵀ into on-chip imageblock memory, subpass 1 reads it with `subpassLoad`/local read and writes softmax·V, and the scores never reach DRAM because the tile store is `DONT_CARE`.

Specimen:
```
renderpass head_h:
  att0  R32F  loadOp=CLEAR  storeOp=DONT_CARE    // scores, lives in tile SRAM
  att1  RGBA32F storeOp=STORE                    // out rows
  subpass 0: frag writes s = q·k (one fragment per (i,j))
  subpass 1: input_attachment att0 -> online softmax, accumulate V
```
A floor plan of the 291x291 score matrix cut into 10x10 tiles, each tile lit and dark in turn.

Aimed at: S13 dark (graphics render-pass tile memory as a scratchpad). This is #7 FlashAttention in the grammar of a TBDR GPU.

## Blend-Unit Split-K

Sketch: The gemm's K dimension is split into 8 slices, one per GPU core. Each slice draws its partial product as a fragment onto the same fp32 render target with `VK_BLEND_OP_ADD`, so the ROP blenders do the reduction and no shader needs a barrier.

Specimen:
```
pipeline.colorBlend = { ONE, ONE, ADD }   // R32G32B32A32_SFLOAT target 1024x291
for s in 0..8: vkCmdDraw(quad, slice=s)   // each core adds its K/8 partial
```
fp32 blending order is not fixed, so golden-ness is checked as a token-level match and passes 254/256.

Aimed at: S13 dark (blend hardware as an accumulator), S11 dark (barrier and sync cost removed).

## Aliased Masks

Sketch: Every [MASK] row has the same embedding, and before RoPE its layer-0 QKV projection is identical too. The GPU allocates one physical page for "the mask row" and uses sparse binding to map all 220 masked virtual rows onto it, so the MMU does the dedup.

Specimen:
```
vkQueueBindSparse: rows[71..290] of X0, QKV0_pre  ->  physical page P_mask
gemm dispatch over 291 rows touches 72 distinct physical rows
```
When a position is committed, its virtual row is rebound to a fresh page, and the commit itself is a page-table edit.

Aimed at: S13 dark (GPU page tables as a dedup structure). Near #36 token merging, moved into the memory-mapping medium.

## Conditional Rendering Clock

Sketch: One giant command buffer holds all 64 steps of a block. Each step's dispatch is wrapped in `VK_EXT_conditional_rendering` that reads a predicate written by the previous step's sampler: "is there still a mask in this block?" The GPU skips finished steps itself, and the CPU submits once per block.

Specimen:
```
for k in 0..64:
  vkCmdBeginConditionalRenderingEXT(pred_buf, offset=k*4)
    encoder(k); head(k); commit(k) -> writes pred[k+1] = any_mask && !eos
  vkCmdEndConditionalRenderingEXT
```
EOS inside the block turns the remaining steps into no-ops at about 1 us each.

Aimed at: S13 dark (a graphics predicate feature as a control-flow engine), S14 dark.

## Scanout Answer

Sketch: The answer is a 1-pixel-tall swapchain image. Each position is a pixel whose color is a hash of its current argmax word. Every step presents, and tokens/s is defined as pixels that stop changing per second on the panel, so the reader watches the row settle.

Specimen:
```
step 1: ▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒   (grey = mask, flicker = shifting argmax)
step 9: ██▓▒█▒▒▓▒▒▒▒▒▒▒▒▒▒
step 31: █████████▓▓██▒▒▒▒▒
```
A glyph overlay renders the words. The stopwatch stops when a person can read the sentence, which happens about 40% of the steps before the last mask falls.

Aimed at: S15 dark (the metric becomes "settled on screen", not "committed"), with the display controller as the output path.

## PipeWire Metronome

Sketch: The denoising loop runs as a PipeWire realtime node at quantum 1024 / 48 kHz. Each audio period is one step. The node's RT priority and the graph's deadline scheduler keep the GPU submit thread off the slow path, and a missed step is an xrun that you hear as a click.

Specimen:
```
$ pw-cli create-node adapter { node.name=dllm-steps node.latency=1024/48000 }
on_process(): vkQueueSubmit(step_k); write sine(440 Hz * confidence[k]) to out
```
A clean steady tone means 46.9 steps/s. Clicks mean jitter, and a falling pitch means the block is getting hesitant.

Aimed at: S13 dark (an audio server's RT scheduler as a compute scheduler), S11 dark (scheduling jitter as the cost).

## Confidence Sonata

Sketch: Each masked position is an oscillator whose loudness is its top-1 margin. The operator listens to the block, presses space when it "sounds resolved", and every position above a threshold is committed at once. The ear sets the commit policy.

Specimen:
```
64 voices, pitch = position, gain = margin
[ dissonant hum ......... chord resolves ]  <space>
-> 23 tokens committed in step 14
```
Tokens/s is measured per listening session. The keypress log is training data for a later policy.

Aimed at: S15 dark (the human perceptual "done" replaces the sampler's contract). Near #45 thresholding, moved into sound and a human hand.

## Lazy Directory

Sketch: The answer is a FUSE directory `/answer/000…255`. A position is computed when someone `read()`s its file, and the unmasking order is the reader's order. A program that only needs the first sentence `head`s `000-020` and the generation stops there.

Specimen:
```
$ ls /answer            # instant: 256 files, all size 0, mode ----
$ cat /answer/00{0..9}  # blocks ~0.4 s each, then: "The function returns"
$ stat /answer/200      # still mode ----, never computed
```
Tokens/s is counted at the reader, as tokens delivered per second of `read()` wall time.

Aimed at: S15 dark (the request is redefined by what is actually read), S14 dark (length decided by the consumer).

## Prompt Baked into SPIR-V

Sketch: The prompt is a specialization constant. Mesa's NIR optimizer constant-folds the prompt's layer-0 embedding lookup and projections into the shader, and the pipeline cache becomes a per-prompt artifact compiled while the user is still typing.

Specimen:
```
keystroke -> spec_constants.prompt_ids[] updated -> vkCreateComputePipelines (async)
pipeline_cache/
  9f3a…  "write a python function that"   (compiled 210 ms, 1.4 MB)
```
On Enter, step 1 starts from a pipeline that already "knows" its prefix.

Aimed at: S13 dark (the shader compiler as a precompute engine), S9 dark (work moved into typing time).

## Page-Filling Typesetter

Sketch: The answer is a printed page of fixed size, 40 lines x 72 columns. The typesetter measures committed tokens in points, and generation ends when the page is full, at a paragraph end, or at the footnote. Tokens/s becomes pages per minute, and blocks are lines.

Specimen:
```
\pagegoal=40\baselineskip   block := one justified line (~13 tokens)
line 38: badness 10000 -> force EOS candidate up, commit, \vfill
```
A 64-token block that would overfull the line is cut to the tokens that fit, and the rest is never computed.

Aimed at: S14 dark × S15 dark (length and the unit both redefined by the page).

## Garden Rows

Sketch: The answer row is a garden bed, a 1D cellular automaton texture run between encoder passes. A committed token is a plant that spreads "sun" to its neighbors. A masked cell sprouts, and is committed, when its argmax has been stable for 3 automaton ticks and it has a plant on either side. Ticks are nearly free, while encoder passes are the seasons.

Specimen:
```
season 4:  . . 🌱 . 🌿🌿🌿 . . . . .
ticks 1-3: . 🌱🌱 . 🌿🌿🌿🌱 . . . .     (stable + neighbor -> sprout)
commit: 4 tokens this season
```
The garden decides how many tokens a pass yields, and growth ripples outward from the confident cells.

Aimed at: S7 dark (cheap automaton ticks interleaved with expensive passes), S6 dark. This is a near neighbor of #45 thresholding, pushed into a spatial growth rule.

## Ligature Drafter

Sketch: A font file whose GSUB ligature table encodes the code corpus's frequent continuations is the draft model. HarfBuzz shapes the committed prefix, the substituted ligatures are unpacked into candidate tokens for masked positions, and one encoder pass checks them all.

Specimen:
```
feature liga { sub d e f space by def_space_LPAREN_self; } # "def " -> "def (self"
hb_shape(prefix) -> glyphs -> [ (self , ) : ] drafted into positions 12..17
pass 9: 5/6 confirmed by argmax
```
The `.otf` is 300 KB and shipped with the model.

Aimed at: S10 dark (a second "model" made of typography), S13 dark (a font shaper as an inference engine). A known star in costume (#55 speculative), pushed into the font medium.

## Round for Eight Cores

Sketch: The 28 layers are dealt across the 8 agx cores as a canon, 3-4 layers each. Persistent workgroups spin on unified-memory flags, and step k+1 enters core 0 with the *provisional* commit of step k while step k is still in core 5. A late mismatch sends a "wrong note" back down the round.

Specimen (dance notation):
```
beat:   1    2    3    4    5    6    7    8
core0:  s1   s2   s3   s4   s5   s6*  s6   s7
core7:            s1   s2   s3   s4   s5   s6
* s6 re-entered: s5's argmax changed at layer 26
```
In steady state, all eight cores are busy on eight different steps.

Aimed at: S7 dark (steps overlapped as choreography), S13 dark (persistent spin-waiting workgroups, which Vulkan does not promise to schedule). Near #12 pipelining, pushed into speculative cross-step overlap.

## Occlusion Census

Sketch: The question "how many positions are above threshold" is answered by an occlusion query. Every position whose margin passes draws one fragment, and `vkCmdCopyQueryPoolResults` lands the count straight into the next step's indirect dispatch size, so the GPU sizes its own next step.

Specimen:
```
vkCmdBeginQuery(occl); draw 64 points, discard if margin<τ; vkCmdEndQuery
vkCmdCopyQueryPoolResults(-> indirect_buf.groupCountX)
vkCmdDispatchIndirect(head_pass, indirect_buf)
```
The CPU never learns how many tokens a step made until the block is presented.

Aimed at: S13 dark (visibility-counting hardware as the commit counter), S7 dark.

## Mask as Fog

Sketch: The all-mask tail is not computed position by position. It is rendered as fog: one "mask density" value per block, with distance from the frontier as a depth. Attention to the fog is a single analytic integral term, the way volumetric fog is shaded, and a position becomes solid geometry only when it enters the current block.

Specimen:
```
k_fog, v_fog = fog(block_index, density = n_masks)    // 1 pseudo-key per future block
scores[i, fog_b] = q_i·k_fog + log(n_masks_b)          // a whole block in one column
```
The 291-token row becomes 71 + 64 + 3 fog columns.

Aimed at: S12 dark × S13 dark (graphics participating-media shading as an attention approximation). Near #35 tail truncation, pushed into a density medium.

## Teletext Answer

Sketch: The answer is broadcast as teletext pages: a fixed 40x24 grid where the header row cycles. A page counts as delivered when the carousel completes, so the generator fills the cells the carousel will draw next, in raster order and not reading order.

Specimen:
```
P100  DLLM  06 Dec 11:42
row 1: def fib(n):_______________
row 2: ____if n < 2:_____________   <- next in carousel, unmasked first
```
Tokens/s becomes "pages per carousel", and the remasking order is tied to the raster.

Aimed at: S15 dark (the metric belongs to a broadcast medium), S6 dark (commit order set by the scan, not left to right).
