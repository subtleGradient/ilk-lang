Source: [[2026-12-06-1129-coronagraph-dllm-tokens-per-second|coronagraph dllm tokens per second]]

# r2 Binary Star: the joint opposite of #55 and #34, aimed at the dark side of S17

Seed: "#55 speculative draft-verify and #34 dead-code elimination are opposites along *when and by whom correctness is settled*: #55 does extra work and a second pass checks it afterwards at run time; #34 skips work because a compiler proved beforehand that nothing reads it. What is their joint opposite?"

Joint opposites found:
(a) skip work that *is* used, and let the evidence come from somewhere other than a second pass or a proof: the data, the MMU, the weights, history.
(b) settle correctness *sideways*, across requests or positions, instead of before or after within a single request.
(c) *prove after*, statically: post-mortems that are compiled into the next request.
Every glimpse below runs on cake: macOS on the M4 Mac mini's CPU side, with AMX/SME and 120 GB/s unified memory.

## Clean Pages Don't Compute

**Sketch:** Each request is a `fork()` of a warm parent that already ran the all-mask row, and the SME gemm skips any 16-row tile whose input pages the child never dirtied, so the MMU's dirty bit (neither a proof nor a check) decides which work is dead.

**Specimen:**
```
$ dllm-cake serve --fork-from warm-allmask.core
req 41  fork  pid 8812  shared 2.31 GB  dirty 0 pages
step 1  L0..L27  tiles 18/18 recomputed  (prompt rows dirty)
step 9  L14      tiles  4/18 recomputed  14 clean (page soft-dirty=0, reused parent's)
```
(Darwin has no soft-dirty bit, so the runtime write-protects the activation arena with `mprotect` and counts faults.)

