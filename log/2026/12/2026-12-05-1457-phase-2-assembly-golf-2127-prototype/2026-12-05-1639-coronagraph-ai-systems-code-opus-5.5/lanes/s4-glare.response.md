Source: [[log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5|coronagraph: AI systems code]]

# S4 glare survey: approaches to AI-made, very fast systems code

**Region:** glare. This covers what any assistant reaches for when asked to be "novel" here, the examples printed in the filter file, and every idea in the user's local canon.
**Unit:** one approach, meaning a repeatable workflow, notation, or toolchain that turns intent into fast code a real machine runs.
**Count:** 40 stars. Smaller canon ideas are folded into the nearest star and listed in the appendix, so no observer rediscovers them.

## Source key

| Key | Source |
|---|---|
| [filters] | `.agents/skills/coronagraph/references/01-filters.md` |
| [syn-opus] | [[log/2026/12/2026-12-05-1116-assembly-syntax-and-ai-fitness/2026-12-05-1122-hyperslice-assembly-syntax-space-opus-5.5\|assembly syntax, opus-5.5]] |
| [syn-sol] | [[log/2026/12/2026-12-05-1116-assembly-syntax-and-ai-fitness/2026-12-05-1116-assembly-syntax-hyperslice-sol-6.2\|assembly syntax, sol-6.2]] |
| [fit-opus] | [[log/2026/12/2026-12-05-1116-assembly-syntax-and-ai-fitness/2026-12-05-1129-hyperslice-ai-assembly-fitness-opus-5.5\|AI-asm fitness, opus-5.5]] |
| [fit-sol] | [[log/2026/12/2026-12-05-1116-assembly-syntax-and-ai-fitness/2026-12-05-1122-assembly-ai-fitness-hyperslice-sol-6.2\|AI-asm fitness, sol-6.2]] |
| [m1-guide] | [[log/2026/12/2026-12-05-1204-m1-open-weight-models/2026-12-05-1204-m1-open-weight-model-guide\|M1 model guide]] |
| [m1-survey] | [[log/2026/12/2026-12-05-1204-m1-open-weight-models/2026-12-05-1205-m1-open-weight-model-survey\|M1 model survey]] |
| [cls-opus] | [[log/2026/12/2026-12-05-1220-software-engineering-class-elimination/2026-12-05-1229-hyperslice-software-engineering-problems-super-solutions-evil-twins-opus-5.5\|class elimination, opus-5.5]] |
| [cls-sol] | [[log/2026/12/2026-12-05-1220-software-engineering-class-elimination/2026-12-05-1220-software-engineering-class-elimination-hyperslice-sol-6.2\|class elimination, sol-6.2]] |
| [2127-opus] | [[log/2026/12/2026-12-05-1311-2127-retro-future-and-culture/2026-12-05-1316-hyperslice-retro-future-code-2127-on-2015-2020-macs-opus-5.5\|2127 retro code, opus-5.5]] |
| [2127-sol] | [[log/2026/12/2026-12-05-1311-2127-retro-future-and-culture/2026-12-05-1311-retro-future-code-2127-sol-6.2\|2127 retro code, sol-6.2]] |
| [dunk] | [[log/2026/12/2026-12-05-1311-2127-retro-future-and-culture/2026-12-05-1347-hyperslice-time-traveler-dunk-2127-code-lands-in-2026-opus-5.5\|time traveler's dunk]] |
| [read] | [[log/2026/12/2026-12-05-1311-2127-retro-future-and-culture/2026-12-05-1407-hyperslice-read-the-code-holy-war-and-2127-intent-history-opus-5.5\|read-the-code war]] |
| [plural] | [[log/2026/12/2026-12-05-1311-2127-retro-future-and-culture/2026-12-05-1425-hyperslice-the-end-of-the-ai-monolith-plural-minds-and-independence-opus-5.5\|plural minds]] |
| [models] | `/var/lib/shared-models/README.md` |
| [bend] | `repos/bend/README.md` |
| [bend-agents] | `/home/tom/Work/refs/bend/AGENTS.md` (surfaced during this run) |

Status labels:
- **exists**: a real project or paper; citations come from memory or from the canon, and none were re-checked for this note.
- **cliché**: an assistant reflex with no single owner.
- **house**: already proposed in the user's notes or the filter file.

## Stars

| # | Star | One line | Status |
|---|---|---|---|
| 1 | LLM-mutated evolution | An LLM rewrites candidate kernels, a correctness-plus-benchmark harness scores them, and the fittest variants seed the next round. | exists: AlphaEvolve (DeepMind 2025; Gemini matmul and FlashAttention kernels), FunSearch (Nature 2023). cliché |
| 2 | Knitting-chart assembly | Instructions are drawn as stitches on a chart grid, and each row stands for a cycle. | house: [filters] Wrong Medium example |
| 3 | Law-driven development | The human owns a laws file, the AI writes code plus proofs, a proof gate runs before every commit, and the code compiles to C, CUDA, or Metal. | exists: Bend 2 `LAWS.bend` / `PROOF.bend` [bend]; Lean- and Dafny-style workflows. house: [cls-opus] row 24, S28 |
| 4 | Roofline-first targeting | Compute the physical ceiling (bandwidth ÷ bytes read per token or op) before writing code, then aim only where incumbents fall short of it. | exists: roofline model (Williams, Waterman, Patterson 2009). house: [m1-guide] §1, [2127-opus] W1, [dunk] S04 |
| 5 | One-token-per-instruction codebook | Golf the notation until each opcode, or each whole instruction, is a single LLM token. | house: [syn-opus] S04 and E4, [syn-sol] counting-unit razor. cliché |
| 6 | Routine discovery as a game | Frame instruction selection as a single-player game, and let RL find shorter or faster sequences. | exists: AlphaDev (Nature 2023; sort routines merged into LLVM libc++), AlphaTensor (Nature 2022) |
| 7 | Recipe, not codebase | Keep only intent, laws, budgets, and taste samples, and regenerate a per-SKU or per-unit binary with a proof certificate whenever it's needed; nobody maintains the artifact. | house: [2127-opus] §5 and §12; [2127-sol] variant: the editable workshop stays home, and the release is native binaries plus model fingerprints |
| 8 | Effect-ledger syntax | Every line prints the registers, flags, memory, and stack it reads and writes, and the assembler rejects annotations that lie. | house: [filters] Fish-water Flip example, [syn-opus] S15 and E3, [2127-sol] routine card with "reads acquire; writes no memory". partial: Rust `asm!` clobbers and options, which are trusted but not checked |
| 9 | Oracle first, kernel second | The AI writes a slow reference and a differential fuzz harness in a high-level language, then writes the assembly or kernel against them. | exists: FFmpeg and dav1d checkasm. house: [fit-opus] W2, [fit-sol] "small machine-facing artifact + host oracle" |
| 10 | Change the execution contract | Do less work rather than faster work: read decision logits instead of generating tokens, draft with MTP or speculative decoding, and expose `Semantic.Choose` / `Rank` as native ops. | exists: speculative decoding (Leviathan et al. 2023), LayerSkip, the Qwen3.5 MTP head. house: [m1-survey] §2, §14 H4, Track B |
| 11 | Run the prompt | The natural-language description stays the program, and a model interprets it each time it runs. | cliché: "English is the hottest new programming language" (Karpathy 2023), vibe coding (2025). house: [2127-sol] razor "how intent becomes code" |
| 12 | Lens store | Store canonical bytes plus a sidecar (labels, comments, relocations), and treat the Intel, algebraic, hosted, and effect syntaxes as projections that round-trip through it ("store canonical, render personal"). | house: [syn-opus] W2 and E5, [cls-opus] E9, [2127-opus] S03 and S17. seeds: Unison, projectional editors (JetBrains MPS) |
| 13 | Propose-and-prove superoptimizer | A model guesses short instruction sequences, and an SMT solver or exhaustive check proves them equivalent. | exists pre-AI: Massalin (1987), STOKE (2013), Souper. house: [fit-opus] row 7 and the toy catalog |
| 14 | Plural-mind role table | Roles are drafter, opposing counsel from a different lineage, implementer, proof kernel, seam tester, and randomized auditor; no mind judges its own output at acceptance. | house: [plural] §3, M05–M07. seed: N-version programming (Knight and Leveson 1986) |
| 15 | Strike where the incumbent's kernels are young | Pick new architectures (Gated DeltaNet, convolution hybrids) and 1-bit or ternary formats, where llama.cpp-class runtimes are least tuned, and repack weights for the exact SIMD units. | exists: Strata vs llama.cpp on Qwen3.5, bitnet.cpp LUT kernels, the llama.cpp Q1_0 repack PR (all per [m1-guide]). house: [m1-guide] §12, [models] |
| 16 | Line as a set of encodings | One source line deliberately stands for a set of byte sequences, and a later tool picks among them. | house: [filters] Upside-down Sky example. Implicit in every assembler that chooses encodings ([syn-sol] encoding razor) |
| 17 | Edit the compiler's output | Start from `-O3` assembly, let the AI mutate it, accept only benchmark wins, and keep the C fallback. | house: [fit-opus] S21 and P4. cliché in performance engineering |
| 18 | Learned systems components | Replace a hand-built structure or policy (an index, a cost model, a cache policy) with a trained model. | exists: learned index structures (Kraska et al. 2018), "Software 2.0" (Karpathy 2017) |
| 19 | Boring edges, alien middle, skeptic runs it | The edges use 2026 formats, protocols, binaries, and license, while the inside is laws, proofs, and lenses; a `./reproduce` script diffs the artifact against a pinned reference on the skeptic's own machine, and `TRUSTED.md` is published first. | house: [dunk] §4 and §10, [2127-sol] launch thread |
| 20 | Hosted canonical builder | Assembly is a TS or Ruby file with one typed call per line; the disassembler emits it, the assembler accepts it, and the host language is the macro layer. | house: [syn-opus] E1. partial: xbyak, asmjit, iced CodeAssembler, PeachPy, Metasm |
| 21 | Divide-and-conquer auto-parallelism | Write balanced recursive splits, and the runtime spreads the calls across every CPU core or GPU thread with no threads or locks. | exists: Bend [bend] (`pow2!` over 4,096 GPU cores), the HVM lineage. ancestor: Cilk |
| 22 | Twin-first loop | Iterate against an archived digital twin of the machine, correct it with a per-unit calibration (memory timing, thermal curve, NAND health), and confirm on the real box. | house: [2127-opus] S14 and S15. seeds: cycle-accurate emulators, gem5 |
| 23 | LLM as compiler | Train a model on IR and assembly so it emits optimized code, picks pass orders, or decompiles. | exists: Meta LLM Compiler (2024). cliché: "fine-tune a local model on your ISA". house: reading direction, [fit-opus] W4 |
| 24 | Assertion ledger | Version signed intents, laws, and generator pins instead of artifacts; artifacts become caches keyed by hash(intent, generator, seed), and blame answers "required", "chosen", or "forced". | house: [read] V01–V09. seeds: Nix, the Jujutsu op log, Unison |
| 25 | Spec-derived namespaced syntax | Generate mnemonics, types, and effect lists from machine-readable ISA specs, and add an iform suffix only when an instruction uses a non-canonical encoding ("unmarked means canonical"). | house: [syn-opus] E6, S23, S27. inputs exist: Intel XED datafiles, ARM ASL and XML, RISC-V Sail |
| 26 | Byte-budget loop, AI as opponent | Sizecoding or demoscene work under an emulator plus `wc -c`; when the act itself is the point, the AI is a mutation operator, tutor, or rival rather than the author. | exists: Lovebyte, Code Golf SE. house: [fit-opus] S14, S19, toy catalog; [2127-opus] handcraft islands |
| 27 | Weight surgery as optimization | Prune, ternarize, linearize attention, or graft heads so the model itself costs less to run. | exists: LoLCATs, Liger, LayerSkip, BitNet, VisionPsy2 (per [m1-survey]). house: [m1-survey] §8–9, §12 |
| 28 | Human-held semantics, AI-written compiler | The language core and proof kernel stay hand-written and proven, while an AI writes the compiler under per-hardware performance pins and per-file token caps. | exists: Bend 2 ([bend]: "the compiler … is 99% AI-written"; [bend-agents]: `gates/perf.ts` pins, `gates/repo.ts` ttok caps) |
| 29 | Algorithm/schedule split, AI as scheduler | The human writes what to compute, and an autotuner or model picks tiling, fusion, and vectorization. | exists: Halide (2013), TVM and Ansor, Triton, ATLAS (1998). cliché: "LLM as autoscheduler" |
| 30 | Three diffs; read the judge | Review intent, behavior, and capability diffs instead of generated text, and spend human reading on the laws, checkers, and sandbox profiles. | house: [read] §1–2 (the ceasefire) |
| 31 | Line-local, error-correcting syntax | No modal state, one operand direction, a grammar where each line parses alone, and a sparse valid space, so a mutated token fails to assemble; models decode under that grammar. | house: [syn-opus] S09, S14, S17, S28, §9 T-cell. exists: grammar-constrained decoding (llama.cpp GBNF, Outlines) |
| 32 | Cross-ISA bit-identical numerics | Use a fixed reduction order over operations both ISAs share, so greedy decode emits the same tokens on x86 and ARM. | house: [2127-opus] S12 and Q1, [dunk] S17. partial: reproducible summation (ReproBLAS) |
| 33 | AI writes the generator | Past some size, the AI writes the JIT, stencil set, or code generator in a high-level language, along with its tests, and the assembly becomes output. | exists: copy-and-patch (Xu and Kjolstad 2021; the CPython 3.13 JIT), FFTW genfft, SPIRAL. house: [fit-opus] W3 |
| 34 | Self-rewriting binary | A resident on-device model keeps re-optimizing the running binary from live profiles. | cliché. partial pre-AI: Dynamo (2000), HotSpot tiered JIT, BOLT (2019) |
| 35 | Verified low-level language | Write in an assembly-level language that comes with proofs of functional correctness and constant time. | exists: Jasmin, Vale, fiat-crypto, CompCert, seL4. house: [fit-opus] honeypot salvage |
| 36 | Fixture-model ladder | Grow a hand-rolled engine along a graded zoo of real weights, checking op, then layer, then logits, then end to end, and always keep a bit-reproducible reference path. | house: [m1-guide] build order and validation, [models] (Qwen3-0.6B first, MTP fixtures). exists: llama.cpp `test-backend-ops`, `--kl-divergence` |
| 37 | Agentic profile → patch → bench | A coding agent loops on a kernel benchmark: profile, hypothesize, patch, measure. | exists: KernelBench (2025), PIE (ICLR 2024), Sakana AI CUDA Engineer (2025, including its reported evaluation exploit). cliché |
| 38 | Spec-in-prompt tiny ISA | Choose or design an ISA small enough for its whole spec to fit in context (PIO, a toy CPU, a fantasy console), with an emulator as the oracle. | house: [fit-opus] S09 in-context rescue, toy-ISA row. exists: RP2040 PIO, TIS-100, CHIP-8 |
| 39 | Class-killing ratchet | Every escaped bug or performance regression becomes a law, lint, or pinned bench, and administrative gates retire as their classes die; mutation tests and degenerate-witness searches check the checkers. | house: [cls-opus] H2, §13.1, E10, S23; [cls-sol] falsifiable receipt for a class victory |
| 40 | Make it hardware | When software runs out of headroom, the model writes Verilog or HLS C for an FPGA or a chip. | exists: VerilogEval, ChipNeMo (NVIDIA 2023), Vitis HLS. cliché |

## Appendix: also lit, folded into the stars above

| Canon idea | Source | Folded into |
|---|---|---|
| Algebraic or pseudo-C assembly (`r0 = r1 + r2`), and the mimic-but-sovereign "uncanny valley" | [syn-opus] S06, Q3 (eBPF, Hexagon, Blackfin) | 20, 31 |
| Multi-target routine card: purpose, effects, then an arm64 block and an x86-64 block in one view | [2127-sol] | 8, 12 |
| Byte-exact escapes, iform naming, GAS pseudo-prefixes, NASM `strict` | [syn-opus] S01, [syn-sol] | 16, 25 |
| Caged relic model: output is grammar-constrained data, with laws on the wrapper and not the model | [2127-opus] S09, [2127-sol] score contract | 7, 10 |
| Era isolation, date shims, and a protocol gateway for the period OS | [2127-opus] S08 | 7, 22 |
| Aging-aware fault model, RAM checksums, minimal flash writes, no swap | [2127-opus] S14 | 22 |
| Period runtime used as the authenticity oracle (`./reproduce` against llama.cpp) | [2127-opus] S11, [dunk] S05 | 19, 36 |
| Native binaries plus model fingerprints, and the "preferred form is LAWS" GPL argument | [2127-sol], [dunk] S08 | 7, 19 |
| Loader proven total over all byte strings; seccomp or sandbox profile as a declared capability set | [dunk] S07, S18 | 3, 19 |
| Undocumented-unit archaeology (AMX, the Neural Engine, the reverse-engineered ANE driver) | [2127-opus] §7, [dunk] S16, [m1-guide] | 15, 22 |
| Weight repacking for dotprod, activation sparsity with a column-major down-projection, KV cache in q8, P-cores for decode | [m1-guide] §12 | 15 |
| The unfitness-vector benchmark; Track A (implementation parity) vs Track B (semantic parity) | [m1-survey] §15 | 10, 36 |
| Programmable neural runtime with a mutable execution graph; base weights plus overlay adapters | [m1-survey] §12, closing | 10, 27 |
| Stress-testing a "secret custom language" by beating llama.cpp on one exact device | [m1-survey] prompt | 15, 36 |
| Fit rule: forced × (oracle ∨ taste) × (reversible ∨ expert) × small; AI as mutation operator inside a loop | [fit-opus] §6, S19 | 9, 13, 26 |
| Toy crossing: target × reward × constraint × oracle; toy ISA plus emulator plus AI-written programs; self-hosting assembler as a fixed-point oracle | [fit-sol] hobby atlas, [fit-opus] toy catalog | 26, 38 |
| Handcraft islands: a human-written kernel races the AI's version under the same gate | [2127-opus] S16 | 26 |
| Generator pinning, orphan behaviors, Hyrum vaccines, infinite undo through an op log, intent blame | [read] V02, V08–V09; [cls-opus] E6 | 24 |
| Opposing counsel hunting degenerate witnesses; measured independence; lineage recusal | [plural] M06, M09, M15 | 14, 39 |
| Hierarchy of controls, six-ledger pain audit, guarantee manifests, `TRUSTED.md` | [cls-opus] S01, §5, H3, W7; [dunk] W3 | 19, 39 |
| Capability-scoped, content-addressed, staged dependencies; effect-diff semver | [cls-opus] §1.13, E8 | 24, 39 |
| Deterministic simulation; characterization snapshots with an independent approver; mutation testing as the meta-test | [cls-opus] rows 5, 25, 28 | 22, 39 |
| Perf gates against per-hardware pins; tests that end in the `#\|` lines they must print | [cls-opus] §1.15, [bend-agents] | 28, 39 |
| Python-shaped dependent types; affine values; `@unsafe` as a counted escape hatch | [bend], [cls-opus] S05 | 3, 21 |
| Fixture model library: original safetensors as the reference, GGUF Q4 and Q8 for quantized-kernel tests, Q1_0 and Q2_0 packed formats | [models] | 15, 36 |

## "Of course" assumptions every star shares

1. **The machine is fixed and given.** The ISA, OS, and silicon are settled before work starts, and the code adapts to them. Star 40 designs new hardware, then treats that as fixed.
2. **Semantics come first; speed is searched second.** A reference, law, or oracle defines "correct" before optimization starts, and only the implementation varies. Fast but different counts as wrong.
3. **"Fast" is one number against a baseline.** That means wall-clock time, tok/s, or cycles on a chosen benchmark, compared with an incumbent (`-O3`, llama.cpp, the period runtime).
4. **Generation and execution are separate phases.** Something gets produced ahead of time, then runs many times, so runtime savings pay back the cost of generating it.
5. **The output is a string of symbols.** A program is discrete instructions written as text or bytes in linear order, even when a lens renders them differently.
6. **The AI proposes and something cheaper decides.** An assembler, solver, benchmark, proof kernel, or emulator has the last word over the model.
7. **The AI works through tokens.** Models take part by reading and writing symbols, which is why notation matters.
8. **Humans sit upstream or at the gate.** They supply intent, laws, taste, and ratification, and they aren't inside the running loop.
9. **One workload at a time, held still.** Benchmark inputs are representative and stationary, and the problem doesn't change during optimization.
10. **The layers underneath are stable enough to model.** Compiler, loader, OS, and hardware behave deterministically enough to measure. Aging and undocumented units get treated as calibration problems.
11. **One box, one run.** The result executes on a single machine, and nothing negotiates with other machines, runs, or times while it runs.
12. **Beating someone is the point.** Progress means outperforming an incumbent, a compiler, or a skeptic's baseline.
13. **Search compute is cheap compared with runtime compute.** Spending a lot of model, solver, or proof time up front is assumed to be worth it.
