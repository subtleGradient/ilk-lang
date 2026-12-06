Source: [[log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5|coronagraph: AI systems code]]

# Slices: spectrograph lane

16 binary slices over all 118 stars in [`02-catalog.md`](02-catalog.md), hyperslice-jr style. Heads is the lit (crowded) side on every slice; lit doesn't mean good. Each slice turns one or more "of course" assumptions (O#) into a razor, so its dark side is the negation of that assumption. Placements live in `sky.toml`.

| id | razor | heads (lit) | tails (dark) | heads examples | tails examples |
|---|---|---|---|---|---|
| S1 | machine (O1) | the machine is fixed and given; code bends to it | the machine is chosen, invented, or reshaped too | LLMs trained on compiler IR and assembly; Differential testing and fuzzing gate; Singeli SIMD metaprogramming; Recipe not codebase (+100 more) | LLM writes HLS or Verilog; Fantasy-console token budgets; Gate-up curricula; Hardware construction languages; Golden-model co-simulation (+9 more) |
| S2 | behavior (O2) | preserved: equivalent to a reference, exactly or within tolerance | renegotiated: approximated, redefined, or with no reference at all | Superoptimization; Hand-written assembly for the hot path; Bitslicing; One-token-per-instruction codebook (+102 more) | Learned systems components; Evolved hardware exploiting physics; Bytebeat; Change the execution contract; Strike where incumbent kernels are young (+7 more) |
| S3 | finish line (O3, O16, O18) | none stated: faster or smaller is simply better | a stated target defines enough: byte cap, frame or latency budget, ceiling, pin, proven optimum | Agentic kernel benchmark loop; GPU kernel languages; Undocumented GPU ISA hacking; Lens store (+101 more) | Racing the beam; Teensy ELF and boot-sector minimalism; PPA design-space closure loops; Wire-to-wire measurement and replay; Human-held semantics AI-written compiler (+8 more) |
| S4 | how candidates arise (O4) | construct one: derive, solve, prove, or craft it by reasoning | generate many, then filter by check or timing | Roofline-first targeting; AI-assisted translation and lifting; One-person whole systems; Lens store (+80 more) | LLM-driven evolutionary search; Tensor compilers with learned cost models; Community speedrun leaderboards; Oracle first kernel second; Human-held semantics AI-written compiler (+28 more) |
| S5 | when it is optimized (O5, O19) | before ship: the artifact and the workload are frozen | during the run: the optimizer ships and adapts to the live workload | ML-guided compiler heuristics; LLMs trained on performance-improving edits; Top-down microarchitecture analysis; Edit the compiler's output (+106 more) | Data-centric query compilation; Run the prompt; Self-rewriting binary; JIT and tiered runtime specialization; Minimal hacker ML compiler (+2 more) |
| S6 | form of the program (O6) | linear text or bytes in files | chart, grid, graph, diagram, weights, or projections | Profile-guided and post-link optimization; Agentic coding CLI in the repo; Hardware construction languages; Divide-and-conquer auto-parallelism (+105 more) | Knitting-chart assembly; Lens store; Learned systems components; Evolved hardware exploiting physics; colorForth and GA144 co-design (+3 more) |
| S7 | sequence (O7) | correct first, fast later as a separate pass | performance shapes the design from the first line | Math-spec-to-code generators; Optimal sorting networks by SAT; Bit-true fixed-point conversion; Cross-ISA bit-identical numerics (+91 more) | Teensy ELF and boot-sector minimalism; APL K Whitney terse code; Data-centric query compilation; FPGA tick-to-trade pipelines; Roofline-first targeting (+18 more) |
| S8 | scope (O8) | local: a few hot spots, kernels, or routines | global: whole program, layout, system, or stack | LLM writes HLS or Verilog; GOAL Lisp with inline vector assembly; Strike where incumbent kernels are young; LLM-driven evolutionary search (+58 more) | Racing the beam; Bytebeat; Minimal hacker ML compiler; Wire-to-wire measurement and replay; Human-held semantics AI-written compiler (+51 more) |
| S9 | human seat (O9) | outside the loop: humans set it up or ratify it | inside the loop: human hands on every iteration | Learned throughput models; Model-based design autocoding; Divide-and-conquer auto-parallelism; Agentic kernel benchmark loop (+71 more) | Hardware-aware algorithm redesign; New systems languages; Singeli SIMD metaprogramming; One-person whole systems; Knitting-chart assembly (+38 more) |
| S10 | substrate (O11) | trusted as given: toolchain, OS, hardware, timers | distrusted: proven, audited, bypassed, rebuilt, or pinned deterministic | Partial evaluation and whole-program specialization; Core War evolvers; One-token-per-instruction codebook; Superoptimization (+93 more) | One-person whole systems; Kernel-bypass busy-poll hot path; Twin-first loop; Verified low-level code and certified compilation; Gate-up curricula (+16 more) |
| S11 | targets (O12) | one build for one box | one source fanned out to many ISAs, SKUs, or units | Expression-template codegen; Undocumented GPU ISA hacking; Oracle first kernel second; Equality saturation (+97 more) | Minimal hacker ML compiler; Twin-first loop; Cross-ISA bit-identical numerics; Math-spec-to-code generators; Assembly-emitting generator scripts (+12 more) |
| S12 | parties (O12) | one author or team | independent parties push on it: rivals, opposing roles, public boards, outside skeptics | Portable SIMD notation; Undocumented GPU ISA hacking; Oracle first kernel second; LLM-driven evolutionary search (+105 more) | Shader golf; Zachtronics assembly games; Community speedrun leaderboards; Strike where incumbent kernels are young; Demoscene size-coding (+4 more) |
| S13 | generality (O14) | specialize: bake in everything known before the run | stay general on purpose: interpret, or keep one generic order or form | Assembly-emitting generator scripts; Microcode tinkering; Lens store; Demoscene size-coding (+108 more) | Code golf and golfing languages; APL K Whitney terse code; Vectorized interpretation; Run the prompt; Divide-and-conquer auto-parallelism; Cross-ISA bit-identical numerics |
| S14 | notation (O15) | inherited: an existing language, IR, or ISA syntax | designed as part of the approach | Bytebeat; Kernel-bypass busy-poll hot path; Class-killing ratchet; JIT and tiered runtime specialization (+75 more) | Fantasy-console token budgets; colorForth and GA144 co-design; One-token-per-instruction codebook; Human-held semantics AI-written compiler; Math-spec-to-code generators (+34 more) |
| S15 | who authors the space (O13) | humans author the space; search or people explore inside it | a learned or evolved process authors what gets proposed | Core War evolvers; Model-based design autocoding; Weight surgery as optimization; Tensor compilers with learned cost models (+91 more) | Run the prompt; Human-held semantics AI-written compiler; LLMs trained on compiler IR and assembly; LLM writes HLS or Verilog; AI-assisted translation and lifting (+17 more) |
| S16 | what is kept (O10, O17) | the winner; the know-how stays in heads, docs, and code | the derivation: proofs, laws, ledgers, traces, and histories kept as executable assets | Evolved hardware exploiting physics; PPA design-space closure loops; Spec-derived namespaced syntax; Data-oriented design (+103 more) | Law-driven development; Boring edges alien middle with reproduce; Assertion ledger; Class-killing ratchet; LLMs trained on performance-improving edits (+6 more) |

