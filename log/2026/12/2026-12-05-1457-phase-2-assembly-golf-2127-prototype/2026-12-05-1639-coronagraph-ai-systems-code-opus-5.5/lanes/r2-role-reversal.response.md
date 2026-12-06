Source: [[log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5|coronagraph: AI systems code]]

# Observer lane r2: Role Reversal

Test-bed for every specimen: an LZ4 or zstd decompression inner loop on the M1.

## Reader-Worn Archive

**Sketch:** The decode loop is frozen. Each night, the M1's sampled counters from that day's real decodes tell a re-encoder which sequences cost the most, and the files re-parse themselves around their reader, the way a desire path wears into grass.

**Specimen:**
```
$ lz4 --rewear ~/Library/Caches/assets.lz4 --by-counters last-30-days
seq 18,204  lit=15 ml=19 off=3   41 cyc (overlap path, BRANCH_MISPRED)
        ->  lit=17 ml=16 off=412  9 cyc (plain 16B match copy)
file +11 B · sustained decode 3.9 -> 4.6 GB/s on this Air · lz4_decompress.S last edited 2026-03-02
```

**Aimed at:** S17's dark side (the data is edited and the code stays put) crossed with S5's dark side (it happens during the run). The hardware's counters are the author, and the decoder's maintainer is retired. This relights the ember "nobody edits hymn.S; we edit the data".

## Blocks That Write Themselves

**Sketch:** An E-core translates each upcoming LZ4 block into a branch-free, straight-line ARM64 program, with one stencil per sequence and every length and offset baked in as an immediate. The P-core branches into the block and returns with the output written, so the data runs itself and the decoder loop no longer exists on the hot path.

**Specimen:**
```
blk_41f2:                         ; emitted by icestorm#2, run by firestorm#0
  ldr  q0, [x1, #0]   ; seq0: 13 literals (16B over-copy, slack guaranteed)
  str  q0, [x0, #0]
  ldur q1, [x0, #-187] ; seq0: match off 200, len 16 (dst+13-200)
  stur q1, [x0, #13]
  ...                  ; 212 more lines, zero branches
  ret
```
Assets that are hot at every app launch keep their compiled blocks in a code cache keyed by block hash. Cold blocks decode the old way.

**Aimed at:** Role reversal of maker and user twice over. The compressed data becomes the program, the decoder becomes the compiler, and the little core writes the code that the big core runs. This sits on the S6 dark side (the program's form is the data) and the S5 dark side (during the run).

## Found Decoder

**Sketch:** A search on the M1 finds the fastest 48-instruction branch-free loop that maps random input bytes onto every possible 64-byte output window. Only afterwards do people and a local model write an encoder that finds the input bytes that make that loop print your file.

**Specimen:**
```
found/0007.S   38 GB/s on random input · surjective onto 64B windows: yes
encoder (beam search, qwen-coder, day 3): enwik8 -> 41% of original via 0007
standup: "0007 turns out to be an LZ with a 2-slot offset cache and XOR'd literals. Nobody designed that."
```

**Aimed at:** The S2 dark side, where there's no reference at all, crossed with the S15 dark side, where an evolved process authors the space. The program exists before its purpose, and the humans are the tool that gives it a meaning.

## Downhill from memcpy

**Sketch:** The first candidate is `memcpy(dst, src, n)`. The reference decoder acts as a stingy teacher that returns only the offset of the first wrong byte, and a local model adds the smallest change that fixes that byte. GB/s only ever falls as correctness is added, and the run stops at the first loop that is correct on the corpus.

**Specimen:**
```
step  0  memcpy                    52.1 GB/s   first wrong byte @1      (token)
step  1  + consume token           49.8        first wrong byte @16     (literal len 15+255 run)
step  9  + match copy, off >= 16   11.3        first wrong byte @4,102  (off=1 overlap)
step 14  + tbl overlap path         5.2        none on silesia · stop
```

**Aimed at:** O7 turned upside down, on the S7 dark side: speed is the starting balance and correctness is what gets spent. The reference stops being a judge and becomes a teacher that hands out one counterexample at a time to a fast, wrong student.

## Bulls and Cows Against the Champion

**Sketch:** When the overnight search finds a zstd sequence-execution loop that nobody can explain, the loop is sealed. A person plays bulls and cows against it: they submit their own loop and get back only bulls (right instruction in the right slot) and cows (right instruction in the wrong slot). What ships is the human's reconstruction, once it matches the champion's speed.

**Specimen:**
```
guess 6: 41 instr · bulls 22 · cows 11 · 0.83x champion
guess 7: 40 instr · bulls 29 · cows  9 · 0.97x
guess 9: 40 instr · bulls 31 · cows  9 · 1.00x  -> ships as g9.S with all 9 guesses attached
champion.S: deleted unread
```

**Aimed at:** The machine is the teacher and the person is the student who rewrites the machine's work. This sits on the S9 dark side (a human inside the loop) and the S16 dark side (the human's guess trail is the kept derivation). It relights the ember "Losers are not oracles", turned around: here the winner is the one thrown away.

