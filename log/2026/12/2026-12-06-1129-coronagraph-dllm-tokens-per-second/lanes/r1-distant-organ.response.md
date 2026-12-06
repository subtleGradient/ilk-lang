Source: [[2026-12-06-1129-coronagraph-dllm-tokens-per-second|coronagraph dllm tokens per second]]

# r1 · Distant Organ: glimpses

Test-bed for every specimen: gold's M1 Neural Engine (fp16; ~45 µs per submit; static-shape conv/matmul programs compiled to `.hwx` with their weights baked in; reached through `ane.ko`/`libane`).

## Brief Book

**Sketch:** As a court reporter's personal "briefs" do, the vocabulary head gets about 4096 extra rows. Each row is a whole multi-token phrase that the model itself writes often, so a single committed position can put down up to eight answer tokens.

**Specimen:**
```
brief.ilk  (built overnight from 40k greedy answers on gold)
TPHR-FPL   -> " for each element in"        rows 151936+0017   5 toks
STKPWHR    -> "\n    return self."           rows 151936+0302   4 toks
ANE head program head_v+briefs.hwx: 1x1 conv 1024 -> 156032, fp16
step 31: argmax = brief 0302, margin 4.1 -> commit 4 tokens, pos 217..220
```

**Aimed at:** S5 dark side (re-tokenized output space, with a per-host phrase alphabet); S9 dark side (the brief book is mined and compiled before any request arrives).

## Chord Head

**Sketch:** A steno keyboard has 23 keys and writes every English word as one chord. Here each Qwen token gets a fixed 24-bit chord code. The ANE scores 24 sigmoid keys per masked position instead of 151936 logits, and a precomputed chord-to-token table turns the pressed keys back into a word.

**Specimen:**
```
chord_head.hwx   conv 1x1  1024 -> 24   (fp16, 49 KB of weights, one submit)
pos 240 keys: S T K P . . R A O . . E U . F R P B . L G T S D
chord 0x5E3A11 -> chordtab[0x5E3A11] = " parse"   (unique)
chord 0x0000C4 -> collision {" the", " thé"} -> CPU rescues with 2 rows
```

**Aimed at:** S5 dark side (approximate, factored output space; the full head becomes a lookup); S9 dark side (the chord assignment and its inverse table are built offline).

## Untranslate Lane

**Sketch:** A CART writer's dictionary leaves some words as "untranslates" for the scopist to fix later. The ANE head holds only the 32768 most-written tokens plus one learned UNTRANS row. Positions that land on UNTRANS go into a CPU scopist queue, which scores them against the full vocabulary between ANE submits.

**Specimen:**
```
ANE  head32k+U.hwx   pos 199 -> UNTRANS (score 7.2)  -> scopist.q
ANE  head32k+U.hwx   pos 201 -> " config"            -> commit
CPU  scopist         pos 199 -> full 151936 fp32 -> " Kubernetes"  -> commit
untrans rate on the golden prompts: 1.8% of positions
```

**Aimed at:** S5 dark side (a reduced output space with an explicit escape hatch, rather than a bounded argmax).

## Conflict Class

**Sketch:** A steno chord can be a "conflict" that writes their/there/they're, and the writer resolves it later from context. Each step commits only a cluster token, one of 4096 embedding clusters. The specific member of each cluster is chosen once per block, in one batched pass, after all its neighbours are known.

**Specimen:**
```
step 12  pos 230 := CLASS#0811  {" their"," there"," they're"," thee"}
         (input embedding at pos 230 = cluster centroid until resolved)
...
block end: one ANE submit, 64 positions x <=16 member rows each
pos 230 -> " there"
```

**Aimed at:** S5 dark side (a two-level output space: a coarse token now, the exact token later); it also touches S6 (committed is not final).

## Cheater Squares

**Sketch:** A crossword constructor adds black "cheater squares" that change no word count but make the fill easier. Some positions are forced by their crossings, such as the `)` after a balanced `(`, the `"` that closes a string, or the indent after `:\n`. An offline grammar automaton fills those positions with no ANE head call, and they count as committed tokens for free.

**Specimen:**
```
row:   def area(self, r[M][M]: [M][M] [M][M]
                        ^ forced ')'      by paren automaton
                             ^ forced '\n    ' after ':' (python mode)
forced-fill this step: 2 positions, head calls: 0, commits: 1 + 2
```

**Aimed at:** S5 dark side (the output space is collapsed to one word by a precomputed rule); S9 dark side (the automata are compiled per language before the request).

## Theme Wordlists

