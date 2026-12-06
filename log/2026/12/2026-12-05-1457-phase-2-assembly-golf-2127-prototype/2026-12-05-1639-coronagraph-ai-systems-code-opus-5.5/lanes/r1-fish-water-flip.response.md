Source: [[log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5|coronagraph: AI systems code]]

# Fish-water Flip: glimpses

This is the observer lane for Fish-water Flip. The test-bed is a Q4_K dequantize-plus-matvec decode kernel for Qwen3.5-0.8B on the M1 (NEON with dotprod, no i8mm). The machine is a MacBook Air with 16 GB running Asahi Linux. The model's shape is taken from `/var/lib/shared-models/Qwen/Qwen3.5-0.8B/original/config.json`:

- hidden 1024, intermediate 3584, 24 layers (3 Gated DeltaNet layers to each full-attention layer)
- vocab 248,320, with tied embeddings
- Q4_K stores 256 weights in a 144-byte superblock, so one 1024-wide row is 576 bytes

The substrate is every model in `/var/lib/shared-models` plus the P-cores, E-cores, AGX GPU, and Neural Engine.

Glimpses are grouped by flip: S13 alone, S5 alone, S6 alone, then S13+S5 and S5+S6.

---

## The Hymn Loop

**Sketch:** One 38-instruction NEON loop has been frozen since it was first written. Every tensor in the model gets poured into the shape that loop expects: FFN, attention, the DeltaNet projections, the LM head, and even the embedding lookup. The AI lanes optimize only the pouring and never touch the loop.

**Specimen:**
```
hymn:  ld1   {v0.16b, v1.16b}, [x1], #32   // 64 nibbles, always
       and   v2.16b, v0.16b, v31.16b        // v31 = 0x0F, always
       ushr  v3.16b, v0.16b, #4
       sdot  v16.4s, v2.16b, v8.16b
       sdot  v17.4s, v3.16b, v9.16b
       ...
       subs  x3, x3, #1
       b.ne  hymn
```
The loop's hash, `hymn-v1 9c04e1`, hangs on the lab wall. Qwen3.5-4B writes `hymnify`, which emits `blk.*.ffn_down.weight → 3584 cols → 14 verses/row, padded 0 bytes`. The loop sits on one read-only page shared by every process on the box, so it stays in L1i all day. When someone asks "who last edited hymn.S?", the answer is "nobody; we edit the data."

**Aimed at:** S13 tails (keep one generic form on purpose). The optimization target moves from the code to the layout of the data.

## Tag-Bit Superblocks (the branch predictor is the specializer)

**Sketch:** Every superblock carries a 2-bit format tag in the sign bits of `d` and `dmin`, which Q4_K never sets. A single generic kernel branches on the tag inside the hot loop. That branch costs nothing, because the tensor never changes and the M1's predictor memorizes the per-row tag sequence by the second token. Mixing quant formats per superblock becomes free.

**Specimen:**
```
sb 0000 tag=K4   sb 0001 tag=K4   sb 0002 tag=K2   sb 0003 tag=Q8
       tbnz  w9, #15, 1f        // d.sign  → escape path
       tbnz  w10, #15, 2f       // dmin.sign → 2-bit path
```
Qwen3.5-2B reads a per-superblock error budget and rewrites the tags. It never emits a new kernel. In `perf stat`, `branch-misses` reads 0.00% from token 2 onward.

**Aimed at:** S13 tails. The code stays general, and the hardware's own run-time learning does the specializing.

## Format Descriptors, Not Kernels

**Sketch:** A quant format is a 32-byte descriptor stored in the GGUF header, giving bit offsets, widths, and how the scales are packed. One generic kernel loads the descriptor into four TBL index registers and decodes any format through shuffles. A new quant format ships as a descriptor, and nobody ever writes a kernel for it.

**Specimen:**
```
fmt Q4_K  sb=256 sub=32 q=4@lohi-split sc=6@packed12 mn=6@packed12 d=f16@0 dmin=f16@2
→ v24..v27 = tbl indices (64 B), loaded once per tensor
       tbl   v2.16b, {v0.16b}, v24.16b    // same instruction for Q4_K, Q5_K, IQ4, ternary
```
A lane on Qwen3.5-9B proposes `fmt Q3_Kx` for the DeltaNet `in_proj` only. The runtime picks it up on the next launch, and no code changes.

