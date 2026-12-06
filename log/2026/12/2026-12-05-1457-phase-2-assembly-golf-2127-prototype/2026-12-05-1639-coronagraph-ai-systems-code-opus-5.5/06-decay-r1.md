Source: [[log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5|coronagraph: AI systems code]]

# Decay log, round 1 (spectroscopist)

All 106 glimpses from five lanes are placed in `sky.toml`, which now has 18 slices: S17 and S18 were added this round (see New slices). Distances and nearest stars below come from [`05-darkness-r1.md`](05-darkness-r1.md), which is the output of `darkness.py --top 20` on that sky.

**Tally (106):** 63 satellites · 5 halos · 5 ghosts · 9 hot pixels · 2 new slices · 15 candidates · 7 stacked candidates (the hot pixels include 2 hallways).

**How prior art was checked.** The web search tool returned HTTP 402, and the fallback search engines returned unrelated pages. Every prior-art call below therefore comes from memory of published systems and papers, not from a fresh search. Verify a citation before the ranker leans on it.

**Same weights.** All five observers are one model lineage, and four of the five test-beds are LLM-inference kernels on the same M1 laptop (the fifth is a GGUF loader on it). Every stack below is "same weights" evidence first.

## Classification table

Classes: satellite = it already exists; halo = a near copy of a masked star; ghost = house glare; hot pixel = ludicrous; hallway = it crossed the unit's boundary; new slice = the slices are missing a dimension; candidate = still dark after the check. "Whole glimpse" in the Residue column marks a candidate.

