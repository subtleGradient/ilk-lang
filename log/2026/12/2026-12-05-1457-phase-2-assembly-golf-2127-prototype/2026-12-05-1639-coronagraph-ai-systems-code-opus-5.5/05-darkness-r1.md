# Darkness report: approaches to using AI to produce ludicrously high-performance systems code: machine code, assembly, or new syntaxes and notations for systems code

118 stars · 18 slices · 106 glimpses

## Slices (heads = lit side by convention)

| Slice | Razor | Heads | Tails | H | T | ? | Dark share | Edge |
|---|---|---|---|---|---|---|---|---|
| S1 | machine (O1) | the machine is fixed and given; code bends to it | the machine is chosen, invented, or reshaped too | 104 | 14 | 0 | 12% |  |
| S2 | behavior (O2) | preserved: equivalent to a reference, exactly or within tolerance | renegotiated: approximated, redefined, or with no reference at all | 106 | 12 | 0 | 10% |  |
| S3 | finish line (O3, O16, O18) | none stated: faster or smaller is simply better | a stated target defines enough: byte cap, frame or latency budget, ceiling, pin, proven optimum | 105 | 13 | 0 | 11% |  |
| S4 | how candidates arise (O4) | construct one: derive, solve, prove, or craft it by reasoning | generate many, then filter by check or timing | 84 | 33 | 1 | 28% |  |
| S5 | when it is optimized (O5, O19) | before ship: the artifact and the workload are frozen | during the run: the optimizer ships and adapts to the live workload | 110 | 7 | 1 | 6% | dim |
| S6 | form of the program (O6) | linear text or bytes in files | chart, grid, graph, diagram, weights, or projections | 109 | 8 | 1 | 7% | dim |
| S7 | sequence (O7) | correct first, fast later as a separate pass | performance shapes the design from the first line | 95 | 23 | 0 | 19% |  |
| S8 | scope (O8) | local: a few hot spots, kernels, or routines | global: whole program, layout, system, or stack | 62 | 56 | 0 | 47% |  |
| S9 | human seat (O9) | outside the loop: humans set it up or ratify it | inside the loop: human hands on every iteration | 75 | 43 | 0 | 36% |  |
| S10 | substrate (O11) | trusted as given: toolchain, OS, hardware, timers | distrusted: proven, audited, bypassed, rebuilt, or pinned deterministic | 97 | 21 | 0 | 18% |  |
| S11 | targets (O12) | one build for one box | one source fanned out to many ISAs, SKUs, or units | 101 | 17 | 0 | 14% |  |
| S12 | parties (O12) | one author or team | independent parties push on it: rivals, opposing roles, public boards, outside skeptics | 109 | 9 | 0 | 8% | dim |
| S13 | generality (O14) | specialize: bake in everything known before the run | stay general on purpose: interpret, or keep one generic order or form | 112 | 6 | 0 | 5% | dim |
| S14 | notation (O15) | inherited: an existing language, IR, or ISA syntax | designed as part of the approach | 79 | 39 | 0 | 33% |  |
| S15 | who authors the space (O13) | humans author the space; search or people explore inside it | a learned or evolved process authors what gets proposed | 95 | 22 | 1 | 19% |  |
| S16 | what is kept (O10, O17) | the winner; the know-how stays in heads, docs, and code | the derivation: proofs, laws, ledgers, traces, and histories kept as executable assets | 107 | 11 | 0 | 9% | dim |
| S17 | what the optimizer edits (r1 new) | the instructions: code, schedule, or compiler output | the data: weight layout, format, residency, or parameters, while the code stays put | 111 | 3 | 4 | 3% | faint |
| S18 | physics of fast (r1 new) | time on a cool, unthrottled machine; heat, power, and energy left out | heat, power, or energy is in the objective: sustained under throttling, per watt, or per joule | 117 | 1 | 0 | 1% | faint |

## Least-visited dark sides (aim here; fish-water edges first)

