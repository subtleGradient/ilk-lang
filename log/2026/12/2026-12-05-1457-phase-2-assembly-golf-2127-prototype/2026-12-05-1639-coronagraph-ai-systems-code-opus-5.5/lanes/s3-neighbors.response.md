Source: [[log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5|coronagraph: AI systems code]]

# S3 neighbors: bright stars from professions that do the same job under another name

Lane: neighbors. Category: approaches to using AI to produce very high-performance systems code. Unit: one repeatable workflow, notation, or toolchain that turns intent into fast code a real machine runs. This lane only catalogs. It does not rank or invent.

Status key: **exists** = documented practice or tool (citation from memory, not re-verified in this lane). **cliché** = the first thing anyone says when they hear "AI plus fast code". A star can be both.

## Stars (38)

### Compiler engineering

1. **Superoptimization**: exhaustively or stochastically search instruction sequences for the shortest or fastest one equivalent to a target sequence. Exists: Massalin 1987; STOKE (Schkufza, Sharma, Aiken 2013); Souper for LLVM IR (Sasnauskas et al. 2017).
2. **Verified peephole rewrite synthesis**: propose local IR rewrite rules (now often LLM-proposed), then accept only those an SMT checker proves correct. Exists: Alive / Alive2 (Lopes et al. 2015, 2021); LLM-plus-Alive2 papers 2024–25.
3. **Equality saturation**: put all equivalent program forms into an e-graph, then extract the cheapest one under a cost function. Exists: egg (Willsey et al. 2021); Cranelift aegraphs and ISLE; Herbie for floating-point.
4. **Learned pass ordering and heuristics**: swap hand-written compiler heuristics (inlining, register allocation, phase ordering) for RL or ML policies trained on code size and speed. Exists: MLGO in LLVM (Trofin et al. 2021); CompilerGym (Cummins et al. 2022).
5. **IR-trained foundation models for compilers**: pretrain models on LLVM IR and assembly so they can predict flags, emulate passes, and disassemble. Exists: Meta LLM Compiler (Cummins et al. 2024).
6. **Post-link profile-guided layout**: record real execution profiles, then reorder functions and basic blocks in the finished binary for i-cache and branch locality. Exists: PGO/FDO in GCC and LLVM; BOLT (Panchenko et al. 2019); Propeller.
7. **Declarative instruction-selection descriptions**: write the target machine as pattern tables and let a generator emit the code generator. Exists: LLVM TableGen; GCC machine descriptions (.md); Cranelift ISLE.

### HPC performance engineering

8. **Roofline-guided tuning**: put each kernel on an arithmetic-intensity vs. bandwidth plot to tell whether to optimize compute or data movement. Exists: Williams, Waterman, Patterson 2009 (CACM).
9. **Top-down microarchitecture analysis**: sort hardware-counter stalls into frontend, backend, bad-speculation, and retiring buckets, then fix the dominant bucket. Exists: Yasin 2014; Intel VTune; Linux `perf` / `toplev`.
10. **Static throughput simulators as a cheap oracle**: estimate cycles per iteration for a basic block without running it, and use that as a fast inner fitness. Exists: llvm-mca, IACA, uiCA, OSACA, uops.info tables.
11. **Algorithm/schedule separation**: write *what* to compute in one language and *how* to tile, vectorize, and parallelize it in a separate schedule language that humans, search, or AI can rewrite. Exists: Halide (Ragan-Kelley et al. 2013) plus its autoschedulers; TVM TE; Exo (Ikarashi et al. 2022).
12. **Polyhedral loop transformation**: model loop nests as integer polyhedra and solve for legal tilings, fusions, and parallelizations. Exists: PLUTO, isl, Polly (LLVM), Graphite (GCC).

### Kernel autotuning

