Source: [[log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5|coronagraph: AI systems code]]

# Observer lane r1: Wrong Medium

Filter: the method itself lives in another sense or material. Media used: bells, cloth, a card rack, a garden over the seasons, a farm book, square dance, a board game, Go, harmony, juggling, stained glass, polarized light, water in sand, paper folding, solitaire, a sand mandala, dance notation, a hand bell, and a choir.
Test-bed: a read-only-mapped GGUF loader on the M1 that is total over all byte strings. Every input either loads or is rejected, and nothing else happens.

## Truth of the Touch

**Sketch:** The loader's control flow is composed as a change-ringing method on eight bells, one bell per live ARM64 register, and a band rings it in the tower. A touch is "true" only when no row repeats, which means the parse never revisits a state, so a true touch is a terminating, total loader.

**Specimen:** The conductor's sheet for the metadata loop is Plain Bob Major on x0–x7 (x0 cursor, x1 end, x2 kv-remaining, x3 type tag, x4 length…):

```
place notation  x18x18x18x18,12
calls           B @ tag==ARRAY      (bob: x3 and x4 dodge, nested count pushed)
                S @ len > x1-x0     (single: ring down → REJECT)
```

The band rings it, a local audio model transcribes each change into a register-renaming schedule, and the schedule becomes arm64.

- Coming back into rounds at the end of the touch is the `ret` of a loaded model.
- Ringing down mid-touch is `b reject`.
- A clash, where two bells strike together, is a write-after-read hazard, and the band rings the lead again.
- The peal board on the tower wall records the composition, the date, and the M1 cycle count.

**Aimed at:** S6 tails: the program is a permutation you hear. Also S10 tails × S16 tails: the band's ear proves truth, and the peal board keeps the derivation as an asset.

## Sixteen-Tablet Band

**Sketch:** The header validator is woven as a tablet-woven band on exactly sixteen tablets, one per byte lane of a NEON q register. Each quarter-turn is one vector op. A float, a thread that skips over the weave unbound, is a byte that no check touched.

**Specimen:** The draft taped above the loom:

```
tablets   1  2  3  4 | 5  6  7  8 | 9 10 11 | 12 … 16
thread    G  G  U  F | 3  0  0  0 | count   | undyed (must read 00)
turns     F  F  F  F | F  F  F  F | B  B  B | F  F  F  F  F
```

The weaver weaves 20 cm, then holds the band up to the window, where a float shows as a long bar of one colour. The local model reads a photo of the band and emits:

```
ld1   {v0.16b}, [x0]
cmeq  v1.16b, v0.16b, v_draft.16b
orr   v1.16b, v1.16b, v_dontcare.16b   // lanes 9–11 bound elsewhere
uminv b2, v1.16b                       // 0xFF or reject
```

A tablet threaded with nothing gives a lane that no draft colour binds and no other check claims, so the band will not compile until it is re-threaded.

**Aimed at:** S6 tails: the program is cloth. Totality becomes something you can touch: no float may be longer than zero. This pushes past the knitting-chart star: here the chart *is* the register.

## The Rejection Rack

**Sketch:** The parse automaton is a wall rack of slots: 256 columns, one per byte value, and one row per parser state. Every slot holds exactly one coloured card: green for advance, blue for accumulate, red for reject. An empty slot is a totality hole you can see from the doorway.

**Specimen:** Row `S_VTYPE_B0` is the low byte of the gguf value-type tag. Slots 0x00–0x0C hold green cards, each naming its next row (`S_U8`, `S_I8` … `S_F64`). Slots 0x0D–0xFF hold red cards stamped "unknown gguf_type".

Overnight, a local model fills in new rows when upstream adds a type. In the morning, two people walk the rack with a torch and pull any slot that holds two cards (nondeterminism) or none (non-totality).

Each row is photographed and flattened into a transition table for the M1: a `tbl`/`tbx` chain over four 64-byte quarters of the row, with each quarter held in `v16–v19`.

**Aimed at:** S6 tails, and the thin cell S9=T × S15=T: human hands touch every iteration while a learned process proposes the cards.

## Perennial Border

**Sketch:** The loader's code layout is kept as a planted border that is replanned every season. Perennials (magic, version, counts, alignment) are straight-line code that never moves. Annuals (each ggml quant type) are replanted every spring from upstream's seed list. A local model walks the bed every week with a camera and decides what self-sows into the hot path.

**Specimen:** The planting plan for bed 3:

```
PERENNIAL  magic/version/counts        → inlined, first 64 bytes of __text
SHRUB      string-length guard         → inlined at every key/value read
ANNUAL '26 Q4_K, Q6_K, IQ4_XS          → jump table, cold page
SELF-SOWN  BF16 (bloomed in 91% of local files last summer) → promote to inlined
COMPOST    Q4_2, Q4_3 (dug out upstream 2023) → red card, no code
```

