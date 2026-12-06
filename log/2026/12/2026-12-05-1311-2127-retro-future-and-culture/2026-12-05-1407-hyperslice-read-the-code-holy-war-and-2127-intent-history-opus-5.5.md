Source: [[log/2026/12/2026-12-05-1311-2127-retro-future-and-culture/2026-12-05-1347-hyperslice-time-traveler-dunk-2127-code-lands-in-2026-opus-5.5|2026-12-05-1347-hyperslice-time-traveler-dunk-2127-code-lands-in-2026-opus-5.5]]

# Hyperslice: the read-the-code holy war, and what replaces version control by 2127 (opus-5.5)

- Date: 2026-12-05 14:07
- Model: claude-opus-5-5 (suffix `opus-5.5`)
- Variant: Junior speed with Pro hooks (§13). Part I is about 2026. Part II is a 2127 forecast and uses the parent notes' confidence labels: **strong**, **lean**, **toss-up**.
- Lineage: seventh note in the series. Its parent is the time-traveler note linked above. It also builds on:
  - [[log/2026/12/2026-12-05-1220-software-engineering-class-elimination/2026-12-05-1229-hyperslice-software-engineering-problems-super-solutions-evil-twins-opus-5.5|software engineering]]
  - [[log/2026/12/2026-12-05-1311-2127-retro-future-and-culture/2026-12-05-1316-hyperslice-retro-future-code-2127-on-2015-2020-macs-opus-5.5|2127 retro]]
- Independence: no sol-6.2 or `m1-open-weight-model` note has been opened.
- Seed (user): "seems like the biggest culture split right now is the holy war between the 'there's no point reading the code anymore' AI natives and the 'can't trust anything you haven't personally spent 9 hours reviewing' camp; and by 2127 ain't nobody reading AI generated artifacts anymore. probably not even generating text anymore by then. but they've got to have some kind of version control or infinite undo or intent blame or something? not sure"

## 0. Two blobs

- **Blob 1, 2026:** every stance, practice, and identity in the fight over whether humans should read AI-generated code.
  - Target **T1**: the decomposition that dissolves the war. The software-engineering note's §1.14 method applies: kill the hazard, default the taste, make the trade-off explicit, leave identity alone.
- **Blob 2, 2127:** every way to record, query, undo, attribute, and merge change in a world where nobody reads artifacts, and the artifacts may not be text at all.
  - Target **T2**: the least-unlikely shape of whatever replaces version control.

The bridge between the two is a single claim: **reading doesn't disappear; it moves up the stack.** In 2127 nobody reads artifacts, and everybody reads intents.

# Part I — The 2026 holy war

## 1. "Reading the code" is a bundled oracle

Reading code is one expensive, general-purpose oracle used for eight different jobs. Each camp is right about different jobs.

| Job | What reading gives you | How good reading is at it | A cheaper, dedicated oracle (available in 2026) | Which camp is right |
|---|---|---|---|---|
| **J1 Validation**: does it do what I meant? | mental simulation | weak: running it beats reading it | run it; human-owned examples and acceptance checks | natives (run it) |
| **J2 Verification**: is it right on every input? | a few paths traced in your head (∃) | weak, and it degrades with diff size and hours spent (classic industry review studies found detection falls past a few hundred lines or about an hour) | types, property tests, proofs, mutation testing, *with oracle authority separated* | **reviewers** (on authority), natives (on method) |
| **J3 Containment**: does it do anything else? | spotting obvious side effects | weak against subtle ones; a big diff hides things (xz) | **capability diff**: new dependencies, syscalls, network, files, permissions; sandboxes | **reviewers** (the hazard is real); dedicated diffs do it better |
| **J4 Changeability**: can we change it later? | judging structure | moderate | in 2026, mostly still judgment; regeneration dissolves it later | reviewers, for now |
| **J5 Comprehension**: do I understand my system? | a mental model (SECI internalization) | **strong**: the one job reading really is best at | explanations on demand, architecture lenses, cross-examining the agent | **reviewers**, for the core |
| **J6 Accountability**: did someone sign off? | "I reviewed it" | a social ritual, often theater | signed intent, plus gates whose results are recorded | neither; it's a ritual on both sides |
| **J7 Learning and craft** | reading teaches | strong | — | an act-value; optional |
| **J8 Taste**: is the code pretty? | aesthetics | — | lenses: render it however you like | nobody, eventually |

