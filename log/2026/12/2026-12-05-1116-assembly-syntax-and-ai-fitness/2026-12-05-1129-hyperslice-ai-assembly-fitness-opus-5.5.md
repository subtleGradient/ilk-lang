Source: [[log/2026/12/2026-12-05-1116-assembly-syntax-and-ai-fitness/2026-12-05-1122-hyperslice-assembly-syntax-space-opus-5.5|2026-12-05-1122-hyperslice-assembly-syntax-space-opus-5.5]]

# Hyperslice: where writing it in assembly with AI is least and most unfit (opus-5.5)

- Date: 2026-12-05 11:29
- Model: claude-opus-5-5 (suffix `opus-5.5`)
- Variant: Junior speed with Pro hooks (§12). Same format as the parent note.
- Independence: a sibling run on this same question ([`2026-12-05-1122-assembly-ai-fitness-hyperslice-sol-6.2.md`](2026-12-05-1122-assembly-ai-fitness-hyperslice-sol-6.2.md)) is in the folder. I didn't read it, or the earlier sol-6.2 note.
- Seed (user): "hyperslice all the stuff where writing it in assembly with AI is least unfit and most unfit … include all the honey pots and hobby toy ideas, etc"

## 0. Hyperblob

The blob holds every artifact, task, project, stunt, and toy that someone could write, with AI as the main author. That includes products, kernels, firmware, demos, puzzles, CTFs, research rigs, business apps, and jokes. It also holds every reason someone might give for doing it in assembly.

Target **T**: the cells where *assembly as the language* × *AI as the author* is least unfit. The question's wording ("least unfit") already assumes that unfit is the default. I accepted that framing, then tested it in §4.

Vocabulary:

- **Honeypot**: a cell that looks like T from outside and isn't.
- **Toy**: a cell where fitness is measured in joy or learning rather than ROI.

## 1. Slice log

Format: **Razor**, then Blob A | Blob B, then where T lands, then notes.

### S01 Language necessity
- A **Forced**: no other language can say it. That covers:
  - exact bytes
  - a specific instruction sequence
  - running before a stack or a C runtime exists
  - cycle-exact timing
  - targets with no compiler
  - platforms where the ISA *is* the platform (PIO, puzzle games)
- | B **Chosen**: asm is hoped to be faster, smaller, purer, or cooler.
- T → A. B is allowed only with a measured baseline (S15).

### S02 Author fitness
- A **AI-writable**: a careful model plus tooling converges on correct code. | B **AI-hostile**: correctness depends on things the model can't see or check.
- This is independent of S01. Q1 (§2) crosses the two and defines T.

### S03 Oracle
- A **Oracled**: a cheap, exact, automatic check exists. Examples:
  - a reference implementation plus differential fuzzing
  - emulator test ROMs
  - the eBPF verifier
  - SMT equivalence checking
  - a game's own solution checker
  - checkasm-style harnesses
- | B **Oracle-less**: correctness rests on taste, feel, an unknown attacker, timing side channels, or real-silicon behavior.
- T → A. This razor came out cardinal.

### S04 Surface size
- A **One screen / one context** (roughly ≤300 instructions) | B **Sprawling**
- A model's consistency decays with length, and review cost grows at least linearly.

### S05 Decomposability
- A **Many tiny kernels behind a stable C ABI**: the FFmpeg / dav1d pattern. | B **Monolithic asm**: KolibriOS, RollerCoaster Tycoon.
- If a large codebase decomposes, it behaves like a small one. Monolithic asm projects exist, but each was carried by one master's consistency, and that doesn't transfer to the AI.

### S06 Interface width
- A **Narrow**: a pure function over buffers and registers, defined by the ABI. | B **Wide**: syscalls, libraries, strings, allocation, Unicode, locale, time zones, network.
- T → A.

### S07 Blast radius / reversibility
- A **Sandboxed or reversible**: an emulator, VM, CTF box, dev board, or reflashable part. | B **Irreversible or adversarial**: production money, a smart-contract mainnet, one-time-programmable (OTP) silicon, a kernel security boundary, medical devices.
- T → A.