The autumn cut-back regenerates the linker order file, and the winter binary ships. In spring the seed list arrives again.

**Aimed at:** S5 tails: the layout adapts to the live workload, one season at a time. S6 tails: the layout is a bed plan.

## Four-Field Rotation

**Sketch:** Register allocation for the software-pipelined tensor-info walk is done as a Norfolk four-course rotation, with fields as registers and crops as values. No field grows the same crop two years running. Every field lies fallow once per cycle, and the fallow field holds the overflow high half.

**Specimen:** The farm book for the dims-product loop:

```
         yr1        yr2           yr3           yr4
x9       dims[i]    prod lo       FALLOW        offset
x10      prod lo    dims[i+1]     offset        FALLOW
x11      FALLOW     offset        dims[i+2]     prod lo
x12      offset     FALLOW        prod lo       dims[i+3]
```

Lying fallow means `umulh fallow, a, b; cbnz fallow, reject`: the field is turned over to catch overflow. Yields are recorded as cycles per tensor. A local model proposes next year's rotation from the yields, and the farmer signs the book before it compiles.

**Aimed at:** S6 tails: the schedule is a field map, a Latin square you can walk. S9 tails: the farmer signs every season.

## Calling the Tip

**Sketch:** Instruction scheduling for the Firestorm core is called by a local model acting as a square-dance caller to eight dancers who hold instruction placards. Squares are execution ports and figures are scheduling idioms. A dancer still standing when the music stops is an unretired µop, which counts as a path that neither loads nor rejects.

**Specimen:** The caller calls: "Loads, promenade to L1 and L2! Bounds check, do-si-do your cursor! Branch, swing your REJECT partner and sit down! Allemande left the umulh, all eight home!"

The tip is filmed from the balcony, and pose estimation turns the final positions into instruction order. A collision on the floor is a port conflict, and the caller rewrites the figure. Every tip must end with every dancer seated at HOME (load) or at REJECT.

**Aimed at:** S6 tails and S9 tails: human bodies are inside the scheduling loop. S3 tails: the tip has a fixed length of music, and that length is the cycle budget.

## Total (the board game)

**Sketch:** A two-player tile game. The Loader lays code tiles onto a board shaped like the GGUF file. The Forger plays byte-cards, trying to walk a token off the board anywhere except the two exits, LOAD and REJECT. The game ends when the Forger passes three times, and the final board compiles.

**Specimen:** On turn 14 the Forger plays the card `len = 0xFFFFFFFFFFFFFFF8` on the key-string square. The token's cursor wraps and lands back on square 2, so the Forger scores. The Loader answers with the tile `GUARD-SUB` (`sub x12,x1,x0; cmp x4,x12; b.hi reject`), and the wrap is closed.

In club play the Forger is a local model paired with a coverage-guided fuzzer, and the Loader is a person. At tournaments they swap seats. The winning board is photographed and goes straight into `loader.s`.

**Aimed at:** S12 tails (rival parties) × S6 tails, and the empty cell S3=T × S6=T: the finish line is "Forger passes ×3", played on a board.

## Two Eyes

**Sketch:** Every region of the file is a Go group, and a group lives (is accepted) only if it has two eyes: two independent checks that both close it off, a length check and an end-of-mapping check. The loader is played out as a life-and-death problem, with the AI attacking.

**Specimen:** A 9×9 tsumego in which the rows are header fields. The tensor-info group at E5 has one eye (`n_dims ≤ 4`) and lacks a second. The model plays F5 ("dims[3] = 2⁶²") and captures. The human answers with the eye at F4: a `umulh` overflow check plus `offset + nbytes ≤ data_len`.

The problem counts as solved when every group on the board is unconditionally alive (accepted) or dead (rejected), with no seki left. The solved position is transcribed into checks in board order.

**Aimed at:** S6 tails and S12 tails, with totality read as "no seki": an unsettled group is a byte region that is neither accepted nor rejected.

## Cadence Rule

**Sketch:** The parser is composed as a chord progression in which every phrase must cadence. The authentic cadence to the tonic is LOAD. The deceptive cadence to the relative minor is REJECT. A local model composes, the band plays it through, and any phrase left hanging on the dominant is a path that neither loads nor rejects.

**Specimen:** The lead sheet for "Array of Strings":

```
| I (magic) | IV (version 3) | V (counts) |
| ii–V ostinato × count  (bass walks count down one step per bar) |
| V → I   when the bass reaches the root (count==0)          → LOAD
| V → vi  when a bar's length exceeds what's left (len > end-cur) → REJECT
```

