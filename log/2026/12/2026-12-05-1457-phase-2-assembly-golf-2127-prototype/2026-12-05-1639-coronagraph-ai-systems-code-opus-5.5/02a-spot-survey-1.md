Source: [[log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5|coronagraph: AI systems code]]

# Spot survey 1: dependable and approximate computing

Region: algorithm-based fault tolerance, N-version programming and TMR, checker cores, result checkers, approximate-computing languages and compilers, loop perforation, bit-exact codec and DSP arithmetic, floating-point control, and reproducible numerics.

**30 stars.** Placements are in `spot-1.toml`, and the star names are its keys.

## How this list was built

- **Seen-list reasons.** Several of these works are cited in [`02b-seen-r1.md`](02b-seen-r1.md), but only as *reasons* for classing a glimpse as a satellite: ABFT, Blum-Kannan, Freivalds, N-version/TMR, DIVA, Rely, ACCEPT, Precimonious, CADNA, ReproBLAS, FTZ/DAZ, and codec bit-exactness. None of them was ever a catalog star, so they're catalogued here.
- **Glimpses skipped.** The glimpses themselves (Amnesia ECC, Argmax Quorum, Canonized Bug, and the rest) are not repeated.
- **Near neighbors skipped because they're already stars:**
  - Bit-true fixed-point conversion
  - Cross-ISA bit-identical numerics (batch-invariant kernels belong there)
  - Golden-model co-simulation
  - Differential testing and fuzzing gate
  - Herbie, which sits under Equality saturation
  - Weight surgery as optimization
  - Formal equivalence checking across levels
  - Verified low-level code and certified compilation
- **Dropped to keep the list varied:**
  - WCET analysis and PRET machines (timing dependability, outside the stated region)
  - Paraprox
  - Rumba
  - Selective-reliability solvers
  - Algorithmic noise tolerance
  - Failure-oblivious computing
  - Exhaustive float32 testing (close to the differential-testing star)

## Stars