| Slice | Dark side | Stars there | Share | Who lives there |
|---|---|---|---|---|
| S18 | heat, power, or energy is in the objective: sustained under throttling, per watt, or per joule | 1 | 1% | PPA design-space closure loops |
| S17 | the data: weight layout, format, residency, or parameters, while the code stays put | 3 | 3% | Data-oriented design, Learned systems components, Weight surgery as optimization |
| S13 | stay general on purpose: interpret, or keep one generic order or form | 6 | 5% | Code golf and golfing languages, APL K Whitney terse code, Vectorized interpretation, Run the prompt, Divide-and-conquer auto-parallelism (+1) |
| S5 | during the run: the optimizer ships and adapts to the live workload | 7 | 6% | Math-spec-to-code generators, JIT and tiered runtime specialization, Minimal hacker ML compiler, Copy-and-patch stencils, Data-centric query compilation (+2) |
| S6 | chart, grid, graph, diagram, weights, or projections | 8 | 7% | Learned systems components, Evolved hardware exploiting physics, Zachtronics assembly games, colorForth and GA144 co-design, Model-based design autocoding (+3) |
| S12 | independent parties push on it: rivals, opposing roles, public boards, outside skeptics | 9 | 8% | Demoscene size-coding, Code golf and golfing languages, Shader golf, Zachtronics assembly games, Core War evolvers (+4) |

## Surprising cells (empty, or thin versus independence)

| Cell | Means | Kind | Observed | Expected |
|---|---|---|---|---|
| S4=T × S9=T | generate many, then filter by check or timing AND inside the loop: human hands on every iteration | thin | 1 | 11.8 |
| S9=T × S15=T | inside the loop: human hands on every iteration AND a learned or evolved process authors what gets proposed | thin | 1 | 8.1 |
| S4=T × S7=T | generate many, then filter by check or timing AND performance shapes the design from the first line | empty | 0 | 6.5 |
| S7=T × S15=T | performance shapes the design from the first line AND a learned or evolved process authors what gets proposed | thin | 1 | 4.3 |
| S8=H × S13=T | local: a few hot spots, kernels, or routines AND stay general on purpose: interpret, or keep one generic order or form | empty | 0 | 3.2 |
| S2=T × S10=T | renegotiated: approximated, redefined, or with no reference at all AND distrusted: proven, audited, bypassed, rebuilt, or pinned deterministic | empty | 0 | 2.1 |
| S2=T × S11=T | renegotiated: approximated, redefined, or with no reference at all AND one source fanned out to many ISAs, SKUs, or units | empty | 0 | 1.7 |
| S1=T × S16=T | the machine is chosen, invented, or reshaped too AND the derivation: proofs, laws, ledgers, traces, and histories kept as executable assets | empty | 0 | 1.3 |
| S11=T × S12=T | one source fanned out to many ISAs, SKUs, or units AND independent parties push on it: rivals, opposing roles, public boards, outside skeptics | empty | 0 | 1.3 |
| S5=T × S10=T | during the run: the optimizer ships and adapts to the live workload AND distrusted: proven, audited, bypassed, rebuilt, or pinned deterministic | empty | 0 | 1.3 |
| S14=T × S17=T | designed as part of the approach AND the data: weight layout, format, residency, or parameters, while the code stays put | empty | 0 | 1.0 |
| S3=T × S6=T | a stated target defines enough: byte cap, frame or latency budget, ceiling, pin, proven optimum AND chart, grid, graph, diagram, weights, or projections | empty | 0 | 0.9 |
| S1=T × S5=T | the machine is chosen, invented, or reshaped too AND during the run: the optimizer ships and adapts to the live workload | empty | 0 | 0.8 |
| S6=T × S16=T | chart, grid, graph, diagram, weights, or projections AND the derivation: proofs, laws, ledgers, traces, and histories kept as executable assets | empty | 0 | 0.8 |
| S3=T × S13=T | a stated target defines enough: byte cap, frame or latency budget, ceiling, pin, proven optimum AND stay general on purpose: interpret, or keep one generic order or form | empty | 0 | 0.7 |
| S12=T × S17=T | independent parties push on it: rivals, opposing roles, public boards, outside skeptics AND the data: weight layout, format, residency, or parameters, while the code stays put | empty | 0 | 0.2 |

18 more surprising cells (use --top or --per-slice).

## Glimpses (ordered by darkness, not value)