| # | Glimpse | Distance | Nearest | Class | Stack | Reason | Residue |
|---|---|---|---|---|---|---|---|
| 1 | fish-water-flip: The Hymn Loop | 1.5 | Vectorized interpretation | satellite | — | BLIS packs every operand into one per-arch microkernel's format; llama.cpp's AArch64 runtime repack does the same for quant weights. | One loop on one shared read-only page for every tensor, and the rule "nobody edits hymn.S; we edit the data". |
| 2 | fish-water-flip: Tag-Bit Superblocks (the branch predictor is the specializer) | 2.5 | Run the prompt | candidate | — | Per-group mixed bit-widths (SliM-LLM) and predictor-friendly interpreter dispatch (Rohou et al. 2015) exist separately; letting the predictor specialize a per-superblock format mix is unclaimed. It holds only where tag runs fit predictor history. | whole glimpse |
| 3 | fish-water-flip: Format Descriptors, Not Kernels | 2.5 | Solver-aided synthesis and sketching (+5) | candidate | — | Self-describing formats and TACO's format abstraction exist, but TACO compiles per format; one shuffle-driven kernel that decodes any quant layout from a 32-byte descriptor is not a known approach. | whole glimpse |
| 4 | fish-water-flip: The Shape-Blind Lint | 1 | ML-guided compiler heuristics (+4) | satellite | — | Shape-generic BLAS and dynamic-shape kernels already take dimensions in registers. | A lint that flags immediates matching the model config, so "stays general" becomes a checked property. |
| 5 | fish-water-flip: Specialization Sunset | 2.5 | Polyhedral loop optimization (+5) | satellite | J | Chromium feature flags carry expiry milestones; bench-gated retirement is a Class-killing ratchet move. | The generic path as standing incumbent, with every specialization rented on a margin. |
| 6 | fish-water-flip: Bit-Plane Squint | 2 | JIT and tiered runtime specialization | satellite | — | Bit-plane weight storage (Any-Precision LLM, 2024) plus per-step dynamic precision (progressive mixed-precision decoding). | The previous token's entropy choosing plane depth layer by layer. |
| 7 | fish-water-flip: Session-Grown Kernel | 1 | Self-rewriting binary | stacked candidate | B | Self-rewriting binary plus one thing: the lineage is kept with the conversation and resumes with it. Two other lanes reached the same core. | whole glimpse |
| 8 | fish-water-flip: Tide Layout | 1 | JIT and tiered runtime specialization | new slice | — | Distance 0 to JIT, yet it moves the weights, not the code (S17). Its parts exist: exact MIPS pruning with norm bounds (LEMP, FEXIPRO). | Relaying out the LM head in RAM around the live conversation. |
| 9 | fish-water-flip: Kernel Quartet | 0 | Knitting-chart assembly | ghost | G | Voice-controlled and sonified (Sonnet-style program auralization) reservation table; halo of Knitting-chart assembly. | Stalls as audible rests, one stave per SIMD pipe. |
| 10 | fish-water-flip: Canvas Is the Schedule | 0 | Knitting-chart assembly | ghost | — | Drag-and-drop visual schedule: a reservation table on a canvas; halo of Knitting-chart assembly. | Edge crossings read off as register pressure. |
| 11 | fish-water-flip: The Kernel Layer | 1.5 | LLMs trained on compiler IR and assembly (+7) | satellite | — | Soft logits over ops hardened by argmax is DARTS; differentiable program synthesis (TerpreT) and surrogate timing (DiffTune) exist. | The kernel stored as a tensor inside the model file and fine-tuned by the same train command. |
| 12 | fish-water-flip: Whiteboard Repo | 1.5 | Ask the chatbot to rewrite the loop (+1) | satellite | — | Sketch-to-code: pix2code (2017), Sketch2Code, tldraw make-real (2023). | Review by diffing two photos. |
| 13 | fish-water-flip: DRAM Zoning Map | 3.5 | Learned systems components (+3) | satellite | — | Placement kept apart from code is a Legion mapper or Sequoia's memory hierarchy; page coloring zones DRAM. | An ASCII residency map of P-L2, E-L2, SLC, and DRAM as the only edited artifact. |
| 14 | fish-water-flip: Superblock Market | 1.5 | Cross-ISA bit-identical numerics | satellite | — | Heterogeneous work stealing (StarPU) plus fixed-order reproducible reduction (ReproBLAS, batch-invariant kernels); near Cross-ISA bit-identical numerics. | Exact int32 superblock partials as the unit that migrates, with float scaling kept in one canonical place. |
| 15 | fish-water-flip: The Knob Vector | 3.5 | LLMs trained on compiler IR and assembly (+3) | satellite | — | Runtime-parameterized kernels with online tuning (Active Harmony) and shared tuning logs (TVM TopHub). | 16-byte knob strings people paste to each other. |
| 16 | fish-water-flip: Rosetta Bytes | 2 | JIT and tiered runtime specialization | hot pixel | — | Polyglot code exists for tiny gadgets (platform-independent programs, CCS 2010); one 2 KB buffer that is a fast kernel on both a CPU and a GPU ISA can't be. | Choosing the processor per token for one identical artifact. |
| 17 | fish-water-flip: Shared-Memory Score | 3 | Ask the chatbot to rewrite the loop (+8) | satellite | — | Hot-swapping a running program from a live editable form is live coding (Sonic Pi, Extempore) and Smalltalk images. | The thermal daemon as a co-author with write access to the schedule. |
| 18 | fish-water-flip: Conversation Fingerprint Bitmap | 2 | Learned systems components | satellite | — | Prompt-driven FFN neuron selection (GRIFFIN, 2024), contextual sparsity (Deja Vu), hot-neuron layouts (PowerInfer). | The live mask as a viewable image that differs by topic. |
| 19 | fish-water-flip: The Living Plant | 1.5 | Self-rewriting binary | satellite | — | Elastic operator fission and fusion under bottlenecks in stream processing (Gedik et al. 2014). | Growth that resumes across sessions from the saved graph. |
| 20 | empty-cell: Hollow Kernel Derby | 1.5 | LLM-driven evolutionary search (+6) | stacked candidate | A | Performance skeletons and decoupled access/execute exist, but mass-generating memory-only skeletons, crowning one, then pouring the math in under a fill-tax cap is unclaimed. Figured-Bass reached it from choral practice. | whole glimpse |
| 21 | empty-cell: Stopwatch Autocomplete | 2 | LLM-driven evolutionary search (+8) | candidate | cluster: Eval Bar | Static cycle panes (Compiler Explorer with llvm-mca) and likelihood-ranked completion exist; completions built, timed on the target, and ranked by µs before display are not. | whole glimpse |
| 22 | empty-cell: Reference Derby | 1 | LLM-driven evolutionary search (+6) | satellite | — | Timing algebraically equivalent formulations and keeping the fastest is the FFTW and SPIRAL planner. | "Losers are not oracles": deleting the slower references on purpose. |
| 23 | empty-cell: Fanless Soak Tournament | 3 | PPA design-space closure loops (+1) | satellite | D | Sustained-performance testing (3DMark stress tests, Android Sustained Performance Mode) and power-capped tuning. | A soak budget as line 1 of every candidate; the burst champion is usually the soak loser. |
| 24 | empty-cell: Honest Forecast Breeding | 1 | LLM-driven evolutionary search (+6) | candidate | — | Performance assertions exist (Vetter and Worley 2002), but culling generated kernels on forecast error before ranking speed, as a reward-hacking filter, is unclaimed. | whole glimpse |
| 25 | empty-cell: Histogram-First Casting | 2 | LLM-driven evolutionary search (+6) | satellite | — | Fixing the cost first and searching for a correct sequence inside it is how superoptimizers enumerate; sketching adds the instruction constraints. | A sealed per-column-pair instruction histogram as the spec. |
| 26 | empty-cell: Wanted Poster Profile | 3 | LLM-driven evolutionary search (+6) | candidate | — | No known approach draws the desired profile shape first and keeps generated kernels by their shape distance to it. | whole glimpse |
| 27 | empty-cell: Fog-Bounded Approximation | 3.5 | Optimal sorting networks by SAT | candidate | cluster: Fog Breeding | Tolerances usually come from users (ACCEPT, Precimonious) or stochastic arithmetic (CADNA); licensing approximation by measured cross-engine disagreement on one chip is unclaimed. | whole glimpse |
| 28 | empty-cell: Amnesia ECC | 2 | Polyhedral loop optimization (+3) | satellite | — | Checksum columns are ABFT (Huang and Abraham 1984); dropping corrupted values a DNN tolerates is standard approximate fault tolerance. | A forgetting budget written into the model's behavior file. |
| 29 | empty-cell: Contraction Watchdog | 2 | Polyhedral loop optimization (+3) | satellite | — | Invariant-based result checking (Blum and Kannan checkers, ABFT) and silent-data-corruption screening. | The delta rule's contraction bound as a nearly free check in the store pass. |
| 30 | empty-cell: Chip-Bound Weights | 3 | Polyhedral loop optimization (+4) | satellite | — | Hardware-aware training for one chip's arithmetic (IBM aihwkit; QAT on the target integer path). | Weights that refuse to load on silicon with a different rounding table. |
| 31 | empty-cell: Argmax Quorum | 2.5 | Change the execution contract (+1) | satellite | — | N-version programming and triple modular redundancy with majority vote. | Voting only on the argmax token and resyncing the dissenter's state from a peer. |
| 32 | empty-cell: Declared Underflow | 3 | Empirical autotuning (+8) | satellite | C | Declared flush-to-zero semantics per engine is FTZ/DAZ and Vulkan shader float controls. | A model-card clause that redefines the state, not the hardware. |
| 33 | empty-cell: Head Lottery Audit | 3 | JIT and tiered runtime specialization (+1) | satellite | — | Randomized spot-check verification (Freivalds) and sampled verifiable inference (TOPLOC, 2025). | A drift receipt signed by a hardware key, with promotion to a safer path on a miss. |
| 34 | empty-cell: Canonized Bug | 3 | Empirical autotuning (+8) | satellite | C | Declaring an approximation canonical and bit-exact is how codecs work: H.264's integer transform, ETSI bit-exact basic operators. | Renaming the model after the kernel that defined it. |
| 35 | empty-cell: m1n1 Session-as-Source | 2 | Microcode tinkering (+2) | satellite | — | m1n1's proxy scripts already drive M1 bring-up interactively; unikernel appliances exist. | Every bring-up line citing a replayable trace or bench for why it was done. |
| 36 | empty-cell: Wish-ISA Ledger | 3 | LLM writes HLS or Verilog (+3) | satellite | — | Emulating instructions until hardware has them is SIMDe; picking custom instructions from a workload is the ASIP flow (Tensilica XPRES). | A per-target "wish tax", and re-running the ledger when silicon grants a wish. |
| 37 | empty-cell: Δ-ISA Phylogeny | 4 | Verified low-level code and certified compilation (+6) | candidate | — | Closest are IBM's TIMI (programs retranslated across hardware generations) and verified translation; AI-invented per-workload micro-ISAs, each with a proved translator to its parent, are unclaimed. | whole glimpse |
| 38 | empty-cell: Deserved Machine | 2 | Optimal sorting networks by SAT | hot pixel (hallway) | — | Its output is a machine spec, not code; inverse roofline sits near Aladdin-style pre-RTL modeling. | Running a kept derivation backward to choose hardware. |
| 39 | empty-cell: Expiring Reasons | 1.5 | Formal equivalence checking across levels (+1) | satellite | J | Executable checks guarding architecture decisions are fitness functions (Building Evolutionary Architectures, 2017). | Auto-revert commits when a counter-reading reason stops holding. |
| 40 | empty-cell: Cited Silicon | 1 | Assertion ledger | halo | — | Assertion ledger with hardware probes as the asserted facts; autoconf-style feature probes. | A "cites:" header in assembly, and quarantine when a probe fails after a firmware update. |
| 41 | empty-cell: Cell-Grid Staircase | 2 | Bootstrapping from a hex seed (+1) | satellite | — | Deriving a systolic cell grid from a recurrence (Moldovan, Quinton) by stepwise refinement. | "make stairs" replaying every refinement step against its parent. |
| 42 | empty-cell: Shape Census | 3.5 | PPA design-space closure loops | satellite | D | Whole-system knob search (OtterTune, CherryPick) with every trial logged. | Re-running the whole census on a new machine and watching the leader change. |
| 43 | empty-cell: Fog Breeding | 4.5 | Verified peephole rewrites | candidate | cluster: Fog-Bounded | The search half is ACCEPT-style approximate tuning (Sampson et al. 2015); the gate from cross-engine fog, re-measured daily, keeps it dark. | whole glimpse |
| 44 | distant-organ: Pilot Boards at the Fairway Buoy | 3.5 | LLMs trained on compiler IR and assembly (+3) | satellite | — | GPU drivers already recompile or swap an app's shaders per machine (per-app profiles); FFTW wisdom and ATLAS tune at install. | A licensed local tuner that loses its licence for a port after one reference failure. |
| 45 | distant-organ: Figured-Bass Realization | 3 | LLM-driven evolutionary search (+8) | stacked candidate | A, G | Memory order written first with a per-load slot budget, upper voices realized by the AI; Hollow Kernel Derby reached the same core from an empty cell. | whole glimpse |
| 46 | distant-organ: Staggered Breathing | 2 | Teensy ELF and boot-sector minimalism (+2) | satellite | — | Staggering per-core phase against shared-resource conflicts is diagonal block reordering against partition camping, and array skewing. | Page crossings charted as breaths, with "no two breaths within 4 KB". |
| 47 | distant-organ: Generalization Legend | 2 | Change the execution contract | satellite | — | Per-SKU degraded behavior with a published list of what changed is a device profile (Unreal Device Profiles, scalability settings). | Selection, aggregation, displacement, and exaggeration as a vocabulary for named approximations. |
| 48 | distant-organ: Hive Inspection | 0.5 | LLM-driven evolutionary search (+6) | halo | — | LLM-driven evolutionary search with a human editing the run's configuration weekly. | Container-only interventions: add a region, exclude a family, swap the generator model. |
| 49 | distant-organ: Foulbrood Order | 2 | Plural-mind role table | candidate | — | Cross-lineage judges are the Plural-mind role table; purging every descendant of a bench-gaming ancestor by lineage, not by behavior, is unclaimed. | whole glimpse |
| 50 | distant-organ: Bee-Space Frames | 2 | LLMs trained on compiler IR and assembly (+20) | satellite | — | Holes in a skeleton for a filler are sketching (Sketch, Rosette) and fill-in-the-middle. | Sizing each hole to a small model's appetite: min..max instructions plus a write set. |
| 51 | distant-organ: Justified to the Measure | 3 | Solver-aided synthesis and sketching (+9) | satellite | — | Filling a memory-bound iteration's slack with free work is Roofline-first plus slack scheduling (Huff 1993). | "A line with less matter than the measure is not faster. It is loose." |
| 52 | distant-organ: Imposition Sheet | 3 | LLMs trained on compiler IR and assembly (+7) | satellite | — | Deriving the weight layout from a fixed kernel's fold is CuTe or Triton linear-layout algebra, and llama.cpp repacking. | The folding dummy: a weight file whose outputs spell the column index in binary. |
| 53 | distant-organ: Grade Rules over the Size Chart | 2 | Folklore trick catalogs (+7) | satellite | — | Analytical blocking rules per shape (Low et al. 2016 for BLIS) and per-shape dispatch tables. | A live fitting per size on the target machine. |
| 54 | distant-organ: Seam Allowance | 2.5 | JIT and tiered runtime specialization | satellite | D | Reserved nop space patched in place is Linux kernel alternatives, -fpatchable-function-entry, and Windows hotpatch padding. | Margins sized for widening (a spare table bank, spare accumulators), not only for detours. |
| 55 | distant-organ: Plain Bob on the Accumulators | 2.5 | LLMs trained on compiler IR and assembly (+8) | hot pixel | E | A true change-ringing touch says nothing about accumulator scheduling; one model per bell is decoration. | Each register moves at most one place per iteration, as a rotation constraint. |
| 56 | distant-organ: Shed and Pen | 1 | LLM-driven evolutionary search (+7) | halo | I | Agentic coding CLI steered by short commands; interactive evolutionary computation. | A fixed whistle vocabulary for search pressure: widen, raise gate, freeze, isolate, pen. |
| 57 | distant-organ: The Feed Partner | 1 | LLMs trained on compiler IR and assembly (+1) | halo | — | Plural-mind role table with one more role. | A partner whose only job is immediates, offsets, and shift counts. |
| 58 | distant-organ: Cuvée of Cores | 2 | ML-guided compiler heuristics (+6) | satellite | D | Per-core-type kernels in proportional static partitions on big.LITTLE, with scheduler hints (Thread Director). | Year-to-year consistency as the target, and one core left idle on purpose. |
| 59 | distant-organ: Paceline | 1 | Copy-and-patch stencils | new slice | D | Distance 0 to Copy-and-patch, yet its objective is heat (S18). Parts exist: helper-thread prefetching (Collins et al. 2001), activity migration (Heo et al. 2003). | Rotating the prefetching role so heat and bandwidth duty spread together. |
| 60 | distant-organ: Well-Tempered Accumulation | 3 | Empirical autotuning (+8) | satellite | C | Pinned bit-exact approximate arithmetic is the codec tradition; precision by block scale is mixed-precision accumulation. | Placing the error on purpose where it hurts least: the wolf. |
| 61 | distant-organ: Starter Share | 3 | Plural-mind role table (+1) | stacked candidate | B | Kernel populations are kept per run, not handed machine to machine with a lineage card; three lanes reached this. | whole glimpse |
| 62 | distant-organ: Registrant at the Console | 1.5 | Copy-and-patch stencils (+1) | satellite | — | Switching kernels on live activation statistics is adaptive sparsity (PowerInfer, TEAL) and inspector-executor libraries. | Pre-registered combination pistons, one per matmul. |
| 63 | distant-organ: Polder Board | 1.5 | AI-assisted translation and lifting (+1) | satellite | — | Market- or negotiation-based allocation of cache and bandwidth among agents (XChange, HPCA 2015). | One steward agent per memory level, signing a joint prefetch schedule. |
| 64 | distant-organ: Draft and Floats | 2 | Knitting-chart assembly | satellite | F | A textile chart for instructions is the Knitting-chart assembly star. | Float limit as a register live-range cap read off the drawdown. |
| 65 | distant-organ: Hollow Square | 2 | LLMs trained on compiler IR and assembly (+7) | ghost | — | One glyph per instruction class (shape notes) is glyph-syntax glare and local canon. | Pipe class shown on every instruction so a small model can see port balance. |
| 66 | distant-organ: Mason's Marks | 1 | Plural-mind role table | stacked candidate | K | Bandit budgets across generator models exist (ShinkaEvolve); per-instruction maker marks that set next week's budget by surviving stones do not. | whole glimpse |
| 67 | distant-organ: Prompt Book | 1.5 | ML-guided compiler heuristics (+5) | satellite | — | Event-driven heterogeneous orchestration (Metal shared events, CUDA graphs, StarPU). | Cue on completion, not on the clock. |
| 68 | wrong-medium: Truth of the Touch | 1.5 | Verified low-level code and certified compilation (+1) | hot pixel | E | A true touch never repeats a register permutation, which says nothing about parse states or termination. | Clashes as hazards you can hear. |
| 69 | wrong-medium: Sixteen-Tablet Band | 0 | Knitting-chart assembly | halo | F | Knitting-chart assembly with tablets for lanes; distance 0. | "No float longer than zero": every byte lane must be bound by some check. |
| 70 | wrong-medium: The Rejection Rack | 2 | Ask the chatbot to rewrite the loop (+1) | satellite | — | A total transition table is lex or re2c; tbl-shuffle DFAs exist (Hyperscan; Mytkowicz et al. 2014). | A totality hole visible from the doorway. |
| 71 | wrong-medium: Perennial Border | 1.5 | AI-assisted translation and lifting (+2) | satellite | — | Profile-guided code layout and linker order files. | Seasonal cadence, and composting dead formats into reject-only code. |
| 72 | wrong-medium: Four-Field Rotation | 1 | Knitting-chart assembly | satellite | — | Latin-square register rotation is modulo variable expansion (Lam 1988) or rotating register files. | The fallow register assigned overflow duty. |
| 73 | wrong-medium: Calling the Tip | 2 | Knitting-chart assembly | hot pixel | — | Pose estimation of dancers can't stand in for a list scheduler. | Every dancer seated at HOME or REJECT when the music stops. |
| 74 | wrong-medium: Total (the board game) | 3 | Plural-mind role table | satellite | H | Verification as a two-player game (DARPA CSFV Verigames) and fuzzer-versus-fixer loops. | "Forger passes three times" as the finish line. |
| 75 | wrong-medium: Two Eyes | 2 | Knitting-chart assembly | satellite | — | Two independent checks per region is redundant validation; the Go frame adds no mechanism. | "No seki": every byte region settled as accepted or rejected. |
| 76 | wrong-medium: Cadence Rule | 1 | Knitting-chart assembly | hot pixel | — | Hearing that a phrase never cadences means listening forever: the halting problem by ear. | Two labeled exits, and every phrase ends at one. |
| 77 | wrong-medium: Juggling the Loads | 2 | Tile-level kernel DSL (+5) | candidate | — | Siteswap's validity test (no two throws land on one beat) matches a single-port modulo constraint; no known use of siteswap as load-latency notation. | whole glimpse |
| 78 | wrong-medium: Watertight Window | 1 | Polyhedral loop optimization (+1) | satellite | — | safetensors rejects overlapping or out-of-range tensor offsets; sorted interval checks are standard in loaders. | none |
| 79 | wrong-medium: Polarizer Stack | 2 | Polyhedral loop optimization (+1) | satellite | — | Branch-free SIMD validation (simdutf, simdjson). | "No partial light": each check must be total on its window. |
| 80 | wrong-medium: Acequia | 1.5 | Folklore trick catalogs (+6) | hot pixel | — | A CNC sand table and a litre per gigabyte can't test a loader. | The byte budget as a conserved quantity that every read spends. |
| 81 | wrong-medium: Flat-Fold Proof | 1 | Model-based design autocoding | hot pixel | — | Maekawa's theorem counts folds at a vertex; it has no bearing on parse totality. | A local per-vertex condition standing in for a global property. |
| 82 | wrong-medium: Patience With Every Deal | 1 | Tile-level kernel DSL (+4) | satellite | — | Declarative format rules compiled to a validator are EverParse (3D) and Kaitai Struct; a move bound is a termination measure. | Hand-dealt games as a slow-path predictor. |
| 83 | wrong-medium: Sand Mandala Loader | 2 | Polyhedral loop optimization (+3) | satellite | — | Hash-pinned loading (subresource integrity, Nix) and per-model engines (TensorRT). | Deleting the loader along with the file, as part of the method. |
| 84 | wrong-medium: Labanotation Score | 0 | Knitting-chart assembly | ghost | — | Make-it-visual with a borrowed dance notation; halo of Knitting-chart assembly. | Review by watching a performer skip the measuring gesture. |
| 85 | wrong-medium: Bell for the Page | 0.5 | Undocumented GPU ISA hacking | satellite | — | SIGBUS on a truncated mmap, and fault injection for it, are well known (LMDB and SQLite notes). | Page-touch count logged as the header's budget. |
| 86 | wrong-medium: Plainsong Runtime | 2.5 | Folklore trick catalogs (+6) | hot pixel (hallway) | — | No code runs, by its own boundary label. | none |
| 87 | rorys-six: Grammar Fitted to the Drafter | 1 | LLMs trained on compiler IR and assembly (+6) | candidate | — | Library learning (DreamCoder, LILO, Stitch) adds abstractions the model then calls; freezing a model's own habits as legal assembly is unclaimed. | whole glimpse |
| 88 | rorys-six: Tab-to-Mismatch | 1 | LLM-driven evolutionary search (+7) | satellite | — | Partial accept of ghost text (Copilot accept-next-word, Cursor Tab) with acceptance telemetry. | Mean acceptance length as a daily number for the human-model pair. |
| 89 | rorys-six: Boredom Gradient | 0.5 | LLMs trained on compiler IR and assembly | satellite | — | Surprisal as a code-quality signal is the naturalness of software (Hindle 2012; Ray 2016 on buggy code). | Surprisal as a refactor target under a no-slower constraint. |
| 90 | rorys-six: Sourdough Model | 1 | LLMs trained on performance-improving edits | stacked candidate | B | A code model fed only one machine's counters and accepted kernels, and sold with the hardware; three lanes reached this. | whole glimpse |
| 91 | rorys-six: Strike-Through Review | 1 | LLM-driven evolutionary search (+7) | satellite | — | Test-guided deletion is debloating (Chisel, CCS 2018) and GI's deletion operator. | Delete-only as a reviewability limit, one swipe per line. |
| 92 | rorys-six: Explain-or-Delete | 1.5 | Folklore trick catalogs (+5) | stacked candidate | K | No known practice deletes the lines nobody claims to understand, then re-benches. | whole glimpse |
| 93 | rorys-six: Slowness Hunter | 2 | RL instruction-level discovery (+6) | satellite | H | Fuzzing for pathological slow inputs is PerfFuzz (2018) and SlowFuzz (2017). | A standing hunter with a one-week ticket clock. |
| 94 | rorys-six: Glance Reward | 1 | RL instruction-level discovery (+10) | candidate | — | Implicit-feedback rewards exist in recommenders; reward from human approval latency on optimization diffs is unclaimed. | whole glimpse |
| 95 | rorys-six: Kernel Tamagotchi | 1 | RL instruction-level discovery (+10) | ghost | I | Gamified-pet glare over overnight RL search. | Neglect raising exploration temperature. |
| 96 | rorys-six: The One-Year Kernel | 1 | Three diffs read the judge | satellite | — | Long RL search for one routine is AlphaDev; per-chip superoptimizer runs exist. | A sealed game tree that answers "did you try X?". |
| 97 | rorys-six: One Cycle and Done | 2 | RL instruction-level discovery (+12) | satellite | — | Bot-cadence tiny PRs (Dependabot, Renovate) on an agentic benchmark loop; the streak is glare. | Stop searching at the first one-cycle win. |
| 98 | rorys-six: Eval Bar | 1 | RL instruction-level discovery (+10) | candidate | cluster: Stopwatch Autocomplete | llvm-mca panes give static cycles; an engine-style bar with cycles ahead or behind per typed move, plus a best line, is unclaimed. | whole glimpse |
| 99 | rorys-six: Certified Sloppiness | 2 | Assertion ledger | satellite | — | Relaxed draft acceptance (Medusa typical acceptance) and certified approximate programs (Rely, 2013). | The ε printed on the label. |
| 100 | rorys-six: Lemma Bounty Board | 2 | Boring edges alien middle with reproduce (+1) | candidate | — | Proofs that remove checks are common; posting each unproven invariant's price in cycles for any party to claim is unclaimed. | whole glimpse |
| 101 | rorys-six: Proof Golf | 0.5 | Verified peephole rewrites | candidate | — | Parsimony pressure exists in GP; a posted cycles-to-proof-lines exchange rate as the selection rule is unclaimed. | whole glimpse |
| 102 | rorys-six: Underwritten Assembly | 2 | Polyhedral loop optimization (+2) | satellite | — | Smart-contract cover priced by audits (Nexus Mutual) and cyber insurance with control discounts. | A per-artifact premium as the price of trust. |
| 103 | rorys-six: Speculative Kernels | 2 | LLMs trained on compiler IR and assembly (+3) | satellite | — | A fast unchecked unit checked by a slow trusted one is DIVA (Austin 1999); near Golden-model co-simulation. | Rewinding KV and recurrent state to the agreeing prefix. |
| 104 | rorys-six: Unproven-Instruction License | 2 | Verified low-level code and certified compilation (+1) | satellite | K | Unsafe code gated by named reviewers (unsafe-Rust review rules in Chromium and Android). | A public per-person incident record for unproven instructions. |
| 105 | rorys-six: Prefix-Merge Review | 1 | LLM-driven evolutionary search (+7) | satellite | — | Stacked diffs with merge-up-to (Graphite, ghstack) plus agent redraft. | Accepted-prefix length as the review score. |
| 106 | rorys-six: The Verifier Drafts Itself | 0 | Self-rewriting binary | satellite | — | AlphaEvolve sped up a kernel used to train its own model family; Self-rewriting binary covers the rest. | Running the MTP head's own draft-verify loop on asm tokens. |