Holy-war decomposition, per the software-engineering note's §1.14:

| Component | Where it shows up in this war | Genocide move |
|---|---|---|
| **Hazard** | J2 and J3: unreviewed AI code really does ship bugs and capabilities nobody asked for | dedicated oracles the implementer can't edit, plus capability diffs |
| **Taste** | J8 | lenses |
| **Trade-off** | J5: throughput vs comprehension | read where comprehension pays (the core, the one-way doors), and skip where it doesn't |
| **Identity** | "real engineers read code" vs "dinosaurs" | leave it alone |

## 2. The war's razors (H01–H10)

### H01 What gets read
- A **The implementation text** | B **The intent, plus three diffs** (H03).
- **T1 → B.**

### H02 Oracle authority (the hidden real axis)
- A **The same agent writes the code and the checks** | B **Separated**: human-owned laws or tests that the agent can't edit.
- **T1 → B.** This is the software-engineering note's S28.
- The reviewers' distrust is really about this axis: *the AI wrote its own tests*. The natives' trust is also about this axis: *the tests pass*. Once authority is separated, both are satisfied.

### H03 Unit of review
- A **One text diff** | B **Three diffs**:
  1. **Intent diff**: what did we ask for differently?
  2. **Behavior diff**: what does it do differently, on representative inputs and against the laws?
  3. **Capability diff**: what new powers did it gain?
- **T1 → B.** The three diffs answer J1, J2, and J3 directly. A text diff answers them only indirectly, and badly.

### H04 How review depth is allocated
- A **Uniform**: read all of it, or none of it. | B **Weighted by risk**: read (through a lens) the core, the one-way doors, and the security boundary; skip the rest.
- **T1 → B.** This is the software-engineering note's P03 (blast radius) applied to attention.

### H05 Where trust comes from
- A **Control**: I read it, so I trust it. | B **Trust in oracles**: I trust gates I can inspect and that the implementer can't move.
- **T1 → B.** This is the human-needs note's S08 (control-sourced vs trust-sourced certainty), so the war is partly a protect-tier vs expand-tier split.

### H06 How comprehension happens
- A **Read to understand** | B **Ask to understand**: generated explanations, lenses, cross-examining the agent.
- **T1 → B, with a caveat.** An explanation from the same agent is an oracle-authority problem: the explainer can be wrong, or flattering. Cross-check with an independent lens or the disassembly.

### H07 Accountability
- A **"I read it"** | B **"I signed the intent, and these gates passed"**.
- **T1 → B.**

### H08 Identity
- A **Reading as craft identity and status** | B **Reading as an optional sport**: the 2127 notes' "handcraft islands".
- **T1 → B, slowly.** Identity can't be forced (W4 of the time-traveler note).

### H09 Review fatigue
- A **A nine-hour read**: a sight-shift. It feels like assurance, but its quantifier is low and it decays with fatigue. | B **Short, focused human attention on intent and the three diffs.**
- **T1 → B.**

### H10 Honesty about failure
- A **"Vibes, it ran once"** | B **A declared assurance level for each change**: what was checked, and how.
- **T1 → B.**

### Q1 Reads the code? × separated oracle?

| | Oracle separated | Same-agent oracle, or none |
|---|---|---|
| **Reads everything** | belt and braces: safe, slow, doesn't scale | **review theater**: nine hours reading AI code whose tests the AI also wrote |
| **Reads only intent and diffs** | **the ceasefire (T1)** | **vibes**: no oracle at all |

Finding: the war is fought along the *rows*, but the axis that matters is the *columns*. Both camps' evil twins sit in the right-hand column.

### The ceasefire, in one line (usable in 2026)

