Source: [[log/2026/12/2026-12-05-1311-2127-retro-future-and-culture/2026-12-05-1316-hyperslice-retro-future-code-2127-on-2015-2020-macs-opus-5.5|2026-12-05-1316-hyperslice-retro-future-code-2127-on-2015-2020-macs-opus-5.5]]

# Hyperslice: the time traveler's dunk, when 2127 code lands in 2026 (opus-5.5)

- Date: 2026-12-05 13:47
- Model: claude-opus-5-5 (suffix `opus-5.5`)
- Variant: Junior speed with Pro hooks, written as a sci-fi experiment. §6 and §7 are fiction and are labeled as such.
- Lineage: sixth note in the series. Its parent is the 2127 note linked above, and this note **reframes** it:
  - **Before:** the 2127 hobbyist's code stayed in 2127, and the relic OS was kept in its own era.
  - **Now:** the code travels *back* to 2026 and has to live in 2026's world. The generator (the 2127 AI pals) stays home.
- Independence: I still haven't opened any sol-6.2 note (including [`2026-12-05-1311-retro-future-code-2127-sol-6.2.md`](2026-12-05-1311-retro-future-code-2127-sol-6.2.md)) or the two `m1-open-weight-model` notes.
- Seed (user): "part of the fun is imagining being a time traveler and just completely dunking on everybody in the past. nobody in the past would be excited about a totally new alien tech stack with all new protocols and stuff that's just totally incompatible with the reality of the world of 2026. and we don't want to bring 2127 era AI models back to 2026 … so the fun is imagining how Twitter/X or hackernews geeks from the ancient past would wet themselves and be irrationally pissed off by how weird the software is but then can't argue with the results. it's a fun sci-fi writing experiment"

## 0. The game

**The traveler's objective:** maximize *weirdness × undeniability*. The 2026 crowd should hate how the software looks and still be unable to argue with what it does.

**Constraints:**

| # | Constraint | Consequence |
|---|---|---|
| C1 | runs on hardware and OSes that exist in 2026, including the 2015–2020 Macs | no 2127 hardware |
| C2 | speaks only 2026 protocols and file formats at its edges | no alien stack |
| C3 | runs only open weights that exist in 2026 | no 2127 models |
| C4 | every result can be checked with 2026 tools | no "trust me, I'm from the future" |
| C5 | physics: memory-bandwidth and compute ceilings (previous note, §1) | no impossible numbers |
| C6 | the generator stays in 2127 | the artifact arrives finished, and 2026 can't regenerate it |

**Orientation:**

- **A-ward** = *dismissible*: 2026 can wave it away (hoax, malware, slop, toy).
- **B-ward** = *undeniable*.
- Each slice also carries a **rage** note: what the geeks scream when the artifact lands at that pole.

**Target T:** the dunk-optimal artifact.

### Q0 The master square: weirdness × undeniability

| | Undeniable | Dismissible |
|---|---|---|
| **Weird** | **the dunk (T)**: irrational rage, then grudging silence, then forks | crank, hoax, or malware: flagged within the hour |
| **Familiar** | a great PR to an existing runtime. It gets merged and nobody notices it came from the future. | just another repo |

The whole game is getting into the top-left without sliding right.

## 1. Slice log

Format: **Razor**, then Blob A (dismissible) | Blob B (undeniable), then where T lands, then the **rage**.

### S01 Edge compatibility
- A **Alien edges**: new protocols, new file formats, a new OS. | B **2026-native edges**: GGUF and safetensors in; a llama.cpp-style CLI and an OpenAI-compatible HTTP endpoint out; ELF / Mach-O binaries; POSIX or libSystem; Metal.
- **T → B.** Boring at the edges, alien in the middle. It drops into every 2026 workflow with zero adapters.
- **Rage:** none. This is the slice that disarms everyone and lets the other slices hurt.

### S02 Internal form
- A **Conventional source** in a mainstream language | B **Laws, generated per-SKU binaries, proof certificates, and lenses**: the 2127 recipe shape from the parent note.
- **T → B.**
- **Rage: maximum.** "WHERE IS THE SOURCE."

