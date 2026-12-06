# The 12 axes

Strokes are integers `0–5`, and lower is closer to par. Give every score a
bite: one concrete feature of the alternative. If you can't name one, score
`?`.

Each axis lists:

- **Question**: what the axis asks
- **Anchors 0–5**: what each score looks like
- **Evil twin**: a version that looks 2127 but scores 4–5
- **Not this axis**: comfort traps and other axes' territory
- **Move**: candidate mutations toward par
- **Sources**: which notes it came from (paths are in [`04-superposition-provenance.md`](04-superposition-provenance.md))

Confidence labels come from the forecast notes:

- **strong**: follows from physics, frozen specs, or holds across the
  alternate futures
- **lean**: a long trend that would have to reverse

---

## Recipe family: authorship and history

### R1 Intent Primacy (lean)

**Question:** What do the humans author and keep? What gets regenerated?

| Score | Anchor |
|---|---|
| 0 | Intent, laws, budgets, examples, and taste picks are the maintained source, ratified by someone with standing. Artifacts regenerate from (intent, pinned generator, seed). Any hand-written implementation is a declared island, judged by the same gate as generated work. |
| 1 | Intent and laws are the source of truth. Machine-facing source is kept *linked* to them, and any shipping edit can be explained or rebuilt from the retained materials. |
| 2 | Specs or laws exist and are checked, but the implementation is also maintained by hand and can drift from them. |
| 3 | Implementation text is the master record. Specs or prompts sit beside it as documents. |
| 4 | Implementation text is the only durable record. Intent lives in commit messages, chat, or someone's head. |
| 5 | Nobody can say what the implementation is for. |

- **Evil twin (scores 5):**
  - Intent authored by nobody: drafted and accepted with no ratifier.
  - Total delegation, including taste and ratification.
- **Not this axis:**
  - Whether the source is in a mainstream language.
  - Whether a human typed some of the code. A chosen handcraft island is par.
- **Move:**
  - Write the intent and laws down.
  - Make artifacts regenerable.
  - Record hand edits as islands or as intent.
- **Sources:**
  - opus 1316 S02, S16, S21
  - opus 1407 V01, V16
  - opus 1425 M08
  - sol 1311 "where the source of truth lives", and its project artifacts table

### R2 Faithful Lenses (lean)

**Question:** Is meaning stored once and viewed in many ways? Can a view
silently change it?

| Score | Anchor |
|---|---|
| 0 | One canonical store (a semantic graph, or bytes plus a sidecar). Text, assembly, and diagram forms are generated views. Editable views round-trip, or declare themselves read-only. Each machine-facing routine shows its checked effects and costs on demand. A line means the same thing wherever it appears. |
| 1 | Canonical store plus views. One view is lossy and labeled as such. |
| 2 | One canonical format, kept by a formatter and rendered per reader. Effects are documented but not checked. |
| 3 | One blessed text format carries both meaning and presentation. Style is settled by a formatter. Some meaning depends on file-level modes. |
| 4 | Hand-formatted text. Modal state (`.code16`, syntax modes, macros defined far away) changes what a line means. Effects are implicit. |
| 5 | Only the author can recover the meaning. |

- **Evil twin (scores 5):**
  - Writable views that silently rewrite meaning on save.
  - Effect annotations nothing checks, which can lie. That's worse than having none.
- **Not this axis:**
  - Hash names vs readable names. Names are a lens, if the lens exists.
  - Whether a readable text form ships, as long as a faithful lens can produce it.
- **Move:**
  - Separate the store from its views.
  - Turn effect and cost notes into a checked view.
  - Remove file-level modes.
  - Make "unmarked" mean the canonical encoding.
- **Sources:**
  - opus 1122 S08–S10, S15, W2, E3, E5, §9
  - opus 1229 E9
  - opus 1316 S03, S17
  - sol 1116 "what travels with the text", "compact exact transport plus qualified structural authoring view"
  - sol 1311 "one reviewed meaning has different faithful views", and its 2127 assembly view

### R3 Assertion Ledger (strong)

**Question:** What does history record? Can you get back?