**Read the intent. Review three diffs. Run an oracle you didn't let the agent write. Read code only where the blast radius is a one-way door. And read the judge, not the defendants.**

"Read the judge" means concentrating human reading on the trusted base: the laws, the checkers, the sandbox profile. Those are small, reviewed once, and reused for every change.

# Part II — What replaces version control by 2127

## 3. Hyperblob and premise

If nobody reads artifacts, and artifacts may not even be text, then versioning *artifacts* makes as much sense as versioning compiler output does in 2026.

But humans still need to know four things:

- what changed
- why it changed
- who authorized it
- how to get back

So the history layer moves to whatever humans *do* still author: **assertions**. That means intents, laws, budgets, taste picks, and decisions, in whatever medium 2127 uses to express them.

## 4. Slice log (V01–V18)

### V01 What gets versioned
- A **Artifacts**: text, binaries, weights. | B **Inputs**: intents, laws, budgets, taste picks, decisions, generator pins.
- **T2 → B, strong.** Artifacts become caches keyed by `hash(intent, generator, seed)`. Seeds visible in 2026: Nix derivations, lockfiles, Bazel action caches.

### V02 Generator pinning
- A **A floating generator** | B **A pinned generator** (model hash), plus a seed and a numeric spec.
- **T2 → B, strong**, because otherwise "regenerate" means nothing.
- New failure class: **generator drift**. The same intent under a new generator gives different behavior. A generator upgrade becomes a migration: every law re-proven, and the behavior diff reviewed.

### V03 Kind of diff
- A **Text diff** | B **Behavior diff, capability diff, and intent diff** (H03).
- **T2 → B, strong.** When nobody reads artifacts, "what does it do differently?" is the only diff that means anything.

### V04 Granularity
- A **Commits**: human-chosen checkpoints. | B **Continuous**: an operation log of every intent edit and agent action, plus *named states* that the human asserts are meaningful.
- **T2 → B, lean.** Seeds: Jujutsu's operation log with `jj undo`, editor undo trees, CRDT histories.

### V05 Topology
- A **Order-sensitive**: text merges conflict because edits touch the same lines. | B **Commutative where intents are independent**, with conflicts only where assertions contradict.
- **T2 → B, lean.** Seeds: Pijul and Darcs patch theory, CRDTs.

### V06 What a merge conflict is
- A **Textual** | B **Semantic**: unsatisfiable law sets, an overcommitted budget, conflicting taste.
- **T2 → B, strong (given V01).** The only conflicts left are **conflicts of value between people**. A merge becomes a conversation, which is tactical-empathy territory, not diff3.

### V07 Scope of undo
- A **Inside the system**: assertions and the artifacts derived from them. | B **Including effects in the world.**
- **T2: infinite undo inside, strong.** Outside, an effect ledger with compensation, and law-gated one-way doors (W1).

### V08 The blame question
- A **"Who last touched this line?"** | B **"Why does this behavior exist?"**
- **T2 → B, strong.** Intent blame has exactly three answers:
  1. **Required**: a law demands it. You get the law, its author, a timestamp, and the rationale.
  2. **Chosen**: the generator picked it within unspecified space. Nobody asked. This is an **orphan behavior**.
  3. **Forced**: the world demands it (physics, an external protocol, a compatibility constraint).

### V09 Orphan behaviors (Hyrum's law in 2127)
- A **Generator choices people rely on become accidental contracts** | B **Orphans get perturbed on each regeneration** (a Hyrum vaccine) **and promoted to laws once someone relies on them**.
- **T2 → B, lean.** The most valuable report intent blame produces is "**nobody asked for this**".
- 2026 analog: surviving mutants in mutation testing are exactly the behaviors no oracle requires.

### V10 Chain of authority
- A **Anonymous changes** | B **Every assertion signed by a key holder.** Agent actions carry a *delegation chain*: who authorized this agent to assert this, under which capabilities.
- **T2 → B, lean.** This is the software-engineering note's S06 (key holder) applied to history.