### S03 Verification medium
- A **Alien proof format**: checkable only by a 2127 checker. | B **Proofs a 2026 checker can run** (Bend 2 and Lean 4 as they exist in late 2026), plus a differential harness against a pinned reference runtime.
- **T → B.** A proof nobody can check is the same as a claim (C4). So the traveler writes the certificates in period tools, the way the parent note's hobbyist used period lenses.
- **Rage:** "Proof assistants are academic toys." The proofs then check on their laptops in seconds.

### S04 Claims vs physics
- A **Above the ceiling**: an instant, correct hoax call. | B **At or under the ceiling**, with the arithmetic shown.
- **T → B.** The dunk is *reaching* the ceiling, not breaking it. Decode headroom is small wherever period runtimes are already close to bandwidth-bound. The bigger openings are prefill (compute-bound), footprint, startup, energy, determinism, robustness, and proofs.
- **Rage:** the calculator crowd shows up to debunk it, and confirms it instead.

### S05 Benchmark provenance
- A **Numbers the author ran** | B **Numbers the skeptic runs**: a single `./reproduce` runs the artifact and the pinned reference runtime side by side, on the skeptic's machine, with the skeptic's chosen model, and prints both.
- **T → B.** This is the oracle concept from the fitness note, handed to the enemy.
- **Rage:** "Cherry-picked." Then a thousand comments post their own numbers.

### S06 Authenticity of outputs
- A **"About the same outputs"** | B **Bit-identical greedy tokens** against the pinned reference build (CPU, fixed threads), or a declared and explained deviation.
- **T → B.** It closes the "it's only faster because it's worse" escape.
- **Rage:** "Impossible with floats." (S17)

### S07 Trust posture
- A **An opaque blob from a day-old account** | B **Small static binaries with a declared capability set**:
  - a seccomp policy and a macOS sandbox profile are included
  - a law states "only these syscalls"
  - 2026 people can confirm it with `strace`, `sandbox-exec`, and `objdump`
- **T → B.**
- **Rage:** "I'm not running a binary from a stranger." So they run it in a VM under `strace`, and it does exactly what the laws say.

### S08 Regenerability (the open-source fight)
- A **Regenerable in 2026** from what's shipped | B **Verifiable but not regenerable**.
- **T → B, unavoidably (C6).** This is the deepest *rational* objection (Q1). The GPL defines source code as "the preferred form of the work for making modifications to it."
- **Rage:** a 400-comment subthread.
- **The traveler's best answer:** the preferred form is `LAWS.bend`. 2026 people can edit a law, and their own AI plus Lean can try to re-prove it. Slowly.

### S09 Readability
- A **Unreadable**: hash identifiers, no comments. | B **Lens-readable**: generated views (annotated disassembly, a C-like lens, a dataflow lens), each block labeled with the law it serves.
- **T → B, but in 2127 taste.** The lenses exist and still feel alien.
- **Rage:** "Hash names are psychological warfare."

### S10 Tests
- A **A conventional `tests/` directory** | B **No tests**: laws, proofs, and the differential harness. `./reproduce` is the test suite.
- **T → B.**
- **Rage:** "No tests in 2026. Unserious."
- **The rational counter:** "proofs cover a model; tests cover reality". It's answered by the differential harness running on real hardware (W3).

### S11 Dependencies
- A **Many** (CMake, Python, pip, a GPU SDK) | B **Zero**: one static binary per target plus a proof bundle.
- **T → B.**
- **Rage:** envy, disguised as "NIH syndrome".

### S12 History
- A **One commit, no history, issues closed with "file a law"** | B **One commit plus a changelog of laws and a public trusted-base file.**
- **T → B-ish.** A lone commit looks like a dump, which is A-ward on trust. The traveler keeps the weirdness (no code history) and adds just enough provenance to stay on the undeniable side.
- **Rage:** "Code dump. Hoax."

> Boredom point. S13–S23 are the "at least that many more" pass.

### S13 Language of the readable parts
- A **Mainstream** (Rust, C++) | B **Period-obscure but real** (Bend 2, Lean 4).
- **T → B.** Those are the 2026 tools that can check the proofs.
- **Rage:** Rust and C++ partisans; "Bend? The GPU Python thing?" (That was Bend 1. Bend 2 is the dependently typed one.) The Lean community throws a party.

### S14 Platform coverage
- A **Everything, including Windows** | B **Only the targets where it can prove things**: Linux x86-64 and arm64, macOS arm64, plus the 2014 Mac mini as a flex.
- **T → B.**
- **Rage:** "No Windows, DOA." This one is partly rational, and the results don't answer it.