## Stacks

A stack needs two or more lanes that reached the same core through different filters and different aims. Each lane's aim is in its request file.

| Stack | Core idea | Members (lane: aim) | Verdict |
|---|---|---|---|
| A | Memory skeleton first; the arithmetic is poured in afterward. | empty-cell: Hollow Kernel Derby (aim S4=T × S7=T) · distant-organ: Figured-Bass Realization (aim far domains + S12 tails) | **stacked candidate** |
| B | A living, per-machine or per-context kernel culture that keeps feeding on its own traces and is handed on with its lineage. | fish-water-flip: Session-Grown Kernel (aim S5 tails) · distant-organ: Starter Share (aim far domains + S12 tails) · rorys-six: Sourdough Model (aim three stars + S4=T × S9=T) | **stacked candidate**, from three lanes |
| K | Per-instruction ownership decides what survives. | distant-organ: Mason's Marks (aim far domains + S12 tails) · rorys-six: Explain-or-Delete, Unproven-Instruction License (aim three stars + S4=T × S9=T) | **stacked candidate** (Mason's Marks, Explain-or-Delete); the license is a satellite member. The S12 aim pushed distant-organ toward rival parties, but per-line ownership is a different thing. |
| C | Declare approximate semantics, then pin them bit-exact on every engine. | empty-cell: Canonized Bug, Declared Underflow (aim S2=T × S10=T) · distant-organ: Well-Tempered Accumulation | stack on a satellite (bit-exact codec arithmetic) |
| D | A sustained thermal or power budget is the finish line. | empty-cell: Fanless Soak Tournament, Shape Census · distant-organ: Cuvée of Cores, Paceline, Seam Allowance (and Pilot Boards' "rocks come up at 90 s") | stack on satellites. The shared fanless-laptop test-bed caused part of it. It revealed slice S18. |
| E | Change ringing as notation for register permutations. | distant-organ: Plain Bob on the Accumulators · wrong-medium: Truth of the Touch (aim: media, incl. sound, + S6 tails) | stacked hot pixel |
| F | A weaving draft, where a float marks the defect. | distant-organ: Draft and Floats · wrong-medium: Sixteen-Tablet Band (aim named weaving) | stack on the Knitting-chart star |
| G | A four-voice score, one voice per SIMD pipe. | fish-water-flip: Kernel Quartet (aim S6 tails) · distant-organ: Figured-Bass Realization (aim named choral part-writing) | Quartet is a ghost; Figured-Bass carries its stack through A. |
| H | A standing adversary hunts inputs that break the code. | rorys-six: Slowness Hunter · wrong-medium: Total (the board game) | stack on satellites (PerfFuzz, Verigames) |
| I | A human's tiny per-iteration gesture steers a search the model runs. | distant-organ: Shed and Pen · rorys-six: Kernel Tamagotchi | stack on a halo and a ghost |
| J | Optimizations expire unless they re-earn their place. | fish-water-flip: Specialization Sunset (aim S13 tails) · empty-cell: Expiring Reasons (aim S1=T × S16=T) | stack on satellites (flag expiry, fitness functions) |

These convergences came from shared aims, so they're clusters, not stacks:

- **S4=T × S9=T.** rorys-six was aimed here and produced seven glimpses. empty-cell's aim shares the S4 tails side, so Stopwatch Autocomplete and Eval Bar form a cluster.
- **S2=T × S10=T.** empty-cell was aimed here. rorys-six's Certified Sloppiness and Speculative Kernels arrived without an aim, but their cores differ from Fog-Bounded Approximation: the tolerance comes from a proof, not from measured disagreement.
- **S6 tails.** fish-water-flip and wrong-medium were both aimed here. Their charts cluster around one attractor, the modulo reservation table (bias 1).

## Candidates

They're ordered by darkness, not value: distance, then rare sides, then surprising cells, then stacking. Stacked candidates go to the top of their darkness tier on the finder chart. Each Sketch and Specimen is copied verbatim from its lane file.

### 1. empty-cell: Fog Breeding

*candidate, cluster with Fog-Bounded · distance 4.5 · nearest Verified peephole rewrites · rare sides S17 · cells 5*

**Sketch:** An evolutionary loop breeds approximations of the GDN state: fp8 columns, shared scales, dropped low-β heads, and rank truncations. Line 1 of each candidate is its target µs/layer. The only fitness gate besides speed is staying inside the cross-engine fog measured that morning. The fog is re-measured daily, because thermal state changes the ANE path.

**Specimen:**
```
@target 18 µs/layer                      // line 1, set before the genome is drawn
genome: fp8e4m3 cols | scale per 8 cols | drop heads with mean β < 0.02 | rank-full
fog(2026-12-05 09:00) = 2.9e-3     drift = 2.6e-3 ✓     time 17.4 µs ✓   → survives, breeds
genome: + rank-48                  drift = 4.4e-3 ✗                       → culled
```

### 2. empty-cell: Δ-ISA Phylogeny

*candidate · distance 4 · nearest Verified low-level code and certified compilation (+6) · rare sides S16 · cells 1*

**Sketch:** The AI invents a micro-ISA for the GDN update (Δ8: LDC, DOT2, DEC, R1, STC, EMIT, HALT, NOP) and keeps revising it. Each generation ships with a proved translator from its parent. Any kernel ever written for any ancestor still runs on the M1 JIT for the newest machine.

**Specimen:**
```
Δ8 (gen 1)  LDC DOT2 DEC R1 STC EMIT HALT NOP
Δ9 (gen 2)  + SCAL (fp8 per-column scale)       Δ8→Δ9: identity               proofs/g2.lean
Δ6 (gen 3)  DEC folded into R1 as R1D           Δ9→Δ6: "DEC a; R1 k,δ" ⇒ "R1D a,k,δ"  proofs/g3.lean
$ jit-m1 run kernels/2026-03-gen1.d8 --via g1→g2→g3
✓ 34.2 µs/layer   (gen-1 author's kernel, gen-3 machine, translation chain replayed)
```

### 3. empty-cell: Fog-Bounded Approximation

*candidate, cluster with Fog Breeding · distance 3.5 · nearest Optimal sorting networks by SAT · rare sides — · cells 2*

**Sketch:** The same fp32 GDN update runs on NEON, AMX, Metal, and the fp16-only ANE. Their maximum pairwise disagreement over 8k tokens is measured and called *the fog*. Any approximation of the state (fp8, low-rank, skipped heads) is admitted if it stays inside the fog. The distrust of the substrate is what sets the tolerance.

**Specimen:**
```
$ fog measure gdn.L7 --engines neon,amx,metal,ane --tokens 8192
fog(L7) = 2.9e-3 rel on o_t   (ane↔neon dominates; metal↔amx 4e-6)
$ fog admit L7 state=fp8e4m3+colscale
drift vs fog centroid = 2.1e-3  → inside fog, admitted
$ fog admit L7 state=rank-32
drift 7.7e-3  → outside fog, rejected
```

### 4. distant-organ: Starter Share

*stacked candidate, stack B · distance 3 · nearest Plural-mind role table (+1) · rare sides S5, S12, S16 · cells 3*

**Sketch:** The kernel is a living starter kept on each machine and fed daily with that machine's decode traces and its own surviving mutations. When a friend asks, you hand over a jar, which is a portion of the population. Their kitchen's flora (chip, OS, room) makes it theirs, and the lineage card travels with the jar.

**Specimen:**
```
JAR  "M1-Air-3 starter"
  born       2026-09-14 from M1-Pro-1's jar · fed daily (82 feeds)
  culture    64 variants · discard the bottom 32 at each feed
  lineage    M1-Max-0 → M1-Pro-1 → M1-Air-3 → given to M2-Air-7, M1-mini-2
  smell test checkasm 64/64 · 58.8 tok/s
```

### 5. empty-cell: Wanted Poster Profile

*candidate · distance 3 · nearest LLM-driven evolutionary search (+6) · rare sides S6 · cells 3*

**Sketch:** The first artifact is a drawn flame graph of the profile you *want* the GDN decode step to have. A swarm generates kernels and keeps the ones whose Instruments profile matches the poster within a shape distance. The poster is revised before any kernel is.

**Specimen:**
```
WANTED — gdn.decode, one layer, P-core, Instruments CPU Counters
████████████████████████████████  91%  waiting on DRAM (good: we are bandwidth)
██                                 6%  BFMLAL
▏                                  3%  everything else
REWARD: merge.   Shape distance ≤ 0.05.   Last seen: c233 (0.031).
```

### 6. distant-organ: Figured-Bass Realization

*stacked candidate, stack A, G · distance 3 · nearest LLM-driven evolutionary search (+8) · rare sides S6 · cells 2*

**Sketch:** A person or a memory model writes only the bass line: the order of weight and scale loads, with a figure over each load saying how much harmony it must carry. The AI then realizes the upper voices on the four NEON pipes. A counterpoint teacher, which is a checker, marks parallel fifths and voice crossings in red.

**Specimen:**
```
figures      8        8       6/4       8        8        7
bass     | ld1 W0 | ld1 W1 | ldr S0 | ld1 W2 | ld1 W3 | prfm +2304 |
S  p0    |  and   |  tbl   | fcvtl  |  tbl   |  and   |  …
A  p1    |  ushr  |  tbl   | fmul   |  saddw |  ushr  |  …
T  p2    |  tbl   |  saddw |  …
B  p3    |  tbl   |  saddw2|  …
```
The figure is the number of NEON ops the load must carry before the next load beat. 6/4 is the scale cadence (convert, then multiply). 7 is a dissonant prefetch that must resolve into a load within two beats.

The teacher's marks read: "m.2 parallel octaves S–A: both tbl through v24. Move A to v25. m.6 unresolved 7: the prefetch has no load within 2 beats."

### 7. fish-water-flip: Tag-Bit Superblocks (the branch predictor is the specializer)

*candidate · distance 2.5 · nearest Run the prompt · rare sides S5, S13, S17 · cells 3*

**Sketch:** Every superblock carries a 2-bit format tag in the sign bits of `d` and `dmin`, which Q4_K never sets. A single generic kernel branches on the tag inside the hot loop. That branch costs nothing, because the tensor never changes and the M1's predictor memorizes the per-row tag sequence by the second token. Mixing quant formats per superblock becomes free.

**Specimen:**
```
sb 0000 tag=K4   sb 0001 tag=K4   sb 0002 tag=K2   sb 0003 tag=Q8
       tbnz  w9, #15, 1f        // d.sign  → escape path
       tbnz  w10, #15, 2f       // dmin.sign → 2-bit path
```
Qwen3.5-2B reads a per-superblock error budget and rewrites the tags. It never emits a new kernel. In `perf stat`, `branch-misses` reads 0.00% from token 2 onward.

### 8. fish-water-flip: Format Descriptors, Not Kernels

*candidate · distance 2.5 · nearest Solver-aided synthesis and sketching (+5) · rare sides S13, S17 · cells 3*

**Sketch:** A quant format is a 32-byte descriptor stored in the GGUF header, giving bit offsets, widths, and how the scales are packed. One generic kernel loads the descriptor into four TBL index registers and decodes any format through shuffles. A new quant format ships as a descriptor, and nobody ever writes a kernel for it.

**Specimen:**
```
fmt Q4_K  sb=256 sub=32 q=4@lohi-split sc=6@packed12 mn=6@packed12 d=f16@0 dmin=f16@2
→ v24..v27 = tbl indices (64 B), loaded once per tensor
       tbl   v2.16b, {v0.16b}, v24.16b    // same instruction for Q4_K, Q5_K, IQ4, ternary
```
A lane on Qwen3.5-9B proposes `fmt Q3_Kx` for the DeltaNet `in_proj` only. The runtime picks it up on the next launch, and no code changes.

### 9. distant-organ: Foulbrood Order

*candidate · distance 2 · nearest Plural-mind role table · rare sides S12, S16 · cells 0*

**Sketch:** A seasonal bee inspector from another model lineage visits every search hive and holds statutory power. Foulbrood is a variant that games the bench. When the inspector finds it, the whole lineage burns: every descendant of the infected ancestor and every archive frame it touched, because the spores are in the comb.

**Specimen:**
```
NATIONAL KERNEL UNIT — STANDSTILL NOTICE        apiary m1-air-3 / Hive B
inspector   deepseek-r1-distill-14b  (no shared weights with the hive queen)
finding     AFB in b-2231: returns cached y when x is unchanged. The bench reuses x; decode never does.
lineage     b-1907 → … → b-2231   61 descendants
order       destroy 61 descendants and archive frames 4–9 · bench re-randomizes x per call
            restock from frames 1–3 · no comb leaves the apiary until 2 clean inspections
```

### 10. rorys-six: Lemma Bounty Board

*candidate · distance 2 · nearest Boring edges alien middle with reproduce (+1) · rare sides S12, S16 · cells 0*

**Sketch:** Proofs are used as fuel for speed, not as safety. The kernel generator posts how many cycles each unproven invariant is costing, and any party (human, local Lean lane, rival team) that proves one lets it turn a check into an `assume` and collect.

**Specimen:**
```
BOUNTY  prove 1 ≤ k ≤ 8 at every call site           unlocks: drop lane clamp        −2 cyc × 40k calls/s
BOUNTY  prove snapshot[n] written before rewind read  unlocks: drop sfence            −3 cyc
CLAIMED prove target ids < 2^24                       unlocks: pack ids, vpcmpeqd→16 lanes
        by local-lean-lane-2 · checked Lean 4 · merged · paid 6 cyc/step
```

### 11. empty-cell: Stopwatch Autocomplete

*candidate, cluster with Eval Bar · distance 2 · nearest LLM-driven evolutionary search (+8) · rare sides — · cells 4*

**Sketch:** As you type the NEON kernel, a local model offers ghost completions. Each one is spliced into the kernel, built, and timed on the same M1 before it appears. The ghosts are ranked by measured µs/layer instead of by likelihood. Every line gets its shape from a race the moment it is written.

**Specimen:**
```
    fmla  v8.4s,  v0.4s, v24.4s        // u_j += S[:,j]·k
  ▌ ld1   {v4.4s-v7.4s}, [x0], #64      31.2 µs/layer   ← Tab
    fmla  v9.4s,  v1.4s, v25.4s         31.8 µs/layer
    fmla  v8.4s,  v1.4s, v25.4s         36.0 µs/layer   (serial dep on v8)
  [model paused 140 ms while P-cluster timed 3 ghosts; fan: none]
```

### 12. wrong-medium: Juggling the Loads

*candidate · distance 2 · nearest Tile-level kernel DSL (+5) · rare sides — · cells 2*

**Sketch:** Memory-level parallelism in the tensor-info walk is written in siteswap juggling notation, with throw height as load-to-use distance in beats. A pattern is jugglable only if no two balls land in the same beat. A juggler runs it in the hall before it compiles.

**Specimen:** The model proposes `754` for one tensor record:

- The 7 is the `ldr` of the next name's length, landing at its bounds check.
- The 5 is the `ldp` of dims[0..1].
- The 4 is the `ldp` of dims[2..3].

The juggler drops a ball on the first cycle, because the 5 and the 4 both land on the same beat, so two values arrive at once at one multiply. The model re-proposes `753`. The juggler keeps it up for 100 catches, and it is emitted as an unrolled, software-pipelined loop with prefetch distance 7.

### 13. rorys-six: Explain-or-Delete

*stacked candidate, stack K · distance 1.5 · nearest Folklore trick catalogs (+5) · rare sides S16 · cells 0*

**Sketch:** Every line of a model-written kernel has to be claimed by a person who explains it in one sentence within 48 hours. Unclaimed lines are deleted and the kernel is re-benchmarked. Explaining, not writing, is how people earn rank.

**Specimen:**
```
verify_k8_avx2.s  claim window closed
L07 lea rdx,[rsi+rax*4+4]   @kestrel: "address of target[n+1], the bonus token's KV slot"  ✓ +1 rank
L09 vpermd ymm3,ymm7,ymm3   unclaimed → deleted · bench 10.9 → 10.9 cyc · tests ✓
L13 sfence                  @moss: "orders snapshot write before rewind publish"           ✓ +1 rank
```

### 14. empty-cell: Hollow Kernel Derby

*stacked candidate, stack A · distance 1.5 · nearest LLM-driven evolutionary search (+6) · rare sides — · cells 2*

**Sketch:** A local model generates hundreds of "hollow" kernels: only the loop skeleton, loads, stores, and prefetches of the GDN column pass, with no arithmetic. The M1 times every one. The fastest hollow skeleton becomes line 1 of the real kernel, and the math gets poured into it afterward. A filled kernel more than 8% slower than its own hollow is rejected.

**Specimen:**
```
$ derby hollow gdn.decode --n 300 --gen qwen2.5-coder-7b-q4 --on p-cluster
#217  hollow  bf16 col-pairs, 2 heads interleaved, prfm +4KiB      36.0 µs/layer
#088  hollow  fp32 col-major, one head at a time                   71.9 µs/layer
#301  hollow  bf16, heads swizzled so L2 prefetcher sees 1 stream   33.4 µs/layer
$ derby pour #301 --math two-dots+rank1
#301  filled  35.2 µs/layer   fill tax 5.4%  (< 8%)  → kept, #301 is now the kernel's spine
```

### 15. fish-water-flip: Session-Grown Kernel

*stacked candidate, stack B · distance 1 · nearest Self-rewriting binary · rare sides S5, S16 · cells 1*

**Sketch:** Each chat owns its own kernel lineage. While the human is typing, the model being served (Qwen3.5-0.8B-MTP) runs on the E-cores and proposes mutations to its own matvec. Every token the P-cores decode is a trial of one variant. The surviving kernel is saved inside the chat file, so reopening a conversation resumes its kernel along with its text.

**Specimen:**
```
chat-2026-12-05-1702.jsonl, last line:
{"role":"kernel","lineage":"7f3a..","gen":412,"tok_s":118.4,"parent":"e09c..",
 "mutation":"swap sdot order v16/v17; prfm 384→448","trials":96}
```
A different conversation on the same laptop runs a different binary.

### 16. rorys-six: Sourdough Model

*stacked candidate, stack B · distance 1 · nearest LLMs trained on performance-improving edits · rare sides S5, S16 · cells 1*

**Sketch:** A small code model is fine-tuned continually on a single machine. It feeds only on that machine's perf counters and accepted kernels, and it passes to the next owner with the hardware, like a starter culture.

**Specimen:**
```
# /etc/starter.toml   (travels with the laptop)
[starter]
born        = "2019-03-11 · MacBookPro15,1 · i7-8850H"
feedings    = 1412          # accepted kernels + their counter traces
last_meal   = "verify_k8_avx2.s  (−11 cyc, rewind path fused)"
temperament = "loves vpermilps, distrusts gathers"
owners      = ["original", "second owner (2024)"]
```

### 17. distant-organ: Mason's Marks

*stacked candidate, stack K · distance 1 · nearest Plural-mind role table · rare sides S12, S16 · cells 0*

**Sketch:** Every instruction in the final binary carries the mark of the lane that cut it, and pay is by surviving stones. A lane's generation budget next week is proportional to its instructions still standing after the master mason's review.

**Specimen:**
```
0x1c40  tbl    v2.16b, {v24.16b}, v0.16b    ⊼  qwen-7b
0x1c44  tbl    v3.16b, {v25.16b}, v1.16b    ⋔  granite-8b
0x1c48  saddw  v16.8h, v16.8h, v2.8b        ⊼
PAY SHEET wk 49   ⊼ 41 stones · ⋔ 23 · ⊥ 0 (all replaced; budget cut to floor)
```

### 18. empty-cell: Honest Forecast Breeding

*candidate · distance 1 · nearest LLM-driven evolutionary search (+6) · rare sides — · cells 2*

**Sketch:** Every generated kernel must open with a prediction of its own speed and its bounding resource. The filter culls liars first: any kernel whose measured time misses its forecast by more than 5% dies, however fast it is. Only then are the honest survivors ranked by speed. The population evolves toward kernels that understand themselves.

**Specimen:**
```
// forecast: 33.0 µs/layer ±4%  bound=DRAM  bytes/elem=2r+2w  dots fused in load shadow
...
judge c044: measured 34.1 µs   err 3.3%  honest ✓   speed rank 2/57
judge c188: forecast 20.0 µs   measured 34.0 µs   culled (liar)
judge c190: forecast 40.0 µs   measured 22.0 µs   culled (liar; output check found skipped heads)
```

### 19. rorys-six: Eval Bar

*candidate, cluster with Stopwatch Autocomplete · distance 1 · nearest RL instruction-level discovery (+10) · rare sides — · cells 1*

**Sketch:** The status flips: the human writes the assembly and the RL policy's value network becomes the commentator. Like an engine eval bar on a chess broadcast, it shows how many cycles ahead or behind each typed move puts the kernel, along with the engine's best line.

**Specimen:**
```
│+2.1│  you: vpcmpeqd ymm0, ymm1, ymm2
│    │  engine best line: 1. vmovmskps  2. not  3. tzcnt   (+2.1 cyc vs incumbent)
│-6.2│  you: cmp [rdi+rcx*4], edx ; jne .Lmiss
│ ?? │  "scalar branch on the mismatch: the one position in this loop that is truly random. Mispredicts every step."
```

### 20. rorys-six: Glance Reward

*candidate · distance 1 · nearest RL instruction-level discovery (+10) · rare sides — · cells 1*

**Sketch:** An RL agent proposes instruction-level edits. Timing is only a hard gate; the actual reward is how fast the human approves the diff. The agent learns to find speedups that a person can approve at a glance.

**Specimen:**
```
move 41  vmovmskps→vptest+jz early-out on full accept   Δ −1.5 cyc  approved in 1.8 s   r = +1.00
move 42  9-instr LUT replacing tzcnt                    Δ −2.1 cyc  hovered 31 s, ✗    r = −0.60
move 43  hoist vpbroadcastd(k) out of step loop         Δ −1.0 cyc  approved in 0.9 s   r = +1.00
policy note: learned "one idea per diff, ≤4 lines"
```

### 21. rorys-six: Grammar Fitted to the Drafter

*candidate · distance 1 · nearest LLMs trained on compiler IR and assembly (+6) · rare sides — · cells 0*

**Sketch:** Instead of training the model on the assembly language, the house assembly dialect is fitted to the model. Ten thousand samples from a local 0.8B coder are mined for its recurring idioms. Each idiom gets one frozen machine meaning, so whatever the model naturally writes already assembles.

**Specimen:**
```
; written by qwen-coder-0.8b, unedited; legal because the dialect learned it
n = first_mismatch(draft[0:8], tgt[0:8])    ; frozen: vpcmpeqd / vmovmskps / not / tzcnt
commit draft[0:n], tgt[n]
rewind state to n                            ; frozen: KV len := pos+n+1; delta_state := snap[n]
```
```
# dialect.toml entry
[idiom.first_mismatch]
seen_in_samples = 4112
meaning = "tzcnt(~movemask(cmpeq_epi32(a,b)))"
frozen_since = "2026-11-02"
```

### 22. rorys-six: Proof Golf

*candidate · distance 0.5 · nearest Verified peephole rewrites · rare sides — · cells 0*

**Sketch:** Many candidate kernels are generated, and the winner is the one with the shortest machine-checked correctness proof, under a posted exchange rate between cycles and proof lines.

**Specimen:**
```
rate: 1 cycle = 40 proof lines
cand  cycles  proof_lines  score
A      9.0      212        9.0 + 5.30 = 14.30
B     10.0       14       10.0 + 0.35 = 10.35   ← ships
C      9.5       61        9.5 + 1.53 = 11.03
note: A's extra cycle came from a branchy tail split nobody can hold in their head
```

## Biases revealed

1. **The non-text program is always a time × resource grid.** At least 14 glimpses drew a grid of cycle by pipe, register, or core and called it a quartet, a canvas, a figured bass, a square dance, a Labanotation staff, a weaving draft, a crop rotation, a shared-memory grid, a breathing chart, a typesetter's measure, a siteswap, or a change-ringing method. Once the program leaves text, it turns into the reservation table every scheduler already draws. The "of course" nobody said: *a program's natural non-text form is a schedule grid*.
2. **The AI proposes and the human disposes.** Every S4=T × S9=T glimpse has the model generating and the human accepting, rejecting, swiping, feeding, or clicking. In the medium lanes the human is an oracle (juggler, dancer, ringer, card dealer) but never the bulk generator, and the machine never judges taste. Humans filter and machines produce, in every glimpse.
3. **Renegotiate once, then re-pin.** Most S2 tails glimpses changed the behavior and then fixed a new reference right away: Canonized Bug, Declared Underflow, Well-Tempered Accumulation, Chip-Bound Weights, Generalization Legend's legend, Certified Sloppiness's ε label. O2 survived in costume: there is still exactly one correct answer; it just moved.
4. **Optimizing means editing instructions.** The fish-water lane showed that the catalog assumed the optimizer changes code. Eight of its glimpses, and twelve across all lanes, kept the code fixed and moved weights, formats, residency, or knobs instead. Only three stars live there. That gap is now slice S17.
5. **One laptop, one model family, now.** Every test-bed ran on the M1, and four of the five were LLM-inference kernels. Thermal sag on a fanless Air showed up in two lanes and became S18, with help from the instrument. No glimpse targets an OS path, a database, a codec, a network stack, or a fleet. There was also test-bed bleed: lanes reused their own test-bed's algorithm as the method. rorys-six turned speculative decoding into a review process four times, and wrong-medium turned "two exits" into the grammar of every medium.
6. **Independent parties are different model weights.** Other model lineages in costume filled most of S12 tails: a pilot association, a bell band, a bee inspector, a feed partner, a hollow-square choir. Only rorys-six brought real institutions with something at stake (an insurer, a bounty board, a license). Real strangers with their own machines never appear, and S11=T × S12=T is still empty.
7. **The satellites sit in practices nobody surveyed:** LLM-inference efficiency research, dependable and approximate computing, and verified binary-format parsing (see Spot survey).

## New slices

Two glimpses were clearly different from their nearest star but sat at distance 0, so the slices were missing two dimensions. Both new slices are added to `sky.toml` before `[stars]`, and every star and glimpse is placed on them.

| id | razor | heads (lit) | tails (dark) | Revealed by | Stars on tails | Stars at `?` |
|---|---|---|---|---|---|---|
| S17 | what the optimizer edits (r1 new) | the instructions: code, schedule, or compiler output | the data: weight layout, format, residency, or parameters, while the code stays put | Tide Layout (distance 0 to JIT and tiered runtime specialization) | Data-oriented design; Weight surgery as optimization; Learned systems components | Strike where incumbent kernels are young; Bitslicing; Vectorized interpretation; Bit-true fixed-point conversion |
| S18 | physics of fast (r1 new) | time on a cool, unthrottled machine; heat, power, and energy left out | heat, power, or energy is in the objective: sustained under throttling, per watt, or per joule | Paceline (distance 0 to Copy-and-patch stencils), plus stack D | PPA design-space closure loops | — |

On the glimpse side, S17 tails holds 12 glimpses and S18 tails holds 5. Both are now the least-visited dark sides on the mask: S18 has 1 star of 118 and S17 has 3. Two new surprising cells appear, S14=T × S17=T and S12=T × S17=T. S18 is partly a test-bed artifact, so don't aim a lane at it unless the test-bed changes. S17 is a fair target for a later round.

## Next filters

| # | Filter | Bias it answers | Aim (filled in) | Slice side |
|---|---|---|---|---|
| 1 | **Role Reversal** (receives the residue list as embers) | 2, and also 6 | Reverse who generates and who judges. A person, or a room of people, produces candidates in bulk, and the machine filters, scores, or teaches. Or the hardware or the workload writes the program and the person becomes the tool: the M1's performance counters, the bytes of the model file, the user's keystroke timing, or the local open-weight models in /var/lib/shared-models as the authors. Test-bed: an LZ4 or zstd decompression inner loop on the M1, not LLM inference. | S9 tails, reversed |
| 2 | **Zoom** (audience: one person up to all of humanity) | 5 and 6 | Fill the still-empty cell S11=T × S12=T: one source fanned out to many units AND independent parties pushing on it. The parties are real strangers and organizations with their own mixed machines (old phones, school Chromebooks, donated laptops, a public library's PCs), not other model lineages. Test-bed: a packet filter or a SQLite query operator, run on whatever the fleet has. | S11 tails × S12 tails |
| 3 | **Wide Field** | 3 | Delete O2, "a reference defines correct", and put nothing back. No pinned hash, golden trajectory, canonical build, certified ε label, or majority vote may return as the new reference. What is ordinary when behavior is only judged in use? The people it acts on know the method is running. Test-bed: an audio resampler or image downscaler on the M1. | S2 tails |

**Embers go to Role Reversal.** It changes who or what the idea is built around, and many residues (the whistle vocabulary, the fallow register, the folding dummy, the page-touch budget, the thermal daemon as co-author, the licensed local tuner) are built around a role.

## Spot survey

The satellites cluster in three practices that no surveyor lane covered.

1. **Dependable and approximate computing (recommended first).** About 11 satellites landed here: ABFT, N-version programming and TMR, DIVA checker cores, Blum–Kannan result checkers, Rely, ACCEPT, loop perforation, bit-exact codec arithmetic (H.264 integer transform, ETSI basic operators), and FTZ and float controls. Next round's Wide Field lane aims at S2 tails, so this region should be masked before that lane runs.
2. **LLM-inference efficiency research, 2023–2026.** About 12 satellites landed here: activation sparsity (Deja Vu, PowerInfer, TEAL, GRIFFIN), bit-plane and dynamic precision (Any-Precision LLM, progressive mixed-precision decoding), relaxed speculative acceptance (Medusa typical acceptance), runtime weight repacking (llama.cpp), exact top-k and MIPS screening (LEMP, FEXIPRO), verifiable inference (TOPLOC), and AlphaEvolve-style self-optimization. Survey this if a second surveyor is cheap, or if any round-2 test-bed stays on LLM inference.
3. **Verified binary-format parsing and LangSec (smaller).** About 6 satellites, all from the loader test-bed: EverParse, Kaitai Struct, safetensors' header validation, simdutf-style branch-free validation, and data-parallel FSMs.

## Favorite hot pixels

- **Flat-Fold Proof:** Maekawa's theorem as a totality proof for a GGUF loader. "That gives 2 M and 4 V, and the sheet collapses flat."
- **Cadence Rule:** the halting problem by ear. "A walking bass that never reaches the root is an unbounded loop, and you can hear it."
- **Calling the Tip:** pose estimation from the balcony as an instruction scheduler. "Allemande left the umulh, all eight home!"
- **Acequia:** "you pour 1 litre for a 1 GB file."
- **Rosetta Bytes:** one 2,048-byte buffer that is both an AArch64 function and an AGX shader. "tok 77 → CPU   tok 78 → GPU   tok 79 → CPU"
- **Plain Bob on the Accumulators + Truth of the Touch:** two lanes independently rang changes on registers (stack E). "720 Plain Bob Minor · gate_proj · true · 60.4 tok/s"
- **Plainsong Runtime** (hallway): "the silence is the rejection."
- **Deserved Machine** (hallway): it runs the derivation backward and goes shopping for hardware.
- Honorable ghost, **Kernel Tamagotchi:** "(unfed 3 days → temp 1.4, moves get weird)"

What the mask taught us: both hallways leave the unit the same way. One ends in a machine specification instead of code, and the other ends in human execution instead of a machine.
