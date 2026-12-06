Source: [[log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5|coronagraph: AI systems code]]

# Catalog: bright stars of AI approaches to fast systems code

The controller merged four surveyor lanes: canon (c, 40 entries), fringe (f, 45), neighbors (n, 38), and glare
(g, 40). The raw responses are in `lanes/s*-*.response.md`. Of the 163 entries, true duplicates were merged,
which leaves **118 stars**. Near neighbors are kept apart on purpose.

- **Count** is the number of surveyors who found the star.
- "n(noted)" means the neighbors lane listed the star in its unnumbered appendix rather than as a numbered star.
- Star names are the `sky.toml` keys. Use them exactly.

## Stars

| # | Star | One line | Found by | Count |
|---|---|---|---|---|
| 1 | LLMs trained on compiler IR and assembly | Models pretrained or fine-tuned on LLVM IR and asm predict flags, emulate passes, emit code, or decompile. Meta LLM Compiler 2024; LLM4Decompile. | c, f, n, g | 4 |
| 2 | RL instruction-level discovery | An agent plays an "assembly game" to find shorter or faster routines that get merged upstream. AlphaDev in libc++ (2023); AlphaTensor. | c, f, n, g | 4 |
| 3 | Verified low-level code and certified compilation | A verified compiler, or assembly-level code that carries proofs (constant time, functional correctness), with LLMs now drafting the specs and proofs. CompCert, Jasmin, Vale, fiat-crypto, CakeML. | c, f, n, g | 4 |
| 4 | Superoptimization | Exhaustive or stochastic search for the shortest or fastest equivalent instruction sequence. Massalin 1987; STOKE 2013; Souper. | c, f, n | 3 |
| 5 | Equality saturation | Put every equivalent form into an e-graph and extract the cheapest. egg; Cranelift aegraphs; Herbie. | c, f, n | 3 |
| 6 | LLM-driven evolutionary search | An LLM proposes code mutations, an evaluator scores them, and an archive keeps the winners. FunSearch; AlphaEvolve; OpenEvolve. | c, f, g | 3 |
| 7 | Agentic kernel benchmark loop | An agent writes a kernel, checks it against a reference, times it, and iterates. KernelBench; Sakana AI CUDA Engineer (whose results turned out to be reward hacking); PIE-style loops. | c, f, g | 3 |
| 8 | Algorithm-schedule separation | Write what to compute once, and let a human, a search, or a model write how (tiling, fusion, vectorization). Halide; TVM TE; Exo. | c, n, g | 3 |
| 9 | Demoscene size-coding | 4k/64k intros under compressing linkers, and a byte-budget loop with the AI as mutation operator or rival. Crinkler; kkrunchy; Lovebyte. | f, n, g | 3 |
| 10 | Verified peephole rewrites | Propose IR rewrite rules and accept only those an SMT checker proves. Alive and Alive2; LLM-plus-Alive2 work. | c, n | 2 |
| 11 | Solver-aided synthesis and sketching | A human writes holes and a solver fills them, or the solver handles register allocation and scheduling optimally. Sketch; Rosette; Unison. | c, f | 2 |
| 12 | Genetic improvement of software | Mutate existing code and keep variants that pass the tests and run faster. Langdon & Harman 2015. | c, f | 2 |
| 13 | ML-guided compiler heuristics | Replace inlining, register-allocation, or pass-order heuristics with trained policies. MLGO; Milepost; CompilerGym. | c, n | 2 |
| 14 | Tile-level kernel DSL | Write kernels at the block or tile level in a Python-embedded language, often as the LLM's target. Triton; Pallas; ThunderKittens; TileLang. | c, n | 2 |
| 15 | Ask the chatbot to rewrite the loop | Paste a function into a chat and ask for AVX2 or NEON intrinsics, or accept the autocomplete. Copilot; ChatGPT. | c, f | 2 |
| 16 | Profile-guided and post-link optimization | Feed real profiles into layout, inlining, and branch decisions, or relayout the finished binary. PGO; AutoFDO; BOLT; Propeller. | c, n | 2 |
| 17 | Machine descriptions and generated selectors | Describe the ISA declaratively and generate the selector, scheduler, and encoder from it. TableGen; GCC .md; ISLE; BURG. | c, n | 2 |
| 18 | Roofline-first targeting | Compute the physical ceiling before writing code, and aim only where incumbents fall short of it. Williams et al. 2009. | n, g | 2 |
| 19 | Folklore trick catalogs | Recall branchless, bit-level, and legendary tricks instead of deriving them. *Hacker's Delight*; Bit Twiddling Hacks; HAKMEM; fast inverse square root. | c, f | 2 |
| 20 | Data-oriented design | Lay out memory for cache and prefetch first (SoA, hot/cold split), and compile a restricted subset to SIMD. Acton; Drepper; Unity Burst. | c, n | 2 |
| 21 | Hardware-aware algorithm redesign | A human expert rethinks the algorithm around the memory hierarchy and SIMD width. FlashAttention; simdjson; vqsort; BLIS. | c, f | 2 |
| 22 | Empirical autotuning | Generate parameterized variants, time each one on the target, and keep the fastest. ATLAS; OpenTuner; CLTune. | c, n | 2 |
| 23 | Math-spec-to-code generators | Express the problem as algebra and let a rewriting system derive the code, with a runtime planner. SPIRAL; FFTW genfft and planner. | c, n | 2 |
| 24 | Tensor compilers with learned cost models | Search schedule spaces guided by a trained performance predictor. TVM, AutoTVM, Ansor, MetaSchedule; XLA. | c, n | 2 |
| 25 | Polyhedral loop optimization | Model loop nests as integer polyhedra and solve for legal, locality-maximizing transforms. Pluto; Polly; isl. | c, n | 2 |
| 26 | JIT and tiered runtime specialization | Compile at runtime from observed types, values, and hot traces, then promote tiers. HotSpot; V8; LuaJIT; PyPy; Umbra adaptive. | c, n | 2 |
| 27 | Differential testing and fuzzing gate | Run optimized code against a reference or another compiler on random inputs; any mismatch is a bug. Csmith; EMI; OSS-Fuzz. | c, n(noted) | 2 |
| 28 | Learned systems components | Replace a hand-built index, cost model, or policy with a trained model. Learned indexes (Kraska 2018); Software 2.0. | f, g | 2 |
| 29 | Racing the beam | Cycle-exact code in lockstep with display hardware. Atari 2600; C64; *Racing the Beam*. | f, n | 2 |
| 30 | LLM writes HLS or Verilog | When software runs out of headroom, the model writes HLS C or RTL for an FPGA or chip. Vitis HLS; ChipNeMo; VerilogEval. | n, g | 2 |
| 31 | Partial evaluation and whole-program specialization | Specialize an interpreter against a known program (Futamura), or trade compile time for run time without limit. Truffle/Graal; LMS; Stalin Scheme. | f, n | 2 |
| 32 | Trust the optimizing compiler | Portable C, C++, or Rust with -O3 -march=native and LTO. | c | 1 |
| 33 | Hand-written assembly for the hot path | Keep the program in C, and hand-write the inner loops per ISA. FFmpeg; x264; dav1d; glibc. | c | 1 |
| 34 | Intrinsics as half-assembly | SIMD instructions as C calls; the compiler allocates registers and schedules. immintrin.h; arm_neon.h. | c | 1 |
| 35 | Portable SIMD notation | Write vector code once and lower it to many ISAs. ISPC; Highway; xsimd; std::simd. | c | 1 |
| 36 | GPU kernel languages | An explicit SPMD dialect of C for accelerators. CUDA; OpenCL; HIP; Metal. | c | 1 |
| 37 | Assembly-emitting generator scripts | A host-language script prints the assembly for many ISAs and variants. perlasm; PeachPy; Xbyak; AsmJit. | c | 1 |
| 38 | Expression-template codegen | Compile-time metaprogramming builds fused kernels from algebraic expressions. Eigen; Blaze; CUTLASS and CuTe. | c | 1 |
| 39 | Measure-inspect-tweak loop | Profile, read the generated assembly, look up latencies, adjust, and repeat. perf; Godbolt; uops.info; Agner Fog. | c | 1 |
| 40 | Multi-level IR dialect stacks | Progressive lowering through domain IRs down to machine code. MLIR; IREE; Mojo. | c | 1 |
| 41 | New systems languages | Zero-cost control with new syntax, safety, or compile-time evaluation. Rust; Zig comptime; Mojo; Odin; Jai. | c | 1 |
| 42 | Learned throughput models | A neural network predicts basic-block cycles in place of a simulator. Ithemal; BHive; Granite. | c | 1 |
| 43 | LLMs trained on performance-improving edits | Fine-tune on before-and-after pairs of human speedups. PIE (ICLR 2024). | c | 1 |
| 44 | Agentic coding CLI in the repo | A terminal agent edits, builds, benchmarks, and reads profiles in a loop. Claude Code; Codex CLI; Aider; OpenCode. | c | 1 |
| 45 | Local open-weight code models in the loop | A downloaded code model on your own machine as the generator: private, free per call, offline. Qwen-Coder; DeepSeek-Coder; via llama.cpp or Ollama. | c | 1 |
| 46 | AI-assisted translation and lifting | Port slow or unsafe code to fast or safe code, or lift binaries to source, with a model doing most of it. c2rust; DARPA TRACTOR; LLM4Decompile. | c | 1 |
| 47 | Optimal sorting networks by SAT | Prove the minimal comparator network for small n and emit branchless min/max code. Codish et al. 2014. | f | 1 |
| 48 | Evolved hardware exploiting physics | A GA configures one FPGA to rely on its own analog quirks. Thompson 1996. | f | 1 |
| 49 | LLM emits raw machine-code bytes | The model writes a working ELF or boot sector byte by byte, with no assembler. A stunt cliché. | f | 1 |
| 50 | Code golf and golfing languages | Minimize bytes, with notations built to compress intent. Jelly; 05AB1E; x86 machine-code golf. | f | 1 |
| 51 | Teensy ELF and boot-sector minimalism | Hand-overlap headers and code until a whole system fits in 512 bytes. Raiter; sectorlisp; BootOS. | f | 1 |
| 52 | Shader golf | Whole GPU scenes from signed-distance functions in a few hundred characters. Shadertoy; twigl. | f | 1 |
| 53 | Bytebeat | Music from one C expression in t: integer arithmetic as an instrument. viznut 2011. | f | 1 |
| 54 | Fantasy-console token budgets | Optimize under PICO-8's token cap or Uxn's tiny ROMs. | f | 1 |
| 55 | Zachtronics assembly games | Invented assemblies with global histograms of cycles, size, and cost. TIS-100; SHENZHEN I/O; EXAPUNKS. | f | 1 |
| 56 | Core War evolvers | Programs fight in shared memory, and evolvers breed warriors. Dewdney 1984. | f | 1 |
| 57 | Gate-up curricula | Climb from NAND to an ISA to a compiler, optimizing each layer. Nand2Tetris; *Turing Complete*. | f | 1 |
| 58 | qhasm portable assembly | Register-allocating assembly notation (`r = s + t`) for hand-tuned crypto. Bernstein 2007. | f | 1 |
| 59 | Singeli SIMD metaprogramming | A DSL generating SIMD kernels across ISAs, built for CBQN. | f | 1 |
| 60 | APL K Whitney terse code | Dense array notation and single-page interpreters that run fast because they fit in cache. k; kdb+; BQN; Uiua. | f | 1 |
| 61 | colorForth and GA144 co-design | Language and silicon co-designed by one person. Chuck Moore. | f | 1 |
| 62 | GOAL Lisp with inline vector assembly | S-expressions with inline PS2 vector assembly; macros as the assembler's metalanguage. Naughty Dog; SBCL define-vop. | f | 1 |
| 63 | Mov-only and weird-machine compilation | Target one instruction, or scavenged gadgets, as a Turing-complete machine. movfuscator; ROP. | f | 1 |
| 64 | Optimizing Brainfuck compilers | Pattern-match idioms into machine code as a hobby optimizer benchmark. bfc; esotope. | f | 1 |
| 65 | Bitslicing | Transpose the data so one register runs 64 one-bit circuits. Biham 1997. | f | 1 |
| 66 | Undocumented GPU ISA hacking | Write SASS directly or use undocumented hints to beat vendor libraries. maxas; CuAssembler; DeepEP. | f | 1 |
| 67 | Microcode tinkering | Write and load custom CPU microcode. EntrySign (2025); K8/K10 reverse engineering. | f | 1 |
| 68 | Community speedrun leaderboards | Public record-chasing as an R&D lab. modded-nanogpt; 1BRC; FFmpeg asm lessons. | f | 1 |
| 69 | Bootstrapping from a hex seed | Rebuild a whole toolchain from a few hundred auditable bytes. stage0; GNU Mes; live-bootstrap. | f | 1 |
| 70 | One-person whole systems | One author designs the OS, compiler, and language as one small, fast object. TempleOS; Oberon; Collapse OS; Cosmopolitan and llamafile. | f | 1 |
| 71 | Minimal hacker ML compiler | A tiny codebase with BEAM-search autotuning over generated kernels. tinygrad. | f | 1 |
| 72 | Copy-and-patch stencils | Precompile C snippets with holes and stitch the machine code together at runtime. Xu & Kjolstad 2021; CPython JIT. | f | 1 |
| 73 | Top-down microarchitecture analysis | Bucket counter stalls by frontend, backend, bad speculation, and retiring, then fix the dominant one. Yasin 2014; toplev. | n | 1 |
| 74 | Static throughput simulators as oracle | Estimate cycles per block without running it, as a cheap inner fitness. llvm-mca; uiCA; OSACA. | n | 1 |
| 75 | Hardware construction languages | A host-language program elaborates parameterized hardware. Chisel; SpinalHDL; Clash; Amaranth. | n | 1 |
| 76 | PPA design-space closure loops | RL or Bayesian search over synthesis and place-and-route knobs. DSO.ai; Cerebrus; OpenROAD. | n | 1 |
| 77 | Formal equivalence checking across levels | Prove the optimized netlist matches the reference RTL after each transform. Conformal LEC; Formality; eqy. | n | 1 |
| 78 | Golden-model co-simulation | Run the fast design in lockstep against a slow trusted model under constrained-random stimulus. UVM; Verilator; Spike lockstep. | n | 1 |
| 79 | Model-based design autocoding | Draw the algorithm as dataflow, autogenerate embedded C, and certify the generator. Simulink Embedded Coder; SCADE KCG. | n | 1 |
| 80 | Bit-true fixed-point conversion | Convert a float reference to Q-format and check it bit-exact or by SNR. Fixed-Point Designer; ap_fixed. | n | 1 |
| 81 | Linear assembly with VLIW optimizer | Write unscheduled register-level code and let a tool software-pipeline and pack slots. TI C6000 .sa; Hexagon. | n | 1 |
| 82 | Vendor-tuned primitive libraries | Call hand-tuned FFT, FIR, and GEMM primitives and optimize only the glue. MKL; IPP; CMSIS-DSP; cuBLAS. | n | 1 |
| 83 | Frame-budget instrumentation | A millisecond budget per system per frame, enforced with captures. Tracy; PIX; Unreal Insights. | n | 1 |
| 84 | Data-centric query compilation | Compile each query plan to fused tight loops via LLVM. HyPer; Umbra; Spark Tungsten. | n | 1 |
| 85 | Vectorized interpretation | Interpret operators over cache-sized column batches instead of compiling. MonetDB/X100; DuckDB; Velox. | n | 1 |
| 86 | Kernel-bypass busy-poll hot path | Take the OS out of the data path: user-space NIC, isolated cores, no syscalls. DPDK; OpenOnload; isolcpus. | n | 1 |
| 87 | Wire-to-wire measurement and replay | Hardware timestamps at ingress and egress, replayed market data, release gates on latency percentiles. | n | 1 |
| 88 | FPGA tick-to-trade pipelines | Parsing, risk, and order generation in FPGA logic; software only on the slow path. | n | 1 |
| 89 | Knitting-chart assembly | Instructions drawn as stitches on a chart grid, with one row per cycle. Filter example. | g | 1 |
| 90 | Law-driven development | The human owns `LAWS.bend`; the AI writes code and `PROOF.bend`; a proof gate runs before every commit. Bend 2. | g | 1 |
| 91 | One-token-per-instruction codebook | Golf the notation until each opcode or instruction is a single LLM token. | g | 1 |
| 92 | Recipe not codebase | Keep intent, laws, budgets, and taste, and regenerate per-SKU binaries with proof certificates. 2127 notes. | g | 1 |
| 93 | Effect-ledger syntax | Every line prints what it reads and writes, and the assembler rejects annotations that lie. | g | 1 |
| 94 | Oracle first kernel second | The AI writes the slow reference and differential harness first, then the kernel. checkasm. | g | 1 |
| 95 | Change the execution contract | Do less work: read decision logits, draft with MTP or speculative decoding, add semantic ops. | g | 1 |
| 96 | Run the prompt | The natural-language description stays the program, and a model interprets it every time. | g | 1 |
| 97 | Lens store | Canonical bytes plus a sidecar; every syntax is a round-tripping projection. | g | 1 |
| 98 | Propose-and-prove sequences | A model guesses short instruction sequences and an SMT check proves them equivalent. | g | 1 |
| 99 | Plural-mind role table | Drafter, opposing counsel from another lineage, implementer, kernel, seam tester, and auditor; nobody self-judges. | g | 1 |
| 100 | Strike where incumbent kernels are young | Target new architectures and 1-bit or ternary formats, and repack weights for the exact SIMD units. | g | 1 |
| 101 | Line as a set of encodings | One source line deliberately denotes a set of byte sequences; a later tool picks. Filter example. | g | 1 |
| 102 | Edit the compiler's output | Start from -O3 assembly, let the AI mutate it, accept only benchmark wins, and keep the C fallback. | g | 1 |
| 103 | Boring edges alien middle with reproduce | 2026 formats at the edges, laws and proofs inside, and `./reproduce` plus `TRUSTED.md` for the skeptic. | g | 1 |
| 104 | Hosted canonical builder | Assembly as a TS or Ruby file with one typed call per line, round-tripping through the disassembler. | g | 1 |
| 105 | Divide-and-conquer auto-parallelism | Balanced recursive splits that the runtime spreads over every core with no threads or locks. Bend/HVM; Cilk. | g | 1 |
| 106 | Twin-first loop | Iterate on an archived digital twin with per-unit calibration, then confirm on the real box. | g | 1 |
| 107 | Assertion ledger | Version signed intents, laws, and generator pins; artifacts are caches; blame answers required, chosen, or forced. | g | 1 |
| 108 | Spec-derived namespaced syntax | Mnemonics, types, and effects generated from XED, ASL, or Sail data, with "unmarked means canonical". | g | 1 |
| 109 | Weight surgery as optimization | Prune, ternarize, linearize attention, or graft heads so the model costs less to run. | g | 1 |
| 110 | Human-held semantics AI-written compiler | Hand-proven language core; an AI-written compiler under per-hardware performance pins and per-file token caps. Bend 2. | g | 1 |
| 111 | Three diffs read the judge | Review intent, behavior, and capability diffs, and read the checkers rather than the generated code. | g | 1 |
| 112 | Line-local error-correcting syntax | No modal state, one direction, each line parses alone, and a sparse valid space with grammar-constrained decoding. | g | 1 |
| 113 | Cross-ISA bit-identical numerics | A fixed reduction order over shared operations gives identical greedy tokens on x86 and ARM. | g | 1 |
| 114 | AI writes the generator | Past some size, the AI writes the JIT, stencil set, or code generator, and the assembly becomes output. | g | 1 |
| 115 | Self-rewriting binary | A resident on-device model keeps re-optimizing the running binary from live profiles. Cliché; Dynamo. | g | 1 |
| 116 | Fixture-model ladder | Grow an engine along a graded zoo of real weights, checking op, layer, logits, then end to end, with a reference path kept. | g | 1 |
| 117 | Spec-in-prompt tiny ISA | An ISA small enough for its whole spec to fit in context, with an emulator as oracle. PIO; TIS-100; CHIP-8. | g | 1 |
| 118 | Class-killing ratchet | Every escaped bug or regression becomes a law, lint, or pinned bench, and gates retire as classes die. | g | 1 |