**Aimed at:** S13 tails. The format is data that a generic kernel interprets, rather than a fact baked into the code.

## The Shape-Blind Lint

**Sketch:** The decode binary may not contain any tensor dimension as a constant. Shapes arrive in registers, so a single `libdecode.so` serves every model in the zoo, from Qwen3.5-0.8B to 9B. The AI's speedups have to work without knowing 1024 or 3584.

**Specimen:**
```
$ blindcheck libdecode.so
FAIL  immediate #3584 at 0x1f40 (matches intermediate_size of Qwen3.5-0.8B)
FAIL  immediate #248320 at 0x2a18 (matches vocab_size)
hint: move to x5 (cols) / x6 (rows); unroll by runtime tail only
$ blindcheck libdecode.so
PASS  0 shape constants · 1 binary · 9 models · 1 cert
```

**Aimed at:** S13 tails. Specializing to the shape is forbidden, and "general" is a property the linter enforces.

## Specialization Sunset

**Sketch:** Every specialized kernel ships with an expiry date, and the generic path is the default. When a specialized kernel expires, a local lane has to earn it back by beating the generic kernel on today's model and today's machine. If it can't, the kernel is deleted.

**Specimen:**
```
kernels/q4k_matvec_k1024_r4.S      expires 2027-03-01   margin vs generic  7.9%  (needs ≥3%)  KEEP
kernels/q4k_lmhead_v248320.S       expired 2026-12-01   margin vs generic  1.6%               RETIRED
sunset: 1 kernel retired, 214 lines deleted, generic now serves lm_head
```

**Aimed at:** S13 tails. Generality is the default state, and specialization is rented, not owned.

---

## Bit-Plane Squint

**Sketch:** Each Q4 weight is stored as two 2-bit planes in separate memory regions. A live entropy gauge on the previous token decides, layer by layer, whether to read the low plane at all. Confident tokens read half the bytes and decode about twice as fast, and the decision is made 24 times per token.

**Specimen:**
```
tok 117 "the"        H=0.21  ffn planes: hi only L0–L19, hi+lo L20–23   2.31 ms
tok 118 "Firestorm"  H=3.90  ffn planes: hi+lo all                       4.02 ms
       ld1   {v0.16b}, [x1], #16      // hi plane: 64 weights
       cbz   x12, 1f                  // squint bit for this layer, set by gauge
       ld1   {v1.16b}, [x2], #16      // lo plane
```

**Aimed at:** S5 tails (the optimizer ships and adapts to the live workload). Here the workload is the model's own confidence, token by token.

## Session-Grown Kernel

**Sketch:** Each chat owns its own kernel lineage. While the human is typing, the model being served (Qwen3.5-0.8B-MTP) runs on the E-cores and proposes mutations to its own matvec. Every token the P-cores decode is a trial of one variant. The surviving kernel is saved inside the chat file, so reopening a conversation resumes its kernel along with its text.

**Specimen:**
```
chat-2026-12-05-1702.jsonl, last line:
{"role":"kernel","lineage":"7f3a..","gen":412,"tok_s":118.4,"parent":"e09c..",
 "mutation":"swap sdot order v16/v17; prfm 384→448","trials":96}
```
A different conversation on the same laptop runs a different binary.

**Aimed at:** S5 tails. The kernel lives with the conversation rather than with the binary or the machine.

## Tide Layout

**Sketch:** A background E-core keeps repacking the tied 248,320 × 1024 LM head so that this conversation's likely next-token rows sit together in a hot zone. The LM-head kernel scans the hot zone first and compares its best logit against a Cauchy–Schwarz bound on the cold rows. It reads the cold 137 MB only when that bound could still beat the hot winner, so greedy top-1 stays exact.

**Specimen:**
```
tide: hot=12,288 rows (6.75 MiB)  cold=236,032 rows  re-tide every 32 tok
tok 88:  hot max 17.3  > cold bound 15.9  → skip cold   0.41 ms
tok 89:  hot max 11.2  < cold bound 15.9  → full sweep  2.70 ms   (+3,104 rows tided in)
```

**Aimed at:** S5 tails. The physical layout of the weights in RAM drifts with the live conversation.

---

## Kernel Quartet

**Sketch:** A schedule is written as a four-stave score, one stave for each Firestorm SIMD pipe: each beat is a cycle, and each rest is a stall. Kokoro-82M plays it back as four tones, so stalls are audible as silence. A human corrects it by speaking, and Moonshine-Tiny transcribes the correction into the score. `quartet2s` compiles the MusicXML to `.S`.

