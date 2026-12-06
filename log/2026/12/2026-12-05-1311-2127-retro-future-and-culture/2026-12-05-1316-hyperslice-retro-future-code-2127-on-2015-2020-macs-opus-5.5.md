Source: [[log/2026/12/2026-12-05-1220-software-engineering-class-elimination/2026-12-05-1229-hyperslice-software-engineering-problems-super-solutions-evil-twins-opus-5.5|2026-12-05-1229-hyperslice-software-engineering-problems-super-solutions-evil-twins-opus-5.5]]

# Hyperslice: retro-future code in 2127 for 2015–2020 Macs (opus-5.5)

- Date: 2026-12-05 13:16
- Model: claude-opus-5-5 (suffix `opus-5.5`)
- Variant: Junior speed with Pro hooks (§14). This is a forecast, so every slice carries a confidence label (§0).
- Lineage: fifth note in the series.
  - [[log/2026/12/2026-12-05-1116-assembly-syntax-and-ai-fitness/2026-12-05-1122-hyperslice-assembly-syntax-space-opus-5.5|syntax]]
  - [[log/2026/12/2026-12-05-1116-assembly-syntax-and-ai-fitness/2026-12-05-1129-hyperslice-ai-assembly-fitness-opus-5.5|AI-asm fitness]]
  - [[log/2026/12/2026-12-05-1159-human-needs/2026-12-05-1204-hyperslice-human-needs-certainty-novelty-growth-contribution-opus-5.5|human needs]]
  - the software-engineering note linked above
- Independence: the folder now holds [`2026-12-05-1311-retro-future-code-2127-sol-6.2.md`](2026-12-05-1311-retro-future-code-2127-sol-6.2.md) and two `m1-open-weight-model` notes (1204, 1205). I haven't opened them or any other sol-6.2 note.
- Grounding: this note was written on an **Apple MacBook Air (M1, 2020), 16 GB, running Arch Linux with kernel 7.3 on aarch64** (from `uname`, the device tree, `lscpu`, `free`). That machine is itself one of the "ancient hardware + late-2026 OS" targets, and §1 uses its CPU flags.
- Seed (user): "now let's mentally jump through time to the year 2127. born in 2081, you're doing a fun project to build some software for the ancient hardware from the very end of the pre-AI era of 2015-2020 e.g. late 2015 x86 mac mini, 2020 M1 Apple Silicon, etc … you're going to use 2127 best practices and norms, but with the constraints of 2015-2020 hardware and late 2026 OS. You've found copies of some of the open weights of some ancient late 2026 era AI models and you're going to get them running with some new code that you and your 2127 AI pals will write. use hyperslice to describe what that hybrid retro-future code is least unlikely to look like … include which pre-AI status quo software norms are just not problems anymore and why the 2127 status quo no longer has those issues"

## 0. Frame

**In-world sketch (illustrative):**

> I'm 46. My workbench has a 2020 MacBook Air with the battery pulled and a Late 2014 Mac mini with fresh thermal paste. Somebody in the scene found a 2026 checkpoint on an old drive. My pals and I want the Air to run it at full speed, as authentically as the period hardware allows, and drive a real-time visual from its output. Nobody here writes code the way they did in 2026. That would be like hand-cranking a car.

**What "least unlikely" means.** The year 2127 can't be seen from 2026, so each claim gets a confidence label:

| Label | Basis |
|---|---|
| **strong** | follows from physics, from frozen specs, or from the targets' own constraints. 2127 can't change these. |
| **lean** | follows from long trends that would have to reverse. The earlier notes' findings (laws, content addressing, determinism, lens stores) are the trend lines. |
| **toss-up** | depends on 2127 norms nobody can see from here |

§8 lists the alternate futures in which the lean claims flip.

**Analogy that anchors the forecast.** Retro hobbyists in 2026 who write for NES, C64, or Game Boy develop on modern machines. They use cycle-accurate emulators, modern assemblers, version control, and test ROMs, and they ship to the old hardware. They bring 2026 norms to 1985 constraints; they don't reenact 1985 workflows. The fitness note already found retro targets to be the best AI-asm terrain: frozen spec, perfect emulators, cheap oracles, zero blast radius. The 2127 project is the same move, a century later.

**Hyperblob:** every artifact that a 2127 hobbyist and their AI pals could produce to make 2015–2020 Macs, running a late-2026 OS, do cool things, including running relic open-weight models.

**Target T:** the shape that code is least unlikely to have.

## 1. The targets (2026 knowledge)