## Surprise Sieve

**Sketch:** A room writes 200 sloppy LZ4 literal-copy variants in an hour. The local model never writes a line. It scores each variant by its own perplexity and throws away the familiar ones, so only variants it couldn't have written itself reach the M1 timer.

**Specimen:**
```
$ sieve --model /var/lib/shared-models/coder-7b.gguf --keep-top 12% --by surprise room/*.S
keep  b17.S  nll 4.81/tok   "copies literals backward from the next token"
drop  a03.S  nll 0.62/tok   "this is wildCopy16; seen it thousands of times"
M1:   b17.S 1.04x incumbent on silesia/xml
```

**Aimed at:** The S4 dark side (generate many, then filter) with humans as the bulk generator. The learned model is demoted from author to novelty filter, which flips S15. Ember: surprisal as a target.

## Parse Bee

**Sketch:** People hand-parse one 4 KB block into LZ4 sequences on graph paper. They compete on decode cycles through the frozen M1 loop, not on size, and the winning hand parses become the rules a local model distills into the encoder.

**Specimen:** A thermal printer at the front of the room prints each entrant a slip:
```
your parse: 1,218 B · 611 cycles · rank 2/31
smallest parse in room: 1,174 B · 902 cycles
your 3 matches with off<8 cost 211 cycles; parse #19 used literals there instead
```

**Aimed at:** A room of people generating programs in bulk for the decoder's virtual machine (the sequence stream is the code), with the M1 as judge and coach. This sits on the S12 dark side (many parties) with the human on the generating side of S4.

## Pencil Decode

**Sketch:** Before any code exists for a new zstd-style sequence format, four people decode a printed frame by hand against a stopwatch. The steps where pencils hesitate are the ones the local model must make branch-free first.

**Specimen:** The facilitator's sheet: "Step 'which repeat offset applies when LL=0?': median 14 s, 3 of 4 asked a neighbour. Step 'copy literals': 2 s. Work order to the model: rep-offset select uses `csel` only, no branches; leave the literal copy plain."

**Aimed at:** The person as the profiler, measuring a format before there's a program to measure. This sits on the S7 dark side (performance shapes the design from the first line) and relights the ember of hand-dealt games as a slow-path predictor.

## Copy-Typist's Gate

**Sketch:** A person must retype every line a model proposes for the LZ4 decoder, and the system logs keystroke timing per line. Lines where the fingers slow are handed back to the model, which rewrites them into something the person types fluently, and the M1 vetoes any rewrite that is slower.

**Specimen:**
```
line 31   ubfx w9, w8, #4, #4          typed 1.9 s  ok
line 32   ccmp w9, #15, #0, ne         typed 7.4 s  2 backspaces -> model rewrite
line 32'  cmp  w9, #15 / b.eq Llong    typed 2.1 s  M1 0.996x -> accepted
```

