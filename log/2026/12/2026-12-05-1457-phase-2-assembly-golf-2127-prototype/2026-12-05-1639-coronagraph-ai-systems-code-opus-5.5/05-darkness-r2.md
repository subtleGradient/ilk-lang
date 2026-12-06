# Darkness report: approaches to using AI to produce ludicrously high-performance systems code: machine code, assembly, or new syntaxes and notations for systems code

284 stars · 20 slices · 56 glimpses

## Slices (heads = lit side by convention)

| Slice | Razor | Heads | Tails | H | T | ? | Dark share | Edge |
|---|---|---|---|---|---|---|---|---|
| S1 | machine (O1) | the machine is fixed and given; code bends to it | the machine is chosen, invented, or reshaped too | 250 | 33 | 1 | 12% |  |
| S2 | behavior (O2) | preserved: equivalent to a reference, exactly or within tolerance | renegotiated: approximated, redefined, or with no reference at all | 229 | 51 | 4 | 18% |  |
| S3 | finish line (O3, O16, O18) | none stated: faster or smaller is simply better | a stated target defines enough: byte cap, frame or latency budget, ceiling, pin, proven optimum | 245 | 36 | 3 | 13% |  |
| S4 | how candidates arise (O4) | construct one: derive, solve, prove, or craft it by reasoning | generate many, then filter by check or timing | 203 | 76 | 5 | 27% |  |
| S5 | when it is optimized (O5, O19) | before ship: the artifact and the workload are frozen | during the run: the optimizer ships and adapts to the live workload | 242 | 39 | 3 | 14% |  |
| S6 | form of the program (O6) | linear text or bytes in files | chart, grid, graph, diagram, weights, or projections | 236 | 45 | 3 | 16% |  |
| S7 | sequence (O7) | correct first, fast later as a separate pass | performance shapes the design from the first line | 217 | 66 | 1 | 23% |  |
| S8 | scope (O8) | local: a few hot spots, kernels, or routines | global: whole program, layout, system, or stack | 170 | 114 | 0 | 40% |  |
| S9 | human seat (O9) | outside the loop: humans set it up or ratify it | inside the loop: human hands on every iteration | 202 | 79 | 3 | 28% |  |
| S10 | substrate (O11) | trusted as given: toolchain, OS, hardware, timers | distrusted: proven, audited, bypassed, rebuilt, or pinned deterministic | 215 | 67 | 2 | 24% |  |
| S11 | targets (O12) | one build for one box | one source fanned out to many ISAs, SKUs, or units | 241 | 42 | 1 | 15% |  |
| S12 | parties (O12) | one author or team | independent parties push on it: rivals, opposing roles, public boards, outside skeptics | 246 | 33 | 5 | 12% |  |
| S13 | generality (O14) | specialize: bake in everything known before the run | stay general on purpose: interpret, or keep one generic order or form | 263 | 20 | 1 | 7% | dim |
| S14 | notation (O15) | inherited: an existing language, IR, or ISA syntax | designed as part of the approach | 210 | 73 | 1 | 26% |  |
| S15 | who authors the space (O13) | humans author the space; search or people explore inside it | a learned or evolved process authors what gets proposed | 202 | 73 | 9 | 27% |  |
| S16 | what is kept (O10, O17) | the winner; the know-how stays in heads, docs, and code | the derivation: proofs, laws, ledgers, traces, and histories kept as executable assets | 240 | 43 | 1 | 15% |  |
| S17 | what the optimizer edits (r1 new) | the instructions: code, schedule, or compiler output | the data: weight layout, format, residency, or parameters, while the code stays put | 237 | 36 | 11 | 13% |  |
| S18 | physics of fast (r1 new) | time on a cool, unthrottled machine; heat, power, and energy left out | heat, power, or energy is in the objective: sustained under throttling, per watt, or per joule | 266 | 16 | 2 | 6% | dim |
| S19 | who serves whom (O9, O13; r2 new) | the machine serves people: it drafts, searches, or measures, and a person or a person's rule decides | people serve the machine: a model, search, game, or the hardware sets the task; people generate, execute, fill in, or guess; the machine decides what is kept | 274 | 10 | 0 | 4% | faint |
| S20 | where the code lives (r2 new) | the code ships as its own artifact, apart from the data it processes | the code is carried inside, or compiled from, the particular data it processes: the archive, stream, or model file brings or becomes its own code | 279 | 5 | 0 | 2% | faint |

## Least-visited dark sides (aim here; fish-water edges first)