**Specimen:**
```
V0 | sdot  sdot  sdot  sdot  |
V1 | and   ushr  and   ushr  |
V2 | ld1   —     ld1   —     |
V3 | fmla  rest  rest  fmla  |     ← two beats of silence on V3
human: "move the next scale fmla onto voice three, beat two"
$ quartet2s q4k.musicxml > q4k.S && ./bench   # 1.21 → 1.14 µs/row
```

**Aimed at:** S6 tails (the program is a chart, graph, or diagram). Here the program is a musical score you hear and correct out loud.

## Canvas Is the Schedule

**Sketch:** The kernel's only source is a JSON Canvas file. A card's x position is its cycle and its y position is its pipe. Edges are dependencies, and each edge's label is the register it carries. Edge crossings stand for spill pressure. Dragging a card in Obsidian reschedules the kernel, and local lanes edit the JSON directly.

**Specimen:**
```json
{"id":"sdot-3","type":"text","text":"sdot v17.4s, v3.16b, v9.16b",
 "x":360,"y":0,"width":120,"height":80,"color":"4"}
{"id":"e7","fromNode":"ushr-2","toNode":"sdot-3","label":"v3"}
```
`x/120 = cycle 3, y/80 = pipe 0`. Running `canvas2s q4k.canvas` emits 41 instructions and reports 2 edge crossings, which means 0 spills. No tool goes the other way, from `.S` back to canvas.

**Aimed at:** S6 tails. The program is a spatial graph, and moving a card on the board is what reschedules it.

## The Kernel Layer

**Sketch:** The matvec kernel is stored inside the GGUF as a weights tensor: soft logits over which operation fills each schedule slot. It is trained by gradient against a timing surrogate, which is ettin-encoder-17m fine-tuned on M1 bench traces. At load time it is hardened by argmax into real instructions. Fine-tuning the model and fine-tuning its kernel use the same `train` command.

**Specimen:**
```
$ gguf-dump qwen3.5-0.8b-q4k.gguf | grep kernel
kernel.q4k_matvec.slot_logits   [64 slots × 23 ops]  f16
kernel.q4k_matvec.reg_logits    [64 slots × 32 vregs] f16
load: harden argmax → 64 insns, hazard check ok → mmap PROT_EXEC
```

**Aimed at:** S6 tails. The program is literally weights: a learnable tensor that hardens into executable code at load time.

## Whiteboard Repo

**Sketch:** The source of truth is a photo of the whiteboard where the register flow was drawn. In CI, PaddleOCR-VL-1.6 reads the boxes and arrows, Qwen3.5-9B compiles the diagram to AArch64, and the benchmark runs. Reviewing a change means comparing two photos.

**Specimen:**
```
$ git log --stat -1
    redraw: split nibble unpack into two lanes
 whiteboard/2026-12-05-1702.jpg | Bin 0 -> 2.1 MB
$ make
ocr: 17 boxes, 22 arrows, 3 smudges ignored → q4k.S (41 insns) → 1.14 µs/row ✓
```

**Aimed at:** S6 tails. The program is a hand-drawn diagram, and the camera is part of the toolchain.

## DRAM Zoning Map

**Sketch:** The decode code is generic, and the real program is a zoning map that says which cache or memory district each tensor lives in and streams through: P-cluster L2, E-cluster L2, the SLC, or which DRAM page color. Lanes re-zone the map, and nobody edits code.

**Specimen:**
```
+-------- P-L2 12M --------+---- E-L2 4M ----+------- SLC 8M -------+
| full-attn KV L3,7,11..   | DeltaNet state  | lm_head tide 6.75M   |
| rmsnorm γ (all)          | ×18 layers      |                      |
+--------------------------+-----------------+----------------------+
| DRAM: ffn_{gate,up,down} streamed, 2 lanes interleaved, color 01 |
+-------------------------------------------------------------------+
rezone #31: moved DeltaNet state P→E-L2, tok/s 112 → 121
```

**Aimed at:** S6 tails, with an S13 tint. The program is a map, and the code stays generic.

---

## Superblock Market

**Sketch:** Inside each superblock the Q4×Q8 sums are integer arithmetic, so they come out exact no matter which device computes them. Each token, the P-cores, E-cores, AGX GPU, and Neural Engine bid for superblocks at their live latency. A single P-core then combines the float scales in one fixed canonical order. Work moves freely between devices, and the output hash never changes.