A walking bass that never reaches the root is an unbounded loop, and you can hear it. The compiler maps each bar to a basic block, the bass line to a down-counting register (`subs x2, x2, #1; b.ne`), and the two cadences to the two exit labels.

**Aimed at:** S6 tails: the program is harmony. S9 tails: during rehearsal, the listener's ear is the totality check.

## Juggling the Loads

**Sketch:** Memory-level parallelism in the tensor-info walk is written in siteswap juggling notation, with throw height as load-to-use distance in beats. A pattern is jugglable only if no two balls land in the same beat. A juggler runs it in the hall before it compiles.

**Specimen:** The model proposes `754` for one tensor record:

- The 7 is the `ldr` of the next name's length, landing at its bounds check.
- The 5 is the `ldp` of dims[0..1].
- The 4 is the `ldp` of dims[2..3].

The juggler drops a ball on the first cycle, because the 5 and the 4 both land on the same beat, so two values arrive at once at one multiply. The model re-proposes `753`. The juggler keeps it up for 100 catches, and it is emitted as an unrolled, software-pipelined loop with prefetch distance 7.

**Aimed at:** S6 tails and S7 tails: performance shapes the design from the first throw, and the body's success is the feasibility check.

## Watertight Window

**Sketch:** The tensor-data region of each model is drawn as a stained-glass window. Each tensor is a pane and the leading is the alignment padding. The window must be watertight: no gaps outside the leading and no panes overlapping. The glazier's light-box check compiles into the overlap-and-bounds pass.

**Specimen:** The local model draws the cartoon from the tensor-info table. The pane `blk.0.attn_q.weight` spans 0x0000–0x480000, and the leading is 32 bytes wide. On the light box, two overlapping panes show as muddy brown where their colours stack. A pane hanging past the frame throws light onto the bench.

The cutting list becomes code:

1. Sort the offsets: an 8-wide NEON sorting network for small batches, a radix sort above that.
2. Make one pass of `ldp`, `cmp end_i, start_{i+1}`, `b.hi reject`.

**Aimed at:** S6 tails: the memory map is a picture you light from behind. It also states a law the test-bed rarely writes down: tensors may not alias inside the read-only map.

## Polarizer Stack

**Sketch:** Each validation rule is a polarizing film with a printed window. A candidate byte string is printed as a transparency slide, and the stack goes over a light table. Light passes only where every film agrees. The stack compiles to a branch-free NEON mask chain, one stage per film.

**Specimen:** The stack has three films:

- Film A has a clear window over bytes 0–3 shaped like "GGUF".
- Film B has a window over bytes 4–7 that passes only `03 00 00 00`.
- Film C is cross-polarized over bytes 8–23, so it blocks any count whose top 20 bits are set.

A corrupt file's slide turns the table dark, which means REJECT. A good file shows the load glyph. The model's job is to design films so that no slide can produce partial light. Partial light is what a non-total check looks like, and the film is redesigned on the spot.

**Aimed at:** S6 tails and S13 tails: every input goes through the same mask order, with no branching and no specialization.

## Acequia

**Sketch:** The loader's cursor arithmetic is built as an irrigation channel in a sand table. Water is the remaining byte budget, and each sluice gate is a read that spends some of it. All the water must end in either the cistern (LOAD) or the drain (REJECT). Standing water anywhere is a non-total state.

**Specimen:** A CNC router mills the channel into the sand table from the model's plan, and you pour 1 litre for a 1 GB file. The key-length sluice diverts its measured share. When a gate asks for more water than is left upstream, its overflow lip sends everything to the drain: that lip is `cmp len, remaining; b.hi reject` set in sand.

A puddle forming behind the nested-array gate is the bug where an inner count never goes down. The photo of the sand table is diffed against the plan, and the plan emits arm64.

**Aimed at:** S6 tails and S2 tails. Totality becomes conservation of the byte budget, something your hands can feel.

## Flat-Fold Proof

**Sketch:** The parse graph is drawn as an origami crease pattern, with mountain folds for accept-branches and valley folds for reject-branches. If the sheet folds flat, meeting Maekawa's |M − V| = 2 at every vertex, the loader is total. The layer order of the folded model is the emitted instruction order.

**Specimen:** The model generates a 30 cm crease pattern for the KV-value reader, with one vertex per type tag. The ARRAY vertex has three mountains and three valleys, so the sheet won't lie flat. The fix turns one mountain into a valley: the "nesting depth > 4" branch now goes to REJECT. That gives 2 M and 4 V, and the sheet collapses flat.

The folded stack is read off from top layer to bottom as a `cmp`/`b.eq` chain, with the deepest layer emitted last.

