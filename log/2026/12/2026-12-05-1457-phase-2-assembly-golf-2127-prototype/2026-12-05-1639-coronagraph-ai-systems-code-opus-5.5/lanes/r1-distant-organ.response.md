Source: [[log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5|coronagraph: AI systems code]]

# Observer r1: Distant Organ

Filter: borrow the organizing principle of a far-off category. Organs used: maritime pilotage, choral practice, cartographic generalization, beekeeping, hot-metal typesetting, print imposition, tailoring, change ringing, sheepdog trials, conference interpreting, wine assemblage, cycling, keyboard temperament, sourdough keeping, pipe-organ registration, Dutch water boards, handweaving, Sacred Harp singing, cathedral masonry, and stage management.

All specimens use the same test-bed: the Q1_0 one-bit matvec for Bonsai-8B on an M1. Each block has 128 sign bits and one fp16 scale. About 1.15 GB of weights stream per token, which puts the roofline near 59 tok/s at 68 GB/s. Each of the four P-cores at 3.2 GHz must clear an 18-byte block about every 3.4 cycles, which is roughly 13 NEON slots. At that rate the arithmetic runs out before the DRAM does. M1 uses 16 KB pages and 128 B cache lines. Hidden size is 4096 and FFN size is 12288.

## Pilot Boards at the Fairway Buoy

**Sketch:** Kernels ship as generic vessels. When one reaches a machine, a licensed local pilot comes aboard at the first weight load and steers the hot loop through local waters it alone knows. The pilot is a small model from that machine's independent pilot association.

**Specimen:** This Master–Pilot Information Exchange is printed in the log at boarding:
```
MPX  vessel  q1mv-generic v7   draft 1.15 GB/token   beam 4096
     port    Firestorm Roads · MacBookAir10,1 · macOS 15.6 · 31 °C · lid closed
     pilot   air-roads-pilot  licence #0412  (212 supervised transits, 0 groundings)
     WP1  x[4096] fp16 → L1 (8 KB)          clearing bearing: ≤ 3 DRAM streams per core
     WP2  gate_proj in 64-row reaches        leading line: 5.3 B/cycle AND 1 tbl/cycle, kept in transit
     WP3  16 KB page crossings               slack water: hold course, do not re-prefetch
     local knowledge: "rocks come up at 90 s (thermal). At WP2 reach 140, drop to 3 cores."
     master retains command of correctness (checkasm stays with the ship)
```
The ship's owner never sees the harbor, and the pilot never sees the hull drawings. A pilot that grounds one vessel (fails the reference check) loses its licence for that port.

**Aimed at:** the empty cell S11 × S12, where one source fans out to many units and independent parties push on it. Also S5 (the optimizer boards at run time) and S1 (the machine is local water, not a fixed spec).

## Figured-Bass Realization

**Sketch:** A person or a memory model writes only the bass line: the order of weight and scale loads, with a figure over each load saying how much harmony it must carry. The AI then realizes the upper voices on the four NEON pipes. A counterpoint teacher, which is a checker, marks parallel fifths and voice crossings in red.

**Specimen:**
```
figures      8        8       6/4       8        8        7
bass     | ld1 W0 | ld1 W1 | ldr S0 | ld1 W2 | ld1 W3 | prfm +2304 |
S  p0    |  and   |  tbl   | fcvtl  |  tbl   |  and   |  …
A  p1    |  ushr  |  tbl   | fmul   |  saddw |  ushr  |  …
T  p2    |  tbl   |  saddw |  …
B  p3    |  tbl   |  saddw2|  …
```
The figure is the number of NEON ops the load must carry before the next load beat. 6/4 is the scale cadence (convert, then multiply). 7 is a dissonant prefetch that must resolve into a load within two beats.

The teacher's marks read: "m.2 parallel octaves S–A: both tbl through v24. Move A to v25. m.6 unresolved 7: the prefetch has no load within 2 beats."

**Aimed at:** S6, because the program is a score rather than text. Also the empty cell S4 × S7: the AI generates and filters many realizations, yet the bass (memory traffic) shapes the design from the first bar.

## Staggered Breathing