13. **Empirical autotuning on install**: generate many parameterized kernel variants, time each one on the user's machine, and keep the winner. Exists: ATLAS (Whaley and Dongarra 1998); PHiPAC; OpenTuner.
14. **Formula-to-code generators with runtime planners**: derive kernels from algebraic identities (FFT factorizations, transform algebra), then pick a plan at runtime by measuring. Exists: FFTW genfft and planner (Frigo and Johnson); SPIRAL (Püschel et al.).
15. **Learned cost model plus tensor-program search**: search huge schedule spaces with an ML cost model trained on measured runs. Exists: TVM AutoTVM, Ansor, MetaSchedule (Chen et al. 2018 onward).
16. **Tile-level kernel DSL as the LLM target**: have AI write kernels in a block or tile language rather than raw PTX or assembly, and benchmark them. Exists and cliché: Triton (Tillet 2019); KernelBench (Ouyang et al. 2025); Sakana "AI CUDA Engineer" (2025); ThunderKittens.
17. **RL or evolutionary discovery of algorithms at instruction level**: treat assembly generation as a game or an evolutionary search scored on latency and correctness. Exists and cliché: AlphaDev sorting routines merged into libc++ (Mankowitz et al. 2023, Nature); AlphaEvolve (DeepMind 2025); FunSearch.

### HLS and chip design

18. **High-level synthesis with pragmas**: write C/C++ and steer pipelining, unrolling, and memory partitioning with pragmas that the HLS tool turns into RTL. Exists: AMD/Xilinx Vitis HLS, Siemens Catapult, LegUp; recent LLM pragma-insertion papers.
19. **Hardware construction languages (generators over netlists)**: write a program in a host language that *elaborates* hardware, so parameterized generators replace hand RTL. Exists: Chisel, SpinalHDL, Clash, Bluespec, Amaranth.
20. **PPA design-space closure loops**: iterate synthesis and place-and-route over tool knobs, guided by RL or Bayesian search, against power, performance, and area targets. Exists: Synopsys DSO.ai, Cadence Cerebrus; OpenROAD autotuner.
21. **Formal equivalence checking between abstraction levels**: prove that the optimized netlist matches the reference RTL after each transform. Exists: Cadence Conformal LEC, Synopsys Formality, Yosys eqy/SymbiYosys.
22. **Golden reference model co-simulation with constrained-random stimulus**: run the fast design in lockstep against a slow trusted model under randomized inputs and coverage goals. Exists: UVM methodology; Verilator plus C++ reference models; RISC-V DV and Spike lockstep.

### DSP firmware

23. **Model-based design autocoding**: draw the algorithm as a block diagram or dataflow model and auto-generate the embedded C, or certify the generator itself. Exists: MATLAB/Simulink Embedded Coder; SCADE KCG (DO-178C-qualified code generator).
24. **Bit-true fixed-point conversion**: convert a floating-point reference to Q-format fixed point, then check bit-exact or SNR against the reference before handing it to firmware. Exists: MATLAB Fixed-Point Designer; standard DSP practice; ac_fixed / ap_fixed types.
25. **Linear assembly plus assembly optimizer for VLIW**: write unscheduled register-level code and let a tool do software pipelining and slot packing. Exists: TI C6000 linear assembly (.sa) and assembly optimizer; Hexagon, CEVA, and SHARC equivalents.
26. **Vendor-tuned intrinsic libraries as the substrate**: call hand-tuned primitives (FFT, FIR, GEMM) instead of writing kernels, and optimize the glue. Exists: CMSIS-DSP, Intel IPP/MKL, Arm Compute Library, cuBLAS/cuDNN.

### Game-engine and demoscene optimization

27. **Data-oriented design and ECS with a restricted-subset compiler**: lay data out for the cache (SoA, hot/cold split) and compile a no-GC, no-alias subset of the language to SIMD. Exists: Mike Acton, CppCon 2014; Unity DOTS and the Burst compiler.
28. **Frame-budget instrumentation**: give every system a millisecond budget per frame and enforce it with instrumented captures and GPU timelines. Exists: Tracy, PIX, RenderDoc, Razor, Unreal Insights.
29. **Cycle-exact "racing the beam" coding**: count every cycle by hand so code lines up with display hardware timing. Exists: Atari 2600 kernels, C64 and Amiga demos (Montfort and Bogost, *Racing the Beam*, 2009).
30. **Size-coding with compressing linkers and minifiers**: optimize for executable size under 4k/64k limits using context-modeling linkers and shader minifiers. Exists: Crinkler, kkrunchy, Shader Minifier; Revision and Assembly party compos.

### Database query compilation