### V11 Capturing rationale
- A **None** (a commit message that says "fix") | B **A rationale attached to every assertion**: the compressed why, the evidence, the alternatives that were rejected.
- **T2 → B, lean.**

### V12 Memory
- A **Total recall** | B **Principled forgetting**: retention laws, redaction, crypto-shredding of personal data and secrets.
- **T2 → B, lean.** An append-only history still has to forget. Without that, intent history becomes surveillance of half-formed thoughts (Q3).

> Boredom point. V13–V18 are the "at least that many more" pass.

### V13 What blame is used for
- A **Blaming people** | B **System learning**: Just Culture applied to the history of intent.
- **T2 → toss-up.** Intent blame makes it *easier* to find a person, and blame culture can come back through it. Just Culture's distinction between error, at-risk behavior, and recklessness still applies.

### V14 Counterfactuals
- A **A history of what happened** | B **Branches of what would have happened**: replay the intent history without law X, regenerate, and diff the behavior.
- **T2 → B, lean.** This requires deterministic generation (V02).

### V15 Kind of artifact
- A **A persistent artifact**: text, binary, or learned weights. | B **No persistent artifact**: behavior is generated on demand, each time.
- **T2 → toss-up.**
  - If artifacts are learned weights, blame becomes *attribution* (2026 seeds: influence functions, data attribution) and is only approximate (W4).
  - If behavior is generated on demand, version control is just the assertion ledger plus the action ledger. The "program" never exists at rest.

### V16 Does reading survive?
- A **Nobody reads anything** | B **Humans read intents, behavior diffs, capability diffs, and orphan reports.**
- **T2 → B, strong.** Reading moves up the stack.

### V17 Time model
- A **Wall-clock history** | B **Causal history**: a provenance graph of what depended on what.
- **T2 → B, lean.** Seeds: SLSA and in-toto provenance, build graphs.

### V18 Identity of "the program"
- A **A name plus a version number** | B **A hash of (intent, generator, seed)**, with names as lenses.
- **T2 → B, lean.** This continues the earlier notes.

### Rejected or merged
- **R1** Branching strategies (gitflow vs trunk): dissolved by V05 and V06.
- **R2** Commit-message conventions: dissolved into V11.
- **R3** "Squash or keep history": dissolved by V04's continuous log plus named states.

## 5. Squares

### Q2 V07 undo scope × reversibility of the effect

| | Reversible effect | Irreversible effect |
|---|---|---|
| **Inside the system** | **infinite undo (T2)** | — |
| **Out in the world** | compensation through the effect ledger: refund, retraction, rollback of downstream state | **one-way doors**: gated by laws that require an explicit human assertion beforehand. Afterwards, history can only record them and learn. |

Finding: "infinite undo" is true only for assertions and the artifacts derived from them. The world has no undo, so 2127 gates its one-way doors instead.

### Q3 V11 rationale × V12 memory

| | Principled forgetting | Total recall |
|---|---|---|
| **Rationale captured** | **decision memory (T2)**: the why is kept; noise, secrets, and personal data are shredded | **surveillance**: every half-thought kept forever, which chills honesty and brings back the software-engineering note's P20 |
| **No rationale** | lean and forgetful; archaeology later | logs without meaning |

### Q4 V08 blame answer × V13 blame use

| | System learning | People blame |
|---|---|---|
| **Required (a law)** | revisit the law: what was it protecting? | "who wrote this law?!" → people fear writing laws → under-specification |
| **Chosen (an orphan)** | promote it to a law, or perturb it | the blame lands on the nearest human: a moral crumple zone |
| **Forced (the world)** | document the constraint | blame physics |

## 6. Walls and the hallways behind them

- **W1 The irreversibility wall.** The world has no undo. The hallway: an effect ledger, compensation for whatever can be compensated, and gates on one-way doors.
- **W2 The regeneration wall.** Regenerating old intent requires the old generator, and generators get retired or lost. The hallway: **archive generators** and keep cached artifacts as a fallback.
  - This links to the 2127 retro note: its relic models are exactly the old generators that some ancient artifact was pinned to. Archiving model weights *is* version control, once the model is part of the build.