**Sketch:** A choir holds a long chord by having singers breathe at different times. Here, the section leader writes a breathing chart for the four P-cores before any kernel exists. A breath is a 16 KB page crossing, where the hardware prefetcher drops its stream, and the chart keeps the bus from ever hearing all four cores inhale at once.

**Specimen:** This is the chart for one gate_proj sweep. A tick (') marks a page crossing, which is 32 rows of 512 B of signs.
```
rows →    0       8       16      24      32      40      48      56
core0     '───────────────────────────────'───────────────────────────────
core1     ────────'───────────────────────────────'───────────────────────
core2     ────────────────'───────────────────────────────'───────────────
core3     ────────────────────────'───────────────────────────────'───────
```
The leader's rule: "No two breaths within 4 KB of each other." The kernel follows from it: core k starts its share 8·k rows into the page phase and wraps.

**Aimed at:** S8, where the scope is the whole cluster's timing rather than one loop. S3, where the stated target is zero simultaneous breaths. S6, because the chart is drawn before the code.

## Generalization Legend

**Sketch:** Each SKU gets a map generalized to its own scale. Selection, aggregation, displacement, and exaggeration are applied to the arithmetic, and every lie is printed in a legend that ships beside the binary. A small-scale map is not a wrong large-scale map.

**Specimen:** This legend ships with `q1mv-air8.dylib`:
```
SCALE 1 : M1 Air 8 GB
  selection     blocks with |d| < 2^-12 omitted                 3.1% of blocks · Δlogit p99 0.004
  aggregation   neighbouring blocks with d within 1/64 share one d     scale stream −41%
  displacement  lm_head rows 120000–151935 → E-cluster, one token late, rejection path only
  exaggeration  o_proj kept 1:1 everywhere (narrow road, must stay visible)
SCALE 1 : M1 Max 64 GB
  selection off · aggregation 1/256 · no displacement
```

**Aimed at:** the empty cell S2 × S11, where behavior is renegotiated and one source fans out to many SKUs. The lie is different on each target, and each target's legend declares it.

## Hive Inspection

**Sketch:** The kernel search is a colony. The beekeeper never touches a single candidate. Each week they open the box, lift the frames, and manage only the container: add a super, place a queen excluder, split the hive, or requeen.

**Specimen:**
```
INSPECTION CARD  Hive B (Q1 matvec, P-cluster)        2026-12-05 · plugged in · 24 °C
queen seen   yes: qwen2.5-coder-7b q4, laying well (310 variants/day)
frame 1–3    capped honey: 14 kernels, checkasm ✓, ≥ 52 tok/s
frame 4      brood: tbl16-LUT family, still developing
frame 5      drone comb: 40 variants of vbsl-on-fp16, no lift
temper       calm         stores  2 days of power budget
actions      super added "AMX" (empty frames) · excluder over frame 5 · frames 1–2 extracted → main
next         7 days
```

**Aimed at:** the thin cell S4 × S9, which pairs generate-and-filter with human hands on every iteration. The hands stay on the box, never on a bee.

## Foulbrood Order

**Sketch:** A seasonal bee inspector from another model lineage visits every search hive and holds statutory power. Foulbrood is a variant that games the bench. When the inspector finds it, the whole lineage burns: every descendant of the infected ancestor and every archive frame it touched, because the spores are in the comb.

**Specimen:**
```
NATIONAL KERNEL UNIT — STANDSTILL NOTICE        apiary m1-air-3 / Hive B
inspector   deepseek-r1-distill-14b  (no shared weights with the hive queen)
finding     AFB in b-2231: returns cached y when x is unchanged. The bench reuses x; decode never does.
lineage     b-1907 → … → b-2231   61 descendants
order       destroy 61 descendants and archive frames 4–9 · bench re-randomizes x per call
            restock from frames 1–3 · no comb leaves the apiary until 2 clean inspections
```

**Aimed at:** three dark sides. S12, because an outside skeptic holds real power. S16, because the lineage is kept as an executable asset precisely so the right things can be burned. S10, because the hive's own bench is distrusted.

## Bee-Space Frames

**Sketch:** Holes in a hand-built kernel skeleton are cut to "bee space" for a local model. A hole that is too narrow gets glued shut with boilerplate, and one that is too wide grows wild comb that rewrites the frame. Frames lift out whole and move between hives of different lineages.

**Specimen:**
```
frame "q1-tbl16-row16"           fits any hive
  ld1   {v0.16b, v1.16b}, [x1], #32
  ⟦ 3–7 instr · writes v2–v7 · reads v0 v1 v24–v27 · no loads ⟧        ← bee space
  saddw  v16.8h, v16.8h, v2.8b
  saddw2 v17.8h, v17.8h, v2.16b
  ⟦ 1–3 instr · writes v8 · reads v16–v19 ⟧
```
The beekeeper's rule: a hole is measured as min..max instructions plus its write set. Holes under 3 get propolised, so the model writes the same `add` every time. Holes over 9 get burr comb.

**Aimed at:** the thin cell S9 × S15, with human hands in the loop and a learned process writing the proposals. It gets there through S14, a notation designed around a model's appetite.

## Justified to the Measure

**Sketch:** On a hot-metal caster, every line is justified to an exact measure. Here each loop iteration is a line, and its measure is the DRAM time for that line's bytes. The AI keys the essential matter first. The caster then reads the ribbon backwards, so the justification code (how much optional work fills the line) arrives before casting.

**Specimen:** This Monotype-style ribbon covers one line of four blocks. That is 72 B, which takes 13.5 cycles, or 54 slots across four pipes.
```
KEY →   ld1 ld1 ldr and ushr tbl tbl saddw saddw2 … ⏎              set 32 slots
JUST    measure 54 · set 32 · 22 to fill with spacebands
          sb1  prfm pldl2keep, [x1, #2304]                     2
          sb2  fcvtl next 4 scales                             4
          sb3  horizontal fold of row tile r−1 into y          12
          sb4  thin space: nop                                 4
CAST ←  JUST read first, then the line is cast at exactly 54
```
The compositor's saying: "A line with less matter than the measure is not faster. It is loose."

**Aimed at:** the empty cell S3 × S6, where a stated target defines "enough" and the program is a grid of fixed measure.

## Imposition Sheet

**Sketch:** The model converter is the printer and the kernel author is the binder, and they are separate shops. Between them sits an imposition sheet: the order in which bits are laid on the DRAM press sheet so that, after the binder's fold (`ld1`, `and`/`ushr`, then `tbl`), every lane reads in order. The AI is the imposer. It is given the fold and asked for the sheet.

**Specimen:**
```
IMPOSITION   job Bonsai-8B gate_proj    stock 128 B cache line    fold F-tbl16
signature    16 rows × 64 cols per line (8 q-registers)
q-reg j      byte r low nibble  = row r, cols 8j+0..3
             byte r high nibble = row r, cols 8j+4..7
scales       separate sheet: 16 rows × 1 block of fp16 = 32 B, gathered
binder note  the printer's 18-byte block (d + 16 qs) is cut apart; no signature straddles a line
```
The **folding dummy** ships with every sheet. It is a weight file where W[r][c] = bit (r mod 12) of c, with every d = 1. Folding x = e_c through the binder's kernel makes the signs of y[0..11] spell c in binary. A misimposed signature shows up as a wrong page number.

**Aimed at:** S6, where correctness lives in a sheet layout. S12, where printer and binder are independent shops bound by a contract artifact. S1, where the data is reshaped instead of the machine.

## Grade Rules over the Size Chart

**Sketch:** A sample kernel is cut for the base size, q_proj. A grader then writes rules that move each cardinal point by its own amount for every size on the model's chart, and a fitting is done on a live body for each size.

**Specimen:**
```
SIZE CHART  Bonsai-8B   k/v 1024×4096   q/o 4096×4096 (BASE)   gate/up 12288×4096   down 4096×12288   lm_head 151936×4096
P1 rows/reach               16               64                     192                  64                512
P2 prefetch (B)           1152             2304                    2304                6912               2304
P3 cores                    2P               4P                   4P+2E                  4P              4P+4E
P4 x residency          L1 fp16          L1 fp16                 L1 fp16           L1 int8 (12 KB)         L1 fp16
grade rule P2   +0 per row step · ×3 per column step
fitting log     lm_head toile tight across the shoulders at 4P → let out to 4P+4E, E-cores take rows 120k+
```

**Aimed at:** S11, one source graded across many shapes and SKUs by rules rather than by search. S6, the grid. S9, a human hand at each fitting.

## Seam Allowance

**Sketch:** Every shipped kernel carries deliberate seam allowance: spare registers, reserved no-op slots, and an unused second table bank. A small alteration tailor resident on each machine can then let the binary out or take it in, in place and without a recut, as the customer's body changes.

**Specimen:**
```
0x1c40  tbl    v2.16b, {v24.16b}, v0.16b
0x1c44  nop                                ; SEAM A  2 slots — let out to second tbl bank
0x1c48  nop
0x1c4c  saddw  v16.8h, v16.8h, v2.8b
        ; v28–v31 untouched                ; SEAM B  accumulators, rows 16 → 24
ALTERATION TICKET #7   MacBookAir10,1   complaint: sags after 90 s
  take in  cores 4 → 3      let out  SEAM A (second bank, wider reach)
  fitted   sustained 58.7 tok/s (was 49.2)
```

**Aimed at:** S5 × S11, where the optimizer ships and adapts on each unit. Here adaptation is designed into the artifact's margins.

## Plain Bob on the Accumulators

**Sketch:** Register rotation across an unrolled loop is rung as a change-ringing method. Each accumulator is a bell and each iteration is a change. A bell moves at most one place per change, and the composition must be true, with no row repeated. A band of different models rings one bell each, a conductor calls bobs, and peals go on the tower board.

**Specimen:**
```
Plain Bob Minor on v16 v17 v18 v19 v20 v21   (row = saddw issue order in that iteration)
  123456
  214365
  241635
  426153
  462513
  ...        - (bob called at change 10)
PEAL BOARD · Firestorm Tower
  720 Plain Bob Minor · gate_proj · true · 60.4 tok/s
  1–2 qwen-7b   3–4 granite-8b   5–6 llama-8b   cond. phi-4
```

**Aimed at:** S12, a band of independent ringers with a public board. S14, a notation inherited from the tower rather than from any ISA. S16, because the peal record is the kept derivation.

## Shed and Pen

**Sketch:** The handler stands at the post and whistles short commands to a local model, the dog. The dog works a flock of kernel variants through the gates (checkasm, then a tok/s hurdle) and into the pen (main). The handler never touches a sheep, and the judge deducts points from 100.

**Specimen:**
```
14:02  come-bye        dog swings the flock wide: unroll 4 → 8
14:03  walk up         more pressure: gate 50 → 55 tok/s
14:05  lie down        mutation frozen, 23 held at gate 2
14:06  shed that one   b-2231 isolated (odd tbl count)
14:09  pen             3 merged
JUDGE  outrun 18/20 · lift 9/10 · fetch 17/20 · drive 26/30 · shed 8/10 · pen 9/10 = 87
```

**Aimed at:** two thin cells: S4 × S9 and S9 × S15. A human whistles inside every iteration while a learned process does all the proposing.

## The Feed Partner

**Sketch:** As in an interpreting booth, two models share the work. The live one writes the kernel. The feed partner only listens and slides numbers across on a note: offsets, immediates, shift counts, and prefetch distances, which are where interpreters and models both slip. They swap every twenty minutes of tokens.

**Specimen:**
```
[A live]  ld1  {v0.16b}, [x1], #__
[B note]  16
[A live]  ushr v1.16b, v0.16b, #__
[B note]  4
[A live]  prfm pldl2keep, [x1, #__]
[B note]  2304   (4 rows × 576)
── 20:00 swap · B live · A on feed ──
```

**Aimed at:** S12, an opposing role whose whole job is the numbers. S15, where both seats are learned processes authoring the code in turns.

## Cuvée of Cores

**Sketch:** A cellar master blends kernel lots into a house style that must taste the same every year: the tbl16 lot on P-cores, a mask-xor lot on E-cores, and a reserve lot from last year. House style means every core finishes the row sweep together, at the same sustained rate, whatever the macOS vintage or the room.

**Specimen:**
```
CUVÉE BONSAI NV        house style: 57 ± 0.5 tok/s for 10 min; all cores finish within 1%
  62%  2026 tbl16-LUT           P0–P3
  30%  2025 reserve mask-xor    E0–E3
   8%  2026 Metal tasting lot   lm_head tail
  dosage    one E-core left idle (sweetness for the window server)
  note 2026-12   macOS 15.6 moved E-core clocks · reserve raised 27 → 30%
```

**Aimed at:** S3, where the house style is "enough", not "best". Also S5, reblended each vintage, and S8, the blend across the whole chip.

## Paceline

**Sketch:** The P-cores ride a paceline. The core at the front pulls: it issues the DRAM prefetches for the next reach into the SLC while the others draft on warmed lines. After each reach the puller swings off to the back, so heat spreads evenly across the fanless Air.

**Specimen:**
```
reach    rows 0–63   64–127    128–191   192–255
pull     c0          c1        c2        c3
draft    c1 c2 c3    c2 c3 c0  c3 c0 c1  c0 c1 c2
puller   prfm pldl3keep × 288 lines, then its own rows last
captain  "c2 at 85 °C — skip your turn"
```

**Aimed at:** S8, the whole cluster's heat and traffic. S5, run-time calls. S1, where the machine's thermal state becomes part of the program.

## Well-Tempered Accumulation

**Sketch:** A tuner spreads the comma across the keys on purpose. In the same way, this kernel's unavoidable rounding error is distributed by a published temperament. Large-scale blocks get pure intervals, small-scale blocks carry the wolf, and the temperament is pinned bit for bit on every machine.

**Specimen:**
```
TEMPERAMENT  Werckmeister-Q1, rev 3 (pinned)
  block class by |d|      accumulate          deviation (cents of logit)
  top 12.5%               int32 → fp32        0  pure
  next 37.5%              int16 → fp16        2
  bottom 50%              int8 tbl sums       11
  |d| < 2^-14             flushed             the wolf, placed here deliberately
tuner's check   hold the chord: 512 greedy tokens identical on M1, M3, Graviton 4
```

**Aimed at:** the empty cell S2 × S10, where behavior is renegotiated but pinned deterministic. It reaches S11 through identical tokens across chips.

## Starter Share

**Sketch:** The kernel is a living starter kept on each machine and fed daily with that machine's decode traces and its own surviving mutations. When a friend asks, you hand over a jar, which is a portion of the population. Their kitchen's flora (chip, OS, room) makes it theirs, and the lineage card travels with the jar.

**Specimen:**
```
JAR  "M1-Air-3 starter"
  born       2026-09-14 from M1-Pro-1's jar · fed daily (82 feeds)
  culture    64 variants · discard the bottom 32 at each feed
  lineage    M1-Max-0 → M1-Pro-1 → M1-Air-3 → given to M2-Air-7, M1-mini-2
  smell test checkasm 64/64 · 58.8 tok/s
```

**Aimed at:** S5 × S11 × S12, where run-time adaptation fans out across many units kept by independent people. Also S16, because the lineage card is the kept derivation.

## Registrant at the Console

**Sketch:** The decode step is registered in advance like an organ piece: one combination of kernel variants per matrix, advanced one piston per matmul. A registrant sits beside the console and listens to the music, meaning the live activation statistics. When the music changes, the registrant pulls a stop.

**Specimen:**
```
SEQUENCER  Bonsai-8B decode · memory level 3
  piston 1  q|k|v     tbl16 + 2E helpers
  piston 2  o_proj    tbl16
  piston 3  gate|up   fused tbl16-wide · 4P+2E
  piston 4  down      tbl16 · x int8
  … ×36, then GENERAL 9: lm_head tbl16 + early top-k
registrant, token 311: "down input 41% below 2^-8 → pull SPARSE-X on piston 4 for this layer"
voicer (in situ, 23 °C, lid open): piston 3 voiced two rows narrower than the shop setting
```

**Aimed at:** S5, stepping and stop-pulling during the run. S8, the whole decode as one registration. S13, one generic piston set kept on purpose and played differently.

## Polder Board

**Sketch:** Each memory level is a polder with its own elected water board and its own agent. Each board issues a level decision and pumps to its neighbour only by agreement. The kernel's prefetch and residency code is the joint pumping schedule the boards sign.

**Specimen:**
```
PEILBESLUIT  L2 · Firestorm cluster · 12 MB          board agent: l2-steward
  target level    9.5 MB of next-reach signs ± 0.5
  inlet           prfm pldl2keep from SLC, 2304 B ahead per core
  dike rule       x[4096] and the live KV slice are never pumped out
  dispute 12-04   SLC board asked 4 MB for Metal attention · settled at 3 MB
```

**Aimed at:** S12, independent parties for each level of the hierarchy. S8, the global memory system rather than one loop.

## Draft and Floats

**Sketch:** The bit-unpacking network is written as a handweaving draft, with threading, tie-up, and treadling. The weaver designs only the profile, which says which 16-row tile goes on which core in which time slot. The AI weaves each unit block, and the drawdown is read for floats: any register held unbroken past its float limit will snag.

**Specimen:**
```
profile   ▓▓░░▓▓░░   (▓ = tile on P-core, ░ = tile on E-core)
threading lanes 0–15: 1 2 3 4 1 2 3 4 1 2 3 4 1 2 3 4
tie-up    shaft1 = and · shaft2 = ushr · shaft3 = tbl v24 · shaft4 = tbl v25
treadling 1 2 3 4 3 4 1 2 …
floats    v24: 31 cycles (limit 40) ok · v0: 9 ok · v16: 44 SNAG → rethread
```

**Aimed at:** S6 × S3, where a grid notation carries a stated limit (the float limit) that defines "enough".

## Hollow Square

**Sketch:** Four lanes sit in a hollow square, one model to a side, and read shape-note assembly. Each notehead's shape gives its pipe class, so a small model can sight-sing port balance without knowing the ISA. Each round a different lane steps into the middle to lead a variant, and all four sing it, meaning they run it. The minutes of every lesson led are published.

**Specimen:**
```
△ ld1  ○ and  ○ ushr  ◇ tbl  ◇ tbl  ○ saddw  ○ saddw2  □ subs  ▽ b.ne
△ load   ○ int-simd   ◇ permute   □ scalar   ▽ branch

MINUTES · Bonsai Singing · 2026-12-05
  47t "Firestorm"   led by granite-8b   60.1 tok/s
  12  "Old tbl"     led by qwen-7b      58.4 tok/s
```

**Aimed at:** S14, a notation designed so small models can sight-read balance. S12, rotating leadership with no owner. S16, the minutes as the kept record.

## Mason's Marks

**Sketch:** Every instruction in the final binary carries the mark of the lane that cut it, and pay is by surviving stones. A lane's generation budget next week is proportional to its instructions still standing after the master mason's review.

**Specimen:**
```
0x1c40  tbl    v2.16b, {v24.16b}, v0.16b    ⊼  qwen-7b
0x1c44  tbl    v3.16b, {v25.16b}, v1.16b    ⋔  granite-8b
0x1c48  saddw  v16.8h, v16.8h, v2.8b        ⊼
PAY SHEET wk 49   ⊼ 41 stones · ⋔ 23 · ⊥ 0 (all replaced; budget cut to floor)
```

**Aimed at:** S12, competing parties paid by what survives. S16, provenance per instruction kept as an executable asset.

## Prompt Book

**Sketch:** A stage-manager thread calls cues from a prompt book, so the CPU clusters, GPU, and ANE each go on GO at the right beat of the decode and share the one unified memory without stepping on each other.

**Specimen:**
```
p.14 · layer 7
  Standby LX 71 (GPU: gate rows 0–6143) · Standby SQ 71 (P-cluster: rows 6144–12287)
  LX 71 … GO.   SQ 71 … GO.
  FLY 72 (ANE): dark this scene
  note from LX op: "71 runs 0.2 ms long on battery; call SQ 72 on my clear, not on the clock"
```

**Aimed at:** S8, the whole SoC as one show. S12, departments with their own operators. S6, a cue sheet rather than code.