31. **Data-centric query compilation to machine code**: compile each query plan into fused tight loops via LLVM (produce/consume model) instead of interpreting operators. Exists: HyPer (Neumann 2011, VLDB); Umbra; Spark Tungsten whole-stage codegen.
32. **Vectorized interpretation as the rival school**: interpret operators over cache-sized column batches so dispatch cost is amortized without codegen. Exists: MonetDB/X100 (Boncz et al. 2005); DuckDB, ClickHouse, Velox.
33. **Partial evaluation / Futamura projections ("abstraction without regret")**: write a high-level interpreter and specialize it against the known program to get compiled code. Exists: Truffle/Graal (Würthinger et al.); LMS and LegoBase (Rompf, Koch et al.); PyPy meta-tracing.
34. **Adaptive tiered execution**: start in an interpreter or quick baseline compiler and promote hot paths to optimizing codegen while running. Exists: Umbra adaptive compilation (Kohn, Leis, Neumann 2018); HotSpot C1/C2; V8 Ignition/TurboFan.

### Low-latency trading

35. **Kernel-bypass, pinned, busy-polling hot path**: take the OS out of the data path (user-space NIC access, isolated cores, no syscalls or allocations on the hot path). Exists: DPDK, Solarflare/AMD OpenOnload and ef_vi, `isolcpus`; standard HFT practice.
36. **Wire-to-wire measurement and capture replay**: timestamp packets in hardware at ingress and egress, replay recorded market data, and gate releases on latency percentiles. Exists: Corvil, Exablaze/Cisco Nexus timestamping, pcap replay rigs; standard HFT practice.
37. **FPGA tick-to-trade pipelines**: move parsing, risk checks, and order generation into FPGA logic, leaving software only for slow-path control. Exists: commercial FPGA trading platforms (AMD/Xilinx Alveo, Exegy, Algo-Logic); widely reported.

### Certified compilation and verified fast code

38. **Proof-producing synthesis of verified fast code**: generate optimized low-level code (often crypto) from a spec with a machine-checked proof, or verify the compiler or each compilation. Exists: CompCert (Leroy 2006–09); translation validation (Pnueli et al. 1998; Necula 2000); Fiat Cryptography in BoringSSL/Chrome (Erbsen et al. 2019); Jasmin/EasyCrypt; Vale (F*); CakeML.

*(Adjacent stars from testing, governance, and research also overlap this region, cataloged without a number to stay within the 15–40 limit: compiler differential fuzzing (Csmith, Yang et al. 2011; EMI); constant-time verification (ct-verif, dudect); measurement-bias-aware benchmarking (Mytkowicz et al. 2009, "Producing Wrong Data…"); continuous perf-regression bots (LLVM LNT, Chromium perf dashboards, Mozilla Perfherder); scientific codegen from math notation (FEniCS UFL, SymPy codegen, Tensor Contraction Engine); and the craft reference shelf (Agner Fog's manuals, *Hacker's Delight*).)*

## "Of course" assumptions (13)

Every star above takes these for granted:

1. **A trusted reference exists.** There is a slow, correct source of truth (source program, golden model, float reference, spec) that fast code is checked against.
2. **Speed is measured on a specific machine.** The fitness function is time (or cycles, latency, area) on a fixed target and benchmark, and that number decides.
3. **The target is fixed, and software bends to it.** The ISA, microarchitecture, or FPGA fabric is a given contract. Even HLS takes the fabric and cell library as fixed.
4. **Search is generated, then filtered cheap before measured expensive.** A mechanical generator enumerates candidates, a cost model or simulator prunes them, and only then does real measurement run.
5. **Correctness and performance are separate passes.** Make it right, then make it fast, or make it fast and then check it is still right. The two are never one act.
6. **Specialization beats generality.** The more that is known before runtime (sizes, types, the query, the target), the faster the code.
7. **A few hot spots dominate.** Effort goes to a small kernel, loop, or hot path, and the rest of the program barely matters (Amdahl, 80/20).
8. **The human writes the language, and the machine explores inside it.** Experts author the DSL, rewrite rules, schedule space, or pragmas. Search or AI only moves within that authored space.
9. **Optimization happens before deployment.** Tuning is offline at build or install time. Runtime adaptation (JIT, planners, tiering) is a special case.
10. **The deliverable is a stored text or binary artifact.** Fast code is a file that is versioned, diffed, shipped, and reused.
11. **Equivalence means same input/output behavior.** Timing, power, and side channels are secondary concerns, except in crypto and HFT, where they become the spec.
12. **Determinism and reproducibility.** The same inputs and toolchain give the same output, so a measured win stays won.
13. **Performance knowledge lives in documents and craft.** Instruction tables, vendor manuals, profiler output, and tribal know-how carried by experts are the medium through which speed is learned and passed on.