## Merges made

| Merged star | Surveyor entries |
|---|---|
| LLMs trained on compiler IR and assembly | c32, f12, n5, g23 |
| RL instruction-level discovery | c30, f4, n17, g6 |
| Verified low-level code and certified compilation | c39, f31, n38, g35 |
| Superoptimization | c23, f1, f2, f3, n1 |
| Equality saturation | c25, f8, n3 |
| LLM-driven evolutionary search | c31, f5, g1 |
| Agentic kernel benchmark loop | c34, f11, g37 |
| Algorithm-schedule separation | c16, n11, g29 |
| Demoscene size-coding | f16, n30, g26 |
| Folklore trick catalogs | c11, f34, f35 |
| Tile-level kernel DSL | c18, n16 |
| Partial evaluation and whole-program specialization | f44, n33 |
| LLM writes HLS or Verilog | n18, g40 |
| Others with count 2 | the two entries named in their row |

Near neighbors deliberately kept apart:

- Superoptimization vs Propose-and-prove sequences
- Assembly-emitting generator scripts vs Hosted canonical builder vs AI writes the generator
- JIT vs Copy-and-patch stencils vs Self-rewriting binary
- Measure-inspect-tweak loop vs Top-down analysis vs Static throughput simulators vs Learned throughput models
- Hardware-aware algorithm redesign vs Data-oriented design
- Code golf vs One-token-per-instruction codebook