**Sketch:** Constructors keep one scored wordlist per puzzle theme. Gold's ANE holds 40 compiled head programs, one per answer theme (Python, shell, JSON, recipe prose, maths), each with an 8k-row shortlist baked into the `.hwx`. The first step picks the theme, and every later step submits only that small program.

**Specimen:**
```
/var/lib/ane/heads/
  theme-python-8k.hwx   theme-json-4k.hwx   theme-prose-en-12k.hwx ...
step 0: full head once -> theme vote: python 0.91
steps 1..63: theme-python-8k.hwx  (ANE 0.21 ms/submit vs 3.9 ms full head)
miss (top < floor) -> full head that step only
```

**Aimed at:** S9 dark side (shortlists compiled into the device program at build time); S5 dark side (a reduced output space chosen per request).

## Rebus Squares

**Sketch:** A crossword rebus square holds several letters in one cell. When the prompt arrives, every identifier and multi-token span in it becomes a temporary head row. One masked position can then copy `parse_config_file` (five BPE tokens) in a single commit.

**Specimen:**
```
prompt spans -> 212 rebus rows; row vector = final hidden state of span start
ANE head program: 151936 static rows + 212 rows uploaded as a second weight input
step 9: argmax = REBUS#37 "parse_config_file(" -> commit 6 tokens
```

**Aimed at:** S5 dark side (an output space re-tokenized per prompt).

## Plain Hunt Peal

**Sketch:** Ringers ring a fixed, pre-composed method, so nobody decides the order during ringing. Each block's unmasking order is fixed ahead of time as a "method", for example two positions per change in plain-hunt order. That fixes every step's attention mask and gather index too, so all 32 step programs are compiled with their masks and head-row windows as constants and run back to back.

**Specimen:**
```
method "Plain Hunt on 64, pairs":  12 34 56 ... | 21 43 65 ... | ...
compiled: peal-blk64-step00.hwx ... peal-blk64-step31.hwx   (static masks)
host loop: for s in 0..31: ane_submit(peal[s], x)   # no mask upload, no argsort
32 steps x 2 tokens = 64 tokens per block
```

**Aimed at:** S9 dark side (the schedule and its per-step programs are built before the request); this changes the sampling contract (the order is fixed, not chosen by confidence).

## Ringing Up

**Sketch:** Before service, ringers "ring up" the bells, which means swinging them to the balance point so the first stroke is instant. Every answer position starts as `[MASK]` plus a known RoPE angle, so its layer-0 norm, Q, K and V are the same for every prompt. Gold computes them once per position and stores them on the device. The first step of every block skips layer 0 for all answer positions.

**Specimen:**
```
ringup.bin  : for pos 0..2047: q0,k0,v0 of [MASK]@pos   fp16, 25 MB
step 0, layer 0: prompt rows computed; answer rows memcpy from ringup.bin
saved per block-start step: 1/28 of the answer-row encoder work
```

**Aimed at:** S9 dark side (prompt-independent activations moved to install time); S2 dark side.

## Place Notation

**Sketch:** Change ringers write a whole method in compact place notation, recording only where bells stay put. The head gains 512 pointer rows that mean "start copying the prompt at offset k". Once a pointer is committed, the positions after it "hunt" along the prompt and commit without head calls until the model disagrees.

**Specimen:**
```
step 4  pos 205 := PLACE@k=88   (prompt[88..] = "    for line in f:\n")
hunt:   pos 206..211 committed from prompt[89..94]; ANE checks only that
        the encoder's argmax at 212 != prompt[95] -> hunt stops
commits this step: 7
```

**Aimed at:** S5 dark side (the output space becomes copy operations over the prompt, not only vocabulary words).

## Filed Flight Plan

**Sketch:** In air traffic control, each masked position is a flight strip that carries the route filed when it first entered the bay: its top 16 candidates from the first full head. Later steps score only the filed rows. A strip gets "re-filed" with a full head pass only when its hidden state drifts past a stored cosine limit.

**Specimen:**
```
| POS 217 | filed s0: " return" " yield" " raise" ... (16) | drift lim 0.97 |
| POS 218 | filed s0: " self" " None" " x" ...         | drift lim 0.95 |
ANE: gathered 64x16 rows packed as one 1024->1024 weight input, one submit
step 20: POS 218 cos 0.93 < 0.95 -> re-file (full head, this strip only)
```

**Aimed at:** S5 dark side (each position gets its own output space, reused across steps).

## Slot Allocation

**Sketch:** As a flow-management unit assigns departure slots hours ahead, the scheduler writes the whole generation's ANE submit timetable before the request: 256 steps × N programs, with descriptor chains already in ANE queue memory. At run time the host only patches token IDs into the input buffers, and the ANE never waits on a host round trip.