**Aimed at:** S17 dark side, "proven invariant across requests". The invariance evidence is a hardware page bit, neither a static proof (#34) nor a verify pass (#55). S2=T × S11=T (empty cell).

## Post-Mortem Linker

**Sketch:** After each generation finishes, a static analyzer reads the recorded trace and proves which activation rows were bit-identical to a pure (token, position) function. It emits a relocation table, and the *next* request links that table in place of those gemm calls.

**Specimen:**
```
ilk postmortem run-0412.trace --emit relocs.bin
  L0.qkv   rows[pos 0..37]   == f(tok,pos)   PROVEN (37 rows, 0 ulp)
  L1.attn  rows[pos 200..290] == f(MASK,pos) PROVEN under "no unmasked key > 0.0 weight in fp32"
  L2+      context-dependent   (no reloc)
relocs.bin: 1 412 entries, 46 MB, links into req 0413
```

**Aimed at:** the empty quadrant "proved *after*, statically". It sits on the S17 dark side, and S7=T × S9=T is an empty cell, because the precompute comes from the previous run.

## Tide Tables

**Sketch:** A mask position's hidden state at layer *l* is looked up from a table keyed by (layer, offset-in-block, distance to the nearest committed token). It is not computed. Far from the frontier, the "context" a mask sees has worn down to its geometry.

**Specimen:**
```c
// cake: tide.bin = 28 layers x 64 offsets x 32 distances x 1024 fp16 = 117 MB, L2-streamed
if (dist_to_frontier(p) >= 6)
    memcpy(h[l][p], tide[l][off(p)][min(dist,31)], 2048);   // skip this row's qkv/mlp tile
else
    sme_fmopa_row(h[l][p], ...);
```

**Aimed at:** S17 dark side extended from (token, position) to (token, geometry). The key is a function of the row's mask *pattern*, not its content.

## Ballast Channels

**Sketch:** The handful of "massive activation" channels that sit at the same huge value whatever the prompt are depend on the weights alone. They are frozen as constants, folded into the next layer's bias, and removed from every K dimension the AMX streams.

**Specimen:**
```
$ ilk ballast proto/mayaz.ilk --probe 2000-prompts
L2  ch 447   mean 1873.2  sd 0.04   -> constant, folded into L3 bias
L2  ch 138   mean -612.9  sd 0.11   -> constant, folded
K per gemm: 1024 -> 1022 rows of W streamed; rmsnorm denominators precomputed per layer
```

**Aimed at:** the S17 dark side "activations depending on (weights) alone". This changes the numeric contract (S3=T × S4=T is thin).

## Unconditional Tokens

**Sketch:** An install-time sweep finds (block offset, left-neighbour token) cells where the model's argmax is the same for every prompt it was shown. Those positions are committed for free from the table, with no pass, no draft, and no verify.

**Specimen:**
```
uncond.tsv
offset  left_tok          commit       seen  agree
0       <|im_start|>      assistant    9000  9000
1       assistant         \n           9000  9000
*       ```python\n       def/import   9000  8991   (below 1.0: not tabled)
```
In the demo, the first two answer tokens appear before step 1 runs.

**Aimed at:** the joint opposite of verify-after and prove-before: *trusted from census*. The argmax depends only on (token, position), which is the S17 dark side pushed all the way to the output.

## Sleeping Masks

**Sketch:** Fine-tune the MDLM so that through layers 0–13 a `[MASK]` row attends only to itself. Every mask's state there is then a pure function of position and can be tabulated, and the SME only runs the bottom half on the prompt plus committed tokens.

**Specimen:**
```
train flag: --mask-dormant-layers 0-13
row 291 (prompt 91, committed 40, masks 160):
  L0..13   gemm rows 131     table rows 160   (dormant_table[14][512][1024])
  L14..27  gemm rows 291
cake: 2.9 -> 4.4 tok/s (same answers on 47/50 golden prompts)
```

**Aimed at:** S17 dark side made true by retraining rather than discovered. The weights carry the proof. S12=T × S17=T.

## Canary Layer

**Sketch:** Run only layer 0 on every row. A row whose layer-0 output matches last step's bit for bit is presumed unchanged through all 28 layers and keeps its old state. This settles correctness *before* the work, at run time, from a cheap first layer: neither #55's after nor #34's static.

**Specimen:**
```
step 17: canary L0  291 rows  0.9 ms
         rows bit-equal to step 16 at L0: 268  -> skipped L1..27
         rows changed: 23                    -> full stack
```

**Aimed at:** the missing quadrant "checked *before*, *dynamically*", and S17's "proven invariant across steps", using one layer as the witness.

## Twin Offsets

**Sketch:** Compute one mask row in full. Every other mask row in the block is that row plus a tabulated Δ[layer][p − p₀], applied as a single SME outer-product accumulate (a broadcast row times a ones column).

**Specimen:**
```asm
; za0 <- broadcast(h_p0) ; then add per-row delta table
fmopa za0.s, p0/m, p1/m, z_ones.s, z_hp0.s
ld1w  {z4.s}, p0/z, [x_delta, x_row, lsl #2]
fadd  za0h.s[w12, 0], za0h.s[w12, 0], z4.s     ; 63 rows from 1 + table
```

**Aimed at:** S17 one step beyond Mask Twins. The rows are not shared. Their *differences* are tabulated as (position-pair)-only functions.

## Silent Neuron Register

**Sketch:** A per-token register lists which of the 3072 SwiGLU neurons in layers 0–5 never fire above 1e-6 for that input token, in any context ever seen. The AMX skips those columns of W_up/W_gate/W_down for rows that hold the token.

**Specimen:**
```
silent.reg  (151936 tokens x 6 layers, bitsets, 342 MB, mmap)
tok 11 ","   L0 silent 2210/3072   L1 1904/3072  L2 811/3072
tok MASK     L0 silent 2655/3072   ...
gemm L0 mlp on cake: 0.62 ms -> 0.19 ms
```

**Aimed at:** DCE flipped from "the output is unused" to "the input is inert". The deadness is a function of the token alone (S17), and it is learned from history, not proved.

## Horizon Constant

**Sketch:** Iterate the 28-layer stack on a row made only of masks until it reaches a fixed point h\*, which depends on the weights alone. Positions whose state stays inside a tabulated ball around h\* provably cannot win low-confidence selection this step, so the 151936-row head never runs on them.

**Specimen:**
```
horizon.bin: h*[64 offsets], r_max = 0.031, conf_ceiling = 0.0042
step 3: masks 61; inside ball 48 -> head skipped (ceiling 0.0042 < current best 0.37)
head rows 61 -> 13   (cake head: 38 ms -> 8 ms)
```

**Aimed at:** a weights-only activation (S17 dark side) used as a static liveness bound, so this is DCE settled by a table and not by the compiler.

## Hull Over All Prompts

**Sketch:** Abstract interpretation runs once over the space of *all contexts*. Each (token, position, layer) gets an interval box, which is propagated through the network with interval arithmetic. Wherever the box alone pins the argmax, that cell is tabulated as context-free forever.

**Specimen:**
```
ilk hull --domain zonotope --ctx any --layers 0-27
(tok MASK, off 63, L27) box width 41.2  -> argmax undetermined
(tok ")",  off  *, L0 ) box width 0.003 -> L0 row tabulated (proved, all contexts)
tabled cells: 0.7% of (tok,pos,layer); hit rate on golden prompts 18% of L0 rows
```

**Aimed at:** the dark side of S17 established by proof over *the whole input space* rather than one program. #34's static proof is aimed at data instead of code.

## Rumor Mill

**Sketch:** Several cake processes serving different users publish each layer's (token, position)-keyed rows to a shared `mmap` bulletin. A process takes any row it finds there without checking it. Nobody verifies and nobody proves; a row is trusted because two other requests posted the same key.

**Specimen:**
```
/dev/shm-like: /tmp/rumor.arena (8 GB, MAP_SHARED)
key = hash(L, tok, pos, left_tok, right_tok)
req A posts L3[pos 120] ; req B reads it 4 ms later, skips 1 row of L3
rumor hits/step: 31 of 291 rows across 4 live requests
```

**Aimed at:** the joint opposite on the "who vouches" axis: *peers*, not a verifier or a compiler. This is S17 sharing across requests with a widened key. S1=T × S17=T.

## Weights' Own Answer

**Sketch:** At load time, the model is run on the empty context once per block offset, and the resulting weights-only logit vector is subtracted from every live head output. The residual is sparse, so the head only searches the top-k columns of the *residual's* support.

**Specimen:**
```
prior[64][151936] fp16 = 19 MB
live logits = prior[off] + E · (h - h_prior[off])
residual |Δ| > 1.5 on 2.1k of 151936 columns (indexed by a 4k-row AMX gemm, not 151936)
```

**Aimed at:** S17's "depend on (weights) alone" used as a baseline to subtract, which turns the head's dead space into everything the weights already say.

## Ledger of Absent Influence

**Sketch:** Instead of proving an *output* unused (#34), a table proves an *input* unheard. For every pair (key token, query offset distance), it records the maximum attention weight any layer ever gives it. Keys whose bound × ‖V‖ falls under fp32 half-ulp of the residual are dropped from that query's attention, and the golden tokens stay bit-exact.

**Specimen:**
```
deaf.tbl   L  tok      dist>=  max_attn   ‖V‖    contribution < ulp/2 ?
           9  MASK     40      3.1e-9     0.8    yes  -> drop
           9  "the"    40      2.2e-4     1.1    no
cake: attention keys per query 291 -> 117 (L5..27), golden 50/50 bit-exact
```

**Aimed at:** DCE run in reverse (dead *inputs*, not dead outputs), certified by a (token, distance) table, which is the S17 dark side, so the golden contract holds. S4=T × S12=T is an empty cell.

## Second Opinion from the Future

**Sketch:** The *next* request's prompt prefix is often typed while the current one runs. Its (token, position)-only layer-0/1 rows are computed in the idle SME slots, and when that request arrives they are spliced in without any check.

**Specimen:**
```
cake> typing: "Explain why the sky"  (req 52, not sent)
bg: L0 rows pos 0..9 tabled (S17: depend on (tok,pos) only at L0 qkv)
req 52 sent: L0 for those rows = memcpy; L1 starts 0.4 ms early
```

**Aimed at:** S7=T × S9=T (empty cell). Work moves before the request and overlaps another one, and it is limited to the activations S17 says are context-free.

## Fixed-Point Shrine `boundary`

**Sketch:** The house keeps one canonical "all-mask, every-offset" generation state per model, the hidden states at every layer for a row of N masks. Every request starts from a page-shared copy of the shrine, not from computing its masks, and it only ever *subtracts* the prompt's influence.

**Specimen:**
```
shrine/qwen3-0.6b-mdlm/N=512.state  (28 x 512 x 1024 fp32 = 59 MB, read-only, mmap)
req: diff = encode_delta(prompt rows) ; masks = shrine + rank-8 correction per layer
```
Marked `boundary` because the low-rank correction model is a second network trained to stand in for attention.

**Aimed at:** S17's "weights alone" state treated as the origin of every request, so a request is a delta away from it.
