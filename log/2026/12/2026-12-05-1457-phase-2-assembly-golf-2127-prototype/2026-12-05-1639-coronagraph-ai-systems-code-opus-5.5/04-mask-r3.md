# Darkness report: approaches to using AI to produce ludicrously high-performance systems code: machine code, assembly, or new syntaxes and notations for systems code

340 stars · 20 slices · 0 glimpses

## Slices (heads = lit side by convention)

| Slice | Razor | Heads | Tails | H | T | ? | Dark share | Edge |
|---|---|---|---|---|---|---|---|---|
| S1 | machine (O1) | the machine is fixed and given; code bends to it | the machine is chosen, invented, or reshaped too | 305 | 34 | 1 | 10% |  |
| S2 | behavior (O2) | preserved: equivalent to a reference, exactly or within tolerance | renegotiated: approximated, redefined, or with no reference at all | 264 | 72 | 4 | 21% |  |
| S3 | finish line (O3, O16, O18) | none stated: faster or smaller is simply better | a stated target defines enough: byte cap, frame or latency budget, ceiling, pin, proven optimum | 295 | 42 | 3 | 12% |  |
| S4 | how candidates arise (O4) | construct one: derive, solve, prove, or craft it by reasoning | generate many, then filter by check or timing | 222 | 113 | 5 | 34% |  |
| S5 | when it is optimized (O5, O19) | before ship: the artifact and the workload are frozen | during the run: the optimizer ships and adapts to the live workload | 276 | 61 | 3 | 18% |  |
| S6 | form of the program (O6) | linear text or bytes in files | chart, grid, graph, diagram, weights, or projections | 289 | 48 | 3 | 14% |  |
| S7 | sequence (O7) | correct first, fast later as a separate pass | performance shapes the design from the first line | 266 | 73 | 1 | 22% |  |
| S8 | scope (O8) | local: a few hot spots, kernels, or routines | global: whole program, layout, system, or stack | 224 | 116 | 0 | 34% |  |
| S9 | human seat (O9) | outside the loop: humans set it up or ratify it | inside the loop: human hands on every iteration | 229 | 108 | 3 | 32% |  |
| S10 | substrate (O11) | trusted as given: toolchain, OS, hardware, timers | distrusted: proven, audited, bypassed, rebuilt, or pinned deterministic | 267 | 71 | 2 | 21% |  |
| S11 | targets (O12) | one build for one box | one source fanned out to many ISAs, SKUs, or units | 280 | 59 | 1 | 17% |  |
| S12 | parties (O12) | one author or team | independent parties push on it: rivals, opposing roles, public boards, outside skeptics | 277 | 58 | 5 | 17% |  |
| S13 | generality (O14) | specialize: bake in everything known before the run | stay general on purpose: interpret, or keep one generic order or form | 315 | 24 | 1 | 7% | dim |
| S14 | notation (O15) | inherited: an existing language, IR, or ISA syntax | designed as part of the approach | 262 | 77 | 1 | 23% |  |
| S15 | who authors the space (O13) | humans author the space; search or people explore inside it | a learned or evolved process authors what gets proposed | 222 | 109 | 9 | 33% |  |
| S16 | what is kept (O10, O17) | the winner; the know-how stays in heads, docs, and code | the derivation: proofs, laws, ledgers, traces, and histories kept as executable assets | 289 | 50 | 1 | 15% |  |
| S17 | what the optimizer edits (r1 new) | the instructions: code, schedule, or compiler output | the data: weight layout, format, residency, or parameters, while the code stays put | 289 | 40 | 11 | 12% |  |
| S18 | physics of fast (r1 new) | time on a cool, unthrottled machine; heat, power, and energy left out | heat, power, or energy is in the objective: sustained under throttling, per watt, or per joule | 317 | 21 | 2 | 6% | dim |
| S19 | who serves whom (O9, O13; r2 new) | the machine serves people: it drafts, searches, or measures, and a person or a person's rule decides | people serve the machine: a model, search, game, or the hardware sets the task; people generate, execute, fill in, or guess; the machine decides what is kept | 314 | 26 | 0 | 8% | dim |
| S20 | where the code lives (r2 new) | the code ships as its own artifact, apart from the data it processes | the code is carried inside, or compiled from, the particular data it processes: the archive, stream, or model file brings or becomes its own code | 333 | 7 | 0 | 2% | faint |