**Specimen:**
```
slots.tbl  (written at server start)
t+0.000 ms  submit enc[0]  in=row_buf@0x1000  out=h@0x8000
t+0.045 ms  submit head[0] in=h@0x8000         out=logit@0xC000 -> doorbell only
...
per-step host work: write 1 int32 into row_buf, ring doorbell
```

**Aimed at:** S9 dark side (scheduling and descriptor building done before the request); S11 dark side.

## Tax Table

**Sketch:** As the IRS prints "if line 15 is at least X but less than Y, your tax is Z", the final hidden state is hashed to 64 bits by a sign-projection conv on the ANE. A table built offline from millions of gold passes maps each hash directly to its token, and a miss falls back to the head.

**Specimen:**
```
ANE taxhash.hwx: conv 1024 -> 64, sign()  -> 0x9F21_03AA_7C10_E5D2
taxtable.lmdb[0x9F2103AA7C10E5D2] = " import"   (seen 4,812 times, 100% agree)
hit rate on golden set: 71%   misses -> head
```

**Aimed at:** S5 dark side (logits replaced by a lookup memorized ahead of time); S9 dark side.

## Loss Carryforward

**Sketch:** Unused losses carry forward to next year's return. In a multi-turn chat, the previous answer's final-step hidden states (all 28 layers, for every answer position) are filed with the conversation. The next turn takes them as an approximate prefix and starts its first step with that whole span already paid.

**Specimen:**
```
turn 2 prompt = turn1 prompt + turn1 answer + new question
carryforward.bin (turn 1, step 255 states)  -> layers 0..27 for 291 rows reused
only the 41 new-question rows + 64 masked rows computed on step 0
```

**Aimed at:** S9 dark side (work done in the previous request is used by the next one); S8 dark side.

## Pre-printed Forms

**Sketch:** A form arrives with its boilerplate already printed. For each row-length bucket, gold has stored the answer region's activations at every layer from a run with an empty prompt. A real request starts its masked rows from those states and runs only the upper 14 layers fresh for the masks.

**Specimen:**
```
forms/len320.f16   : masked-row activations, layers 0..13, empty prompt
request (prompt 227 toks): prompt rows full 28 layers; masked rows layer 14..27
token agreement vs golden on 20 prompts: 96.4%
```

**Aimed at:** S9 dark side (a generic "blank form" precomputed); S2 dark side (approximate partial-depth for masks).

## Catchwords

**Sketch:** Early printers put the first word of the next page at the foot of each page so the binder could check order without reading. The ANE runs everything in fp16 and reports top-1, top-2 and the margin for each committed position. The CPU redoes a position in fp32 only when its margin is below a precomputed per-layer error bound, which keeps the golden tokens bit-exact.

**Specimen:**
```
pos 233  top1 " value" top2 " val"  margin 0.08 < bound 0.31 -> CPU fp32 replay
pos 234  top1 " ="     top2 " :"    margin 6.40 > bound 0.31 -> accept
fp32 replays per 256-token answer: 3
```

**Aimed at:** S4 dark side reached through fp16 hardware (golden tokens kept); S9 dark side (the error bounds are calibrated offline per layer).

## Endpapers

**Sketch:** A binder sews the same blank endpapers into every book. The chat template's fixed bracket tokens (`<|im_start|>system`, the default system prompt, `<|im_start|>assistant\n`) are frozen at activations from a typical prompt. They are computed at install time and never recomputed, even though in principle they should change with the prompt between them.

**Specimen:**
```
endpapers.f16: 31 template rows x 28 layers (K,V only), fp16, 1.7 MB
each step: ANE encodes user rows + answer rows; endpaper K,V spliced as constants
row cost per step: 291 -> 260 rows
```

**Aimed at:** S9 dark side (template activations precomputed and baked into the ANE program); S8 dark side.

## Bell Fire

**Sketch:** For a "fire", every bell strikes at once, by design. This is a ringing-style pass with no encoder: on the final step of a block, the ANE head runs once on stale hidden states over all remaining masks, and everything left is committed in one stroke. It is used only when the composition says so.

**Specimen:**
```
composition "Fire at 48": steps 0..47 commit one token each (low-confidence remask)
step 48: no encoder submit; head over 16 remaining masks from step-47 states; commit 16
block: 49 encoder-free-tail steps -> 64 tokens
```

**Aimed at:** S5 dark side (reused output from stale states); S9 dark side (the fire point is fixed in a precompiled composition).