| Glimpse | Nearest star | Distance | Rare sides | Cells | ? | Label |
|---|---|---|---|---|---|---|
| empty-cell: Fog Breeding | Verified peephole rewrites | 4.5 | S17 | 5 | 0 | dark |
| empty-cell: Δ-ISA Phylogeny | Verified low-level code and certified compilation, LLM writes HLS or Verilog, LLMs trained on performance-improving edits (+4) | 4 | S16 | 1 | 0 | dark |
| fish-water-flip: The Knob Vector | LLMs trained on compiler IR and assembly, JIT and tiered runtime specialization, Run the prompt (+1) | 3.5 | S5, S13, S17 | 3 | 1 | dark |
| fish-water-flip: DRAM Zoning Map | Learned systems components, AI-assisted translation and lifting, Weight surgery as optimization (+1) | 3.5 | S6, S13, S17 | 2 | 1 | dark |
| distant-organ: Pilot Boards at the Fairway Buoy | LLMs trained on compiler IR and assembly, JIT and tiered runtime specialization, Plural-mind role table (+1) | 3.5 | S5, S12 | 2 | 1 | dark |
| empty-cell: Shape Census | PPA design-space closure loops | 3.5 | S16, S18 | 2 | 1 | dark |
| empty-cell: Fog-Bounded Approximation | Optimal sorting networks by SAT | 3.5 | — | 2 | 1 | dark |
| distant-organ: Starter Share | Plural-mind role table, Self-rewriting binary | 3 | S5, S12, S16 | 3 | 0 | dark |
| empty-cell: Head Lottery Audit | JIT and tiered runtime specialization, Assertion ledger | 3 | S5, S16 | 4 | 0 | dark |
| wrong-medium: Total (the board game) | Plural-mind role table | 3 | S6, S12 | 3 | 0 | dark |
| distant-organ: Imposition Sheet | LLMs trained on compiler IR and assembly, Solver-aided synthesis and sketching, Expression-template codegen (+5) | 3 | S12, S17 | 2 | 0 | dark |
| fish-water-flip: Shared-Memory Score | Ask the chatbot to rewrite the loop, Folklore trick catalogs, JIT and tiered runtime specialization (+6) | 3 | S5, S6 | 2 | 2 | dark |
| empty-cell: Wanted Poster Profile | LLM-driven evolutionary search, Agentic kernel benchmark loop, Agentic coding CLI in the repo (+4) | 3 | S6 | 3 | 0 | dark |
| distant-organ: Figured-Bass Realization | LLM-driven evolutionary search, Agentic kernel benchmark loop, Agentic coding CLI in the repo (+6) | 3 | S6 | 2 | 0 | dark |
| empty-cell: Chip-Bound Weights | Polyhedral loop optimization, Learned systems components, Optimizing Brainfuck compilers (+2) | 3 | S17 | 2 | 0 | dark |
| distant-organ: Justified to the Measure | Solver-aided synthesis and sketching, Roofline-first targeting, Expression-template codegen (+7) | 3 | S6 | 1 | 0 | dark |
| empty-cell: Fanless Soak Tournament | PPA design-space closure loops, Wire-to-wire measurement and replay | 3 | S18 | 1 | 2 | dark |
| empty-cell: Wish-ISA Ledger | LLM writes HLS or Verilog, LLMs trained on performance-improving edits, Spec-derived namespaced syntax (+1) | 3 | S16 | 1 | 0 | dark |
| distant-organ: Well-Tempered Accumulation | Empirical autotuning, Tensor compilers with learned cost models, Polyhedral loop optimization (+6) | 3 | — | 2 | 0 | dark |
| empty-cell: Canonized Bug | Empirical autotuning, Tensor compilers with learned cost models, Polyhedral loop optimization (+6) | 3 | — | 2 | 0 | dark |
| empty-cell: Declared Underflow | Empirical autotuning, Tensor compilers with learned cost models, Polyhedral loop optimization (+6) | 3 | — | 2 | 0 | dark |
| fish-water-flip: Tag-Bit Superblocks (the branch predictor is the specializer) | Run the prompt | 2.5 | S5, S13, S17 | 3 | 1 | dark |
| fish-water-flip: Format Descriptors, Not Kernels | Solver-aided synthesis and sketching, Expression-template codegen, One-token-per-instruction codebook (+3) | 2.5 | S13, S17 | 3 | 1 | dark |
| fish-water-flip: Specialization Sunset | Polyhedral loop optimization, LLMs trained on performance-improving edits, Optimal sorting networks by SAT (+3) | 2.5 | S13, S16 | 2 | 1 | dark |
| distant-organ: Seam Allowance | JIT and tiered runtime specialization | 2.5 | S5, S18 | 0 | 1 | dark |
| wrong-medium: Plainsong Runtime | Folklore trick catalogs, Hand-written assembly for the hot path, Intrinsics as half-assembly (+4) | 2.5 | S13 | 2 | 1 | dark |
| distant-organ: Plain Bob on the Accumulators | LLMs trained on compiler IR and assembly, Solver-aided synthesis and sketching, Expression-template codegen (+6) | 2.5 | S12 | 0 | 1 | dark |
| empty-cell: Argmax Quorum | Change the execution contract, Cross-ISA bit-identical numerics | 2.5 | — | 2 | 1 | dark |
| fish-water-flip: Conversation Fingerprint Bitmap | Learned systems components | 2 | S5, S6, S17 | 2 | 0 | dark |
| wrong-medium: Polarizer Stack | Polyhedral loop optimization, Optimizing Brainfuck compilers | 2 | S6, S13 | 2 | 0 | dark |
| fish-water-flip: Bit-Plane Squint | JIT and tiered runtime specialization | 2 | S5, S17 | 1 | 0 | dark |
| fish-water-flip: Rosetta Bytes | JIT and tiered runtime specialization | 2 | S5, S13 | 1 | 0 | dark |
| distant-organ: Foulbrood Order | Plural-mind role table | 2 | S12, S16 | 0 | 0 | dark |
| rorys-six: Lemma Bounty Board | Boring edges alien middle with reproduce, Assertion ledger | 2 | S12, S16 | 0 | 0 | dark |
| rorys-six: Unproven-Instruction License | Verified low-level code and certified compilation, Undocumented GPU ISA hacking | 2 | S12, S16 | 0 | 0 | dark |
| wrong-medium: Two Eyes | Knitting-chart assembly | 2 | S6, S12 | 0 | 0 | dark |
| distant-organ: Generalization Legend | Change the execution contract | 2 | S17 | 2 | 0 | dark |
| rorys-six: Certified Sloppiness | Assertion ledger | 2 | S16 | 2 | 0 | dark |
| wrong-medium: Calling the Tip | Knitting-chart assembly | 2 | S6 | 2 | 0 | dark |
| distant-organ: Draft and Floats | Knitting-chart assembly | 2 | S6 | 1 | 2 | dark |
| distant-organ: Staggered Breathing | Teensy ELF and boot-sector minimalism, Frame-budget instrumentation, Wire-to-wire measurement and replay | 2 | S6 | 1 | 0 | dark |
| empty-cell: Cell-Grid Staircase | Bootstrapping from a hex seed, Class-killing ratchet | 2 | S16 | 1 | 0 | dark |
| empty-cell: Deserved Machine | Optimal sorting networks by SAT | 2 | S16 | 1 | 0 | dark |
| empty-cell: m1n1 Session-as-Source | Microcode tinkering, Formal equivalence checking across levels, Assertion ledger | 2 | S16 | 1 | 0 | dark |
| rorys-six: Speculative Kernels | LLMs trained on compiler IR and assembly, JIT and tiered runtime specialization, LLM emits raw machine-code bytes (+1) | 2 | S5 | 1 | 0 | dark |
| wrong-medium: The Rejection Rack | Ask the chatbot to rewrite the loop, Undocumented GPU ISA hacking | 2 | S6 | 1 | 0 | dark |
| distant-organ: Cuvée of Cores | ML-guided compiler heuristics, Profile-guided and post-link optimization, Trust the optimizing compiler (+4) | 2 | S18 | 0 | 0 | dark |
| distant-organ: Grade Rules over the Size Chart | Folklore trick catalogs, Hand-written assembly for the hot path, Intrinsics as half-assembly (+5) | 2 | S6 | 0 | 2 | dark |
| distant-organ: Hollow Square | LLMs trained on compiler IR and assembly, Solver-aided synthesis and sketching, Expression-template codegen (+5) | 2 | S12 | 0 | 0 | dark |
| rorys-six: Slowness Hunter | RL instruction-level discovery, Superoptimization, Equality saturation (+4) | 2 | S12 | 0 | 0 | dark |
| rorys-six: Underwritten Assembly | Polyhedral loop optimization, Optimizing Brainfuck compilers, Undocumented GPU ISA hacking | 2 | S12 | 0 | 0 | dark |
| empty-cell: Stopwatch Autocomplete | LLM-driven evolutionary search, Agentic kernel benchmark loop, Ask the chatbot to rewrite the loop (+6) | 2 | — | 4 | 0 | dark |
| empty-cell: Histogram-First Casting | LLM-driven evolutionary search, Agentic kernel benchmark loop, Agentic coding CLI in the repo (+4) | 2 | — | 2 | 0 | dark |
| wrong-medium: Juggling the Loads | Tile-level kernel DSL, Ask the chatbot to rewrite the loop, Hardware-aware algorithm redesign (+3) | 2 | — | 2 | 0 | dark |
| empty-cell: Amnesia ECC | Polyhedral loop optimization, Optimizing Brainfuck compilers, Undocumented GPU ISA hacking (+1) | 2 | — | 1 | 0 | dark |
| empty-cell: Contraction Watchdog | Polyhedral loop optimization, Optimizing Brainfuck compilers, Undocumented GPU ISA hacking (+1) | 2 | — | 1 | 0 | dark |
| rorys-six: One Cycle and Done | RL instruction-level discovery, Superoptimization, Equality saturation (+10) | 2 | — | 1 | 0 | dark |
| wrong-medium: Sand Mandala Loader | Polyhedral loop optimization, Optimizing Brainfuck compilers, Undocumented GPU ISA hacking (+1) | 2 | — | 1 | 0 | dark |
| distant-organ: Bee-Space Frames | LLMs trained on compiler IR and assembly, LLM-driven evolutionary search, Agentic kernel benchmark loop (+18) | 2 | — | 0 | 2 | dark |
| fish-water-flip: The Hymn Loop | Vectorized interpretation | 1.5 | S13, S17 | 2 | 0 | dark |
| fish-water-flip: Superblock Market | Cross-ISA bit-identical numerics | 1.5 | S5, S13 | 1 | 1 | dark |
| fish-water-flip: The Living Plant | Self-rewriting binary | 1.5 | S5, S6 | 1 | 1 | dark |
| wrong-medium: Truth of the Touch | Verified low-level code and certified compilation, Knitting-chart assembly | 1.5 | S6, S16 | 1 | 1 | dark |
| empty-cell: Expiring Reasons | Formal equivalence checking across levels, Assertion ledger | 1.5 | S16 | 1 | 1 | dark |
| fish-water-flip: Whiteboard Repo | Ask the chatbot to rewrite the loop, Knitting-chart assembly | 1.5 | S6 | 1 | 1 | dark |
| distant-organ: Polder Board | AI-assisted translation and lifting, AI writes the generator | 1.5 | S12 | 0 | 1 | dark |
| distant-organ: Prompt Book | ML-guided compiler heuristics, Profile-guided and post-link optimization, Trust the optimizing compiler (+3) | 1.5 | S6 | 0 | 1 | dark |
| distant-organ: Registrant at the Console | Copy-and-patch stencils, Run the prompt | 1.5 | S5 | 0 | 3 | dark |
| fish-water-flip: The Kernel Layer | LLMs trained on compiler IR and assembly, LLM-driven evolutionary search, Agentic kernel benchmark loop (+5) | 1.5 | S6 | 0 | 1 | dark |
| rorys-six: Explain-or-Delete | Folklore trick catalogs, Hand-written assembly for the hot path, Intrinsics as half-assembly (+3) | 1.5 | S16 | 0 | 1 | dark |
| wrong-medium: Acequia | Folklore trick catalogs, Hand-written assembly for the hot path, Intrinsics as half-assembly (+4) | 1.5 | S6 | 0 | 1 | dark |
| wrong-medium: Perennial Border | AI-assisted translation and lifting, Copy-and-patch stencils, AI writes the generator | 1.5 | S5 | 0 | 1 | dark |
| empty-cell: Hollow Kernel Derby | LLM-driven evolutionary search, Agentic kernel benchmark loop, Agentic coding CLI in the repo (+4) | 1.5 | — | 2 | 1 | dark |
| fish-water-flip: Session-Grown Kernel | Self-rewriting binary | 1 | S5, S16 | 1 | 0 | dark |
| fish-water-flip: Tide Layout | JIT and tiered runtime specialization | 1 | S5, S17 | 1 | 0 | dark |
| rorys-six: Sourdough Model | LLMs trained on performance-improving edits | 1 | S5, S16 | 1 | 0 | dark |
| distant-organ: Mason's Marks | Plural-mind role table | 1 | S12, S16 | 0 | 0 | dark |
| distant-organ: Paceline | Copy-and-patch stencils | 1 | S5, S18 | 0 | 0 | dark |
| wrong-medium: Cadence Rule | Knitting-chart assembly | 1 | S6 | 1 | 0 | dark |
| wrong-medium: Four-Field Rotation | Knitting-chart assembly | 1 | S6 | 1 | 0 | dark |
| distant-organ: The Feed Partner | LLMs trained on compiler IR and assembly, Plural-mind role table | 1 | S12 | 0 | 0 | dark |
| empty-cell: Cited Silicon | Assertion ledger | 1 | S16 | 0 | 0 | dark |
| fish-water-flip: The Shape-Blind Lint | ML-guided compiler heuristics, Profile-guided and post-link optimization, Trust the optimizing compiler (+2) | 1 | S13 | 0 | 0 | dark |
| rorys-six: The One-Year Kernel | Three diffs read the judge | 1 | S16 | 0 | 0 | dark |
| wrong-medium: Flat-Fold Proof | Model-based design autocoding | 1 | S6 | 0 | 0 | dark |
| wrong-medium: Watertight Window | Polyhedral loop optimization, Optimizing Brainfuck compilers | 1 | S6 | 0 | 0 | dark |
| distant-organ: Shed and Pen | LLM-driven evolutionary search, Agentic kernel benchmark loop, Ask the chatbot to rewrite the loop (+5) | 1 | — | 2 | 0 | halo? |
| empty-cell: Honest Forecast Breeding | LLM-driven evolutionary search, Agentic kernel benchmark loop, Agentic coding CLI in the repo (+4) | 1 | — | 2 | 0 | halo? |
| empty-cell: Reference Derby | LLM-driven evolutionary search, Agentic kernel benchmark loop, Agentic coding CLI in the repo (+4) | 1 | — | 2 | 0 | halo? |
| rorys-six: Prefix-Merge Review | LLM-driven evolutionary search, Agentic kernel benchmark loop, Ask the chatbot to rewrite the loop (+5) | 1 | — | 2 | 0 | halo? |
| rorys-six: Strike-Through Review | LLM-driven evolutionary search, Agentic kernel benchmark loop, Ask the chatbot to rewrite the loop (+5) | 1 | — | 2 | 0 | halo? |
| rorys-six: Tab-to-Mismatch | LLM-driven evolutionary search, Agentic kernel benchmark loop, Ask the chatbot to rewrite the loop (+5) | 1 | — | 2 | 0 | halo? |
| rorys-six: Eval Bar | RL instruction-level discovery, Superoptimization, Equality saturation (+8) | 1 | — | 1 | 0 | halo? |
| rorys-six: Glance Reward | RL instruction-level discovery, Superoptimization, Equality saturation (+8) | 1 | — | 1 | 0 | halo? |
| rorys-six: Kernel Tamagotchi | RL instruction-level discovery, Superoptimization, Equality saturation (+8) | 1 | — | 1 | 0 | halo? |
| wrong-medium: Patience With Every Deal | Tile-level kernel DSL, Ask the chatbot to rewrite the loop, GPU kernel languages (+2) | 1 | — | 1 | 0 | halo? |
| rorys-six: Grammar Fitted to the Drafter | LLMs trained on compiler IR and assembly, Solver-aided synthesis and sketching, Expression-template codegen (+4) | 1 | — | 0 | 0 | halo? |
| distant-organ: Hive Inspection | LLM-driven evolutionary search, Agentic kernel benchmark loop, Agentic coding CLI in the repo (+4) | 0.5 | — | 0 | 1 | halo? |
| rorys-six: Boredom Gradient | LLMs trained on compiler IR and assembly | 0.5 | — | 0 | 1 | halo? |
| rorys-six: Proof Golf | Verified peephole rewrites | 0.5 | — | 0 | 0 | halo? |
| wrong-medium: Bell for the Page | Undocumented GPU ISA hacking | 0.5 | — | 0 | 1 | halo? |
| fish-water-flip: Canvas Is the Schedule | Knitting-chart assembly | 0 | S6 | 0 | 0 | glare: halo, or a missing slice |
| fish-water-flip: Kernel Quartet | Knitting-chart assembly | 0 | S6 | 0 | 0 | glare: halo, or a missing slice |
| rorys-six: The Verifier Drafts Itself | Self-rewriting binary | 0 | S5 | 0 | 0 | glare: halo, or a missing slice |
| wrong-medium: Labanotation Score | Knitting-chart assembly | 0 | S6 | 0 | 0 | glare: halo, or a missing slice |
| wrong-medium: Sixteen-Tablet Band | Knitting-chart assembly | 0 | S6 | 0 | 0 | glare: halo, or a missing slice |