**Aimed at:** Keystroke timing as an author. The human body is the counter for legibility, and the machine optimizes the code for the human's fingers. This sits on the S9 dark side and relights the ember of surprisal as a refactor target under a no-slower constraint.

## Testimony-Only Author

**Sketch:** The local model writing the zstd Huffman literal-decode loop never sees source code. Each prompt is the M1's counter readout from the previous variant plus one bit for correct or wrong, so the hardware's testimony is the only thing the author ever reads.

**Specimen:**
```
> prev: cyc/B 0.71  BRANCH_MISPRED/kB 3.2  L1D_MISS_LD/kB 0.4  MAP_STALL 18%  correct: yes
< (52 lines of AArch64)
> prev: cyc/B 0.66  BRANCH_MISPRED/kB 0.4  L1D_MISS_LD/kB 0.4  MAP_STALL 21%  correct: yes
< (49 lines of AArch64)
```

**Aimed at:** The hardware writes the prompt, and the code is hidden from its own author. The performance counters are the only voice in the room.

## Committer: thermalmonitord

**Sketch:** On the fanless Air, the thermal daemon has its own git identity and commit rights to the decoder's `schedule.toml`. It narrows the wildcopy and the unroll when the die soaks, and its commits revert themselves when their stated reason stops holding.

**Specimen:**
```
commit 9c1e  Author: thermalmonitord <smc@air-m1>
    wildcopy 32->16, unroll 4->2  (die 94 C after 41 s; sustained 3.1->3.4 GB/s at 600 s)
    expires-if: sustained(32,4) > sustained(16,2) at ambient < 18 C
commit a07b  Author: thermalmonitord <smc@air-m1>
    Revert "wildcopy 32->16"  (December, ambient 14 C, reason failed)
```

**Aimed at:** The S18 dark side (heat is in the objective), with a hardware sensor as a co-author. Embers relit: the thermal daemon with write access, auto-revert when a counter-reading reason stops holding, and a soak budget as line 1.

## The Dictionary Brings Its Own Loop

**Sketch:** `zstd --train` fits the dictionary and, from the same samples in the same command, fits a sequence-execution loop to that dictionary's offset and length statistics. The loop is stored inside the dictionary file, so the trained data ships its own decoder.

**Specimen:**
```
$ zstd --train logs/*.json -o logs.dict --with-loop m1
dictionary 112 KB · section exec.arm64-m1 1.6 KB · rep1 hit 71% -> rep1 path inlined, off>64K path dropped
$ zstd -d -D logs.dict day.zst     # runs exec.arm64-m1 if the CPU id matches, generic loop otherwise
```

**Aimed at:** The training samples are the author and the trainer is the programmer. Relights the ember of the kernel stored inside the model file and fine-tuned by the same train command.

## The Constants Desk

**Sketch:** A local model writes the LZ4 loop's structure with every tunable immediate left blank. A person whose only job is constants (overlap threshold, literal stride, prefetch distance) fills them in by feel, and the M1 times each fill in under a second. Format-fixed constants such as 15, 255, and MINMATCH are locked.

**Specimen:**
```
cmp  w_off, #__              ; overlap threshold   16 -> 0.98x   8 -> 1.00x   32 -> 1.03x  [32]
ldp  q0, q1, [x_src], #__    ; literal stride      32  [32]
prfm pldl1keep, [x_src, #__] ; prefetch distance   256 -> 1.01x   512 -> 1.04x  [512]
```

**Aimed at:** Sketching turned around: the machine writes the skeleton and the human fills the holes. Relights the ember of a partner whose only job is immediates, offsets, and shift counts.

## Paged Mutator

**Sketch:** An evolutionary search over the zstd decoder treats a human as one more mutation operator. When fitness plateaus, it pages the person with a 64-instruction window and a 10-minute timer. It also tracks the human's survival rate next to "swap", "delete", and "model-rewrite" to decide how often to call them again.

**Specimen:**
```
operator        calls   survived   share of next gen
swap            9,112      0.4%         21%
model-rewrite     640      3.1%         52%
page:human         11     27.0%         27%   (2 pages unanswered -> temperature +0.3)
```

