# Darkness report: approaches to using AI to produce ludicrously high-performance systems code: machine code, assembly, or new syntaxes and notations for systems code

118 stars · 16 slices · 0 glimpses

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

## Least-visited dark sides (aim here; fish-water edges first)

| Slice | Dark side | Stars there | Share | Who lives there |
|---|---|---|---|---|
| S13 | stay general on purpose: interpret, or keep one generic order or form | 6 | 5% | Code golf and golfing languages, APL K Whitney terse code, Vectorized interpretation, Run the prompt, Divide-and-conquer auto-parallelism (+1) |
| S5 | during the run: the optimizer ships and adapts to the live workload | 7 | 6% | Math-spec-to-code generators, JIT and tiered runtime specialization, Minimal hacker ML compiler, Copy-and-patch stencils, Data-centric query compilation (+2) |
| S6 | chart, grid, graph, diagram, weights, or projections | 8 | 7% | Learned systems components, Evolved hardware exploiting physics, Zachtronics assembly games, colorForth and GA144 co-design, Model-based design autocoding (+3) |
| S12 | independent parties push on it: rivals, opposing roles, public boards, outside skeptics | 9 | 8% | Demoscene size-coding, Code golf and golfing languages, Shader golf, Zachtronics assembly games, Core War evolvers (+4) |
| S16 | the derivation: proofs, laws, ledgers, traces, and histories kept as executable assets | 11 | 9% | Verified low-level code and certified compilation, LLMs trained on performance-improving edits, Community speedrun leaderboards, Bootstrapping from a hex seed, Law-driven development (+6) |
| S2 | renegotiated: approximated, redefined, or with no reference at all | 12 | 10% | Demoscene size-coding, Learned systems components, Racing the beam, Evolved hardware exploiting physics, Shader golf (+7) |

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
| S3=T × S6=T | a stated target defines enough: byte cap, frame or latency budget, ceiling, pin, proven optimum AND chart, grid, graph, diagram, weights, or projections | empty | 0 | 0.9 |
| S1=T × S5=T | the machine is chosen, invented, or reshaped too AND during the run: the optimizer ships and adapts to the live workload | empty | 0 | 0.8 |

13 more surprising cells (use --top or --per-slice).

