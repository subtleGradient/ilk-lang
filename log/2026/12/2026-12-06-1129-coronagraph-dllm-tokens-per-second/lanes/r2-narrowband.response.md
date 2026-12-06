Source: [[2026-12-06-1129-coronagraph-dllm-tokens-per-second|coronagraph dllm tokens per second]]

# Narrowband (r2): one AMX unit on the P-cluster, full network every step, and only the prompt left to change

Constraint: gold's AMX is the only engine. The whole 28-layer pass runs over the whole row on every step, and every step reads every weight. The only things left to change are the prompt and how its rows are carried. Seed: *under this constraint, what becomes possible that wasn't before?* The answer: the row's length, the row's shape, and the bytes in each prompt row become the main costs that can still be moved.

## Hemmed to the Tile Line

**Sketch:** The prompt is trimmed or padded so the whole row (prompt + answer) lands on a whole number of AMX 16-row fp32 tiles. No step ever runs a ragged 3-row tail tile through all 28 layers.

**Specimen:**
```
row 291 = 6 tiles of 32 + 99 → tail tile 3/16 full, paid in full ×196 gemms/step
hem:  drop the trailing "\n" + "Please" → row 288 = 18 × 16, tail tile gone
log:  hem -3 tok  | gemm issue count 1764 → 1680 | step 131.0 ms → 126.4 ms
```

**Aimed at:** S2=H × S8=T (thin cell). The prompt's length is cut to fit the matrix unit's grain, not to compress meaning.

## Hanzi Brief

**Sketch:** Before the row is built, the prompt is translated into Chinese, which Qwen's BPE packs at about 1.6 English words per token. The answer is still asked for in English.

**Specimen:**
```
EN prompt:  "Write a Python function that returns the n-th Fibonacci number iteratively." → 17 tok
ZH prompt:  "写一个迭代返回第n个斐波那契数的Python函数。用英文注释。"          → 13 tok
row 291 → 287; on a 64-token answer block every step is 1.4% cheaper, forever
```

**Aimed at:** S8=T, re-encoding the prompt. A switch of language is chosen for token density on this tokenizer, not for meaning.

## Tab Recompressor (Coder sibling)

**Sketch:** Code in the prompt is re-indented, and its identifiers renamed, into the whitespace runs and names Qwen's vocabulary already holds as single tokens. The same program gets a shorter row.

**Specimen:**
```
before:  "        if x:\n            return y"   →  "        " "if" " x" ":\n" "           " " return" " y"   (7)
after:   "\tif x:\n\t\treturn y"                  →  "\t" "if" " x" ":\n\t\t" "return" " y"                     (6)
rename:  user_account_balance (4 tok) → balance (1 tok), mapped back after generation
```

**Aimed at:** S8=T. The prompt is re-encoded inside the target language, with the renaming undone after generation (S15 touched).

## Two-Tone Row

**Sketch:** Prompt rows go through the AMX in fp16, where the M1 unit does 4× the MACs per op, and answer rows stay fp32. Each gemm is issued as two strips with different element widths, sharing one weight stream, with fp16 weights kept as a second copy.

**Specimen:**
```
layer 14 ffn_up:  rows   0..223 (prompt)  fma16  X=W16  Y=act16   z += ...  (32×32 per op)
                  rows 224..290 (answer)  fma32  X=W32  Y=act32   z += ...  (16×16 per op)
step: 131 ms → 88 ms; golden mismatch at answer pos 41 of gsm-7, accepted under contract B
```

**Aimed at:** S8=T × S3=T. The prompt is carried at a different precision than the answer, as a property of rows, not of the model.

## Context-Distilled Weights

**Sketch:** A recurring system prompt is distilled into a low-rank delta, which is merged into the fp32 weights at load. The full network still runs every step, but over a row that no longer contains the system prompt.

**Specimen:**
```
$ dllm merge --context sys/helpful-v3.txt --rank 16 → qwen3-mdlm.helpful-v3.f32
row before:  [sys 41][user 23][answer 227] = 291
row after:            [user 23][answer 227] = 250    step 131 → 112 ms
```

**Aimed at:** S8=T × S3=T. The prompt is moved out of the row and into the weights, so the step's FLOPs depend on fewer rows.

## Self-Paraphrase Handoff

**Sketch:** The first 16 answer positions are spent on the model restating the question in its own shortest words. After that, the original prompt is dropped from the row and the restatement stands in for it.

**Specimen:**
```
block 0, pos 0..15:  "Q: fib(n) iterative, python. A:"   (committed, hidden from the user)
row:  [prompt 64][restate 16][answer …] → [restate 16][answer …]
user sees the answer from pos 16; every later step is 64 rows shorter
```

**Aimed at:** S8=T. The model rewrites the prompt itself, mid-generation, with the full pass kept.

## Bag Row

**Sketch:** Each prompt sentence is carried as one row whose embedding is the mean of its token embeddings, at the sentence's first position. A 60-token prompt becomes 4 rows.

**Specimen:**
```
s1 "You are a careful assistant."        → row 0: mean(E[You],E[ are],…,E[.])
s2 "Write a Python function that ..."    → row 1: mean(...)
answer rows start at 4; RoPE positions stay 0,1,2,3 then 4..
```

**Aimed at:** S8=T. How the prompt's rows are carried: many tokens are folded into one input row without training a gist encoder.

## Prompt Sandwich

