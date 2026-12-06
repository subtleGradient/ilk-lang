# Glimpses already seen (r1), now part of the mask

Everything earlier rounds saw is bright now, candidates included. Don't rediscover these.

| Glimpse | Class | Reason |
|---|---|---|
| fish-water-flip: The Hymn Loop | satellite | BLIS packs every operand into one per-arch microkernel's format; llama.cpp's AArch64 runtime repack does the same for quant weights. |
| fish-water-flip: Tag-Bit Superblocks (the branch predictor is the specializer) | candidate | Per-group mixed bit-widths (SliM-LLM) and predictor-friendly interpreter dispatch (Rohou et al. 2015) exist separately; letting the predictor specialize a per-superblock format mix is unclaimed. It holds only where tag runs fit predictor history. |
| fish-water-flip: Format Descriptors, Not Kernels | candidate | Self-describing formats and TACO's format abstraction exist, but TACO compiles per format; one shuffle-driven kernel that decodes any quant layout from a 32-byte descriptor is not a known approach. |
| fish-water-flip: The Shape-Blind Lint | satellite | Shape-generic BLAS and dynamic-shape kernels already take dimensions in registers. |
| fish-water-flip: Specialization Sunset | satellite | Chromium feature flags carry expiry milestones; bench-gated retirement is a Class-killing ratchet move. |
| fish-water-flip: Bit-Plane Squint | satellite | Bit-plane weight storage (Any-Precision LLM, 2024) plus per-step dynamic precision (progressive mixed-precision decoding). |
| fish-water-flip: Session-Grown Kernel | stacked candidate | Self-rewriting binary plus one thing: the lineage is kept with the conversation and resumes with it. Two other lanes reached the same core. |
| fish-water-flip: Tide Layout | new slice | Distance 0 to JIT, yet it moves the weights, not the code (S17). Its parts exist: exact MIPS pruning with norm bounds (LEMP, FEXIPRO). |
| fish-water-flip: Kernel Quartet | ghost | Voice-controlled and sonified (Sonnet-style program auralization) reservation table; halo of Knitting-chart assembly. |
| fish-water-flip: Canvas Is the Schedule | ghost | Drag-and-drop visual schedule: a reservation table on a canvas; halo of Knitting-chart assembly. |
| fish-water-flip: The Kernel Layer | satellite | Soft logits over ops hardened by argmax is DARTS; differentiable program synthesis (TerpreT) and surrogate timing (DiffTune) exist. |
| fish-water-flip: Whiteboard Repo | satellite | Sketch-to-code: pix2code (2017), Sketch2Code, tldraw make-real (2023). |
| fish-water-flip: DRAM Zoning Map | satellite | Placement kept apart from code is a Legion mapper or Sequoia's memory hierarchy; page coloring zones DRAM. |
| fish-water-flip: Superblock Market | satellite | Heterogeneous work stealing (StarPU) plus fixed-order reproducible reduction (ReproBLAS, batch-invariant kernels); near Cross-ISA bit-identical numerics. |
| fish-water-flip: The Knob Vector | satellite | Runtime-parameterized kernels with online tuning (Active Harmony) and shared tuning logs (TVM TopHub). |
| fish-water-flip: Rosetta Bytes | hot pixel | Polyglot code exists for tiny gadgets (platform-independent programs, CCS 2010); one 2 KB buffer that is a fast kernel on both a CPU and a GPU ISA can't be. |
| fish-water-flip: Shared-Memory Score | satellite | Hot-swapping a running program from a live editable form is live coding (Sonic Pi, Extempore) and Smalltalk images. |
| fish-water-flip: Conversation Fingerprint Bitmap | satellite | Prompt-driven FFN neuron selection (GRIFFIN, 2024), contextual sparsity (Deja Vu), hot-neuron layouts (PowerInfer). |
| fish-water-flip: The Living Plant | satellite | Elastic operator fission and fusion under bottlenecks in stream processing (Gedik et al. 2014). |
| empty-cell: Hollow Kernel Derby | stacked candidate | Performance skeletons and decoupled access/execute exist, but mass-generating memory-only skeletons, crowning one, then pouring the math in under a fill-tax cap is unclaimed. Figured-Bass reached it from choral practice. |
| empty-cell: Stopwatch Autocomplete | candidate | Static cycle panes (Compiler Explorer with llvm-mca) and likelihood-ranked completion exist; completions built, timed on the target, and ranked by µs before display are not. |
| empty-cell: Reference Derby | satellite | Timing algebraically equivalent formulations and keeping the fastest is the FFTW and SPIRAL planner. |
| empty-cell: Fanless Soak Tournament | satellite | Sustained-performance testing (3DMark stress tests, Android Sustained Performance Mode) and power-capped tuning. |
| empty-cell: Honest Forecast Breeding | candidate | Performance assertions exist (Vetter and Worley 2002), but culling generated kernels on forecast error before ranking speed, as a reward-hacking filter, is unclaimed. |
| empty-cell: Histogram-First Casting | satellite | Fixing the cost first and searching for a correct sequence inside it is how superoptimizers enumerate; sketching adds the instruction constraints. |
| empty-cell: Wanted Poster Profile | candidate | No known approach draws the desired profile shape first and keeps generated kernels by their shape distance to it. |
| empty-cell: Fog-Bounded Approximation | candidate | Tolerances usually come from users (ACCEPT, Precimonious) or stochastic arithmetic (CADNA); licensing approximation by measured cross-engine disagreement on one chip is unclaimed. |
| empty-cell: Amnesia ECC | satellite | Checksum columns are ABFT (Huang and Abraham 1984); dropping corrupted values a DNN tolerates is standard approximate fault tolerance. |
| empty-cell: Contraction Watchdog | satellite | Invariant-based result checking (Blum and Kannan checkers, ABFT) and silent-data-corruption screening. |
| empty-cell: Chip-Bound Weights | satellite | Hardware-aware training for one chip's arithmetic (IBM aihwkit; QAT on the target integer path). |
| empty-cell: Argmax Quorum | satellite | N-version programming and triple modular redundancy with majority vote. |
| empty-cell: Declared Underflow | satellite | Declared flush-to-zero semantics per engine is FTZ/DAZ and Vulkan shader float controls. |
| empty-cell: Head Lottery Audit | satellite | Randomized spot-check verification (Freivalds) and sampled verifiable inference (TOPLOC, 2025). |
| empty-cell: Canonized Bug | satellite | Declaring an approximation canonical and bit-exact is how codecs work: H.264's integer transform, ETSI bit-exact basic operators. |
| empty-cell: m1n1 Session-as-Source | satellite | m1n1's proxy scripts already drive M1 bring-up interactively; unikernel appliances exist. |
| empty-cell: Wish-ISA Ledger | satellite | Emulating instructions until hardware has them is SIMDe; picking custom instructions from a workload is the ASIP flow (Tensilica XPRES). |
| empty-cell: Δ-ISA Phylogeny | candidate | Closest are IBM's TIMI (programs retranslated across hardware generations) and verified translation; AI-invented per-workload micro-ISAs, each with a proved translator to its parent, are unclaimed. |
| empty-cell: Deserved Machine | hot pixel (hallway) | Its output is a machine spec, not code; inverse roofline sits near Aladdin-style pre-RTL modeling. |
| empty-cell: Expiring Reasons | satellite | Executable checks guarding architecture decisions are fitness functions (Building Evolutionary Architectures, 2017). |
| empty-cell: Cited Silicon | halo | Assertion ledger with hardware probes as the asserted facts; autoconf-style feature probes. |
| empty-cell: Cell-Grid Staircase | satellite | Deriving a systolic cell grid from a recurrence (Moldovan, Quinton) by stepwise refinement. |
| empty-cell: Shape Census | satellite | Whole-system knob search (OtterTune, CherryPick) with every trial logged. |
| empty-cell: Fog Breeding | candidate | The search half is ACCEPT-style approximate tuning (Sampson et al. 2015); the gate from cross-engine fog, re-measured daily, keeps it dark. |
| distant-organ: Pilot Boards at the Fairway Buoy | satellite | GPU drivers already recompile or swap an app's shaders per machine (per-app profiles); FFTW wisdom and ATLAS tune at install. |
| distant-organ: Figured-Bass Realization | stacked candidate | Memory order written first with a per-load slot budget, upper voices realized by the AI; Hollow Kernel Derby reached the same core from an empty cell. |
| distant-organ: Staggered Breathing | satellite | Staggering per-core phase against shared-resource conflicts is diagonal block reordering against partition camping, and array skewing. |
| distant-organ: Generalization Legend | satellite | Per-SKU degraded behavior with a published list of what changed is a device profile (Unreal Device Profiles, scalability settings). |
| distant-organ: Hive Inspection | halo | LLM-driven evolutionary search with a human editing the run's configuration weekly. |
| distant-organ: Foulbrood Order | candidate | Cross-lineage judges are the Plural-mind role table; purging every descendant of a bench-gaming ancestor by lineage, not by behavior, is unclaimed. |
| distant-organ: Bee-Space Frames | satellite | Holes in a skeleton for a filler are sketching (Sketch, Rosette) and fill-in-the-middle. |
| distant-organ: Justified to the Measure | satellite | Filling a memory-bound iteration's slack with free work is Roofline-first plus slack scheduling (Huff 1993). |
| distant-organ: Imposition Sheet | satellite | Deriving the weight layout from a fixed kernel's fold is CuTe or Triton linear-layout algebra, and llama.cpp repacking. |
| distant-organ: Grade Rules over the Size Chart | satellite | Analytical blocking rules per shape (Low et al. 2016 for BLIS) and per-shape dispatch tables. |
| distant-organ: Seam Allowance | satellite | Reserved nop space patched in place is Linux kernel alternatives, -fpatchable-function-entry, and Windows hotpatch padding. |
| distant-organ: Plain Bob on the Accumulators | hot pixel | A true change-ringing touch says nothing about accumulator scheduling; one model per bell is decoration. |
| distant-organ: Shed and Pen | halo | Agentic coding CLI steered by short commands; interactive evolutionary computation. |
| distant-organ: The Feed Partner | halo | Plural-mind role table with one more role. |
| distant-organ: Cuvée of Cores | satellite | Per-core-type kernels in proportional static partitions on big.LITTLE, with scheduler hints (Thread Director). |
| distant-organ: Paceline | new slice | Distance 0 to Copy-and-patch, yet its objective is heat (S18). Parts exist: helper-thread prefetching (Collins et al. 2001), activity migration (Heo et al. 2003). |
| distant-organ: Well-Tempered Accumulation | satellite | Pinned bit-exact approximate arithmetic is the codec tradition; precision by block scale is mixed-precision accumulation. |
| distant-organ: Starter Share | stacked candidate | Kernel populations are kept per run, not handed machine to machine with a lineage card; three lanes reached this. |
| distant-organ: Registrant at the Console | satellite | Switching kernels on live activation statistics is adaptive sparsity (PowerInfer, TEAL) and inspector-executor libraries. |
| distant-organ: Polder Board | satellite | Market- or negotiation-based allocation of cache and bandwidth among agents (XChange, HPCA 2015). |
| distant-organ: Draft and Floats | satellite | A textile chart for instructions is the Knitting-chart assembly star. |
| distant-organ: Hollow Square | ghost | One glyph per instruction class (shape notes) is glyph-syntax glare and local canon. |
| distant-organ: Mason's Marks | stacked candidate | Bandit budgets across generator models exist (ShinkaEvolve); per-instruction maker marks that set next week's budget by surviving stones do not. |
| distant-organ: Prompt Book | satellite | Event-driven heterogeneous orchestration (Metal shared events, CUDA graphs, StarPU). |
| wrong-medium: Truth of the Touch | hot pixel | A true touch never repeats a register permutation, which says nothing about parse states or termination. |
| wrong-medium: Sixteen-Tablet Band | halo | Knitting-chart assembly with tablets for lanes; distance 0. |
| wrong-medium: The Rejection Rack | satellite | A total transition table is lex or re2c; tbl-shuffle DFAs exist (Hyperscan; Mytkowicz et al. 2014). |
| wrong-medium: Perennial Border | satellite | Profile-guided code layout and linker order files. |
| wrong-medium: Four-Field Rotation | satellite | Latin-square register rotation is modulo variable expansion (Lam 1988) or rotating register files. |
| wrong-medium: Calling the Tip | hot pixel | Pose estimation of dancers can't stand in for a list scheduler. |
| wrong-medium: Total (the board game) | satellite | Verification as a two-player game (DARPA CSFV Verigames) and fuzzer-versus-fixer loops. |
| wrong-medium: Two Eyes | satellite | Two independent checks per region is redundant validation; the Go frame adds no mechanism. |
| wrong-medium: Cadence Rule | hot pixel | Hearing that a phrase never cadences means listening forever: the halting problem by ear. |
| wrong-medium: Juggling the Loads | candidate | Siteswap's validity test (no two throws land on one beat) matches a single-port modulo constraint; no known use of siteswap as load-latency notation. |
| wrong-medium: Watertight Window | satellite | safetensors rejects overlapping or out-of-range tensor offsets; sorted interval checks are standard in loaders. |
| wrong-medium: Polarizer Stack | satellite | Branch-free SIMD validation (simdutf, simdjson). |
| wrong-medium: Acequia | hot pixel | A CNC sand table and a litre per gigabyte can't test a loader. |
| wrong-medium: Flat-Fold Proof | hot pixel | Maekawa's theorem counts folds at a vertex; it has no bearing on parse totality. |
| wrong-medium: Patience With Every Deal | satellite | Declarative format rules compiled to a validator are EverParse (3D) and Kaitai Struct; a move bound is a termination measure. |
| wrong-medium: Sand Mandala Loader | satellite | Hash-pinned loading (subresource integrity, Nix) and per-model engines (TensorRT). |
| wrong-medium: Labanotation Score | ghost | Make-it-visual with a borrowed dance notation; halo of Knitting-chart assembly. |
| wrong-medium: Bell for the Page | satellite | SIGBUS on a truncated mmap, and fault injection for it, are well known (LMDB and SQLite notes). |
| wrong-medium: Plainsong Runtime | hot pixel (hallway) | No code runs, by its own boundary label. |
| rorys-six: Grammar Fitted to the Drafter | candidate | Library learning (DreamCoder, LILO, Stitch) adds abstractions the model then calls; freezing a model's own habits as legal assembly is unclaimed. |
| rorys-six: Tab-to-Mismatch | satellite | Partial accept of ghost text (Copilot accept-next-word, Cursor Tab) with acceptance telemetry. |
| rorys-six: Boredom Gradient | satellite | Surprisal as a code-quality signal is the naturalness of software (Hindle 2012; Ray 2016 on buggy code). |
| rorys-six: Sourdough Model | stacked candidate | A code model fed only one machine's counters and accepted kernels, and sold with the hardware; three lanes reached this. |
| rorys-six: Strike-Through Review | satellite | Test-guided deletion is debloating (Chisel, CCS 2018) and GI's deletion operator. |
| rorys-six: Explain-or-Delete | stacked candidate | No known practice deletes the lines nobody claims to understand, then re-benches. |
| rorys-six: Slowness Hunter | satellite | Fuzzing for pathological slow inputs is PerfFuzz (2018) and SlowFuzz (2017). |
| rorys-six: Glance Reward | candidate | Implicit-feedback rewards exist in recommenders; reward from human approval latency on optimization diffs is unclaimed. |
| rorys-six: Kernel Tamagotchi | ghost | Gamified-pet glare over overnight RL search. |
| rorys-six: The One-Year Kernel | satellite | Long RL search for one routine is AlphaDev; per-chip superoptimizer runs exist. |
| rorys-six: One Cycle and Done | satellite | Bot-cadence tiny PRs (Dependabot, Renovate) on an agentic benchmark loop; the streak is glare. |
| rorys-six: Eval Bar | candidate | llvm-mca panes give static cycles; an engine-style bar with cycles ahead or behind per typed move, plus a best line, is unclaimed. |
| rorys-six: Certified Sloppiness | satellite | Relaxed draft acceptance (Medusa typical acceptance) and certified approximate programs (Rely, 2013). |
| rorys-six: Lemma Bounty Board | candidate | Proofs that remove checks are common; posting each unproven invariant's price in cycles for any party to claim is unclaimed. |
| rorys-six: Proof Golf | candidate | Parsimony pressure exists in GP; a posted cycles-to-proof-lines exchange rate as the selection rule is unclaimed. |
| rorys-six: Underwritten Assembly | satellite | Smart-contract cover priced by audits (Nexus Mutual) and cyber insurance with control discounts. |
| rorys-six: Speculative Kernels | satellite | A fast unchecked unit checked by a slow trusted one is DIVA (Austin 1999); near Golden-model co-simulation. |
| rorys-six: Unproven-Instruction License | satellite | Unsafe code gated by named reviewers (unsafe-Rust review rules in Chromium and Android). |
| rorys-six: Prefix-Merge Review | satellite | Stacked diffs with merge-up-to (Graphite, ghstack) plus agent redraft. |
| rorys-six: The Verifier Drafts Itself | satellite | AlphaEvolve sped up a kernel used to train its own model family; Self-rewriting binary covers the rest. |
