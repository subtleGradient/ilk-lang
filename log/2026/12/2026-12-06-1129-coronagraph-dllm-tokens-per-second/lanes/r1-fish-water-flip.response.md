Source: [[2026-12-06-1129-coronagraph-dllm-tokens-per-second|coronagraph dllm tokens per second]]

# Fish-water Flip: S7 (step clock) and S14 (answer length), each alone and then together

Seed, S7: "Everything known is a step that waits for the previous step. What is ordinary in a world where steps overlap, run at the same time, or start when an event fires?"
Seed, S14: "Everything known is a length fixed up front in 64-token blocks. What is ordinary in a world where the length is decided during generation?"

Test-bed for every specimen: gold's CPU (AMX shared by the 4 P-cores, NEON on 4 P-cores and 4 E-cores, 68 GB/s).

---

## Staircase Clock

**Sketch:** Step k+1 enters layer 1 as soon as step k leaves layer 1. A new commit reaches layer *l* only *l* ticks after it happens, so 28 steps are in flight at once on a diagonal through the layer stack.

**Specimen:** Timeline on gold. Each column is one layer-time tick and each cell names the step occupying that layer.
```
tick   L1  L2  L3 ... L28   head
 t30   s30 s29 s28 ... s3   s3 -> commit pos 17 'the'
 t31   s31 s30 s29 ... s4   s4 -> commit pos 9  ','
```
The head fires once per tick instead of once per 28 ticks. The token committed at t30 is visible to L1 at t31 and to L28 at t58. Nobody calls this stale. They call it "depth latency."

**Aimed at:** S7 alone. Steps overlapped in depth, with no barrier between steps.

## Two-Block Relay

**Sketch:** Block b+1 begins denoising while block b is still on step 40 of 64. Each block runs its own step counter, and every encoder pass carries both blocks' rows as one batch of two, so a single read of the weights serves both.

**Specimen:** `dllm gen --relay 2 --handoff 40`. The log prints:
```
pass 1043  rowA=block3 step41  rowB=block4 step1   weights read: 1x
pass 1044  rowA=block3 step42  rowB=block4 step2   commits: 2
```
Block 4's row sees block 3 as it stood when the pass was issued. Ninety percent of block 3 is already final by then.

**Aimed at:** S7 alone. Concurrent steps across blocks, each block on its own clock.

## Hogwild Sampler

**Sketch:** The P cluster (AMX) and the E cluster (NEON) each run a full denoising step against the same shared row, without locks. Each side commits its argmax with a compare-and-swap on the token slot, and a step that loses the race simply discards its commit.

**Specimen:**
```c
if (__atomic_compare_exchange_n(&row[pos], &MASK, tok, 0, ACQ_REL, ACQUIRE))
    committed++;           /* won the slot */
else
    lost_races++;          /* the other cluster got there; move on */
```
A typical run ends `committed 256  lost_races 3  wall 81 s`.

**Aimed at:** S7 alone. Concurrent steps that read a row that may already be stale.

## Free-Running Encoder

**Sketch:** No step loop exists. The P-cores re-encode the row over and over, like a display refresh, and an E-core sampler thread commits whenever any position's margin crosses a line, using whichever hidden state was published last.

**Specimen:** It works like a game loop decoupled from its render loop:
```
encoder: 3.1 passes/s, publishes h[] by pointer swap
sampler: polls h[] every 2 ms; margin(pos 22)=0.97 -> commit; margin(pos 5)=0.91 -> commit
```
`top` shows `dllm-enc 400%` and `dllm-samp 12%`. Commits arrive in bursts whenever a refresh lands.

**Aimed at:** S7 alone. The step is event-driven: margins trigger commits, not a clock.

## Branch Predictor for Commits

**Sketch:** Under low-confidence remasking, step k+1's commit is usually step k's runner-up position and token. A two-bit saturating predictor per position launches step k+2 on the predicted row before step k+1 finishes. On a misprediction, it flushes the pipeline like a CPU does.

**Specimen:** The `perf`-style counters at the end of a generation read:
```
commit-predictions   255
  correct            231  (90.6%)
  flushes             24  (avg 0.6 pass lost)
```
The predictor table is 64 entries of 2 bits, small enough to sit in one cache line.

**Aimed at:** S7 alone. The next step starts before the current one ends. This is pushed past draft/verify: the hardware branch-predictor discipline, with no draft model.

## Mid-Pass Commit

**Sketch:** At layer 20, a probe head over the current block guesses the commit. Step k+1 starts layers 1–20 on the AMX right away, while the E-cores finish layers 21–28 and the full head for step k to confirm the guess.

**Specimen:** Floor plan of gold:
```
P-cluster/AMX : [k+1 L1..L20][k+2 L1..L20][k+3 ...
E-cluster     :              [k L21..L28 + head ✓][k+1 L21..L28 + head ✓]
```
A ✗ from the E-cluster rewinds a single 20-layer prefix.

**Aimed at:** S7 alone. Overlap that splits the depth of one step across the two clusters.

---

## Last Word First

**Sketch:** Step 1 commits nothing but the answer's end. It finds the argmax over positions of P(`<|im_end|>`), puts EOS there, and from step 2 on the row stops at that position.

**Specimen:**
```
step 1: P(eos) peaks at pos 143 (0.88) -> row length 291 -> 175
step 2..: 143 steps on a 175-token row
```
The user sees `length: 143 (chosen at step 1)` in the footer.

**Aimed at:** S14 alone. The length is decided once, at the first step, by the model.

## Accordion Row

**Sketch:** The answer row grows and shrinks every step. A run of masks with strong EOS mass is cut off, and new masks are inserted mid-answer wherever a slot's top-1 and top-2 tokens disagree about how many words belong there.