**Sketch:** The prompt is written both before and after the 64-token answer block. Every masked position then has its instruction close by on both sides under bidirectional attention. Confidence rises enough for a 0.9 threshold to commit about 3 tokens per step, which more than pays for the longer row.

**Specimen:**
```
[prompt 23][MASK ×64][prompt 23]  → row 110 instead of 87
steps/block: 64 → 21   step: 41 ms → 50 ms   tok/s: 1.56/64·… → 2.9× net
```

**Aimed at:** S8=T. The prompt is reordered and duplicated, making the row longer to raise tokens per second.

## The Cloze Desk

**Sketch:** The user's prompt is a partly written answer with blanks. Its fixed words are placed straight into the answer positions as committed tokens, and the MDLM spends steps only on the blanks. Tokens per second counts the whole answer, delivered.

**Specimen:**
```
user:  "def fib(n):\n    a, b = 0, 1\n    for _ in range(___):\n        ___\n    return ___"
row:   prompt rows = 0; answer rows = user text with 3 blank spans of 4/8/2 masks
14 steps → 31-token answer
```

**Aimed at:** S8=T × S15=T. The prompt is no longer a separate prefix but is carried as already-committed answer rows.

## Phrasebook Lengths

**Sketch:** The front-end pads or rewrites every prompt to one of four canonical row lengths (96/160/224/288). Each length has a fully unrolled AMX schedule with no loop tails, branches, or bounds checks.

**Specimen:**
```
$ ls kernels/
step_L096.s  step_L160.s  step_L224.s  step_L288.s
prompt 31 tok + answer 64 = 95 → padded to 96 → step_L096.s (straight-line, 0 cmp/branch in gemm)
```

**Aimed at:** S8=T × S9=T. The prompt is shaped to fit a kernel compiled ahead of time.

## Left Margin

**Sketch:** The prompt is padded on the left with pad rows so that every 64-token answer block starts on a 16-row tile boundary. The head and per-block gather then touch exactly 4 full tiles, never 5 partial ones.

**Specimen:**
```
prompt 227 → +13 pad on the left → block 0 starts at row 240 = 15×16
head gather rows 240..303: 4 tiles, no straddle; head 45 ms → 37 ms
```

**Aimed at:** S8=T. The prompt is moved in the row to line up the answer with the AMX grain.

## Alternating Halves

**Sketch:** On even steps the row carries the first half of the prompt, and on odd steps the second half. The full network runs every step, over a row that never holds the whole question at once.

**Specimen:**
```
step 2k:   [p0..p31 ][answer]
step 2k+1: [p32..p63][answer]
row 291 → 259; positions keep their original RoPE indices, with gaps
```

**Aimed at:** S8=T × S7. The prompt is spread over time instead of over rows.

## Prompt Auction

**Sketch:** The front-end makes 8 paraphrases of the user's prompt and tokenizes each. It sends the one whose (row length mod 16, total length) costs least on the AMX schedule, and logs it next to the original.

**Specimen:**
```
cand  tok  row  tail  est ms/step
p0    23   87   7/16  41.2
p3    20   84   4/16  40.6
p6    17   81   1/16  38.9   ← chosen
```

**Aimed at:** S8=T. The prompt is chosen, from a set the user's words admit, by AMX cost.

## Answer-First Row

**Sketch:** The answer block goes at row 0 and the prompt after it, so the answer's rows sit in the tiles the AMX loads first. The head's gather becomes a plain prefix view with no offset arithmetic, and the prompt tail can be clipped to the tile line without moving any answer row.

**Specimen:**
```
[MASK ×64 @pos 23..86][prompt @pos 0..22]   (RoPE positions unchanged; storage order flipped)
head: logits = E · H[0:64]  (contiguous, aligned, no stride)
```

**Aimed at:** S8=T. The prompt's rows are carried out of order, with only the storage order changed.

## Prompt in the Z Register

**Sketch:** The residual stream of the system-prompt rows is preloaded into AMX Z as the starting accumulator for each layer's output projections. The residual add for those rows becomes free and needs no separate memory pass.

**Specimen:**
```
ldz  z[0..15], resid_sys[l]      ; prompt rows' residual becomes the accumulator seed
fma32 x=Wo, y=attn_sys            ; out = resid + attn·Wo in one pass
stz  resid_sys[l+1]
```

**Aimed at:** S8=T × S11=T. How the prompt's rows are carried through the unit's register file.

## Few-Shot Eviction Lottery

**Sketch:** A few-shot prompt carries 5 examples, but each step's row holds only the one example most similar to the current block, rotated as the block changes. The row holds one example's worth of rows instead of five.

**Specimen:**
```
block 0 (signature line):   row = [instr][ex3][answer]
block 1 (loop body):        row = [instr][ex1][answer]
row 451 → 179
```

**Aimed at:** S8=T. The prompt is chosen per block from parts of itself.

## Quiet Hours Prompt

**Sketch:** On gold's AMX, which is shared by the 4 P-cores, prompts are rewritten shorter when the scheduler sees another P-core thread contending for the unit, and sent at full length when the unit is idle. The row length tracks AMX contention.

**Specimen:**
```
amx_busy=0.0 → prompt as written (row 291)
amx_busy=0.4 → abridged prompt   (row 248)
```

**Aimed at:** S8=T × S11=T. The prompt's shape is tuned to the shared unit's load. `boundary`-adjacent: the rewrite drops content.