**Aimed at:** S6 tails: a local geometric condition stands in for the global totality proof. S10 tails: the paper is the proof checker.

## Patience With Every Deal

**Sketch:** The loader is a solitaire game whose deck is dealt from the file's bytes. The rules are designed so that every deal resolves in a bounded number of moves: it either comes out (LOAD) or is provably blocked (REJECT). The rulebook is the source code.

**Specimen:** Two of the rules and what they compile to:

- Rule 4: "Deal a length card. If the stock holds fewer cards than its face value, the game is blocked; sweep the tableau." This compiles to `sub x12,x1,x0; cmp x4,x12; b.hi reject`.
- Rule 9: "An ARRAY card opens a new foundation; no more than four foundations may stand open." This compiles to a depth counter.

Evenings in the lab are spent dealing shuffled decks (real model headers and fuzz cases printed on cards) and timing how long each game takes by hand. A hand that runs long predicts a slow path on the M1. The local model rewrites the rules whenever a deal runs past 40 moves.

**Aimed at:** S6 tails and S9 tails: the human hand is both profiler and totality oracle, and the rulebook is the source.

## Sand Mandala Loader

**Sketch:** For each model file on the machine, the monks (a local model plus one reviewer) build a loader whose acceptance set is exactly that one file. It is a NEON BLAKE3 compare over the mapping, with every tensor offset baked in as data. When the file is deleted, the loader is swept away and poured into the river.

**Specimen:**

```
// loader for 9c1f…e2 (qwen3-8b-q4_k.gguf), built 2026-12-05
bl    blake3_neon_mapped         // x0=map, x1=len → v0:v1 digest
ld1   {v2.16b, v3.16b}, [x_expected]
cmeq  v0.16b, v0.16b, v2.16b
cmeq  v1.16b, v1.16b, v3.16b
and   v0.16b, v0.16b, v1.16b
uminv b4, v0.16b                  // 0xFF or reject
adr   x9, tensor_table_9c1f       // 291 entries, offsets as .quad
ret
```

The loader is total at once, because every other byte string is rejected, and it does no parsing at all. The sweeping is part of the method: `rm loader_9c1f.dylib`, with the hash read aloud.

**Aimed at:** S13 heads, pushed past its far wall into absurd specialization. S5 tails: each loader is built for one file, on the live machine.

## Labanotation Score

**Sketch:** The GGUF loader is notated in Labanotation: a vertical staff, columns for registers instead of limbs, and symbol shapes for load, compare, and branch. A dance company performs it, and a local vision model reads the score to emit code. The performance is the code review.

**Specimen:**

- Column 3 (x2, kv-count) carries a hold symbol for four counts, then a downward-direction symbol tied to column 7 (x6). Together they mean `subs x2,x2,#1` feeding the loop-back branch.
- The rehearsal director notices that the dancer in column 5 (x4, string length) exits stage left without passing through the measuring gesture at centre. That is a read with no bounds check.

The score is corrected in pencil, rescanned, and recompiled.

**Aimed at:** S6 tails, using a mature graphical notation borrowed from another art, and S9 tails.

## Bell for the Page

**Sketch:** On the M1, a read-only `mmap` can raise SIGBUS if the file shrinks underneath it. Totality under truncation is tested by ritual. A small brass bell is struck each time a 16 KiB page is first touched, and an assistant truncates the file at a random strike. The loader must answer REJECT before the next strike, and must not crash.

**Specimen:** Listen to a 4 GB load: a fast run of strikes through the header pages, then silence, because the tensor data is never touched at load time.

At strike 3 the assistant runs `truncate -s 40000 model.gguf`. To survive, the loader must already have taken a private `clonefile()` snapshot, or it must catch the SIGBUS in a `sigsetjmp` landing pad that returns REJECT. The model writes the landing pad, and the bell session signs off on it. The strike count is logged as the header's page-touch budget.

**Aimed at:** S10 tails: the substrate is distrusted, because the filesystem can change under the loader mid-load. This is the empty cell S5=T × S10=T, made audible.

## Plainsong Runtime

`boundary`

**Sketch:** A team ships twelve canonical GGUF files and never compiles a loader for them. At the release vigil, a choir chants each file's header on a reciting tone from a hex printout. If the chant falls out of its mode, the file is rejected and the release is held.

**Specimen:** Verse one, on the reciting tone: "Four-seven, four-seven, five-five, four-six: G-G-U-F." The response: "Version three; zero, zero, zero." A cantor who reaches a string length longer than the pages left in the printout stops mid-psalm, and the silence is the rejection.

**Aimed at:** It crosses the boundary on purpose. The people are the machine, and no code runs. This is the far end of S9 tails, where the human seat *is* the execution.