| Slice | Dark side | Stars there | Share | Who lives there |
|---|---|---|---|---|
| S20 | the code is carried inside, or compiled from, the particular data it processes: the archive, stream, or model file brings or becomes its own code | 5 | 2% | Learned systems components, r1 fish-water-flip: Format Descriptors, Not Kernels, r1 fish-water-flip: The Kernel Layer, r1 fish-water-flip: Conversation Fingerprint Bitmap, r1 wrong-medium: Sand Mandala Loader |
| S19 | people serve the machine: a model, search, game, or the hardware sets the task; people generate, execute, fill in, or guess; the machine decides what is kept | 10 | 4% | Zachtronics assembly games, Gate-up curricula, r1 wrong-medium: Truth of the Touch, r1 wrong-medium: Calling the Tip, r1 wrong-medium: Cadence Rule (+5) |
| S18 | heat, power, or energy is in the objective: sustained under throttling, per watt, or per joule | 16 | 6% | PPA design-space closure loops, r1 empty-cell: Fanless Soak Tournament, r1 empty-cell: Shape Census, r1 distant-organ: Seam Allowance, r1 distant-organ: Cuvée of Cores (+11) |
| S13 | stay general on purpose: interpret, or keep one generic order or form | 20 | 7% | Code golf and golfing languages, APL K Whitney terse code, Vectorized interpretation, Run the prompt, Divide-and-conquer auto-parallelism (+15) |
| S1 | the machine is chosen, invented, or reshaped too | 33 | 12% | LLM writes HLS or Verilog, Evolved hardware exploiting physics, Fantasy-console token budgets, Zachtronics assembly games, Core War evolvers (+28) |
| S12 | independent parties push on it: rivals, opposing roles, public boards, outside skeptics | 33 | 12% | Demoscene size-coding, Code golf and golfing languages, Shader golf, Zachtronics assembly games, Core War evolvers (+28) |

## Surprising cells (empty, or thin versus independence)

| Cell | Means | Kind | Observed | Expected |
|---|---|---|---|---|
| S5=T × S9=T | during the run: the optimizer ships and adapts to the live workload AND inside the loop: human hands on every iteration | thin | 1 | 11.1 |
| S5=T × S14=T | during the run: the optimizer ships and adapts to the live workload AND designed as part of the approach | thin | 1 | 10.2 |
| S9=T × S17=T | inside the loop: human hands on every iteration AND the data: weight layout, format, residency, or parameters, while the code stays put | thin | 1 | 9.9 |
| S6=T × S11=T | chart, grid, graph, diagram, weights, or projections AND one source fanned out to many ISAs, SKUs, or units | empty | 0 | 6.6 |
| S16=T × S17=T | the derivation: proofs, laws, ledgers, traces, and histories kept as executable assets AND the data: weight layout, format, residency, or parameters, while the code stays put | thin | 1 | 5.6 |
| S4=T × S13=T | generate many, then filter by check or timing AND stay general on purpose: interpret, or keep one generic order or form | thin | 1 | 5.2 |
| S4=T × S19=T | generate many, then filter by check or timing AND people serve the machine: a model, search, game, or the hardware sets the task; people generate, execute, fill in, or guess; the machine decides what is kept | empty | 0 | 2.7 |
| S8=T × S20=T | global: whole program, layout, system, or stack AND the code is carried inside, or compiled from, the particular data it processes: the archive, stream, or model file brings or becomes its own code | empty | 0 | 2.0 |
| S2=T × S19=T | renegotiated: approximated, redefined, or with no reference at all AND people serve the machine: a model, search, game, or the hardware sets the task; people generate, execute, fill in, or guess; the machine decides what is kept | empty | 0 | 1.8 |
| S7=T × S20=T | performance shapes the design from the first line AND the code is carried inside, or compiled from, the particular data it processes: the archive, stream, or model file brings or becomes its own code | empty | 0 | 1.2 |

15 more surprising cells (use --top or --per-slice).

## Wildcard stars (3+ `?`; resolve them, they blur distances)

r1 distant-organ: Registrant at the Console (3)

## Glimpses (ordered by darkness, not value)