| Score | Anchor |
|---|---|
| 0 | Versions assertions (intent, laws, budgets, taste picks, decisions), each signed with a delegation chain. Generator, seed, and numeric spec are pinned. Diffs show intent, behavior, and capability changes. Blame answers *required, chosen, or forced*, and surfaces orphan behaviors. Undo is unlimited inside the system. Outside it, an effect ledger records what happened and one-way doors need a go-ahead first. Forgetting follows a stated policy. |
| 1 | All of that, minus one piece (no orphan report, or no forgetting policy). |
| 2 | Assertions and generator pins are versioned. Diffs are still text. Undo comes from an operation log. In `2026-landing`, this is also the score for shipping a law changelog, pins, and a trusted-base file. |
| 3 | Conventional version control of artifacts. Specs and prompts are committed alongside. The generator is recorded in commit trailers. |
| 4 | Version control of artifacts only. The generator floats. Text diffs and line blame. |
| 5 | No reproducible history: one dump from an unknown generator. |

- **Evil twins (score 5):**
  - Total recall of every half-formed thought, which is surveillance.
  - Intent blame aimed at people instead of at learning.
- **Not this axis:** the commit count, or "no git history", on its own.
- **Move:**
  - Pin the generator.
  - Version the assertions.
  - Add behavior and capability diffs.
  - Publish what you can of the ledger (law changelog, `TRUSTED.md`).
- **Sources:**
  - opus 1407 V01–V18, H03
  - opus 1316 S20
  - opus 1347 S12
  - sol 1220 "executable history and recovery" and its total-recall twin
  - sol 1311 "accepting one records evidence and the right to back out"

---

## Judge family: trust and evidence

### J1 Independent Judges (strong)

**Question:** Who checks whom? Is each checker independent of what it checks?

| Score | Anchor |
|---|---|
| 0 | Roles are separated: an intent holder who ratifies with standing; a drafter and an opposing counsel from different lineages; an implementer who is never the acceptance checker. Acceptance comes from a small sound kernel, seam tests that use a different method, and reality. Independence is measured, not assumed. An auditor is assigned at random. |
| 1 | Roles are separated, but independence is assumed from lineage rather than measured. |
| 2 | The implementer can't edit the oracle. A different mind drafted the oracle, but there's no opposing counsel and only one checking method. |
| 3 | A different person or model reviews, but it shares the author's lineage or method. A human hand-writing every check alone also lands here: slow, a single point of failure, and degenerate witnesses slip through. |
| 4 | The implementer writes its own checks up front, and they gate acceptance. |
| 5 | The author grades its own work at acceptance. Tests get edited until they pass. "The AI checked it", with no roles named. |

- **Evil twins (score 5):**
  - Plurality theater: different names over the same weights.
  - Roles that share incentives or channels, and collude.
- **Not this axis:**
  - Whether a human read the code. Reading bundles eight different jobs into one check.
  - The author's species.
- **Move:**
  - Split drafter, implementer, and checker.
  - Add a checker that uses a different method.
  - Have the ratifier read the laws together with opposing counsel's attack report.
- **Sources:**
  - opus 1425 M01–M20 and §3
  - opus 1407 H02
  - opus 1229 S28, S10
  - sol 1220 "diversity of failure"
  - sol 1122 "Reference" razor
  - sol 1311 "letting the proposing AI quietly change the oracle"

### J2 Fitted Evidence (lean) · veto: lying guarantee

**Question:** Does each claim get the kind of evidence that can support it,
with its scope stated?

| Score | Anchor |
|---|---|
| 0 | Every claim gets the right kind of evidence: laws or proofs (∀) for modeled invariants, real-seam tests for platforms and backends, measurement on the unit for timing and thermals, observation for experience and taste. Laws are searched for degenerate witnesses. Each guarantee states its scope and trusted base. Escape hatches are explicit, scoped, and counted. |
| 1 | Evidence fits every claim, and one claim kind is thinly covered and labeled so. |
| 2 | Strong evidence on the core. Seams or timing are covered by examples only, and labeled. |
| 3 | Example and integration tests for everything. No scope statements. Coverage numbers stand in for assurance. |
| 4 | Example tests, with a green dashboard presented as the claim. Snapshots are regenerated without review. |
| 5 | **Veto, lying guarantee.** A presented claim exceeds its evidence: one "verified" badge over unlike claims; laws weakened, or `sorry` left in, to pass; a proof of a degenerate law sold as correctness; a hidden trusted base; undisclosed capabilities. |