| # | Star | One line | Citation |
|---|---|---|---|
| 1 | ABFT checksum-carrying kernels | Encode checksum rows and columns into the operands, so a plain fast GEMM or FFT detects and corrects its own faults for a few percent of overhead. | Huang & Abraham, IEEE Trans. Computers 1984 |
| 2 | N-version programming and TMR voting | Run independently built versions, or replicated units, and let a majority vote stand in for trust in any single one. | Avizienis, IEEE TSE 1985; von Neumann 1956; Lyons & Vanderkulk, IBM J. 1962 |
| 3 | Compiler-inserted instruction duplication | A compiler pass duplicates instructions into spare issue slots and compares the copies; Shoestring duplicates only the instructions whose errors would escape silently. | EDDI (Oh, Shirvani, McCluskey, IEEE Trans. Rel. 2002); SWIFT (Reis et al., CGO 2005); Shoestring (Feng et al., ASPLOS 2010) |
| 4 | DIVA checker core | A small, simple in-order checker validates every result from an aggressive speculative core at commit, so the fast core can be unverified. | Austin, MICRO 1999 |
| 5 | Program checkers and self-correctors | Pair a fast, unproven routine with a cheap probabilistic checker of its output, or use random self-reducibility to correct a mostly-right program. | Blum & Kannan, STOC 1989 / JACM 1995; Freivalds 1977; Blum, Luby, Rubinfeld, JCSS 1993 |
| 6 | Certifying algorithms with witnesses | Each answer comes with a witness that a trivial checker verifies, so a complex optimized implementation never has to be trusted. | McConnell, Mehlhorn, Näher, Schweitzer, Comp. Sci. Review 2011; LEDA |
| 7 | Rely and Chisel reliability specs | State a probability of correct output per function, verify it against an unreliable-hardware model (Rely), or solve an ILP that places operations on unreliable units for minimum energy (Chisel). | Carbin, Misailovic, Rinard, OOPSLA 2013; Misailovic et al., OOPSLA 2014 |
| 8 | EnerJ approximate types | `@Approx` and `@Precise` type qualifiers, with a checked flow barrier, mark which data and operations may run on cheap, error-prone storage and units. | Sampson et al., PLDI 2011 |
| 9 | ACCEPT approximate compiler | Annotate C/C++, then let the compiler propose relaxations (perforation, sync elision, NPU offload) and an autotuner keep those within a quality bound, with the programmer in the feedback loop. | Sampson et al., UW-CSE tech report 2015 |
| 10 | Loop perforation | Skip a fraction of loop iterations, profile accuracy against speed, and keep the perforations that stay inside an accuracy bound. | Sidiroglou-Douskos, Misailovic, Hoffmann, Rinard, ESEC/FSE 2011 |
| 11 | Runtime approximation knobs | Turn static quality parameters into dynamic knobs, which a feedback controller turns at run time to hold a power cap or throughput target. | Green (Baek & Chilimbi, PLDI 2010); PowerDial (Hoffmann et al., ASPLOS 2011) |
| 12 | Parrot transformation to neural accelerator | The compiler watches an annotated hot region, trains an MLP to mimic it, and replaces the region with calls to a neural processing unit. | Esmaeilzadeh, Sampson, Ceze, Burger, MICRO 2012 |
| 13 | Razor timing speculation | Run the pipeline below its worst-case voltage, catch late signals with shadow latches, replay them, and tune the voltage per die from the error rate. | Ernst et al., MICRO 2003 |
| 14 | Flikker critical-data partitioning | The programmer splits data into critical and non-critical; the non-critical part lives in DRAM refreshed slowly and allowed to decay. | Liu, Pattabiraman, Moscibroda, Zorn, ASPLOS 2011 |
| 15 | Race-tolerant lock-free updates | Drop the locks and let threads overwrite shared state racily, because the algorithm converges anyway. | Hogwild! (Niu, Recht, Ré, Wright, NIPS 2011); chaotic relaxation (Chazan & Miranker 1969) |
| 16 | Mixed-precision iterative refinement | Factor in fast low precision (FP16 tensor cores), then refine the residual in high precision to recover full double accuracy. | Wilkinson 1948; Moler 1967; Carson & Higham, SISC 2018; Haidar et al., SC 2018; HPL-MxP |
| 17 | Precision tuning by search | Delta-debug over variable types, lowering every precision that keeps the output within an error threshold. | Precimonious (Rubio-González et al., SC 2013) |
| 18 | Static roundoff-bound analysis | Prove a worst-case roundoff bound for a float or fixed-point kernel, with a checkable certificate, and synthesize the cheapest precision that meets it. | Fluctuat (Goubault & Putot); FPTaylor (Solovyev et al., FM 2015); Daisy (Darulova et al., TACAS 2018) |
| 19 | Stochastic arithmetic validation | Rerun the program under randomized rounding (Monte Carlo arithmetic) and count the digits that survive, to find where precision is actually lost. | CADNA (Vignes 1993; Jézéquel & Chesneaux 2008); Verificarlo (Denis et al., ARITH 2016) |
| 20 | Compensated arithmetic | Error-free transformations (TwoSum, FMA-based TwoProduct, double-double) give near-double-double accuracy at native float speed. | Kahan, CACM 1965; Dekker 1971; Ogita, Rump, Oishi, SISC 2005 |
| 21 | Reproducible binned summation | Pre-round summands into fixed bins, so the sum is bit-identical under any order, thread count, or data layout, and the parallel schedule is free. | Demmel & Nguyen, ARITH 2013 / IEEE TC 2015; ReproBLAS; Intel MKL CNR |
| 22 | Correctly rounded libm synthesis | Generate polynomials by LP over rounding intervals (RLIBM) or with proven error bounds (CORE-MATH, Metalibm); the results are correctly rounded for every input and often faster than glibc. | Lim & Nagarakatte, POPL 2021 / PLDI 2021; Sibidanov, Zimmermann, Glondu, ARITH 2022; Brunie et al., ARITH 2015 |
| 23 | ULP-tiered math built-ins | The language spec publishes a ULP error bound for each built-in, plus an explicit fast, loose tier (`native_`, `half_`, `__expf`) for the programmer to opt into. | OpenCL C spec, relative error tables; CUDA math intrinsics and `--use_fast_math` |
| 24 | Floating-point environment control | Set FTZ/DAZ, rounding modes, FMA contraction, and reassociation through mode bits and compiler contracts, from `-ffast-math` to always-strict. | Intel SDM MXCSR; GCC `-ffast-math`; VK_KHR_shader_float_controls; Java JEP 306 |
| 25 | Normative bit-exact basic operators | The standard ships a reference codec written in saturating fixed-point basic operators (`add`, `L_mult`) with weighted op counts (WMOPS), so any DSP port must be bit-exact and within budget; H.264's integer transform makes the same move for video. | ITU-T G.191 STL basop; 3GPP/ETSI AMR and EVS fixed-point references; Malvar et al., IEEE TCSVT 2003 |
| 26 | Statistical IDCT accuracy conformance | Specify error statistics over random blocks instead of exact output, so any IDCT that passes is conformant and vendors race for speed inside the tolerance. | IEEE Std 1180-1990; ISO/IEC 23002-1:2006 |
| 27 | Conformance bitstream suites | Third-party streams built to exercise every syntax element and decoder path; a fast decoder ships only when it matches all of them bit for bit. | ITU-T H.264.1; Argon Streams AV1 (Argon Design 2019) |
| 28 | Stochastic rounding | Round up or down at random with probability set by the residue, so tiny updates survive in 8- and 16-bit formats and cheap low-precision training converges. | Gupta et al., ICML 2015; Croci et al., R. Soc. Open Sci. 2022; Graphcore IPU |
| 29 | Posits with quire | Replace IEEE floats with tapered-precision posits, plus a quire (Kulisch-style exact accumulator) for dot products that round once. | Gustafson & Yonemoto, SFI 2017; Posit Standard 2022; Kulisch & Miranker 1981 |
| 30 | Mercurial-core fleet screening | Continuously test production cores for silent data corruption and quarantine the ones that compute wrong. | Hochschild et al., "Cores that don't count," HotOS 2021; Dixit et al. (Meta), 2021 |

## Unresolved placements (`?`)

- **N-version programming and TMR voting** (S1): N-version programming runs on a given machine, while TMR replicates the hardware itself.
- **EnerJ approximate types** (S17): it approximates storage (data) and also operations (instructions).
- **ULP-tiered math built-ins** (S2): the ULP table preserves behavior within a tolerance, while the `native_` tier renegotiates it.
- **Floating-point environment control** (S2, S17): `-ffast-math` renegotiates behavior while strictfp pins it, and FTZ flips a mode bit while fast-math rewrites the instructions.