| Machine | CPU and SIMD | RAM and bandwidth | GPU and accelerators | Late-2026 OS reality | Ceiling for an 8B dense model at ~4.5 bits (≈ 4.5 GB read per token) |
|---|---|---|---|---|---|
| Mac mini, Late 2014 (Macmini7,1) | Haswell, dual-core with HT (i5-4260U up to i7-4578U); AVX2, FMA3, F16C; no AVX-512 | 4/8/16 GB LPDDR3-1600, soldered; ~25.6 GB/s | Intel HD 5000 / Iris 5100 | officially tops out at macOS 12 Monterey, so "late 2026 OS" means Linux or an unofficially patched macOS | ≲ 5–6 tok/s |
| Mac mini 2018 (Macmini8,1) | Coffee Lake, 4–6 cores; AVX2; no AVX-512; T2 chip | up to 64 GB DDR4-2666 SO-DIMM; ~42.7 GB/s | Intel UHD 630 | macOS 26 Tahoe, which Apple said is the last release for Intel Macs, or Linux | ≲ 9–10 tok/s |
| M1 Mac mini / MacBook Air (2020) | 4 Firestorm + 4 Icestorm cores; NEON with FP16 arithmetic and dot product (this machine shows `asimdhp`, `asimddp`, `asimdfhm`); no bf16 or i8mm flags; undocumented AMX coprocessor | 8/16 GB LPDDR4X-4266 unified; ~68 GB/s | 7/8-core GPU (~2.6 TFLOPS FP32); 16-core Neural Engine (~11 TOPS) | macOS (Metal, Core ML, ANE), or Asahi-family Linux like this machine (open GPU drivers; no mainline ANE support as far as I know) | ≲ 15 tok/s |

Notes:

- **No Mac mini shipped in 2015.** A Mac mini bought in late 2015 is the Late 2014 model, which stayed on sale until 2018. If the "late 2015 x86 Mac" is actually an iMac (Skylake), the razors still hold and only the numbers change.
- The ceilings are upper bounds. Decode reads every weight once per token, so tok/s ≤ bandwidth ÷ model bytes, and real runtimes land below that. Capacity is the other limit: a 16 GB machine holds roughly a 12 GB model plus KV cache, and an 8 GB machine roughly half that.
- The M1 MacBook Air is **fanless** and throttles under sustained load. It also has a battery that will have been dead for a century.

## 2. Slice log

Format: **Razor**, then Blob A | Blob B, then where T lands with a confidence label, then notes.

### S01 Where development happens
- A **On-target**: the toolchain runs on the old Mac. | B **Cross**: a 2127 host generates the artifacts, and the target only runs them.
- **T → B, strong.** The retro scene already works this way. A 2127 toolchain won't run on a Haswell, and wouldn't be fun there anyway.
- The target is the **final oracle**, not the workshop. Exceptions: probing, measurement, and the relic model itself run on-target.

