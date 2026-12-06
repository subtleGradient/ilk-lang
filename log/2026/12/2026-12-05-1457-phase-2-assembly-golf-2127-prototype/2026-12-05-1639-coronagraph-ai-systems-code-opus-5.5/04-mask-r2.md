# Darkness report: approaches to using AI to produce ludicrously high-performance systems code: machine code, assembly, or new syntaxes and notations for systems code

284 stars · 18 slices · 0 glimpses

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

## Least-visited dark sides (aim here; fish-water edges first)

| Slice | Dark side | Stars there | Share | Who lives there |
|---|---|---|---|---|
| S18 | heat, power, or energy is in the objective: sustained under throttling, per watt, or per joule | 16 | 6% | PPA design-space closure loops, r1 empty-cell: Fanless Soak Tournament, r1 empty-cell: Shape Census, r1 distant-organ: Seam Allowance, r1 distant-organ: Cuvée of Cores (+11) |
| S13 | stay general on purpose: interpret, or keep one generic order or form | 20 | 7% | Code golf and golfing languages, APL K Whitney terse code, Vectorized interpretation, Run the prompt, Divide-and-conquer auto-parallelism (+15) |
| S1 | the machine is chosen, invented, or reshaped too | 33 | 12% | LLM writes HLS or Verilog, Evolved hardware exploiting physics, Fantasy-console token budgets, Zachtronics assembly games, Core War evolvers (+28) |
| S12 | independent parties push on it: rivals, opposing roles, public boards, outside skeptics | 33 | 12% | Demoscene size-coding, Code golf and golfing languages, Shader golf, Zachtronics assembly games, Core War evolvers (+28) |
| S3 | a stated target defines enough: byte cap, frame or latency budget, ceiling, pin, proven optimum | 36 | 13% | Demoscene size-coding, Roofline-first targeting, Racing the beam, Optimal sorting networks by SAT, Teensy ELF and boot-sector minimalism (+31) |
| S17 | the data: weight layout, format, residency, or parameters, while the code stays put | 36 | 13% | Data-oriented design, Learned systems components, Weight surgery as optimization, r1 fish-water-flip: The Hymn Loop, r1 fish-water-flip: Tag-Bit Superblocks (the branch predictor is the specializer) (+31) |

## Surprising cells (empty, or thin versus independence)

| Cell | Means | Kind | Observed | Expected |
|---|---|---|---|---|
| S5=T × S9=T | during the run: the optimizer ships and adapts to the live workload AND inside the loop: human hands on every iteration | thin | 1 | 11.1 |
| S5=T × S14=T | during the run: the optimizer ships and adapts to the live workload AND designed as part of the approach | thin | 1 | 10.2 |
| S9=T × S17=T | inside the loop: human hands on every iteration AND the data: weight layout, format, residency, or parameters, while the code stays put | thin | 1 | 9.9 |
| S6=T × S11=T | chart, grid, graph, diagram, weights, or projections AND one source fanned out to many ISAs, SKUs, or units | empty | 0 | 6.6 |
| S16=T × S17=T | the derivation: proofs, laws, ledgers, traces, and histories kept as executable assets AND the data: weight layout, format, residency, or parameters, while the code stays put | thin | 1 | 5.6 |
| S4=T × S13=T | generate many, then filter by check or timing AND stay general on purpose: interpret, or keep one generic order or form | thin | 1 | 5.2 |

1 more surprising cells (use --top or --per-slice).

## Wildcard stars (3+ `?`; resolve them, they blur distances)

r1 distant-organ: Registrant at the Console (3)