**Specimen:**
```
tok 203  lm_head 970,000 sb:  P 61% @0.9 µs/sb · E 14% · AGX 25% · ANE 0% (asleep)
tok 204  lm_head 970,000 sb:  P 48% · E 9% · AGX 43%            (lid warm, P throttled)
token hash a91e…  ==  solo-P reference a91e…
```

**Aimed at:** S13+S5. There is one generic unit of work (the exact int32 superblock partial), and live allocation decides who computes each one.

## The Knob Vector

**Sketch:** A single generic kernel reads a 16-byte knob vector per tensor: accumulator count, rows per sweep, prefetch distance, an unroll factor applied through a computed branch, and the P/E/GPU split. The knob vector is the whole program. Between tokens, the served model writes new knob vectors, and people trade the good ones as short strings.

**Specimen:**
```
ffn_down   k4.r8.p384.u2.e0.g0
lm_head    k8.r16.p512.u4.e2.g1
$ decode --knobs @friend-air-m1.knobs     # pasted from a chat, 16 B per tensor
tok/s 109 → 117 (knobs drifted 3× this session; last change: lm_head p512→p640)
```

**Aimed at:** S13+S5. The code is general on purpose, and the only thing that adapts at run time is a 16-byte vector.

## Rosetta Bytes

**Sketch:** A single 2,048-byte buffer is both a valid AArch64 function and a valid AGX G13 compute shader. The runtime hands the same pointer to whichever processor is idle this token. Lanes are scored on byte overlap and on speed on each side.

**Specimen:**
```
$ objdump -b binary -m aarch64 -D q4k.poly | head -2
   0:  4c40a020   ld1 {v0.16b, v1.16b}, [x1]
$ agx-disasm q4k.poly | head -2
   0:  device_load  r0_r1, u0, 0   ; same four bytes
overlap 1,872 / 2,048 B   tok 77 → CPU   tok 78 → GPU   tok 79 → CPU
```

**Aimed at:** S13+S5. One form serves every device, and the choice of device is made per token at run time.

---

## Shared-Memory Score

**Sketch:** The running decode process exposes its schedule as a mutable grid in `/dev/shm/q4k.grid`, and that grid is the only copy of the source. Anything may write to a cell: a human clicking a cell in the Omarchy bar widget, the thermal daemon, or a Qwen3.5-2B lane. Between tokens, the loop restitches itself from the grid.

**Specimen:**
```
$ grid show
      p0      p1      p2      p3
c0   ld1     and     sdot    ·
c1   ·       ushr    sdot    fmla   ← cell lit amber: 18% of stalls
$ grid set c1,p0 'prfm pldl1keep, [x1, #384]'
restitched at tok 412 · 1.21 → 1.17 µs/row
```

**Aimed at:** S5+S6. The program is a live grid, and it is edited while the kernel runs.

## Conversation Fingerprint Bitmap

**Sketch:** An E-core watches the live SwiGLU outputs and keeps a 1-bit mask over 3584 intermediate channels × 24 layers. That mask is a PNG, and it is part of the program. `ffn_down` is stored in column superblocks, so the kernel skips every column the mask darkens. A chat about cooking and a chat about Rust produce visibly different images.

**Specimen:**
```
$ viu ~/.cache/decode/mask-live.png      # 3584×24, white = read, black = skip
skip 61% of ffn_down superblocks · rel err 2.1e-3 · tok/s 118 → 141
mask redrawn at tok 256; diff vs tok 128: 4.1% of pixels flipped
```

**Aimed at:** S5+S6. The program is an image, and that image changes during the run.

## The Living Plant

**Sketch:** The kernel is a dataflow graph that grows while it runs. A node that stalls buds into an extra unrolled lane, and two idle nodes merge back into one. A terminal pane draws the graph as a plant. The graph file is the source, and when you resume a session it keeps growing from where it stopped.

**Specimen:**
```
        sdot·sdot                 ← budded tok 40 (stall 18%)
       /         \
  ld1 ── and ── sdot ── fadd
       \ ushr ── sdot ─/
            \ (merged tok 91: idle)
plant.log: tok 40 bud sdot.2  ·  tok 91 merge ushr.1+ushr.2  ·  tok/s 104 → 119
```

**Aimed at:** S5+S6. The program is a graph that changes its own shape while the workload runs.