- **W3 The tacit-intent wall.** Blame can only trace to intents somebody stated. "Obviously it shouldn't delete my files" was never written down. The hallway: orphan reports surface behaviors that no intent covers, humans promote the important ones, and shared baseline laws (constitutions) cover the obvious ones.
- **W4 The attribution wall.** Blame through a trained artifact is an estimate. The hallway: keep artifacts program-shaped where accountability matters, and cage learned components behind laws (like the relic in the 2127 note).
- **W5 The attention wall.** Humans in 2127 still get about the same waking hours. The hallway: reading moves to the highest-leverage layer, which is intent.

## 7. Sketch: the history layer in use (illustrative, 2127)

```text
$ why "cache entries expire after 90 s"
  orphan — generator choice (gen 7c1a…), no law covers it
  relied on by: 2 downstream intents   ← Hyrum risk
  options: promote to law | perturb next regen | ignore

$ why "never writes outside ~/relic"
  required — law cage.no_writes, asserted by my-key on 2127-03-02
  rationale: "museum piece; don't wear its SSD"

$ undo --to "before taste sample 'more neon'"
  regenerating 3 artifacts (gen 7c1a…, seed 41)…
  behavior diff: 2 visual changes; capability diff: none

$ undo --effects --since yesterday
  compensable: posted demo to scene board → retract? [y/n]
  irreversible: sent message to a friend → cannot undo; recorded

$ diff --behavior main..what-if/no-thermal-law
  peak die temp +14 °C, tok/s +9 %, violates: thermal.sustained

$ merge friend/taste-experiment
  conflict: friend.law "frame budget ≤ 8 ms" ∧ my.law "visual density ≥ D"
            unsatisfiable together on M1 Air
  this is a conversation, not a text merge
```

## 8. What you can do in 2026 that approximates 2127

| 2127 primitive | 2026 approximation |
|---|---|
| Version assertions, not artifacts | commit specs, `LAWS.bend`, ADRs, and redacted agent transcripts next to the code; treat generated code as a build product where you can |
| Generator pinning | record the model, its version, the settings, and the seed in commit trailers |
| Behavior diff | snapshot and approval tests, differential runs (`./reproduce`-style), property tests diffed across commits |
| Capability diff | lockfile and SBOM diffs, syscall and permission profiles (strace, seccomp), egress allowlists |
| Operation log and infinite undo | Jujutsu (`jj op log`, `jj undo`); git reflog as a weaker version |
| Commutative merges | Pijul or Darcs (niche) |
| Intent blame | `git blame` → commit → trailer linking the spec, issue, or prompt; ADRs |
| Orphan report | surviving mutants from mutation testing |
| Effect ledger and compensation | event sourcing, audit logs, sagas |
| Principled forgetting | `git filter-repo` for leaked secrets; crypto-shredding in event stores |
| Signed assertions | signed commits (SSH, GPG, gitsign); in-toto attestations |

## 9. Value inversions

- **Not reading**, good → bad: comprehension atrophies (Bainbridge). When a gate is wrong, nobody can tell. Reading skill is an immune system.
- **Reading**, good → bad:
  - It creates an illusion of control.
  - It gets used for gatekeeping.
  - Reading AI output at human speed caps throughput at human speed, which pushes people toward rubber-stamping: a sight-shift.
- **Infinite history**, good → bad: surveillance, legal discovery risk, and a chilling effect on honest half-formed thoughts.
- **Forgetting**, bad → good: forgetting is what makes candor safe.
- **Intent blame**, good → bad: it hands blame culture a better search engine (Q4).
- **Orphans**, bad → good: generator choices are where serendipity lives. Specifying every behavior is the over-specification cage from the software-engineering note.

## 10. Adversarial pass