**Specimen:**
```
step 40: row 291 -> 247 (cut 44 tail masks, P(eos)>0.95)
step 41: insert 3 masks after pos 61 ("the ___ of" splitting three ways)
step 42: row 250
```
`--block` has been removed from the CLI. In its place is `--breath`.

**Aimed at:** S14 alone. Length is decided continually, in both directions, inside the answer rather than at its edge.

## Hedging Closes the Block

**Sketch:** A block has no fixed 64 positions. It closes when the model starts hedging: once the best remaining margin in the open block drops below a floor, the block's unfilled tail becomes the start of the next block, and that block runs on a shorter row.

**Specimen:**
```
block 1 closed at 37 tokens (margin floor 0.4 hit)
block 2 closed at 52
block 3 closed at 11 + EOS
```
Readers know the rhythm: short blocks come at hard reasoning and long blocks at boilerplate.

**Aimed at:** S14 alone. The model sets block length, and so total length, as it goes.

## Wall-Clock Thermostat

**Sketch:** The answer gets a time budget, not a token budget. When the budget expires, one last pass commits every remaining mask by argmax, so the answer ends at the deadline at whatever length it has reached.

**Specimen:** `dllm gen --until 20s`:
```
19.6 s: 44 committed one-per-step
20.0 s: final sweep commits 92 masks, EOS at 136
reported: 136 tok / 20.4 s = 6.7 tok/s
```

**Aimed at:** S14 alone. Termination is decided by time during generation. This also crosses into S4, because the sweep's tokens differ from the golden ones.

---

## Tunnel From Both Ends

**Sketch:** Because the model is bidirectional, the E-cores denoise backward from a guessed EOS while the P-cores denoise forward from the prompt. The answer's length is wherever the two fronts meet.

**Specimen:** Diggers' log:
```
t=12 s  forward front pos 48   backward front pos 150 (eos guessed 158)
t=31 s  fronts meet at pos 97 -> length 158, committed 158 in 31 s
```
Both fronts share one row in memory. Each cluster reads the other's commits at every pass.

**Aimed at:** S7+S14. Two concurrent fronts, with the length decided when they meet.

## Length Tournament

**Sketch:** Lengths 96, 160 and 256 run as three rows in one batched pass, so the weights are read once. The first row to reach EOS with its whole tail settled wins, and the others are killed mid-step.

**Specimen:**
```
pass 88: row96 eos@91 settled ✓  -> winner; row160, row256 freed
remaining passes run 1 row of 96 (+prompt)
```
Losing rows leave their commits in a small "might have said" file that nobody reads.

**Aimed at:** S7+S14. Concurrent generations, with termination by race.

## EOS Watchman

**Sketch:** An E-core thread computes a single dot product per position (the hidden state times the EOS embedding row, 1024 MACs) at every layer-28 output. When EOS becomes certain at position p, it rings the P-cores in the middle of the pass, and they stop attending to anything past p for the rest of the current pass.

**Specimen:**
```
[watchman] pass 61 layer 28: pos 118 eos logit margin 14.2 -> RING
[enc]      truncating keys/values >118 mid-pass; next pass row 172
```
The bell is a futex. Its cost is about 0.3 ms per pass.

**Aimed at:** S7+S14. An event-driven interrupt makes the length decision while a pass is running.

## Backpressure Spigot

**Sketch:** Committed tokens stream out as soon as each block's prefix is settled, and the next block starts concurrently. Generation ends when the reader's pipe stops draining, so the consumer decides the length.

**Specimen:**
```sh
dllm gen --stream "explain rope" | head -c 600
```
When `head` closes the pipe, the in-flight steps on all eight cores are reaped and the answer is 141 tokens long. Nothing past what was read was ever computed twice.

**Aimed at:** S7+S14. Overlapped blocks, with termination set by downstream demand. It crosses into S15.

## Tail Hibernation, Concurrent

**Sketch:** The P-cores step the current block once per tick. Meanwhile the E-cores pass over the all-mask tail every 8th tick on their own clock, and from that tail's EOS mass they decide how many blocks are left. When the E-cores say "zero," the P-cores stop after the current block.

**Specimen:**
```
P: block2 step 1..64 (1 tick each)
E: tail sweeps at ticks 8,16,24...  verdict@24: blocks_left=0
-> generation ends after block2; total 128 + 3 = 131 tokens
```

**Aimed at:** S7+S14. A second clock running concurrently is the oracle that decides termination.

## Sibling Swarm on the E-Cores

**Sketch:** `boundary`-adjacent: the model is changed. The 0.6B MDLM runs on the P-cores while four tiny MDLM siblings run on the four E-cores, one each, at separate step rates. Every sibling denoises the row and votes "done/not done" on each block. The answer ends on the first block where three siblings vote done, and the P-core model's step k+1 starts from the siblings' merged row.

**Specimen:** Ballot board, refreshed every 200 ms:
```
block  sib1 sib2 sib3 sib4   verdict
  2    cont cont done cont   continue
  3    done done done cont   END after block 3
```

**Aimed at:** S7+S14. Concurrent model instances on independent clocks vote on termination. It also touches S10 and S12.

## Lazy Ending

**Sketch:** The run never decides on a length. It commits tokens on demand while a pager scrolls, and the encoder runs only ahead of the reader's cursor plus 16 tokens. When the reader stops scrolling, the answer has whatever length it reached.

**Specimen:** `dllm gen --pager` shows a viewport. Pressing ↓ triggers commits at the bottom edge ahead of the cursor, at about one pass per line. The process idles at 0% CPU between key presses.

**Aimed at:** S7+S14. Steps are driven by reader events, and length is decided by use. It crosses into S15.