- **Method-agnostic.** A proof-heavy and a test-heavy alternative can both
  reach 0 if their evidence fits their claims. Whether 2127 is proof-native
  is a toss-up (see `04`).
- **Not this axis:**
  - Whether a `tests/` directory exists.
  - Whether proofs exist, in themselves.
  - Whether proofs are written in an unfamiliar language.
- **Move:**
  - Split merged claims and give each its own evidence.
  - Run a degenerate-witness search on the laws.
  - Publish the trusted base.
- **Sources:**
  - opus 1229 S04, S05, S25–S29, Q7–Q9, W7, §13.1
  - opus 1347 W3
  - sol 1220 evidence table and the "eliminate forever" levels
  - sol 1311 "each release claim asks for fitting evidence"; the three claims never merged into one green indicator

### J3 Witnessability (strong)

**Question:** Can a skeptic check the claims on their own machine, with tools
they already trust, without trusting the author?

| Score | Anchor |
|---|---|
| 0 | A `./reproduce`-style bridge: the skeptic runs the artifact and a pinned period reference side by side, on their own hardware, with inputs they choose. Certificates check with period tools. The physics arithmetic is shown. The trusted base is published before anyone asks. Capability claims can be confirmed with period tools (strace, sandbox profiles). No claim about the author or where they came from is needed. |
| 1 | As 0, but the author picked the reference or the inputs. |
| 2 | The skeptic can reproduce it, with real setup effort. Some claims need a non-period checker; those count as unevidenced. |
| 3 | Author-run benchmarks, with the scripts published. Most claims are testable in principle. |
| 4 | Author-run numbers, screenshots, a video. |
| 5 | "Trust me." Claims rest on the author's authority or on provenance nobody can check ("from the future", "leaked from a lab"). |

- **Evil twin (scores 5):** a reproduce script that replays the author's
  recorded outputs.
- **Not this axis:**
  - Whether the skeptic will like the result.
  - Claims above physical ceilings. Those are OB under E6.
- **Move:**
  - Ship the side-by-side bridge.
  - Let the skeptic pick the model and the prompts.
  - Move certificates into period checkers.
  - Drop authorship claims.
- **Sources:**
  - opus 1347 S03–S07, S20, Q3
  - opus 1316 S24
  - sol 1311 "claim vs witness", "you already have the tools you need to call my bluff"
  - m1 guide, "how to validate numerical correctness"

---

## Machine family: craft on frozen targets

### M1 Target Specificity (strong)

**Question:** Is the artifact made for exact, characterized targets, from
intent that doesn't depend on the target?

| Score | Anchor |
|---|---|
| 0 | Artifacts are generated per SKU (or per unit) from target-agnostic laws. Each target has a profile: ISA features, memory, OS build, thermals. There's an archived twin plus calibration for the specific unit. Development happens on another machine (cross-development). Scope is narrow and declared: one sharp thing. Portability lives in the laws. |
| 1 | Per-SKU artifacts with profiles, but no per-unit calibration. |
| 2 | Per-ISA builds with feature dispatch at runtime. Profiles are partial. |
| 3 | Generic portable builds tuned for one "typical" machine. Target facts are assumed. |
| 4 | A universal runtime that hides ISA and OS constraints, and spends RAM the target doesn't have. |
| 5 | Target-blind: works "everywhere" in theory and is measured nowhere. Platforms sprawl. |

- **Evil twins (score 5):**
  - Per-unit binaries passed around as if they were portable.
  - Laws that bake in SKU assumptions.
- **Note:** a small interpreter is still par when live editing is the point
  (sol 1311). Gray-zone hardware (undocumented AMX, an experimental Neural
  Engine path) is par if it has been characterized by probes, and drift if
  it's used on assumption.
- **Not this axis:**
  - "No Windows build."
  - "Apple will break it." Frozen silicon gets no updates.
- **Move:**
  - Write a profile for each target.
  - Generate per SKU.
  - Narrow the scope.
  - Probe undocumented units before relying on them.