## Least-visited dark sides (aim here; fish-water edges first)

| Slice | Dark side | Stars there | Share | Who lives there |
|---|---|---|---|---|
| S20 | the code is carried inside, or compiled from, the particular data it processes: the archive, stream, or model file brings or becomes its own code | 7 | 2% | Learned systems components, r1 fish-water-flip: Format Descriptors, Not Kernels, r1 fish-water-flip: The Kernel Layer, r1 fish-water-flip: Conversation Fingerprint Bitmap, r1 wrong-medium: Sand Mandala Loader (+2) |
| S18 | heat, power, or energy is in the objective: sustained under throttling, per watt, or per joule | 21 | 6% | PPA design-space closure loops, r1 empty-cell: Fanless Soak Tournament, r1 empty-cell: Shape Census, r1 distant-organ: Seam Allowance, r1 distant-organ: Cuvée of Cores (+16) |
| S13 | stay general on purpose: interpret, or keep one generic order or form | 24 | 7% | Code golf and golfing languages, APL K Whitney terse code, Vectorized interpretation, Run the prompt, Divide-and-conquer auto-parallelism (+19) |
| S19 | people serve the machine: a model, search, game, or the hardware sets the task; people generate, execute, fill in, or guess; the machine decides what is kept | 26 | 8% | Zachtronics assembly games, Gate-up curricula, r1 wrong-medium: Truth of the Touch, r1 wrong-medium: Calling the Tip, r1 wrong-medium: Cadence Rule (+21) |
| S1 | the machine is chosen, invented, or reshaped too | 34 | 10% | LLM writes HLS or Verilog, Evolved hardware exploiting physics, Fantasy-console token budgets, Zachtronics assembly games, Core War evolvers (+29) |
| S17 | the data: weight layout, format, residency, or parameters, while the code stays put | 40 | 12% | Data-oriented design, Learned systems components, Weight surgery as optimization, r1 fish-water-flip: The Hymn Loop, r1 fish-water-flip: Tag-Bit Superblocks (the branch predictor is the specializer) (+35) |

## Surprising cells (empty, or thin versus independence)

| Cell | Means | Kind | Observed | Expected |
|---|---|---|---|---|
| S9=H × S19=T | outside the loop: humans set it up or ratify it AND people serve the machine: a model, search, game, or the hardware sets the task; people generate, execute, fill in, or guess; the machine decides what is kept | thin | 3 | 17.7 |
| S5=T × S14=T | during the run: the optimizer ships and adapts to the live workload AND designed as part of the approach | thin | 2 | 14.0 |
| S9=T × S17=T | inside the loop: human hands on every iteration AND the data: weight layout, format, residency, or parameters, while the code stays put | thin | 3 | 12.6 |
| S8=T × S19=T | global: whole program, layout, system, or stack AND people serve the machine: a model, search, game, or the hardware sets the task; people generate, execute, fill in, or guess; the machine decides what is kept | thin | 2 | 8.9 |
| S6=T × S11=T | chart, grid, graph, diagram, weights, or projections AND one source fanned out to many ISAs, SKUs, or units | thin | 2 | 8.3 |
| S8=T × S20=T | global: whole program, layout, system, or stack AND the code is carried inside, or compiled from, the particular data it processes: the archive, stream, or model file brings or becomes its own code | empty | 0 | 2.4 |
| S4=T × S20=T | generate many, then filter by check or timing AND the code is carried inside, or compiled from, the particular data it processes: the archive, stream, or model file brings or becomes its own code | empty | 0 | 2.0 |

10 more surprising cells (use --top or --per-slice).

## Wildcard stars (3+ `?`; resolve them, they blur distances)

r1 distant-organ: Registrant at the Console (3)