| Glimpse | Nearest star | Distance | Rare sides | Cells | ? | Label |
|---|---|---|---|---|---|---|
| zoom: Recess Chaos Bench | Empirical autotuning, Tensor compilers with learned cost models, Undocumented GPU ISA hacking (+9) | 5 | S18, S19 | 4 | 0 | dark |
| zoom: Bell-Schedule Compiler | Plural-mind role table, r1 distant-organ: Shed and Pen, r1 rorys-six: Tab-to-Mismatch (+2) | 4 | S18, S19 | 4 | 0 | dark |
| zoom: Sortition Bench | Plural-mind role table, r1 distant-organ: Shed and Pen, r1 rorys-six: Tab-to-Mismatch (+2) | 4 | S18, S19 | 4 | 0 | dark |
| zoom: Bucket Brigade Filter | r1 empty-cell: Histogram-First Casting | 4 | — | 0 | 0 | dark |
| role-reversal: Found Decoder | r1 empty-cell: Reference Derby, r1 empty-cell: Honest Forecast Breeding | 3 | S13, S19 | 4 | 0 | dark |
| wide-field: Literacy Ratchet | Self-rewriting binary, r1 distant-organ: Shed and Pen, r1 rorys-six: Tab-to-Mismatch (+3) | 3 | S19 | 4 | 0 | dark |
| role-reversal: Parse Bee | r1 rorys-six: Glance Reward, r1 rorys-six: Kernel Tamagotchi, r1 rorys-six: Eval Bar | 3 | S19 | 3 | 0 | dark |
| wide-field: Landing Number | Self-rewriting binary, r1 distant-organ: Shed and Pen, r1 rorys-six: Tab-to-Mismatch (+3) | 3 | S18 | 2 | 0 | dark |
| zoom: Cross-Family Phrasebook | Empirical autotuning, Math-spec-to-code generators, Tensor compilers with learned cost models (+3) | 3 | S13 | 1 | 0 | dark |
| role-reversal: Human Assembler Desk | Roofline-first targeting, r1 wrong-medium: Juggling the Loads | 3 | S19 | 0 | 0 | dark |
| wide-field: Grievance Book | Ask the chatbot to rewrite the loop, r1 fish-water-flip: Shared-Memory Score, r1 distant-organ: The Feed Partner | 3 | — | 1 | 0 | dark |
| wide-field: Open Kitchen Kernels | Plural-mind role table, Self-rewriting binary, r1 distant-organ: Shed and Pen (+4) | 3 | — | 1 | 0 | dark |
| wide-field: Same-Ears Succession | r1 fish-water-flip: Session-Grown Kernel, r1 distant-organ: Starter Share, r1 distant-organ: Mason's Marks | 3 | — | 1 | 0 | dark |
| wide-field: Sitter's Kernel | Plural-mind role table, Self-rewriting binary, r1 distant-organ: Shed and Pen (+4) | 3 | — | 1 | 0 | dark |
| zoom: Bezel Stickers | r1 distant-organ: Starter Share, r1 distant-organ: Mason's Marks, r1 wrong-medium: Total (the board game) (+1) | 3 | — | 1 | 0 | dark |
| wide-field: Audience Clause | r1 empty-cell: Histogram-First Casting, r1 distant-organ: Justified to the Measure, r1 rorys-six: Grammar Fitted to the Drafter (+1) | 3 | — | 0 | 0 | dark |
| wide-field: Zero-Instruction Day | Strike where incumbent kernels are young, ULP-tiered math built-ins | 2.5 | S19 | 2 | 0 | dark |
| role-reversal: The Constants Desk | r1 distant-organ: Shed and Pen, r1 rorys-six: Tab-to-Mismatch, r1 rorys-six: Strike-Through Review (+1) | 2 | S19 | 3 | 0 | dark |
| role-reversal: Committer: thermalmonitord | r1 fish-water-flip: Tide Layout | 2 | S18 | 1 | 0 | dark |
| role-reversal: Human Drafter | Hardware-aware algorithm redesign, r1 empty-cell: Stopwatch Autocomplete, r1 rorys-six: Glance Reward (+3) | 2 | S19 | 1 | 0 | dark |
| role-reversal: Reader-Worn Archive | Copy-and-patch stencils, r1 fish-water-flip: The Shape-Blind Lint, r1 fish-water-flip: Tide Layout (+1) | 2 | S13 | 0 | 0 | dark |
| wide-field: Deck B Is Being Written | Self-rewriting binary, r1 distant-organ: Shed and Pen, r1 rorys-six: Tab-to-Mismatch (+3) | 2 | — | 1 | 0 | dark |
| wide-field: Encore Compiler | r1 fish-water-flip: Session-Grown Kernel | 2 | — | 1 | 0 | dark |
| wide-field: Find-Time Downscaler | Self-rewriting binary, r1 distant-organ: Shed and Pen, r1 rorys-six: Tab-to-Mismatch (+3) | 2 | — | 1 | 0 | dark |
| wide-field: Hours-on-the-Line Assembly | r1 fish-water-flip: Session-Grown Kernel | 2 | — | 1 | 0 | dark |
| wide-field: Kernel Diet | Self-rewriting binary, r1 distant-organ: Shed and Pen, r1 rorys-six: Tab-to-Mismatch (+3) | 2 | — | 1 | 0 | dark |
| wide-field: Pinch Means No | Self-rewriting binary, r1 distant-organ: Shed and Pen, r1 rorys-six: Tab-to-Mismatch (+3) | 2 | — | 1 | 0 | dark |
| wide-field: Squint Scaler | Self-rewriting binary, r1 distant-organ: Shed and Pen, r1 rorys-six: Tab-to-Mismatch (+3) | 2 | — | 1 | 0 | dark |
| wide-field: What-Count | Self-rewriting binary, r1 distant-organ: Shed and Pen, r1 rorys-six: Tab-to-Mismatch (+3) | 2 | — | 1 | 0 | dark |
| zoom: Call-In Bench | r1 distant-organ: Grade Rules over the Size Chart | 2 | — | 1 | 0 | dark |
| wide-field: Patina Exchange | r1 fish-water-flip: Session-Grown Kernel, r1 distant-organ: Starter Share, r1 distant-organ: Mason's Marks | 2 | — | 0 | 0 | dark |
| zoom: Last Rites Bench | Empirical autotuning, Tensor compilers with learned cost models, Twin-first loop (+3) | 2 | — | 0 | 0 | dark |
| zoom: Rumor of a Faster Neighbor | r1 distant-organ: Starter Share | 2 | — | 0 | 0 | dark |
| zoom: Serial-Number Draft | Empirical autotuning, Math-spec-to-code generators, Tensor compilers with learned cost models (+3) | 2 | — | 0 | 0 | dark |
| role-reversal: Bulls and Cows Against the Champion | r1 rorys-six: Explain-or-Delete | 1.5 | S19 | 0 | 0 | dark |
| zoom: Opcode Allotments | ULP-tiered math built-ins | 1.5 | S13 | 0 | 0 | dark |
| zoom: Slowest-Seat Veto | ULP-tiered math built-ins | 1.5 | — | 0 | 0 | dark |
| role-reversal: Copy-Typist's Gate | r1 distant-organ: Shed and Pen, r1 rorys-six: Tab-to-Mismatch, r1 rorys-six: Strike-Through Review (+1) | 1 | S19 | 1 | 0 | dark |
| role-reversal: Paged Mutator | r1 distant-organ: Shed and Pen, r1 rorys-six: Tab-to-Mismatch, r1 rorys-six: Strike-Through Review (+1) | 1 | S19 | 1 | 0 | dark |
| role-reversal: Surprise Sieve | r1 rorys-six: Glance Reward, r1 rorys-six: Kernel Tamagotchi, r1 rorys-six: Eval Bar | 1 | S19 | 1 | 0 | dark |
| role-reversal: Work Orders from the Model | r1 distant-organ: Shed and Pen, r1 rorys-six: Tab-to-Mismatch, r1 rorys-six: Strike-Through Review (+1) | 1 | S19 | 1 | 0 | dark |
| role-reversal: Blocks That Write Themselves | JIT and tiered runtime specialization | 1 | S20 | 0 | 0 | dark |
| role-reversal: Pencil Decode | Hardware-aware algorithm redesign, Polynomial exp on FMA pipes | 1 | S19 | 0 | 0 | dark |
| role-reversal: The Dictionary Brings Its Own Loop | Polyhedral loop optimization, Optimizing Brainfuck compilers, Compensated arithmetic | 1 | S20 | 0 | 0 | dark |
| role-reversal: Hardware-Named Mnemonics | r1 rorys-six: Grammar Fitted to the Drafter | 1 | — | 0 | 0 | halo? |
| wide-field: Artist's Resampling Rider | r1 distant-organ: The Feed Partner | 1 | — | 0 | 0 | halo? |
| wide-field: Kernel Film Stocks | LLMs trained on compiler IR and assembly | 1 | — | 0 | 0 | halo? |
| wide-field: Seedling Tier | Self-rewriting binary, r1 rorys-six: The Verifier Drafts Itself | 1 | — | 0 | 0 | halo? |
| zoom: Hand-Me-Down Forecast | Plural-mind role table | 1 | — | 0 | 0 | halo? |
| zoom: Laundromat Hotspot | r1 distant-organ: Starter Share | 1 | — | 0 | 0 | halo? |
| zoom: Moon Lap | Empirical autotuning, Tensor compilers with learned cost models, Statistical IDCT accuracy conformance | 1 | — | 0 | 0 | halo? |
| role-reversal: Cost Portrait | r1 fish-water-flip: Whiteboard Repo | 0.5 | — | 0 | 0 | halo? |
| zoom: Dialect Builds | ULP-tiered math built-ins | 0.5 | — | 0 | 0 | halo? |
| zoom: Sister-City Kernels | ULP-tiered math built-ins | 0.5 | — | 0 | 0 | halo? |
| role-reversal: Downhill from memcpy | r1 empty-cell: Reference Derby, r1 empty-cell: Honest Forecast Breeding | 0 | — | 0 | 0 | glare: halo, or a missing slice |
| role-reversal: Testimony-Only Author | LLM-driven evolutionary search, Agentic kernel benchmark loop, Agentic coding CLI in the repo (+5) | 0 | — | 0 | 0 | glare: halo, or a missing slice |