### S02 What the human authors
- A **Implementation** | B **Intent**: laws, budgets, examples, taste samples.
- **T → B, lean.** This is the 2026 law-driven-development thesis (Bend's README: humans stop writing and reading code, but still state intent precisely) carried a century forward.
- Exception: handcraft islands chosen for fun (S16).

### S03 Canonical store
- A **Text files in folders** | B **A content-addressed semantic graph**, with text as one of many lenses.
- **T → B, lean.** The syntax note (its W2/E5) and the software-engineering note (its E9) both pointed here.
- Seeds visible in 2026: Unison, and Bend's hub, where "a hub package is a hash, unless its author names and versions it".

### S04 What runs on the metal
- A **Generic binaries** from a general compiler, portable across x86-64 or arm64. | B **Artifacts specialized for one exact SKU**, or even one unit, superoptimized and carrying proof certificates.
- **T → B, strong.** The hardware is frozen and fully characterized, so genericity buys nothing and costs speed the machine doesn't have.
- Sub-cut: does the artifact pass through a period compiler (clang 2026)? **T → no, lean.** Period compilers become reference oracles and museum pieces.

### S05 Assurance
- A **Period testing**: unit, integration, manual tries. | B **Laws and proofs** checked against an archived machine model, confirmed by runs on the real hardware.
- **T → B, lean.** This depends on F1 (§8).
- The software-engineering note's layered design (its Q7) becomes routine: ∀ over the model, ∃ but real on the unit.

### S06 Source of hardware knowledge
- A **Vendor documentation** | B **The archive**: reverse-engineered, community-built machine models, the "Mesen of Apple Silicon".
- **T → B, strong for M1.** Apple never documented AMX, the internals of the ANE, or the GPU ISA. Seeds in 2026: Asahi's platform and GPU reverse engineering, m1n1, community AMX documentation.
- For Haswell, vendor documentation is mostly enough: Intel's SDM plus measured tables (uops.info, Agner Fog).

### S07 Relationship to the OS
- A **Native citizen**: app bundles, frameworks, GUI toolkits, package managers. | B **Minimal guest**: one static or near-static binary behind a narrow capability shim, with nothing installed.
- **T → B, lean.** OS-specific facts that shape the shim:
  - **Linux** keeps a stable syscall ABI, so a static binary with raw syscalls works.
  - **macOS** doesn't promise stable syscalls. The stable boundary is libSystem; Go moved to calling libSystem on macOS around 2018–19 for this reason.
  - **macOS on arm64** requires all code to be signed, though an ad-hoc signature is enough.
  - On M1, the GPU goes through Metal on macOS and the Asahi drivers on Linux. The Neural Engine goes through Core ML on macOS only.

### S08 The OS's era
- A **Dragged into 2127**: real clock, live network, updates. | B **Kept in its own era**: offline or bridged, with a period-plausible clock, frozen.
- **T → B, strong.** Reasons:
  - Root certificates and protocols have expired, and no update will ever come.
  - Date edges: the NTP era rollover in 2036 needs clients that infer the era; HFS+ dates end in 2040; FAT dates end in 2107. 64-bit `time_t`, APFS, and ext4 are fine.
  - Signing and certificate-validity checks are untested at a 2127 clock.
- The network goes through a 2127 gateway that speaks period protocols. That's the trick 2026 C64 users play with Wi-Fi "modems".

### S09 The relic model's role
- A **Trusted component**: its output drives actions. | B **Untrusted peripheral**: its output is data, grammar-constrained, capability-scoped, and checked by laws in the wrapper.
- **T → B, strong.** The 2127 hobbyist is a naturalist studying a relic, not an operator relying on a tool. Laws go on the *wrapper* ("the model's output never reaches a syscall except writing to the screen"), never on the model.

### S10 Model fidelity
- A **Improved**: requantized, distilled, patched, fine-tuned. | B **Authentic**: reproduces the 2026 reference behavior under a declared accuracy profile.
- **T → B as the baseline, with declared variants, lean.** Precedent: emulator accuracy settings and cycle-accuracy purism.
- **Speedups that preserve authenticity are allowed.** Speculative decoding preserves the output distribution: exact tokens under greedy decoding, and the same distribution under sampling through rejection sampling. So do KV-cache reuse and kernels that are proven equivalent.

### S11 Period software
- A **Dependency**: run llama.cpp, PyTorch, or MLX on the target. | B **Oracle and museum exhibit**: period stacks are references to diff against, never part of the build.
- **T → B, lean.** The best authenticity oracle is the period runtime itself: "our runtime emits the same tokens as the period llama.cpp build on the same machine". Period code is read as a primary source.

### S12 Numerics
- A **Close enough**: whatever reduction order the kernel happens to use. | B **Declared numeric spec**: fixed reduction order, bit-reproducible across Haswell and M1.
- **T → B by default, with an explicit "fast, nondeterministic" escape, lean.**
- Bit-identity across the two ISAs requires the common subset of operations. Haswell has FMA but only F16C conversion; M1 has FP16 arithmetic and dot product. Cost: Q1.

> Boredom point. S13–S26 are the "at least that many more" pass.

### S13 Resource posture
- A **Abundance habits**: 2127 defaults where memory and compute don't matter. | B **Scarcity craft**: budgets as laws for RAM, bandwidth, temperature, flash writes, and binary size.
- **T → B, strong.** Physics (§1, W1). For someone from 2127, the scarcity *is* the fun, as it was for the demoscene.

### S14 Physical aging
- A **Assume pristine hardware** | B **Aging-aware**: a fault model in the proofs, runtime self-checks, gentle duty cycles.
- **T → B, strong.** Specifics:
  - These Macs have no ECC, so weights get checksummed in RAM and critical paths get redundant checks.
  - Apple Silicon Macs reportedly need the internal SSD in order to boot at all. So: no swap, minimal writes, read-only `mmap` for weights. Reads barely wear NAND; writes do.
  - Thermal paste, capacitors, and batteries all age.
- Conservation ethic: don't kill a hundred-year-old machine. Arcade collectors running original boards in 2026 have the same rule.

### S15 Development loop
- A **Hardware-first**: edit, then run on the real machine. | B **Twin-first**: iterate on the archived digital twin, and use the real unit for calibration and final confirmation.
- **T → B, strong.** A per-unit calibration profile (measured memory timing, thermal curve, bad-block map) corrects the twin for this specific unit's aging.

### S16 Where the fun lives
- A **Everything delegated**: the AI pals do it all while the human watches. | B **Chosen handcraft islands**: the human crafts what they enjoy, and the AI pals act as opponents, coaches, and verifiers.
- **T → B, lean.** This is the fitness note's "value in the act" (its S14/Q3). In 2127, hand-writing a NEON dequantization kernel is like hand-cutting dovetails in 2026: optional, and judged by the same gate as the AI's version.

### S17 Who reads what
- A **Humans read source** | B **Humans read** laws, budgets, demos, and on-demand lenses, **while the AI pals read the graph**.
- **T → B, strong (given S02 and S03).**
- For flavor, a human can open a *period lens*: view the artifact as 2026 Rust, or as AT&T assembly. The syntax note's question, "what should assembly syntax look like?", becomes "which lens do I want today?"

### S18 Unit of reuse
- A **Named packages from registries** | B **Content-addressed, proven fragments** with capability manifests, never fetched from a registry at build time.
- **T → B, lean.** This is the software-engineering note's §1.13 genocide, completed.

### S19 Concurrency
- A **Threads and locks** | B **Schedules derived from the core topology** (2 cores / 4 threads on Haswell; 4P + 4E on M1), compiled as proven dataflow.
- **T → B, strong.**
- Residual: macOS offers no hard core pinning on Apple Silicon (QoS classes are only hints), so there the schedule is a law about *observed* behavior. On Linux, affinity works.

### S20 Artifact identity
- A **Mutable builds with version numbers** | B **Content-addressed, reproducible, signed** (ad-hoc on arm64 macOS).
- **T → B, strong.**

### S21 Medium for intent
- A **A natural-language prompt alone** | B **Laws, budgets, examples, and taste samples** ("more like these").
- **T → B, lean.** "Cool" can't be written as a law (W2). Taste arrives as examples and as picks among variants.

### S22 Relic hygiene
- A **Relics executed as found**: pickle checkpoints, 2026 binaries, install scripts. | B **Relics treated as hostile data**: total parsers, sandboxed conversion, provenance hashes.
- **T → B, strong.** Pickle-based PyTorch checkpoints can run code when loaded. That's why safetensors and GGUF exist. The 2127 norm: data is never code.

### S23 Collaboration
- A **A team with process** | B **One human, their AI pals, and a scene.**
- **T → B, strong.** The social problems move to the scene: credit, authenticity claims, sharing.

### S24 Authenticity claims
- A **Claimed** ("trust me, it ran on real hardware") | B **Evidenced**: replayable hardware-in-the-loop traces, matched against the twin.
- **T → B, lean.** Precedent: speedrun verification in 2026.

### S25 Relic ethics and licensing
- A **Ignored** | B **Considered**: 2026 open-weight licenses read as period documents, plus whatever norms 2127 has about running old models.
- **T → toss-up.** The norms are unknowable from here, but it's plausible that they exist.

### S26 Error posture
- A **Exceptions, logs, crashes** | B **Total programs with typed outcomes**, plus hardware faults on a separate, monitored channel.
- **T → B, strong (given S05 and S14).**

### Rejected or merged
- **R1** Programming language choice: dissolved into lenses (S03, S17).
- **R2** GUI framework choice: outputs go through Metal, Vulkan, or a framebuffer. Merged into S07.
- **R3** Open vs closed source: sharing happens through the scene. Merged into S23.
- **R4** Cloud vs local: no period cloud is reachable. Merged into S08.

## 3. Squares

### Q1 Workload phase × S12 numerics: what determinism costs on scarce hardware

| | Bit-reproducible | Close enough |
|---|---|---|
| **Decode (bandwidth-bound)** | **nearly free**: the bottleneck is memory, not arithmetic order. This is the default. | no reason to take it |
| **Prefill (compute-bound)** | a real cost, especially on Haswell | the declared "fast" escape |

Finding: on these machines, determinism is close to free exactly where it matters most, during token generation.

### Q2 S09 role × S10 fidelity

| | Authentic | Improved |
|---|---|---|
| **Untrusted peripheral** | **museum grade**: the relic exactly as it was, in a cage (T) | a modded relic in a cage: fine as a declared variant |
| **Trusted component** | naive nostalgia: trusting a 2026 model's judgment | **worst cell**: a patched relic that you trust, whose behavior is neither original nor checked |

### Q3 S06 knowledge × S14 aging

| | Fully characterized | Partly undocumented |
|---|---|---|
| **Pristine** | proof alone is enough | probe, characterize, then prove |
| **Aging** | proof plus runtime self-checks plus per-unit calibration | gentle hardware-in-the-loop exploration, because the unit can't be replaced |

### Q4 S07 OS × target

| | macOS | Linux |
|---|---|---|
| **M1** | ANE via Core ML, Metal, AMX via Accelerate. A closed OS that has to be modeled empirically; ad-hoc signing. | an open stack that can be modeled completely; open GPU drivers; no ANE in 2026. This is the setup this note was written on. |
| **Late 2014 Mac mini** | officially stuck at Monterey (2021), so not "late 2026" without patches | the natural choice: stable syscalls, static binaries |

Finding: for the 2014 Mac mini, "late-2026 OS" effectively means Linux. For M1, it's a trade between the Neural Engine and transparency.

### Q5 Who crafted it × S05 assurance

| | Proven | Unproven |
|---|---|---|
| **Human-crafted** | **the sport**: the gate judges human and AI work the same way | **period reenactment**: writing 2026-style code by hand, for flavor |
| **AI-crafted** | the standard | out of era. Under F1, 2127 wouldn't ship unproven generated code. |

## 4. Walls and the hallways behind them

- **W1 Bandwidth and capacity (physics).** No 2127 cleverness beats ~68 GB/s on M1 or ~25.6 GB/s on the 2014 Mac mini. The hallway is **reading less per token without changing the math**:
  - speculative decoding, which preserves output
  - KV-cache reuse
  - for MoE relics, inactive experts left on the SSD and read on demand
  - splitting work across CPU, GPU, and (on macOS) the ANE
  - choosing smaller relics
- **W2 The taste wall.** "Cool" isn't a law. The hallway is **taste by example**: the AI pals generate variants, the human picks, and the human is the oracle (the fitness note's act-value; the human-needs note's Explorer).
- **W3 Trusted base and aging.** Proofs hold for the machine model, and a hundred-year-old unit drifts away from it. The hallway is **per-unit calibration, runtime self-checks, and a fault model written into the laws**. This is the software-engineering note's W7, with rust on it.
- **W4 Relic opacity.** The ancient model can't be proven to do anything useful, because it's statistical. The hallway is **naturalism**: behavioral study through eval suites, with laws on the cage, not on the creature.
- **W5 The closed-OS wall.** Late-2026 macOS can't be modeled from source. The hallway is **a minimal surface plus empirical differential probing**, or choosing Linux.
- **W6 The forecast wall.** 2127 norms are invisible from 2026. The hallway is to anchor on physics and frozen specs (strong), extrapolate long trends (lean), mark everything else (toss-up), and name the alternate futures (§8).

## 5. Sketch: what the project least unlikely looks like

This is illustrative. The law syntax is borrowed from Bend 2 as the nearest 2026 ancestor; it is not valid Bend.

```text
relic-oracle/                       # one human + AI pals, 2127
  INTENT.md                         # human: "make the M1 Air run the 2026 relic at
                                    #  full authentic speed and paint its thoughts
                                    #  as a real-time visual"
  LAWS/                             # human-owned; implementers can't edit
    budget.law      RAM ≤ 14.5 GiB; flash writes ≤ 1 MiB/hour; no swap
    thermal.law     sustained die temp ≤ 85 °C (fanless Air)
    authentic.law   fast runtime ≡ reference semantics (proven);
                    reference ≈ period build tokens (measured, greedy, fixed prompts)
    cage.law        relic output never reaches a syscall except the frame writer
    era.law         no network but the gateway socket; clock comes from the era shim
  TASTE/                            # human-picked samples: "more like these"
  MACHINES/                         # archived digital twins + this unit's calibration
    m1-air-2020-16g.twin            (hash)
    this-unit.calib                 measured memory timing, thermal curve, NAND health
    linux-7.3-asahi.abi             empirical model of the period OS boundary
  RELICS/                           # hostile data, hash-pinned, read by total parsers
    weights.gguf  tokenizer  period-llama.cpp   (hashes; the last is an oracle only)
  ARTIFACTS/                        # generated, never hand-edited, one per unit
    m1-air-16g.elf  + proof certificate + lenses (asm, "2026 Rust", dataflow)
  ISLANDS/                          # human handcraft, same gate
    q4_dequant_neon.island          # my own kernel, racing my pals' version
```

```python
# LAWS/authentic.law (illustrative)
law decode_matches_reference:
  for prompt: Tokens
  {Runtime.greedy(prompt, 256n) == Reference.greedy(prompt, 256n) : Tokens}

law never_swaps:
  for run: Trace
  {Trace.swap_writes(run) == 0n : Nat}
```

**The shape in one line:** a **recipe, not a codebase**.

- Intent, laws, budgets, and taste are owned by the human.
- Twins and calibration are owned by the archive and the bench.
- Relics are pinned and caged.
- Artifacts are regenerated, never maintained.
- The scene shares recipes, and each member regenerates for their own unit.

## 6. Pre-AI norms that aren't problems anymore

Most pre-AI norms were coping mechanisms for three facts:

1. **Humans read, wrote, and maintained the same text the machine ran.**
2. **Building cost human time.**
3. **Many humans had to coordinate.**

In 2127, this project has none of the three. What survives is whatever was never about text, effort, or coordination: physics, taste, trust in the base, and the relic's opacity.

### 6.1 The dissolved norms

| Pre-AI norm or problem | Status here | Why it's gone in 2127 | What the retro target brings back |
|---|---|---|---|
| Formatting wars: tabs, braces, ASI | gone | no shared text exists to format; the store is a graph and text is a per-reader lens | — |
| Language wars | gone | languages are lenses over one semantic core | a "period lens" for flavor |
| Readability vs performance; "premature optimization" | gone | the human-facing form and the machine-facing form are separate artifacts linked by proof, so optimizing costs no readability | optimization becomes the fun (S13) |
| Code review as the human gate | replaced | the gate is the proof checker against human-owned laws; humans review laws and demos | law review is still human work: is the law complete? (the software-engineering note's S29) |
| Naming things | mostly gone | names are labels on content hashes, so renaming is free and local | names in the *laws* still matter: they're the human's vocabulary |
| Comments and documentation rot | gone | explanations are generated on demand from laws, proofs, and the graph | *why* the human wanted something stays in INTENT.md |
| Dependency hell, version pinning, semver | gone | content-addressed fragments with proven contracts; compatibility is proven, not promised | relics are fixed blobs, pinned by hash forever |
| Package ecosystem attacks | mostly gone | nothing is fetched from a registry at build; fragments are capability-scoped | **relic hygiene** (S22): pickle checkpoints and 2026 binaries with known CVEs |
| "Works on my machine" | gone | digital twin of the exact SKU plus hermetic generation | "works on the twin, not on this unit" from aging drift, handled by calibration |
| Flaky tests | gone | deterministic by construction; nondeterminism only enters through declared inputs | the period OS scheduler and thermal throttling, which are observed, not assumed |
| Unit vs integration vs E2E debates | dissolved | assurance is laws over the model plus confirmation runs on the unit | the real-hardware run is still the final oracle |
| Regressions ("fix one, break another") | mostly gone | every behavior anyone relies on is either written as a law or left unspecified and randomized, and each regeneration re-proves everything | taste regressions: "correct, but less cool" |
| Estimates and deadlines | gone | it's a hobby, and generation is cheap; the only estimates are runtime and thermal budgets, computed from the twin | hardware time is scarce, and long runs risk the relic |
| Meetings, Scrum, process | gone | one human plus AI pals; coordination happens inside the machines | the scene has its own norms |
| Bus factor, tacit knowledge | gone | the AI pals carry and explain all implementation knowledge, and the laws carry intent | the human's taste is a bus factor of one, by design |
| Tech debt, legacy, fear of rewrites | gone | regenerating from laws is cheap, so no code is ever "legacy" | **law debt**: stale or contradictory laws |
| Null, memory unsafety, data races | gone | proven when the artifact is generated | no ECC, so aging RAM can flip bits under a proven program (W3) |
| Monorepo vs multi-repo | gone | there are no repos, only a graph with views | — |
| DI vs no DI | gone | effects are capabilities passed explicitly; the OS boundary is one capability set | the period OS's ambient authority still sits underneath the shim |
| Merge conflicts | mostly gone | merges are semantic, on the graph | conflicting intents surface as an unsatisfiable set of laws, at proof time |
| Blame culture, burnout, crunch | gone | no team, no deadline | — |
| Cross-platform portability | inverted | one intent generates one artifact per exact target; portability is a property of the laws, not the code | laws mustn't bake in SKU assumptions |
| The security-patching treadmill | inverted | the target is frozen and no patches will ever come, so the posture is isolation, not patching | the relic OS keeps its 2026 vulnerabilities forever, hence S08 |
| Hyrum's law across versions | mostly gone on the 2127 side | contracts are proven | the late-2026 OS is a frozen Hyrum surface that has to be modeled empirically (W5) |
| Performance regressions | gone | budgets are laws, checked on the twin and measured on the unit | thermal and aging drift |
| Logging and observability | changed | the twin replays everything deterministically | logs mustn't wear out the relic's SSD |
| Copy-pasting from tutorials | gone | — | period sources (llama.cpp, Asahi docs, community AMX notes) are read as *archaeology* and cited |
| Onboarding, learning curves | changed | the AI pals teach on demand | the human *chooses* to learn retro skills, for the joy of it |

### 6.2 Root mechanisms (why the norms dissolved)

These are the software-engineering note's super solutions, assumed realized:

1. **Form split**: the human form (laws, lenses) is separated from the machine form (artifacts), with proof linking them. This dissolves formatting, naming, language wars, readability vs performance, docs rot, and review as gatekeeping.
2. **Regeneration replaces maintenance**: this dissolves tech debt, legacy fear, regression fear, and effort estimation.
3. **Content addressing with proven contracts**: this dissolves dependency hell, semver, repo-shape debates, most supply-chain attacks, and merge conflicts.
4. **Determinism plus digital twins**: this dissolves flaky tests, "works on my machine", and the unit-vs-integration debate.
5. **Separated authority**: the human owns the laws, and implementers can't edit them. This dissolves rubber-stamping and keeps the human in charge.
6. **A team of one human plus AI**: this dissolves coordination problems inside the project and moves them to the scene.

### 6.3 Norms the retro target brings back (as fun, not as pain)

- **Scarcity craft**: memory budgets, cache-aware layouts, bandwidth arithmetic, binary size.
- **Cycle and thermal accounting**: the fanless Air turns temperature into a design constraint.
- **I/O frugality**: flash writes are a non-renewable resource of an irreplaceable unit.
- **Offline-first**: the machine lives in its own era.
- **Period authenticity**: bit-faithful relic behavior, like cycle-accurate emulation.

### 6.4 Concerns that only exist in 2127

- **Relic hygiene** (S22) and **relic ethics** (S25)
- **Hardware conservation**: restoration, gentle duty cycles, and never risking the unit's only boot SSD
- **Authenticity evidence** for the scene (S24)
- **Era bridging**: protocol gateways and date shims (S08)

## 7. Exemplar placement: the "cool stuff" list

| Project | Target | Main wall | Key razors | Least-unlikely shape |
|---|---|---|---|---|
| Authentic decode of a 2026 relic at maximum speed | M1 mini or Air | W1 | S10, S12, S13 | proven NEON or Metal kernels; speculative decoding with an exactness proof; deterministic decode |
| The relic as a character in a real-time GPU demo | M1 | W2 | S09, S16, S21 | relic in a cage; frame budget as a law; taste set by examples |
| The Haswell mini as a slow "oracle box" that speaks at a few tokens per second | Late 2014 mini, Linux | W1 | S07, S13 | the slowness is the charm; a static binary using AVX2 and FMA |
| A two-machine pipeline: layers split across the Haswell mini and the M1 | both | W1 plus the link | S12, S19 | bit-identical handoff needs the common numeric subset (Q1) |
| Neural Engine archaeology | M1, macOS | W5 | S06, S07 | probe through Core ML, model it, then prove against the model |
| AMX archaeology | M1 | S06 | S06, S14 | 2026 community docs → the 2127 archive → direct use under laws |
| Fanless thermal art: the Air's throttling curve played as an instrument | M1 Air | W3 | S14 | thermal law plus per-unit calibration |
| Period reenactment: a llama.cpp-style C kernel written by hand, 2026-style | any | — | S16 | Q5's reenactment cell |
| A museum of date edges: the relic OS at 2036, 2038, 2040, 2107 | twin or VM only | — | S08 | never on the real unit |

## 8. Alternate futures (where the lean claims flip)

- **F1 Proof-native (the main line).** What this note describes.
- **F2 Vibes-native.** AI got good enough that 2127 skips formal laws. Code is generated, run, observed, and regenerated, and reliability comes from massive testing plus cheap regeneration.
  - Razors that flip: S05 (proofs become trials), Q5, and partly S12.
  - Unchanged: S01, S04, S08, S09, S13, S14, S22.
  - 2026 signal toward F2: most AI coding today is test-and-iterate, not proof.
- **F3 Collapse.** Knowledge and tooling were lost, and the 2127 hobbyist has worse tools for these machines than 2026 had. The code looks like archaeology rebuilding period stacks.
  - Razors that flip: S06, S15 (no twin exists), S01 (more on-target work).
  - 2026 signal: link rot, closed hardware, abandoned toolchains.
- **F4 Total delegation.** The AI pals do everything, including taste, and the human becomes the audience.
  - Razors that flip: S16, S21.
  - The human-needs note predicts this is unfulfilling, and hobby norms may resist it.

**Why F1 is least unlikely:**

- Frozen, fully specified targets are where proof is cheapest (the fitness note).
- Checking a proof is cheap, and machine-generated proofs were improving fast by 2024–25 (olympiad-level results, Lean/mathlib growth, Bend 2's law gate).
- Trusting generated code at scale needs mechanical checks.
- Authenticity is itself a spec, and a spec invites proof.

**Robust across F1, F2, and F4:** cross-development, per-unit generation, caged relics, era isolation, scarcity craft, aging-awareness, and relic hygiene. These are the strong slices.

## 9. Value inversions

- **Authenticity**, good → bad: purism can forbid useful speedups. The resolution is declared accuracy profiles, plus speedups that preserve authenticity (S10).
- **Scarcity**, bad → good: the constraint is the fun, the same as with the demoscene and the human-needs note's Explorer.
- **Proof**, good → bad: proof-gating a hobby can kill play. The resolution is a "sketch mode" marked visibly as unproven: the software-engineering note's counted escape hatch (its S05).
- **Delegation**, good → bad: it loses the value of doing the thing yourself (F4).
- **Era isolation**, good → bad: it can turn the machine into a museum piece that connects to nothing alive. The bridge (S08) is the repair.
- **Relic hygiene**, good → bad: over-sanitizing erases period quirks that are part of the authenticity, such as an exact tokenizer oddity. Keep quirks and write them down as laws of the relic.
- **Per-unit specialization**, good → bad: binaries can't be shared across the scene. Resolution: **share recipes, not binaries**, and let each member regenerate for their own unit.

## 10. Adversarial pass

| Claim | Attack | Verdict |
|---|---|---|
| S01 cross-development | 2127 people might enjoy developing natively on the relic | That's the reenactment cell (Q5). It's a niche. Survives. |
| S02 humans author intent | People will still write code for joy | Yes, in islands. Survives, scoped (S16). |
| S05 proofs | F2 happens instead | Wobbles. Marked as F1-dependent. |
| S06 the archive | Apple Silicon may never be fully documented | Wobbles. The hallway is probing (Q3), and the ANE stays the least-known part. |
| S08 era isolation | A 2127 bridge makes the relic a full citizen | Survives. The bridge is a translator, and the relic's own stack stays in its era. |
| S10 authenticity | Nobody will care about relic purity | Toss-up. Retro-scene precedent says some will. Declared profiles cover both camps. |
| Q1 determinism cost | Bit-reproducibility is too slow on old hardware | Survives for decode, which is bandwidth-bound. Prefill gets the escape hatch. |
| S14 aging | These machines will be dead by 2127 | A real risk: capacitors, NAND retention, batteries. Restoration becomes part of the hobby. Survives, with restoration as a precondition. |
| §1 facts | "Late 2015 x86 Mac mini" | No such model exists. Corrected to the Late 2014 model; the razors are unaffected. |
| §6 "gone" | Nothing is ever really gone | Fair. Each row lists what comes back on the retro target. "Gone" means gone as a *pain*, not as a topic. |

## 11. Robustness ranking (most cardinal first)

1. S13 Scarcity craft (physics)
2. S01 Cross-development
3. S08 Era isolation
4. S09 Relic as an untrusted peripheral
5. S14 Aging-awareness
6. S04 Per-SKU / per-unit specialization
7. S22 Relic hygiene
8. S15 Twin-first loop
9. S06 Knowledge from the archive
10. S07 Minimal guest
11. S02 The human authors intent
12. S03 Graph store
13. S17 Lenses
14. S05 Proof (F1-dependent)
15. S12 Numeric spec
16. S10 Authenticity
17. S16 Handcraft islands
18. S11 Period software as oracle
19. S18, S19, S20, S26
20. S21, S23, S24
21. S25 Relic ethics (toss-up)

## 12. Emerging picture

Least unlikely, the 2127 code for 2015–2020 Macs isn't "code" in the 2026 sense. It's a **recipe**:

- human-owned intent, laws, budgets, and taste samples
- an archived digital twin of the model of machine, plus a calibration profile of this particular unit
- relics (weights, tokenizer, period runtime) pinned by hash and treated as hostile data
- generated per-unit artifacts that carry proofs and open into any lens on demand

Nobody maintains code; people maintain recipes. The relic OS lives in its own era, reached through a bridge. The relic model lives in a cage and is studied the way a naturalist studies a creature.

The pre-AI norms mostly vanished because their three causes vanished: shared text, costly effort, and many coordinating humans. The retro target brings back a different set of constraints, and in 2127 they're the point of the hobby: physics, scarcity, aging, and taste.

## 13. Cross-links

- **Syntax note:** its lens store (E5) and "syntax as a lens" become the default (S03, S17). Assembly syntax becomes a viewing preference.
- **AI-asm fitness note:** retro and sandbox targets were its A-tier, because they're frozen, emulated, and oracled. This whole project is that tier, a century later. Its act-value finding becomes S16.
- **Human-needs note:** the hobby is an Explorer loop sitting on a Steward's secure base (the archive, the twins, the laws). The scene is where Scout and Steward work happens.
- **Software-engineering note:** §6 is that note's B poles, assumed realized. The six-shift audit still applies. For example, the relic OS's vulnerabilities aren't dissolved; they're *isolated*, which is a contained shift, not a hidden one.

## 14. Pro-variant probes (testable in 2026, some on this machine)

- **P1 Bandwidth ceiling.** Measure decode tok/s for a 4-bit 7–8B model on this M1 Air under Linux, and compare with ~68 GB/s ÷ model bytes. Tests §1 and W1.
- **P2 Thermal law.** Run sustained decode for 30 minutes on the fanless Air and record throttling. Tests whether temperature is a binding constraint (S13, S14).
- **P3 Determinism.** Same prompt, greedy decoding, across thread counts, and across this M1 and an x86 machine running the same period runtime. Count token divergences. Tests S12 and Q1.
- **P4 Proof feasibility now.** Have a 2026 AI write a Bend law and proof for a toy dequantization routine, and measure the effort. Tests whether F1 is already in reach.
- **P5 Relic hygiene census.** Find the fraction of popular open-weight repos that still ship only pickle checkpoints. Tests S22's urgency.
- **P6 Era edges.** In a VM, never on the real unit, set the clock to 2127 and run the period OS. List what breaks: TLS, signing, FAT, NTP. Tests S08.
- **P7 Inter-rater.** Compare against [`2026-12-05-1311-retro-future-code-2127-sol-6.2.md`](2026-12-05-1311-retro-future-code-2127-sol-6.2.md) once both runs are frozen.

## 15. Open threads

- What do the scene's authenticity norms look like? Hardware-in-the-loop traces? A demoparty-style "real hardware" category?
- Relic ethics: how 2127 regards running old models, and how 2026 open-weight licenses read a century later.
- For M1, Linux or macOS: transparency vs the Neural Engine? In 2026 this machine already chose Linux.
- Is there any use for the 2014 Mac mini's GPU? Its Vulkan support in Mesa is, as far as I know, non-conformant, so the CPU path may be the whole story.
- This very machine (M1 Air, Arch Linux 7.3) is a candidate relic. A cheap gift to 2127: archive its calibration data now (memory timing, thermal curve, SSD health), while it's young.