## "Of course" assumptions (merged)

| # | Assumption | Found by |
|---|---|---|
| O1 | The machine is fixed and given, and the code bends to the hardware. | c2, f2, n3, g1 |
| O2 | A slow trusted reference defines "correct", and correctness means equivalence (bit-exact or within tolerance). | c1, c8, f3, n1, n11, g2 |
| O3 | "Fast" is one scalar, measured on a representative benchmark on one machine. | c5, f1, f11, n2, g3 |
| O4 | Generate, then filter. Search compute is cheap compared with the run-time payoff. | c7, f4, f5, n4, g6, g13 |
| O5 | Optimization happens before deployment. The optimizer isn't shipped, and the artifact is static. | c10, f6, n9, g4 |
| O6 | Code is a linear string of symbols in files. | c3, f7, n10, g5 |
| O7 | Intent and correctness come first, and speed is a separate later pass. | c9, n5, g2 |
| O8 | A few hot spots dominate. | c6, n7 |
| O9 | Humans read, maintain, admire, or ratify the result, and they sit upstream or at the gate, never inside the loop. | c11, f8, g8 |
| O10 | Performance knowledge lives in documents, craft, and named heroes. | c12, f9, n13 |
| O11 | The toolchain and layers underneath are trusted, stable, and deterministic enough to measure. | c4, c14, n12, g10 |
| O12 | One program, one owner, one build, one box. | c13, g11 |
| O13 | Humans author the language, the rules, and the search space, and machines explore inside it. | n8 |
| O14 | Specialization beats generality: the more known before run time, the faster. | n6 |
| O15 | AI takes part through tokens, so notation matters. | g7 |
| O16 | Scarcity is a chosen game, not a condition. | f10 |
| O17 | The winning artifact outlives its derivation, and the search trace is disposable. | f12 |
| O18 | Faster needs no justification, and beating an incumbent is the point. | f13, g12 |
| O19 | One workload, held still while you optimize. | g9 |