## Counts

| id | H | T | ? |
|---|---|---|---|
| S1 | 104 | 14 | 0 |
| S2 | 106 | 12 | 0 |
| S3 | 105 | 13 | 0 |
| S4 | 84 | 33 | 1 |
| S5 | 110 | 7 | 1 |
| S6 | 109 | 8 | 1 |
| S7 | 95 | 23 | 0 |
| S8 | 62 | 56 | 0 |
| S9 | 75 | 43 | 0 |
| S10 | 97 | 21 | 0 |
| S11 | 101 | 17 | 0 |
| S12 | 109 | 9 | 0 |
| S13 | 112 | 6 | 0 |
| S14 | 79 | 39 | 0 |
| S15 | 95 | 22 | 1 |
| S16 | 107 | 11 | 0 |

## Unresolved placements (`?`)

- Algorithm-schedule separation (S4): the schedule is written by a human, a search, or a model, by design.
- Verified peephole rewrites (S15): rules come from humans (Alive) or from a model (LLM-plus-Alive2).
- Partial evaluation and whole-program specialization (S5): Truffle specializes at run time; Stalin ahead of time.
- Gate-up curricula (S6): Nand2Tetris HDL is text; *Turing Complete* is drawn circuits.

Swapped so heads is lit: S4.

## Slices added in round 1 by the spectroscopist (see [06-decay-r1.md](06-decay-r1.md), New slices)

| ID | Razor | Heads (lit) | Tails (dark) |
|---|---|---|---|
| S17 | what the optimizer edits | the instructions: code, schedule, or compiler output | the data: weight layout, format, residency, or parameters, while the code stays put |
| S18 | physics of fast | time on a cool, unthrottled machine; heat, power, and energy left out | heat, power, or energy is in the objective: sustained under throttling, per watt, or per joule |

## Slices added in round 2 by the spectroscopist (see [06-decay-r2.md](06-decay-r2.md), New slices)

| ID | Razor | Heads (lit) | Tails (dark) |
|---|---|---|---|
| S19 | who serves whom | the machine serves people: it drafts, searches, or measures, and a person or a person's rule decides | people serve the machine: a model, search, game, or the hardware sets the task; people generate, execute, fill in, or guess; the machine decides what is kept |
| S20 | where the code lives | the code ships as its own artifact, apart from the data it processes | the code is carried inside, or compiled from, the particular data it processes: the archive, stream, or model file brings or becomes its own code |