### S08 Iteration latency
- A **Millisecond loop** (emulator, unit test) | B **Minutes-to-days loop** (flashing, fabbing, OTP burns, real-hardware-only bugs)
- The AI's advantage is cheap iterations, and that advantage disappears on a slow loop. This is distinct from S03, because an oracle can exist and still be slow.

### S09 Model prior for the target
- A **Rich and current**: x86-64, AArch64, Thumb-2, 6502, Z80, AVR. | B **Thin, stale, or poisoned**:
  - SASS
  - 3-cent MCUs (Padauk class)
  - undocumented units (Apple AMX)
  - brand-new extensions (APX / AVX10 era)
  - RVV, where pre-1.0 draft code contaminates the corpus
- Sub-cut inside B: **thin** vs **poisoned**. Poisoned is worse, because the model is confidently wrong.
- **In-context rescue:** ISAs small enough that the whole spec fits in the prompt (PIO's 9 instructions, a homebrew CPU, TIS-100) move from B to A.

### S10 Spec stability
- A **Frozen**: CRC, base64, boot protocols, retro hardware. The 6502 will never change. | B **Churning**: product requirements, re-tuning for each new microarchitecture.
- Asm ossifies code, so frozen targets suit it. This slice explains why retro hobby work keeps landing in T.

### S11 Failure loudness
- A **Loud**: a crash, halt, or mismatch. | B **Silent**: a rare edge case, wrong rounding, a timing leak, a performance regression.
- Silent failures plus AI authorship give you plausible code that is wrong in production.

### S12 Adversary presence
- A **Benign inputs** | B **Untrusted inputs or an active adversary**: parsers, crypto, kernel entry, smart contracts, network-facing code.
- Asm plus an adversary means memory-safety and side-channel exposure on top of hallucination risk.

### S13 Reviewer availability
- A **An expert can read it** | B **Nobody on the team can**
- AI-written asm that no one can read is a liability that compounds.

> Boredom point. S14–S26 are the "at least that many more" pass.

### S14 Where the value lives
- A **In the artifact**: a product, a party demo, a working driver. | B **In the act**: learning, puzzle-solving, craft pride.
- An AI author destroys B-type value: having it solve your TIS-100 puzzle spoils the game, and having it write your learning exercises skips the learning.
- **Repair:** move the AI into the tutor, reviewer, or opponent seat. That restores fit for B.

### S15 Performance claim
- A **Measured against a compiler baseline** | B **Assumed**
- This razor generates honeypots. Most "asm for speed" cells are B.

### S16 Escape-hatch granularity
- From biggest to smallest hatch: whole-file asm → inline asm → intrinsics → compiler builtins or attributes. Binary cut: A **the smallest sufficient hatch is used** | B **a bigger hatch than needed**.
- If intrinsics get you 95% of the way, whole-file asm is a honeypot.

### S17 Who emits the asm
- A **Asm text is written directly** (by a human or an AI) | B **A program emits it**: a JIT, a code generator, copy-and-patch stencils, a superoptimizer, the hosted builder layer from the parent note (its S21).
- Past some size or amount of variety, the right move is to have the AI write the *generator* in a high-level language, along with its tests. See W3.

### S18 Direction
- A **Writing asm** | B **Reading asm**: reverse engineering, decompilation, explaining compiler output, auditing.
- Reading is probably the AI's strongest asm role. It's out of T's scope but marked as a hallway (W4).

### S19 Searchability
- A **Generate-and-test works**: size golfing with the assembler's byte count, superoptimization with SMT, performance tuning against a benchmark. | B **Must be correct on the first try**.
- In A, the AI acts as a mutation operator inside a loop, and the loop does the real work.

### S20 Timing contract
- A **Throughput only, or no timing requirement** | B **Cycle-exact**: Atari 2600 kernels, bit-banging, racing the beam.
- This is a split razor. B pushes S01 toward fit (asm is forced) and S02 toward unfit (models are weak at cycle accounting). It's only fit when a cycle-accurate simulator serves as the oracle.

### S21 Starting point
- A **Edit compiler output**: take the compiler's `-O3` output, have the AI modify it, and benchmark. | B **Blank page**
- A is the main salvage pattern for the S15 honeypots: you stop competing with the compiler and build on it.

### S22 Corpus memorization
- A **Novel problem** | B **Famous solved problem**: memcpy, strlen, Mandelbrot, boot-sector snake.
- Inversion: B is good for correctness and bad for novelty, licensing, and learning.
- B's real failure mode is **ABI blending**: splicing two memorized variants together. Typical cases:
  - 32-bit `int 0x80` syscall numbers used in 64-bit `syscall` code
  - NASM and GAS syntax mixed in one file
  - SysV and Win64 calling conventions crossed

### S23 Platform count
- A **One target** | B **Many ISAs or microarchitectures**
- The cost multiplies with each target. Nearly every F-tier cell is in B.

### S24 Volume economics
- A **Huge volume amortizes asm**: a 3-cent MCU shipping in the millions, a codec running on billions of devices, a hyperscaler hot loop. | B **Low volume**
- Inversion: high volume is when asm pays off, and also when a bug costs the most. This couples to S07.

### S25 Absurdity as the point
- A **Utility** | B **Stunt**: a web server in asm, CRUD in asm, quines, polyglots.
- B inverts the whole ranking. In stunt land, unfitness *is* the appeal: the constraint is the art. Every F-tier cell has a stunt twin that's a legitimate toy.

### S26 Hardware feedback channel
- A **Observable**: a debugger, logic analyzer, emulator trace, or the serial port. | B **Dark**: no JTAG, no output, a brick-on-failure boot path.
- This is the hardware half of S03. Dark channels make every AI mistake a guessing game.

### Rejected or merged
- **R1** Fun vs boring: splits into S14 and S25.
- **R2** Old vs new ISA: splits into S09 (prior) and S10 (frozenness).
- **R3** "Speed matters": merged into S01 and S15.
- **R4** Open vs closed source: no consistent effect on fitness once S09 and S13 are accounted for.

## 2. Squares

### Q1 S01 × S02: the master square

| | AI-writable | AI-hostile |
|---|---|---|
| **Asm forced** | **T (least unfit)**: PIO, context switch, boot stubs, retro homebrew, CTF shellcode, test corpora | expert-gated: constant-time crypto, kernel entry, silicon bring-up, OTP first spin |
| **Asm chosen** | possible but pointless: a CLI tool in asm with good tests. Toy-fit, product-unfit. | **most unfit**: business logic, UI, distributed systems |

### Q2 S03 × S07 (oracle × blast radius)

| | Reversible | Irreversible |
|---|---|---|
| **Oracled** | playground: emulators, QEMU, CTF, differential-fuzzed kernels | disciplined production: codec kernels behind checkasm, bignum behind differential tests |
| **Oracle-less** | taste toys: demoscene art, visual hacks. Fine because a human supplies the taste. | **honeypot pit**: AI-written constant-time crypto, mainnet EVM, OTP chips, kernel mitigations |

### Q3 S14 × AI role

| | AI writes | AI coaches / reviews / opposes |
|---|---|---|
| **Value in the artifact** | fit when Q1 and Q2 allow it | slower, but it builds a reviewer (fixes S13) |
| **Value in the act** | **honeypot**: you outsourced the point | fit: tutor for learning asm, opponent in Zachtronics leaderboards, critic for golf |

### Q4 S01 × S15 (necessity × measured)

| | Measured | Assumed |
|---|---|---|
| **Forced** | fine (measurement is optional) | fine (there's no alternative to compare against) |
| **Chosen** | legitimate performance work (S21 pattern) | **performance theater** honeypot |

### Q5 S04/S05 × S06 (size × interface)

| | Narrow | Wide |
|---|---|---|
| **Small or decomposable** | kernels and stubs: T | syscall toys, coreutils clones: toy-fit |
| **Monolithic** | interpreter VMs: expert-gated | OS or app in asm: F, except as a stunt (S25) |

## 3. Walls and the hallways behind them

- **W1 Necessity (S01-A).** Once asm is forced, its fitness as a language is 1 by definition. The only slice left is the author: an AI, a human expert, or a generator. That leads into author choice and verification.
- **W2 Oracle (S03-B).** Where no oracle exists, more AI can't raise fitness. The hallway is **"build the oracle first."** The oracle is often the real project: an emulator, a Python reference, a checkasm-style harness, a test ROM. Those are high-level-language tasks, which AI is good at. The pair to aim for: the AI writes the oracle in Python, then writes asm against it.
- **W3 Generator (S17).** Past some size or variety, hand-writing asm stops being the right shape. The asm becomes the output of a program rather than its source. This connects back to the parent note's hosted builder and meta-layer (S21 there).
- **W4 Reading (S18).** The AI's best asm role sits in a different blob: reading rather than writing. Reverse engineering, auditing compiler output, and lifting legacy asm *out* into a high-level language.

## 4. Value inversions

- **"Least unfit" assumes unfit is the default → wrong?** In Q1's forced row, asm isn't unfit at all; it's the only option. The real default-unfit thing is *AI authorship without an oracle*. The framing blames the language for an author problem.
- **The oracle is good → bad?** Oracles certify what they test. Differential tests against a reference pass on wrong-but-equivalent-on-tested-inputs code, and side channels sit outside every functional oracle. A strong oracle can breed false confidence (the constant-time crypto pit).
- **Memorized is bad → good?** For famous kernels, regurgitation is the *most* reliable mode. Danger enters when the model blends memorized variants (S22 ABI blending).
- **Retro is a waste → best fit?** Frozen spec, perfect emulators, a rich corpus, zero blast radius. Retro platforms are the best AI-asm terrain that exists.
- **F-tier is useless → art?** S25: unfitness is the appeal of stunts. "CRUD in asm" is a bad product and a fine party piece.
- **High volume justifies asm → also condemns it?** S24: the same multiplier applies to bug cost.
- **AI as author → AI as opponent?** For act-value cells, the best AI role is playing against you.

## 5. Adversarial pass

| Slice | Attack | Verdict |
|---|---|---|
| S01 | Nothing is truly forced; inline asm or intrinsics always exist. | Fails for boot code, exact bytes, PIO, no-compiler targets, and cycle-exact kernels. Survives as cardinal. |
| S02 | Author fitness is just S03 plus S09. | Wobbles. Mostly derived from them, but it's still useful as the Q1 axis. Kept as a composite. |
| S03 | Every domain has *some* oracle. | Survives. The razor is *cheap and exact*. "Users will complain" isn't an oracle. |
| S05 | FFmpeg-scale asm proves large asm works. | Supports the slice: FFmpeg works because it's decomposed and checkasm-tested, not because it's large. |
| S09 | Priors improve every model generation. | Survives with a date stamp. Poisoned priors (RVV drafts) don't fix themselves through scale. |
| S14 | Value in the act is subjective. | Survives. A single question decides it: "would you be sad if it were done for you?" Repeatable. |
| S20 | Models will learn cycle counting. | Wobbles. Simulators already make it moot when the oracle is present. |
| S22 | ABI blending is a toy concern. | Survives. It's a common class of model asm error, and P2 tests it. |
| S25 | Stunts aren't a fitness dimension. | Survives. Without it, half the hobby catalog would be misranked as F. |

## 6. Robustness ranking (most cardinal first)

1. S03 Oracle
2. S01 Language necessity
3. S07 Blast radius
4. S04/S05 Size and decomposability
5. S06 Interface width
6. S14 Where the value lives
7. S09 Model prior (plus in-context rescue)
8. S10 Spec stability
9. S08 Iteration latency
10. S15 Performance claim measured
11. S17 Generator hallway
12. S12 Adversary presence
13. S11 Failure loudness
14. S21 Starting point
15. S20 Timing contract
16. S19 Searchability
17. S22 Corpus memorization
18. S13 Reviewer availability
19. S16 Escape-hatch granularity
20. S26 Hardware feedback
21. S25 Absurdity
22. S24 Volume economics
23. S23 Platform count (strongly implied by 5, 8, and 9)
24. S02 Author fitness (composite)

**Finding:** the top razors combine like an AND gate, not a sum. One ○ on Oracle *and* one on Reversible sinks a cell no matter how many ● it has elsewhere. The working rule is:

> **fit ≈ forced × (oracle ∨ human-taste-in-loop) × (reversible ∨ expert-reviewer) × small-or-decomposed**

## 7. Fitness ladder (anti-hyperslice placement)

Legend:

- ● favors fit, ◐ mixed, ○ against
- **Tiers:**
  - **A**: least unfit
  - **B**: fit with discipline
  - **C**: expert-gated
  - **H**: honeypot
  - **F**: most unfit
- **(toy)**: the tier applies at hobby scale only

These are judgment calls, not measurements.

| # | Cell | Forced S01 | Oracle S03 | Small S04/05 | Narrow S06 | Reversible S07 | Prior S09 | Frozen S10 | Tier |
|---|---|---|---|---|---|---|---|---|---|
| 1 | assembler/disassembler test corpora | ● | ● | ● | ● | ● | ● | ● | A |
| 2 | context switch / coroutine / stack-switch stubs | ● | ● | ● | ● | ◐ | ● | ● | A |
| 3 | boot sector / reset vector under QEMU | ● | ● | ● | ◐ | ● | ● | ● | A |
| 4 | RP2040/RP2350 PIO programs | ● | ◐ | ● | ● | ● | ◐ in-context | ● | A |
| 5 | CTF pwn shellcode in the CTF sandbox | ● | ● | ● | ◐ | ● | ● | ● | A (act-value caveat) |
| 6 | microbenchmarks (latency/port probes, nanoBench-style) | ● | ◐ | ● | ● | ● | ● | ◐ | A |
| 7 | superoptimizer loop: AI proposes, SMT proves | ◐ | ● | ● | ● | ● | ● | ● | A |
| 8 | retro homebrew: 6502 / Z80 / Game Boy / NES small games | ◐ | ● | ◐ | ◐ | ● | ● | ● | A (toy) |
| 9 | size-coding: boot-sector games, 256b intros, tiny ELF, machine-code golf | ● | ● | ● | ◐ | ● | ◐ | ● | A (toy), with a byte-count loop |
| 10 | trap/IRQ entry for a toy OS under QEMU | ● | ◐ | ● | ◐ | ● | ● | ● | A (toy) |
| 11 | toy CPU (breadboard or FPGA) with the spec in context | ● | ◐ | ● | ● | ● | ◐ in-context | ● | A (toy) |
| 12 | codec/DSP kernels behind checkasm (dav1d/FFmpeg pattern) | ◐ | ● | ● | ● | ◐ | ◐ | ◐ | B |
| 13 | SIMD buffer kernels with reference + diff fuzz (UTF-8 validate, base64, CLMUL CRC, memchr) | ◐ | ● | ● | ● | ◐ | ● | ● | B (check intrinsics first) |
| 14 | bignum carry chains (adc/adx/mulx), diff-tested against GMP | ◐ | ● | ● | ● | ◐ | ◐ | ● | B |
| 15 | GEMM micro-kernels | ◐ | ● | ◐ | ● | ◐ | ◐ | ◐ | B |
| 16 | no-libc static tools (Linux syscall-only) | ◐ | ● | ● | ◐ | ● | ● | ● | B (toy A) |
| 17 | bit-banged protocols on AVR (WS2812, V-USB-style) | ● | ◐ | ● | ● | ● | ● | ● | B (cycle caveat) |
| 18 | Atari 2600 kernels | ● | ● | ● | ● | ● | ◐ | ● | B (toy), cycle accounting |
| 19 | single-function binary patch (own software, game mods, ROM hacks) | ● | ◐ | ● | ◐ | ◐ | ● | ● | B |
| 20 | RVV / SVE vector kernels | ◐ | ● | ● | ● | ◐ | ◐ poisoned | ◐ | B− |
| 21 | hand-written eBPF / XDP | ○ | ● | ● | ◐ | ◐ | ◐ | ◐ | B− (C usually better) |
| 22 | hand-written WAT modules (tiny) | ○ | ● | ● | ◐ | ● | ◐ | ● | B− (toy) |
| 23 | interpreter dispatch loop (LuaJIT-style VM) | ◐ | ◐ | ○ | ◐ | ◐ | ◐ | ◐ | C |
| 24 | real kernel entry/exit, syscall paths, mitigations | ● | ◐ | ● | ◐ | ○ | ◐ | ◐ | C |
| 25 | firmware bring-up on new silicon | ● | ○ | ◐ | ◐ | ◐ | ○ | ◐ | C |
| 26 | legacy mainframe HLASM maintenance | ● | ◐ | ○ | ○ | ○ | ○ | ◐ | C (reading direction fits better) |
| 27 | AI-written constant-time crypto | ● | ◐ | ● | ● | ○ | ◐ | ● | H |
| 28 | EVM bytecode / Huff gas golf for mainnet | ◐ | ◐ | ● | ◐ | ○ | ◐ | ● | H |
| 29 | GPU SASS hand-tuning | ◐ | ◐ | ● | ● | ◐ | ○ | ○ | H |
| 30 | "rewrite the hot path in asm" with no compiler baseline | ○ | ◐ | ● | ● | ◐ | ● | ◐ | H |
| 31 | first spin on a 3-cent OTP MCU | ● | ◐ | ● | ● | ○ | ○ | ● | H → B via flash variant + simulator |
| 32 | whole OS or app in asm (KolibriOS / RCT scale) | ○ | ○ | ○ | ○ | ◐ | ● | ○ | H (toy scale is A) |
| 33 | demoscene 4k/64k intro as art | ◐ | ○ | ● | ◐ | ● | ◐ | ● | toy: AI scaffolds, human supplies taste |
| 34 | learning asm by having AI write it | — | — | — | — | — | — | — | H (act-value) |
| 35 | AI solving Zachtronics / Human Resource Machine for you | — | — | — | — | — | — | — | H (act-value) |
| 36 | CRUD / web API / business rules | ○ | ○ | ○ | ○ | ◐ | ◐ | ○ | F |
| 37 | GUI / mobile app | ○ | ○ | ○ | ○ | ◐ | ○ | ○ | F |
| 38 | text / Unicode / locale / date processing | ○ | ◐ | ○ | ○ | ◐ | ◐ | ○ | F |
| 39 | distributed systems / networked services | ○ | ○ | ○ | ○ | ○ | ◐ | ○ | F |
| 40 | ML training / data pipelines | ○ | ○ | ○ | ○ | ◐ | ◐ | ○ | F |
| 41 | glue scripts / CI / build tooling | ○ | ○ | ○ | ○ | ● | ◐ | ○ | F |
| 42 | anything cross-platform | ○ | ◐ | ○ | ○ | ◐ | ◐ | ○ | F |

Pattern: A-tier is **forced + oracled + small + reversible**. Rows 1–11 are almost all sandbox, retro, or bootstrap work. Every H row has the "forced or cool" half and is missing the Oracle or Reversible half.

## 8. Honeypot catalog

Format: lure, then trap, then salvage (what would make it fit).

| Honeypot | Lure | Trap | Salvage |
|---|---|---|---|
| Performance theater | "asm is faster" | `-O3` plus intrinsics often matches or beats it; it's rarely measured | S21: start from compiler output, require a benchmark win, keep the C fallback |
| Token-cheap fallacy | "asm is simple, so it's cheap for AI" | far more tokens and review per unit of behavior | only use asm for small, forced cells |
| Small-binary dream | "asm makes tiny binaries" | `-Os`, LTO, `-nostdlib`, and strip get most of it; asm only wins under ~4 KB targets | treat it as size-coding toy work, or skip it |
| Whole-app in asm | "AI makes the line count free" | context sprawl, no consistency, nobody can review it | decompose into kernels behind C (S05), or treat it as a stunt (S25) |
| Zero-deps purity | "no supply chain, so it's secure" | swaps dependency risk for memory-safety and review risk | keep zero-dep, write it in a memory-safe language with `no_std` |
| AI constant-time crypto | asm is the *right* language here (compilers can break constant-time) | wrong author: functional oracles miss side channels | verified toolchains (Jasmin / Vale / fiat-crypto style), or a human expert plus CT tooling (dudect / ctgrind style) |
| Mainnet gas golf | real gas savings | irreversible money plus adversaries plus hallucination | CTF / testnet toy only, or formally checked and audited |
| GPU SASS | "PTX leaves performance on the table" | undocumented, changes per generation, thin prior | PTX plus vendor libraries; treat SASS as RE reading only |
| Stale-prior ISAs | "the model knows RISC-V vector" | draft-era code in the corpus means confidently wrong output | spec in context, simulator oracle (Spike/QEMU), P6 check |
| OTP first spin | 3-cent MCUs, so the BOM looks great | one bug fills a bin with dead chips | flash-variant dev part plus simulator, and only burn OTP at freeze |
| "Learn asm via AI" | fast progress | you learned to prompt, not asm | AI as tutor or reviewer (Q3) |
| "AI solves the puzzle game" | finish TIS-100 | spoils the game | AI as opponent: solve it first, then race its histogram |
| C → asm "better than the compiler" | the AI knows tricks | the compiler *is* an oracle-backed C→asm translator; competing with it is the trap | edit its output (S21) and benchmark |
| Hand-written obfuscation / anti-tamper | "nobody can read asm" | security by obscurity; AI-written patterns are predictable | use real protections; don't rely on asm opacity |
| Writing your own JIT backend by hand | "LuaJIT did it" | Mike Pall-level consistency is the actual ingredient | copy-and-patch or a generator (W3) |
| Firmware on dark hardware | "small program, how hard can it be" | no feedback channel (S26) means guessing | get a debugger, UART, or emulator first |

## 9. Hobby toy catalog

Format: the oracle, where the joy lives, and the best AI role.

| Toy | Oracle | Joy lives in | Best AI role |
|---|---|---|---|
| 512-byte boot-sector game (snake, tetris, pong) | QEMU plus the byte count | artifact + golf | writer inside a size loop |
| 256b / 128b / 64b intro (Lovebyte-style size categories) | emulator plus a human eye | taste | scaffold and mutation operator |
| tiny ELF / smallest "hello" | `wc -c` plus run | golf | mutation operator |
| x86 machine-code golf answers | test cases plus byte count | golf | opponent: compare after your own attempt |
| Forth in asm (jonesforth-style), then everything else in Forth | Forth test words | act | primitives writer + reviewer |
| Brainfuck JIT in asm | BF test programs | artifact | writer |
| Game Boy homebrew (RGBDS) | SameBoy / test ROMs | artifact | writer |
| NES homebrew (ca65) | Mesen debugger | artifact | writer |
| Atari 2600 racing-the-beam kernel | Stella cycle display | act + artifact | reviewer; cycle checks via the simulator |
| C64 raster bars / SID player | VICE | artifact | writer |
| TI-84 CE eZ80 program | CEmu | artifact | writer |
| Super Mario World ASM hack / ROM hack | emulator plus community tools | artifact | writer (watch licensing; S22) |
| Pico PIO: VGA, DVI-out, WS2812, quadrature decoder, logic analyzer | logic analyzer / PIO simulator | artifact | writer, spec in context |
| ATtiny WS2812 effects, bit-bang USB | logic analyzer, simavr | artifact | writer plus a cycle oracle |
| design a toy ISA, write its emulator, then have AI write programs for it | your emulator | act (the design) + artifact | writer, spec in context. This doubles as a testbed for the parent note's syntax ideas. |
| PicoRV32 / FPGA soft-core firmware | Verilator sim | artifact | writer |
| toy OS: boot → protected mode → long mode → IRQs → keyboard | QEMU plus the OSDev wiki | act | tutor + reviewer |
| green-threads runtime (context switch from scratch) | tests | artifact | writer |
| `yes` / `wc -l` / `cat` racing GNU at memory bandwidth | output diff plus `pv` | golf (speed) | writer, starting from compiler output |
| 1BRC-style parsing kernel in SIMD asm | reference output | golf (speed) | writer, but check whether intrinsics already win |
| SIMD sorting networks | sorted check | artifact | writer |
| superoptimizer toy: ≤8-instruction sequences, Z3 equivalence | SMT | artifact | proposer in the loop |
| uops.info-style port/latency measurement rig | nanoBench-style counters | act (understanding the chip) | writer |
| self-hosting assembler written in its own asm | it assembles itself byte-identically | act + artifact | writer; the fixed point is the oracle |
| quine in asm; boot-sector + PDF polyglot | diff of output vs source; both parsers accept it | golf + stunt | collaborator |
| web server in asm (stunt) | curl | stunt | writer (S25 inversion) |
| Advent of Code in asm | AoC answers | act | reviewer or tutor only |
| TIS-100 / Shenzhen I/O / Exapunks / Human Resource Machine | game checker | act | opponent only |
| LLM eval: asm tasks with exact oracles | the oracle | research | the thing being measured |
| WAT-by-hand 4 KB browser toy | browser | artifact + golf | writer |

## 10. Emerging rule (provisional)

Writing it in assembly with AI is **least unfit** when:

- asm is **forced** (exact bytes, specific instructions, pre-runtime, cycle-exact, no compiler, or the ISA *is* the platform)
- the surface is **small or decomposed** behind a C ABI
- a **cheap exact oracle** runs in milliseconds
- mistakes are **reversible**
- the ISA prior is **rich and current**, or the whole spec **fits in the prompt**
- the spec is **frozen**

It's **most unfit** when asm is merely chosen, the interface is wide (strings, I/O, libraries, Unicode), there's no oracle, requirements churn, and failures are silent or irreversible.

How the rest of the catalog fits the rule:

- **Honeypots:** every honeypot passes the "forced or cool" half and fails the oracle or reversibility half.
- **Hobby sweet spot:** retro and sandbox platforms, which are frozen, emulated, tiny, and well represented in the corpus.
- **Act-value cells** (learning, puzzles): AI moves from author to tutor, reviewer, or opponent.

## 11. Cross-links to the parent note (syntax design)

What the T-cells here need from a syntax:

- **Oracle-friendliness → parent S01/S02.** Differential tests and patch work want byte-exact round-trips, and checkasm-style harnesses want stable canonical text.
- **Temporal explicitness gets promoted → parent S25.** The parent ranked it 21st. Here the hobby A-tier (2600, PIO, AVR bit-banging) is exactly where cycle annotations matter. Re-rank candidate: put temporal explicitness high for cycle-exact ISAs.
- **Effect honesty → parent S15.** Context switch, trap entry, and kernel paths are where clobbers and implicit registers cause bugs. A verified effect view pays off most in rows 2, 10, and 24.
- **In-context ISAs → parent S11.** Tiny ISAs (PIO, toy CPUs) make "model prior" a prompt-design question. A syntax for them should be learnable from a one-page spec.
- **Generator hallway → parent S21.** The decomposed B-tier (codecs, bignum, GEMM) lives behind hosted builders or macro layers in practice.
- **ABI blending → parent S09.** Modal or file-level state (`bits`, `.code64`, syntax mode) is one source of blended output. Line-local syntax reduces it.

## 12. Pro-variant probes (falsifiers)

- **P1 Tier validation.** Pick two cells per tier. Have the AI attempt each under its oracle, and record pass rate and time-to-correct. Tiers should separate monotonically.
- **P2 ABI blending rate.** Ask for N Linux x86-64 syscall programs and count `int 0x80` / syscall-number / calling-convention mixups. Repeat with the syntax mode pinned vs unpinned.
- **P3 Cycle accounting.** Have the AI predict cycle counts for 2600 and AVR snippets, then compare against the simulator. Tests the S20 split.
- **P4 Compiler race.** For 10 kernels, compare AI blank-page asm, AI edits of `-O3` output, plain `-O3`, and intrinsics. Tests S15 and S21.
- **P5 Byte-length prediction.** Have the AI predict encoded instruction lengths and compare with the assembler. Decides whether size-coding needs the loop (S19) or can be done in one shot.
- **P6 Stale-prior detection.** Prompt for RVV 1.0 kernels and count draft-era idioms (e.g. width-less vector loads). Tests the S09 "poisoned" sub-cut.
- **P7 Inter-rater.** Compare against [`2026-12-05-1122-assembly-ai-fitness-hyperslice-sol-6.2.md`](2026-12-05-1122-assembly-ai-fitness-hyperslice-sol-6.2.md) once both runs are frozen. Cells and razors found independently get Pro credit.

## 13. Open threads

- Is there a cheap "build the oracle first" template (Python reference + diff fuzz + emulator harness) that turns more B/C cells into A? That might be the actual product.
- Does Q1's "possible but pointless" quadrant hold anything that isn't a toy?
- How does the oracle ∨ human-taste gate (§6) score demoscene work in practice? It's the one A-adjacent cell without an oracle.
- Licensing and memorization for ROM hacks and famous kernels (S22): what's the policy when the AI reproduces known disassembly?