### S15 Hardware flex
- A **Needs new hardware** | B **Makes old hardware shine**: a 2014 Mac mini near its bandwidth ceiling, an M1 Air prefill that uses every unit it has.
- **T → B.** This is the best dunk on 2026: *your old machine was never slow; your software was.* It's still capped by physics (S04).
- **Rage:** "Fake." Then: "…my 2014 mini is my fastest inference box now??"

### S16 Undocumented hardware
- A **Only documented paths** | B **Uses the M1's undocumented AMX coprocessor**, checkable against the 2026 community documentation.
- **T → lean B.**
- **Rage:** "Apple will break this in the next update." It's 2020 silicon. There is no update.

### S17 Determinism across ISAs
- A **Nondeterministic** | B **Bit-identical across x86 and ARM**: fixed reduction order, using only operations both ISAs share. Nearly free for bandwidth-bound decode (the parent note's Q1).
- **T → B.**
- **Rage:** "Floats are non-deterministic." No: floats are deterministic; *reductions* weren't.

### S18 Robustness
- A **Fuzzers find crashes** | B **A loader with a law that it's total over all byte strings**, and fuzzers find nothing.
- **T → B.** GGUF parsing bugs were reported in period runtimes, so this one lands on a real nerve.
- **Rage:** security people fuzz it for a weekend out of spite.

### S19 License
- A **Weird, alien, or missing** | B **Boring**: Apache-2.0, MIT, or public domain.
- **T → B.** Weirdness belongs in the code, never in the license, because a weird license is a *rational* reason to dismiss it.
- **Rage:** none, which is the point.

### S20 Authorship claim
- A **"I'm from 2127"** | B **No claim**: just results, under a fresh pseudonym.
- **T → B.** A time-travel claim is unfalsifiable and dismissible (C4).
- **Rage:** the vacuum fills itself. "It leaked out of some AI lab." "A lone genius." "A psyop."

### S21 Explanation posture
- A **A long blog post defending every choice** | B **A six-line README**: "run `./reproduce`".
- **T → B.** Terseness makes the rage worse and lets the results talk.
- **Rage:** "Arrogant." The six lines are all true.

### S22 Scope
- A **A framework or platform** | B **One sharp thing**: decoder-only GGUF models of the four or five architectures everyone actually runs.
- **T → B.** Narrow scope is what makes the proofs feasible and the claims checkable.
- **Rage:** "Toy. Only five architectures." They're the five everyone uses.

### S23 Gift or hoard
- A **Hoarded**: rage with nothing to learn from. | B **Gifted**: the lenses expose kernel and layout tricks period runtimes can adopt, and the laws document invariants others can reuse.
- **T → B, over time.** The endgame: the dunk turns into a gift. That's the human-needs note's Scout returning with a boon, even if the tribe hated how it was delivered.

### Rejected or merged
- **R1** Bringing a 2127 model: forbidden by C3, and pointless anyway. The dunk is "your own models, better".
- **R2** New protocols: forbidden by C2. Alien edges belong to the dismissible column.
- **R3** Claims about the future: unfalsifiable. Merged into S20.
- **R4** Cloud GPU benchmarks: off-theme. The flex is local and old hardware.

## 2. Squares

### Q1 S02 internal form × S08 regenerability

| | Regenerable in 2026 | Not regenerable |
|---|---|---|
| **Conventional source** | normal open source | source that needs a missing toolchain: "source-available but unbuildable" |
| **Laws + binaries + proofs** | aspirational: 2026 AI plus Lean re-derives it, slowly | **the actual artifact**: verifiable but not regenerable, which starts the GPL "preferred form" fight |

Finding: this is the one gap the traveler can't close. The best move is to make sure 2026 tools can **re-check every proof**, so modification is possible in principle: edit a law, re-prove it, regenerate by hand or with 2026 AI.

### Q2 S07 trust × S01 edges

| | 2026-native edges | Alien edges |
|---|---|---|
| **Inspectable and sandboxed** | **undeniable and safe to try (T)** | safe but useless |
| **Opaque** | "malware until proven otherwise" | ignored |

### Q3 S04 physics × S05 provenance

| | The skeptic runs it | The author runs it |
|---|---|---|
| **Under the ceiling** | undeniable | "cherry-picked": dismissible, but plausible |
| **Over the ceiling** | the skeptic's run fails, and the hoax is confirmed | instant hoax |

### Q4 Kind of rage × whether results answer it

| | Irrational (identity, taste) | Rational (substance) |
|---|---|---|
| **Answered by results** | style, language, no tests, no comments, hash names, "AI slop" | speed, correctness, security, determinism, robustness |
| **Not answered by results** | "I just don't like it" (lasts forever) | regenerability, maintainability, the trusted base (the proofs assume ISA and OS models), Windows, a bus factor of one time traveler |

Finding: the dunk works because almost all of the rage sits in the top-left. The honest remainder in the bottom-right is what keeps this a good story instead of a power fantasy.

## 3. Walls and the hallways behind them

- **W1 Physics.** The dunk can reach the ceilings, not beat them. The hallway is to aim where 2026 software is furthest from physics: prefill, footprint, startup, energy, determinism, robustness, and proof. Raw decode speed matters least.
- **W2 The generator wall (C6).** The thing that wrote the artifact stays in 2127. The hallway: laws as the preferred form, proofs checkable in 2026, and lenses as study material. 2026 learns *from* the artifact rather than *with* its generator.
- **W3 The trusted base.** The proofs hold relative to a formal ISA model and a model of the OS boundary, and a sharp skeptic finds that seam within hours. The hallway is to **publish it first**: a `TRUSTED.md` in the style of Bend's Limitations section, plus the differential harness on real hardware covering that seam empirically.
- **W4 The identity wall.** Some rage is about tribe, not results. There's no hallway, and none is needed. That's the fun.
- **W5 The provenance wall.** The traveler can't prove where they're from. The hallway is unnecessary: the artifact stands without its author. That's the most 2127 thing about it.

## 4. The artifact as 2026 sees it

Illustrative. The law syntax echoes Bend 2 but isn't valid Bend.

```text
relic/
  README.md        6 lines
  LAWS.bend        14 laws a human can read in five minutes
  PROOF.bend       the proofs; very long; `bend PROOF.bend` → ALL PROOFS CHECK
  machine.lean     machine code ↔ formal ISA model, one file per target (Lean 4)
  TRUSTED.md       what the proofs assume: ISA models, OS boundary, hardware
  bin/             one static binary per target, content-hashed names
    relic-linux-x86_64-haswell-3f9a…
    relic-linux-aarch64-m1-c41e…
    relic-macos-arm64-m1-77d0…      (ad-hoc signed)
  lens/            generated views: annotated disassembly, C-like, dataflow
  sandbox/         seccomp policy, macOS sandbox profile
  reproduce        runs relic and the pinned reference side by side and diffs the tokens
  LICENSE          Apache-2.0
```

```text
# relic
Runs GGUF decoder models at your machine's memory-bandwidth limit.
Greedy tokens match a pinned reference build, bit for bit, on x86 and ARM.
  ./reproduce MODEL.gguf     # both runtimes, your machine, your model
  ./relic MODEL.gguf         # OpenAI-compatible server on :8080
Laws: LAWS.bend   Trusted base: TRUSTED.md   License: Apache-2.0
```

```python
# LAWS.bend (excerpt, illustrative)
law same_tokens:
  for model: Gguf, prompt: Tokens
  {Relic.greedy(model, prompt, 512n) == Reference.greedy(model, prompt, 512n) : Tokens}

law loader_total:            # every byte string loads or is rejected; nothing else happens
  for bytes: List<U8>
  {Loader.outcome(bytes) != Loader.Crash{} : Loader.Outcome}

law no_writes:
  for run: Trace
  {Trace.file_writes(run) == 0n : Nat}
```

## 5. The rage catalog

| Weird feature | What 2026 geeks scream | Irrational or rational? | The result that ends the argument | The traveler's terse reply |
|---|---|---|---|---|
| No source in a mainstream language | "Where's the source? This is a binary dump." | **partly rational** (S08) | `./reproduce`, proofs, lenses | "The source is LAWS. The rest is a build product." |
| Identifiers are hashes | "Psychological warfare." | irrational: names are a lens | `lens --names=laws` renders names derived from the laws | "Names are for people. People read the laws." |
| No `tests/` | "Unserious." | mostly irrational | proofs, the differential harness, fuzzers finding nothing | "Tests sample. Laws don't." |
| No comments | "Unmaintainable." | half | each lens block is labeled with its law | "Comments rot. Proofs don't." |
| One commit | "Dump. Hoax." | rational trust concern | skeptic-run reproduction | "History is for code people edit." |
| Laws in Bend 2 and Lean 4 | "Academic toys." | irrational | the proofs check in seconds on their laptops | "It checked before you finished typing." |
| Zero dependencies, no build system | "NIH." | envy | there's nothing to build | "There's nothing to build." |
| Bit-identical across x86 and ARM | "Impossible with floats." | misconception | `reproduce --cross` diffs two of their own machines | "Floats are deterministic. Your reductions weren't." |
| Undocumented AMX on M1 | "Apple will break it." | misconception for frozen silicon | it runs on every M1 | "Silicon doesn't get updates." |
| Five architectures only | "Toy." | irrational | they're the five everyone runs | "Proof scales with focus." |
| Six-line README | "Arrogant." | taste | all six lines are true | "Run it." |
| Obviously AI-generated | "AI slop." | category error: slop means *unverified* output | the proofs | "Slop is unverified output. Check the proofs." |
| A 2014 Mac mini near its ceiling | "Fake." | the calculators confirm it | bandwidth arithmetic plus `./reproduce` | "Your Mac mini was never slow." |
| Can't be regenerated | "Not open source under the GPL's 'preferred form'." | **rational** | not answered by results | "The preferred form is LAWS. Your tools can re-prove a changed law. Slowly. That's your homework." |
| Proofs about an ISA model | "You proved a model, not the binary." | **rational** | partly: machine code checked against the model, plus differential runs | "Read TRUSTED.md. I wrote it before you asked." |
| Who maintains it? | "Bus factor: one time traveler." | **rational** | not answered | "Within TRUSTED.md there's nothing to maintain. Outside it, nobody can help you, including me." |
| No Windows | "DOA." | rational for some | not answered | "Bring me a Windows that holds still." |

## 6. The thread (fiction)

**Fiction.** Handles, numbers, and events are invented. Every number stays under the physics ceilings from the parent note's §1. None of it was measured, and none of it describes any real project's actual performance.

```text
Show HN: Relic – GGUF inference at your memory-bandwidth limit, with proofs (no source, sorry)
1,412 points | 987 comments

throwaway_kern
  Binaries from an account created today. Hard pass. Flagged.
    mmapforever
      It ships a seccomp profile. I ran it in a VM under strace: openat on the model,
      mmap, one listen socket. That's the entire syscall list.
        throwaway_kern
          That's exactly what a sophisticated attacker would do.

rustacean_prime
  Why is the "readable" part in Bend? Why not Rust? Genuinely asking.
    lean_or_leave
      Because Rust can't check PROOF.bend. `bend PROOF.bend`: ALL PROOFS CHECK, under
      a second. The Lean file took a few minutes. I've done Lean for six years and I
      need to lie down.

greybeard1979
  We had this in Lisp in 1985.
    mmapforever
      Running 8B models near the bandwidth ceiling of a 2014 Mac mini?
        greybeard1979
          Conceptually.

benchmarks_or_gtfo
  Cherry-picked. That mini has ~25.6 GB/s; a 4.5 GB model caps at ~5.7 tok/s.
    benchmarks_or_gtfo (3h later)
      Ran ./reproduce on my own 2014 mini. 5.3 tok/s. Tokens identical to the
      reference build, which was slower than I'd like to admit. I don't like this.

fsf_or_bust
  Not open source. Source is "the preferred form for making modifications."
    relic_dev
      LAWS.bend.
        fsf_or_bust
          You can't regenerate the binaries from LAWS.bend.
            relic_dev
              You can't. Yet.
  [412 more replies]

slop_detector
  Obviously AI slop. Look at the hash names.
    lean_or_leave
      Slop is unverified output. This is the most verified thing on the front page.

where_are_the_tests
  There is no tests/ directory. In 2026.
    relic_dev
      Tests sample. Laws don't.
        where_are_the_tests
          That is the most annoying sentence I have read this year.

floats_are_hard
  Bit-identical between x86 and ARM is impossible with floating point.
    mmapforever
      reproduce --cross on my Haswell box and my M1. 10k tokens. Zero diffs.
        floats_are_hard
          Floats are deterministic, reductions aren't. Fine. FINE.

apple_watcher
  It uses undocumented AMX on M1. Apple will break this next update.
    lean_or_leave
      It's 2020 silicon. What update?

sec_weekend
  Fuzzed the loader out of spite since Friday. Billions of execs. Nothing.
  Then I read the law: the loader is total over all byte strings. I need a walk.

metal_kernel_person
  I've written Metal kernels for a llama.cpp-style backend. The prefill path in
  lens/m1/dataflow lays out the KV cache in a way I've never seen. Not magic. Just
  correct, and nobody thought of it. Porting it this weekend.

maintainability_maximalist
  Even if it works, this is a terrible way to build software. Who maintains it?
    relic_dev
      Within TRUSTED.md, there's nothing to maintain. Outside it, nobody can help
      you, including me.
  [flagged] [vouched] [flagged]

windows_enjoyer
  No Windows build. DOA.
```

On X (fiction):

```text
@perf_poaster   this repo has no tests, no comments, no history, the function names
                are hashes, and it's faster than everything on my M1. I'm going to be sick
@formal_fan     we said this for 40 years and nobody listened. a "time traveler" does it
                and now you listen? (it is very good)
@thread_guy     🧵 Why "relic" is the most important repo of 2026 (1/47)
@burnt_maint    my favorite part is the README is six lines and every one of them is true
@conspiracy_dev one commit. hash names. ceiling-level bandwidth. this leaked out of some
                AI lab and I can prove it (I can't)
@kernel_gremlin ported their KV layout trick to our runtime. prefill noticeably faster on
                M1. still mad.
```

### The arc

The reactions are an anti-hyperslice: each phase is the razor it hits.

| Phase | The crowd says | Razor that answers |
|---|---|---|
| 1. Dismissal | "hoax / malware / slop" | S07, S05, S20 |
| 2. Style outrage | "no source / no tests / hash names / Bend??" | S02, S09, S10, S13 (and these stay unanswered by design) |
| 3. Someone runs it | "…ok it's fast" | S05, S15 |
| 4. Goalposts move | "cherry-picked / it's worse quality" | S04, S06 |
| 5. Deep objections | "not open source / proofs about a model / who maintains it" | S08, W3; honestly not fully answered |
| 6. Security spite-audit | "I fuzzed it all weekend" | S07, S18 |
| 7. "We had this in 1985" | greybeards | none needed |
| 8. Grudging adoption | "I hate that this works" | S01: it drops into their workflow |
| 9. The gift | ported tricks, adopted laws | S23 |

## 7. Value inversions

- **Dunk**, good → bad: humiliation breeds rejection, the Semmelweis reflex. The long-run win is the gift (S23), not the dunk.
- **Weirdness**, good → bad: weirdness costs undeniability. Spend it only where it carries 2127 value (laws, proofs, per-SKU binaries), and keep the edges, license, and protocols boring.
- **Undeniable ≠ adopted**: "can't argue with the results" and "will use it" are different razors. Adoption needs S01; respect needs S23.
- **Rage**, bad → good: rage is attention. A calm thread falls off the front page by lunch.
- **Terseness**, good → bad: a six-line README dunks well, but it shuts out the people who'd turn the gift into upstream improvements. The lenses carry the explanation that the README refuses to give.

## 8. Adversarial pass

| Claim | Attack | Verdict |
|---|---|---|
| T is reachable | 2026 geeks would just ignore it | Ignoring it is the A-ward risk. `./reproduce` plus old-hardware numbers make it hard to scroll past. Survives. |
| S03 period-checkable proofs | Proving an inference engine end to end is infeasible in 2026 | For 2026 authors, yes. Checking is cheap, and that asymmetry *is* the dunk. Survives (C6). |
| S04 / S15 | Speedups are capped by bandwidth, so the dunk is small | On decode, yes. The dunk lives in prefill, footprint, determinism, robustness, proofs, and making old machines competitive. Survives, re-aimed. |
| S17 cross-ISA bit identity | Impossible | Feasible with a fixed reduction order and shared operations. It costs prefill speed. Survives. |
| S08 | The traveler could ship the generator's *outputs* for every possible law | Absurd. The generator is the thing that can't travel (C6). The gap stays honest. |
| S20 | A time-travel claim is funnier | It's funnier and dismissible. The vacuum-filling conspiracy theories are funnier still. |
| Q4 | All the rage is irrational | No. Five rational objections survive (Q4, bottom-right). That's what keeps the story honest. |

## 9. Robustness ranking (what makes the dunk work, most load-bearing first)

1. S01 2026-native edges
2. S05 skeptic-run reproduction
3. S04 claims under physics
4. S03 period-checkable proofs
5. S07 inspectable and sandboxed
6. S06 bit-identical outputs
7. S15 the old-hardware flex
8. S02 alien internal form (the source of the rage)
9. S08 regenerability (the honest wound)
10. S19 a boring license
11. S22 narrow scope
12. S17, S18
13. S09, S10, S11, S12, S13, S16, S21 (rage amplifiers)
14. S20, S23, S14

## 10. Emerging picture

The dunk-optimal artifact is **alien in the middle and boring at the edges**:

- **The edges, all 2026**: 2026 formats in, 2026 protocols out, 2026 binaries, a 2026 license, 2026 proof checkers.
- **The middle, all 2127**: laws instead of source, generated per-SKU binaries instead of portable code, proofs instead of tests, lenses instead of comments, hashes instead of names.
- **The bridge between them**: one script the skeptic runs on their own machine against their own trusted reference.

It can't be argued with because every claim is checkable with tools the critics already trust. It can't be loved, at first, because it breaks every ritual they use to decide whether software is serious. And it can't be fully *owned* by 2026, because the thing that made it stayed in 2127.

The story's honest core is Q4's bottom-right corner: the traveler wins every argument about results and loses the argument about stewardship. Who maintains what nobody here can regenerate? That's also the real 2026 question about AI-generated code, in costume.

## 11. Cross-links

- **Parent (2127 note):** its recipe shape (S02–S05, S17) becomes the alien middle here, and its era isolation (S08) flips into 2026-native edges. Its "period software as oracle" (S11) becomes `./reproduce`.
- **Software-engineering note:**
  - the rage catalog is its holy-war section (§1.14) seen from the receiving end
  - the loader law is its package and loader class killed in public
  - `TRUSTED.md` is its W7
  - S08 here is its S28 turned inside out: the implementer is gone, so no one can edit the oracle *or* regenerate the code
- **Syntax note:** hash identifiers and lenses are its canonical store with text as a view (E5). The rage at hash names is its S11 "reader species" split, in costume.
- **Fitness note:** `./reproduce` is the cheap exact oracle, handed to the skeptic. The old-hardware flex is its retro A-tier.
- **Human-needs note:** the traveler is a Scout returning with a boon to a tribe whose protect-tier twins (significance, belonging) are threatened by it. The rage is identity defense. The gift (S23) is the eventual contribution.

## 12. Probes (some runnable in 2026)

- **P1 Dunk headroom.** On this M1 Air, measure a period runtime's decode tok/s against ~68 GB/s ÷ model bytes. If it's already close to the ceiling, the speed dunk is small and the story has to aim at prefill, footprint, and determinism (W1).
- **P2 Cross-ISA determinism.** Can a fixed-reduction-order decoder produce bit-identical greedy tokens on Haswell and M1 today? Tests S17.
- **P3 Loader totality.** Can a GGUF loader be proven total in Bend 2 or Lean 4 in 2026, and how much effort does it take? Tests whether S18's law is period-checkable.
- **P4 Rage replication.** Read real 2026 threads about formally verified or AI-generated projects (without naming individuals), and tag the comments into Q4's four cells. Prediction: most comments fall in the top-left (irrational, answered by results).
- **P5 Inter-rater.** Compare with the sol-6.2 notes once both runs are frozen.

## 13. Open threads

- **The sequel post:** "Show HN: the same thing for your 2009 ThinkPad." (Sandy Bridge has no AVX2, so the laws change and the dunk gets meaner.)
- **The ending:** does 2026 eventually regenerate it, once its own AI plus Lean catch up? If so, the dunk becomes a timestamp: the moment 2026 learned what it was aiming at.
- **The real-world mirror:** strip off the costume, and every row of Q4's bottom-right is a 2026 question about AI-generated code today.