- **Sources:**
  - opus 1316 S01, S04, S06, S15, S19
  - opus 1347 S14–S16, S22
  - sol 1311 "two actual targets", "where portability resides"
  - sol 1122 "Reach"
  - m1 guide §1, §12

### M2 Budgets and Conservation (strong)

**Question:** Are the target's physics, and the aging of this particular unit,
treated as laws?

| Score | Anchor |
|---|---|
| 0 | Budgets are declared as laws: resident RAM, bytes read per token, sustained thermals (the Air is fanless), flash writes (no swap, read-only `mmap` for weights), binary size. Degradation is explicit, with a fallback (sound keeps playing while inference is slow). Performance is reported as a vector measured under sustained load after warm-up. The design is aging-aware: no ECC means checksums, duty cycles are gentle, and an irreplaceable boot SSD is protected. |
| 1 | Budgets are declared and measured. Aging is ignored. |
| 2 | Budgets are measured but not enforced. Degradation is only partly graceful. |
| 3 | Performance targets are aspirations. A peak tok/s headline. Abundance defaults with some tuning. |
| 4 | Abundance habits: swap allowed, unbounded caches and queues, logs written freely to the SSD. |
| 5 | Works on average and hopes. Overheats or wears out the unit. |

- **Evil twin (scores 5):** budget purism that forbids the experience the
  intent asked for.
- **Not this axis:**
  - How impressive the number is.
  - Claims above the ceiling. Those are OB.
- **Move:**
  - Turn budgets into laws.
  - Add explicit fallback profiles.
  - Report a vector instead of a single number: time to first token, decode under load, peak RSS, sustained temperature, writes.
- **Sources:**
  - opus 1316 S13, S14, W1, Q1
  - opus 1347 S04, S15
  - sol 1311 "how resource shortages resolve", "the physics that keep this honest"
  - m1 survey §15 (the unfitness vector)
  - m1 guide caveats (warm-up, fanless)

### M3 Determinism and Authenticity (strong)

**Question:** Is behavior reproducible, and faithful to the relic's reference,
with approximations labeled?

| Score | Anchor |
|---|---|
| 0 | A declared numeric spec (fixed reduction order). A bit-reproducible reference path is always available. Fast nondeterministic modes are declared escapes. The relic behaves as its reference does: exact tokenizer, greedy tokens match a pinned period build. Approximations are labeled profiles. Speedups preserve the output distribution (for example, speculative decoding that is provably exact). |
| 1 | The reference path is deterministic. Cross-ISA identity isn't attempted, and says so. |
| 2 | Deterministic for a fixed thread count and machine. Approximations are labeled only loosely. |
| 3 | "About the same outputs." A quantized variant is presented as the model. |
| 4 | Nondeterministic across runs, with no reference path. |
| 5 | Behavior is neither original nor checked: a patched relic trusted as if it were the original. |

- **Evil twin (scores 5):** authenticity purism that forbids speedups which
  preserve authenticity.
- **Not this axis:** "Floats are nondeterministic." Floats are deterministic;
  the reductions weren't.
- **Move:**
  - Fix the reduction order on the reference path.
  - Pin the period reference build.
  - Label every approximation profile.
- **Sources:**
  - opus 1316 S10, S12, Q1, Q2
  - opus 1347 S06, S17
  - opus 1407 V02
  - sol 1311 "what faithful means"
  - m1 guide, validation rule 5 ("always keep a bit-reproducible reference path")

---

## Boundary family: edges, cages, keys

### B1 Caged Capabilities (strong)

**Question:** What can each component do? Is untrusted material kept as data?

| Score | Anchor |
|---|---|
| 0 | A minimal guest: one static or near-static binary per target, nothing installed, and a declared capability set (a seccomp or sandbox profile, plus a law such as "only these syscalls"). Relic models and their outputs are untrusted data: grammar-constrained candidates, never direct OS or device commands. Relics are read by total loaders, so data is never code (no pickle). Dependencies are zero, or hash-pinned and capability-scoped, with nothing executed at install. A period OS is isolated or reached through a bridge. |
| 1 | Capabilities are declared, with one undeclared but harmless channel. |
| 2 | Sandboxed, but broadly. Dependencies are pinned but not capability-scoped. |
| 3 | A native citizen: app bundle, package manager, several dependencies. Model output is filtered by heuristics. |
| 4 | Ambient authority, install scripts, model output reaching a shell or file writes through loose parsing. |
| 5 | Relic output drives actions. Pickle checkpoints are executed as found. Capabilities are hidden. Undisclosed capabilities also trigger the J2 veto. |