**Aimed at:** The search is the boss and the person is a subroutine, which flips O9 and O13. Relights the ember of neglect raising exploration temperature.

## Human Drafter

**Sketch:** The person is the draft model in a speculative loop, typing assembly fast. The M1 and the reference verify each line as it lands, accept the longest prefix that stays correct and no slower, and bounce the cursor back to the first rejected line.

**Specimen:** The typist enters nine lines of the match copy. Lines 1 to 6 turn green about 150 ms after each lands. Line 7 (`b.lo Lslow`) turns red with the verdict "correct, 0.97x", and the cursor snaps back to line 7. The status bar reads "today's mean accepted prefix: 5.8 lines".

**Aimed at:** Speculative decoding with the roles swapped: the human drafts and the machine verifies. Relights two embers: accepted-prefix length as the score, and mean acceptance length as a daily number for the human-model pair.

## Human Assembler Desk

**Sketch:** The model emits mnemonics, but nothing reaches the binary until a person hand-encodes each instruction to hex from a printed A64 opcode card. The hand-encoding is the review, and the person's afternoon is the code-size budget.

**Specimen:**
```
model:  ldr q0, [x1], #16
human:  3CC10420   (SIMD&FP LDR, post-index, imm9=16)   assembler agrees: yes
model:  (requests 212 more instructions of unrolled overlap cases)
desk:   "budget today: 60 instructions. Make it fit."
```

**Aimed at:** The person becomes the tool, doing the assembler's job. Human effort sets the byte budget (the S3 dark side, a stated finish line), and the human sits inside the loop (S9).

## Hardware-Named Mnemonics

**Sketch:** The M1 names its own instructions. A nightly probe census clusters every encoding the decoder might use by measured latency, port group, and throughput, and the notation is built from those names. Two instructions the chip treats identically share one name, and a firmware update that changes behavior renames them and breaks the build.

**Specimen:**
```
; LZ4 match copy, m1-census-2026-11 names
MOV16.p3l2  v0, [x_match]    ; ldr q and ld1 {v.16b}: the chip can't tell them apart
PUT16.p1l0  v0, [x_out]
; after firmware update: census split MOV16 -> MOV16a/MOV16b
; error: line 2: unknown mnemonic MOV16.p3l2 (quarantined until re-census)
```

**Aimed at:** A notation authored by the target chip rather than by the vendor or the programmer: the S14 dark side, with hardware as the designer. It also sits on the S10 dark side, since the substrate is re-probed rather than trusted. Relights two embers: pipe class shown on every instruction, and quarantine when a probe fails after a firmware update.

## Work Orders from the Model

**Sketch:** A small local model that is too weak to write AArch64 reliably acts as foreman, issuing English work orders of three lines or fewer against the LZ4 decoder. A person carries out each order by hand, the M1 grades the result, and the share of the model's orders that get accepted is its own score.

**Specimen:**
```
WO-118 (coder-6.7b): "Load the offset before the literal copy; it doesn't depend on it."
       done at desk 2 in 4 min · M1 1.06x · accepted
WO-119 (coder-6.7b): "Use a 32-byte literal copy when the token's high nibble is 15."
       M1 0.99x · rejected · foreman acceptance 61% (week)
```

**Aimed at:** The model as manager and the human as the code-generation backend, which flips O13.

## Cost Portrait

**Sketch:** Decode the LZ4-compressed bitmap of a well-known photo and paint each output pixel with the cycles it cost. Reviewers judge a decoder change by comparing two cost portraits of the same picture, and circling a hot region hands its sequences to the model as the next target.

**Specimen:** Before the change, the sky glows red because offset-3 runs go through the overlap path. After it, the sky is dark but the hair has turned orange from short literal runs. The reviewer circles the hair, and 1,904 sequences go to the model with the note "make these cheap, keep the sky dark".

**Aimed at:** The workload's own content becomes the review surface, and a human points while the machine writes. Relights the ember of review by diffing two photos.