| Claim | Attack | Verdict |
|---|---|---|
| Reading moves up the stack | By 2127, even intents aren't text | Maybe they're examples, demos, gestures, or conversations. The history layer versions *assertions* in whatever medium. Survives, independent of medium. |
| V01 assertions, not artifacts | AI memory makes version control unnecessary | AI memory *is* a history layer. The questions are whether it's auditable, signed, and able to forget (V10, V12). Survives. |
| The ceasefire | Reviewers are right: you can't trust gates you didn't read | Agreed, so read the gates. Read the judge, not the defendants: the trusted base is small and reviewed once. Survives, refined. |
| H02 is the real axis | Some reviewers distrust even separated oracles | That's J5 (comprehension) or identity (H08), not trust. Survives. |
| V13 | Just Culture over intent history is naive | It's a toss-up for exactly that reason. Kept as the most fragile slice. |
| V06 | Value conflicts can be resolved mechanically by priority rules | Some can, through precedence laws. The rest are real disagreements between people. Survives. |

## 11. Robustness ranking

1. H02 Oracle authority (the war's real axis)
2. V01 Version assertions, not artifacts
3. V07 Infinite undo inside, gated doors outside
4. V08 Intent blame: required, chosen, or forced
5. H03 Three diffs
6. V16 Reading moves up the stack
7. V02 Generator pinning
8. V06 Only value conflicts remain
9. V09 Orphan behaviors
10. V12 Principled forgetting
11. H04 Risk-weighted reading
12. V03, V10, V11, V14, V17
13. H05–H10
14. V04, V05, V18
15. V13, V15 (the toss-ups)

## 12. Emerging picture

**The 2026 war:**

- The read-everything camp is right that **trust needs an oracle the implementer can't edit**.
- The read-nothing camp is right that **reading artifacts doesn't scale**.
- Both are fighting about reading when the real disagreement is about **who controls the oracle**.
- The ceasefire: read intent, review three diffs (intent, behavior, capability), run checks the agent couldn't write, read code only at one-way doors, and read the judge, not the defendants.

**2127's version control is an assertion ledger:**

- **It versions** signed intents, laws, budgets, taste picks, and decisions, plus generator pins and an effect ledger. Artifacts are caches.
- **Diffs** are behavioral.
- **Blame** asks "why" and gets one of three answers: required, chosen, or forced. "Nobody asked for this" is its most useful output.
- **Undo** is infinite inside the system. In the world, there's compensation where possible and a gate where not.
- **Merges** conflict only on values, and resolving them is a conversation.
- **History** forgets on purpose.

Nobody reads the artifacts. Everybody reads the intents.

## 13. Probes (testable in 2026)

- **P1 Unbundling survey.** Ask reviewers of AI-generated PRs what they're checking for, and tag the answers by J1–J8. Prediction: the stated reasons cluster in J2 and J3, while the time actually goes to J5 and J8.
- **P2 Orphan census.** Run mutation testing on an AI-generated module with AI-written tests. Prediction: lots of surviving mutants, meaning lots of behavior that no oracle requires.
- **P3 Three-diff trial.** Review the same PRs two ways: by reading text, and by intent + behavior + capability diffs. Compare defects caught and time spent.
- **P4 Infinite undo for agent sessions.** Does `jj undo` / `jj op log` cover the agent mistakes that actually happen in practice?
- **P5 Generator drift.** Same spec, two model versions: measure the behavior diff. Tests V02.
- **P6 Inter-rater.** Compare with the sol-6.2 notes once both runs are frozen.

## 14. Cross-links

- **Software-engineering note:** H02 is its S28. The war is its §1.14 holy-war pattern. Orphans are its P29 (unpinned behavior) and Hyrum vaccine. V13 is its P07 / Just Culture. Review theater is a sight-shift (its §5).
- **2127 retro note:** "recipe, not codebase" is V01. Relic models are the archived generators of W2.
- **Time-traveler note:** its rational remainder "who maintains it?" becomes "whoever holds the assertion ledger and the generator pin". Its regenerability wound (S08) is W2 here.
- **Human-needs note:** the holy war is control-sourced vs trust-sourced certainty (its S08), and reading-as-identity is its S18 (label vs practice).
- **Syntax note:** text as a lens over a canonical store is what makes "nobody reads artifacts" possible without anybody losing the *ability* to read them.