- **Evil twin (scores 5):** over-sanitizing that erases period quirks. Keep the
  quirks, and write them down as laws of the relic.
- **Not this axis:** "I'd never run a binary from a stranger." That's answered
  by a sandbox and strace, which is J3 and this axis's anchors.
- **Move:**
  - Declare the capability set.
  - Put model output through a grammar and a checker.
  - Replace loaders with total parsers.
  - Drop install-time execution.
- **Sources:**
  - opus 1316 S07, S08, S09, S22, Q2
  - opus 1347 S07, S11, S18
  - opus 1229 §1.13, P31
  - sol 1311 "how model uncertainty enters effects", "model packs are inert content"
  - sol 1220 "transitive execution and exposure"

### B2 Boring Edges (strong)

**Question:** At the boundary, does it speak the target era's most widely
deployed dialect, and keep the weirdness in the middle?

| Score | Anchor |
|---|---|
| 0 | Inputs and outputs use the era's standard formats and protocols: GGUF or safetensors in; a CLI and an OpenAI-compatible HTTP API out; ELF or Mach-O; POSIX or libSystem; a standard license (Apache-2.0, MIT). It drops into existing workflows with no adapters. Weirdness is spent only where it carries 2127 value. |
| 1 | One minor adapter or packaging step. |
| 2 | Standard formats, but an unusual (still real) protocol or install path. |
| 3 | Needs a niche or experimental component at the edge: a patched driver, an unofficial OS patcher, an uncommon license. |
| 4 | Its own file format or protocol at the edge: it exists, but only here. |
| 5 | Alien edges: bespoke everything, a weird license. Anything that doesn't exist by the cutoff is OB, not 5. |

- **Boring ≠ old.** The newest standard widely deployed by the cutoff
  (HTTP/3, TLS 1.3) is as boring as HTTP/1.1. Score adapters, not age.
- **Not this axis:**
  - How familiar the middle looks: source language, names, comments, README length.
  - Comfort creep, meaning a mutation that makes the middle familiar. That never improves B2.
- **Move:**
  - Replace bespoke edge formats with era-standard ones.
  - Move experimental dependencies off the run path.
  - Use a boring license.
- **Sources:**
  - opus 1347 S01, S19, Q2, §10
  - opus 1316 S07, S08
  - sol 1311 "compatibility vs familiarity", the list of things not shipped in a 2026 release, "need not look futuristic in the disassembler"

### B3 Keys and Exit (lean) · veto: keys against the risk bearer

**Question:** Who holds the keys? Can people leave, contest, regenerate, or
fork?

| Score | Anchor |
|---|---|
| 0 | The person bearing the risk holds the keys. It runs offline, with no remote gate. Recipes can be shared and regenerated for each unit. The license is boring. Shared invariants allow plural implementations. The gift is reusable: lenses and laws expose tricks others can adopt. Export and exit are practical. |
| 1 | One external dependency, with a documented fallback. |
| 2 | Exit is possible but costly (its own format, with a converter). |
| 3 | A vendor or single steward controls updates. No remote kill. |
| 4 | Needs an account, subscription, or network to run. Telemetry is on by default. |
| 5 | **Veto, keys against the risk bearer.** A remote kill switch, DRM or attestation lock, license-server gate, or data held hostage. |

- **Not this axis:**
  - Whether the editable project is published. That's the user's release
    decision, so score what the artifact itself allows.
  - "Bus factor: one time traveler." Route that to R1 or R3 if anything.
- **Move:**
  - Remove remote gates.
  - Make recipes shareable.
  - Write down the invariants so others can implement them independently.
- **Sources:**
  - opus 1229 S06, S10, S16, §7.4 (hinge), Q3
  - opus 1347 S19, S23
  - sol 1220 "power to exit", "change who holds the power and rerun the same incident"
  - sol 1311 "centralizes veto power … uglier distribution of fear"
