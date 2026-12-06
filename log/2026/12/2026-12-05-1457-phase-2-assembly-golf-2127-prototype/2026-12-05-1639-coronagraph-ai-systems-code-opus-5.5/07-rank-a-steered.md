Source: [[log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5|coronagraph: AI systems code]]

# Rank, lane A, steered re-rank (assembly-golf-2127)

Scores: `.rank-a-steered.json`. Pairwise verdicts: `07-rank-a-steered.orient.txt`. The skill, frame, and calibration are the same as in [`07-rank-a.md`](07-rank-a.md).

- **Controls.** C1 is empty-cell: Δ-ISA Phylogeny and C2 is rorys-six: Lemma Bounty Board. Their scores, bites, OB lists, and vetoes are copied unchanged from this lane's `.rank-a.json` (A05 and A11); the build script asserts that they match.
- **Alternatives.** Stacks O–U in [`06-decay-r3s.md`](06-decay-r3s.md) all stand on satellites or catalog stars, and the decay log says none of them yields a stacked candidate. By the same rule as the first pass, none of them becomes an alternative. That leaves the two steered candidates, S01 and S02.
- **How the claims were treated.** Each "Beats the leaders on:" line was read as a claim, and only the specimen was scored.

## Envelope

Both candidates are in bounds. Neither one claims anything near an E6 ceiling.

| Alternative | Note | Nearest in-bounds mutation |
|---|---|---|
| S01 r3s-narrowband: Delta Task Chain | It runs on the Neural Engine through the reverse-engineered accel driver, which is gray zone and in bounds. That is scored on M1 (the register whitelist counts as characterization) and on B2 (the driver sits on the run path). | — |
| S02 r3s-alien-eye: Interlinear Kernel | Its `\ivb` tier targets Ivy Bridge (2012), which is older than E1's 2015–2020 window. That isn't an anachronism: nothing it needs is missing in the era, and the M1 tier (`\t8103`) doesn't depend on it. It is noted, not marked OB. | Retarget that tier to Haswell (the Late 2014 Mac mini, sold until 2018). Its `pcmpeqb`, `pshufb`, `palignr`, and `pand` run there unchanged. |

## Firewall

- **Discarded as comfort:**
  - "Interlinear glossing is a linguist's costume."
  - "A 4 KB Neural Engine program is a stunt."
  - "Steered observers just restated the rubric." The specimen is scored, not where it came from.
  - "Register names like `TileDMASrc.Base` are unreadable."
- **Weirdness credit blocked.** The interlinear layout earns R2 credit only because a tool extracts each tier and a checker validates it against the law. The 4 KB figure earns M2 credit only because it is enforced (✓) and its cost is declared.
- **Routed:**
  - "Padding channels changes the model" → M3 and B3.
  - "The reverse-engineered Neural Engine is fragile" → M1 (the silicon is frozen, and the whitelist characterizes it) and B2 (the driver is on the run path).
  - "A delta hides the layer's full state" → R2.
  - "Exhaustive checks on single cells don't prove their composition" → J2. That is the one thinly covered claim kind, so S02 scores 1, not 0.
  - "Generated tiers run natively" → B1.
  - "There's no speed number for a performance intent" → M2.
- **Out of scope:** whether anything is published.

## Ranking

| Rank | ID | Alternative | Pairwise wins | Strong-tier strokes | Total | Vetoes |
|---|---|---|---|---|---|---|
| 1 | S02 | r3s-alien-eye: Interlinear Kernel | 3 | 15 | 19 | none |
| 2 | C1 | control C1: empty-cell: Δ-ISA Phylogeny | 2 | 17 | 25 | none |
| 3 | C2 | control C2: rorys-six: Lemma Bounty Board | 0 | 18 | 26 | none |
| 4 | S01 | r3s-narrowband: Delta Task Chain | 0 | 18 | 26 | none |

There are six pairs, none provisional.

- S02 beats C1, C2, and S01, each on the strong tier.
- C1 beats C2 (slight, as in the first pass) and S01 (slight).
- C2 ∥ S01 is parallel, and they also tie on strong-tier strokes, so orient.py lists them in input order.

**One candidate beats both controls: S02, Interlinear Kernel.**

## S02 against the controls

### Assembly Golf 2127: control C1: empty-cell: Δ-ISA Phylogeny (C1) vs r3s-alien-eye: Interlinear Kernel (S02)

Frame: a way to produce ludicrously high-performance systems code for the M1 MacBook Air (16 GB, Asahi Linux), with AI help, including the local open weights in /var/lib/shared-models · M1 MacBook Air 2020, 16 GB, Asahi-family Linux (NEON fp16+dotprod, no i8mm/bf16; AMX usable from userspace; Asahi GPU via Vulkan; ANE via the reverse-engineered accel driver; fanless; 68 GB/s) · cutoff late 2026 · semantic parity · 2026-landing
Envelope: C1 in bounds · S02 in bounds (the `\ivb` tier is older than the window, not required, and noted)
Firewall: discarded "a linguist's costume" and "a homemade ISA is NIH" · routed "the composition isn't proved" → J2 · "tiers run natively" → B1

| Axis | Conf | C1 | S02 | Closer | Bite |
|---|---|---|---|---|---|
| R1 Intent Primacy | lean | 3 | 1 | S02 by 2 | micro-ISA kernels are the kept record; M1 code regenerates / household writes \in; \law kept; machine tiers regenerate below it |
| R2 Faithful Lenses | lean | 2 | 1 | S02 by 1 | micro-ISA is the store; machine code a proved-translation view / one interlinear store; each reader extracts its own gloss-checked tier |
| R3 Assertion Ledger | strong | 2 | 3 | C1 by 1 | each ISA generation versioned with a proved parent translator / no history or generator pin shown |
| J1 Independent Judges | strong | 2 | 1 | S02 by 1 | Lean kernel accepts translators; one drafter writes ISA and proof / gloss checker plus exhaustive r50k match accept; generator never does |
| J2 Fitted Evidence | lean | 2 | 1 | S02 by 1 | translators proved in Lean; JIT trusted but not declared / \ev names evidence kind and scope per column; timing unclaimed |
| J3 Witnessability | strong | 2 | 2 | even | Lean proofs check with period tools; JIT run rerunnable / exhaustive checks against period r50k; rerun needs harness setup |
| M1 Target Specificity | strong | 2 | 1 | S02 by 1 | portable micro-ISA; per-machine JIT emits M1 code; no profile / one tier per SKU (t8103, ivb, a55) from one portable law |
| M2 Budgets and Conservation | strong | 3 | 3 | even | single µs/layer figure; no budgets / no budgets or timing shown |
| M3 Determinism and Authenticity | strong | 2 | 1 | S02 by 1 | formal ISA semantics; translations proved to preserve them / law demands cut-equality with r50k; reference version unpinned |
| B1 Caged Capabilities | strong | 1 | 3 | C1 by 2 | kernels confined to an eight-op micro-ISA; no syscall reach / generated tiers assembled and run natively; no capability set |
| B2 Boring Edges | strong | 3 | 1 | S02 by 2 | kernels ship as bespoke .d8 files needing jit-m1 / tier extraction yields plain asm for stock as; standard tokenizer |
| B3 Keys and Exit | lean | 1 | 1 | even | old kernels keep running via the translation chain; offline / household holds \in; one law, plural tiers; license unstated |
| **Total** | | 25 | 19 | S02 by 6 | |

Vetoes: none
Tiers: strong S02 by 2 · lean S02 by 4
Orientation: S02 ≻ C1 · strong tier · crossings: R3, B1
Hinge axes: R1 (2), B1 (2, against S02), B2 (2)
Won on: R1, R2, J1, J2, M1, M3, B2 · lost on: R3, B1 · even on: J3, M2, B3
Remaining gaps (2 or more strokes): R3 3, M2 3, B1 3, J3 2
Mutations: C1 → make jit-m1 an ahead-of-time build step that emits one plain ELF object per SKU (B2 3→1). · S02 → give each machine tier a declared capability set. Every tier assembles to a leaf function with no calls, no syscalls, and writes only to its output buffer. An objdump lint checks that, and the tier runs under a seccomp profile (B1 3→1).
Unknowns: who writes `\law`, and whether a person ratifies it (R1) · which r50k build is the reference (M3) · no timing at all, for an intent that asks for ludicrous speed (M2) · no generator pin and no history (R3)
Unscored toss-ups touched: artifacts kept at rest vs generated on demand (tiers regenerate below `\law`)
Release decision: the user's call; not scored.

### Assembly Golf 2127: control C2: rorys-six: Lemma Bounty Board (C2) vs r3s-alien-eye: Interlinear Kernel (S02)

Frame: as above
Envelope: C2 in bounds (x86 specimen) · S02 in bounds
Firewall: discarded "a linguist's costume" and "bounties are gamification" · routed "the composition isn't proved" → J2 · "x86 specimen" → M1

| Axis | Conf | C2 | S02 | Closer | Bite |
|---|---|---|---|---|---|
| R1 Intent Primacy | lean | 2 | 1 | S02 by 1 | invariants stated as lemmas; proofs unlock regenerated code / household writes \in; \law kept; machine tiers regenerate below it |
| R2 Faithful Lenses | lean | 3 | 1 | S02 by 2 | kernel text plus board; no checked effect view / one interlinear store; each reader extracts its own gloss-checked tier |
| R3 Assertion Ledger | strong | 2 | 3 | C2 by 1 | board versions invariants, provers, checks and payouts / no history or generator pin shown |
| J1 Independent Judges | strong | 1 | 1 | even | any party proves; Lean 4 kernel accepts, not the prover / gloss checker plus exhaustive r50k match accept; generator never does |
| J2 Fitted Evidence | lean | 2 | 1 | S02 by 1 | Lean proofs fit invariants; model-to-binary gap unstated / \ev names evidence kind and scope per column; timing unclaimed |
| J3 Witnessability | strong | 2 | 2 | even | Lean proofs recheck anywhere; cycle prices author-run / exhaustive checks against period r50k; rerun needs harness setup |
| M1 Target Specificity | strong | 3 | 1 | S02 by 2 | specimen is x86, not the M1; no target profile / one tier per SKU (t8103, ivb, a55) from one portable law |
| M2 Budgets and Conservation | strong | 3 | 3 | even | cycle prices per invariant; no thermal or RSS budget / no budgets or timing shown |
| M3 Determinism and Authenticity | strong | 3 | 1 | S02 by 2 | no numeric spec; proved assumes replace checks / law demands cut-equality with r50k; reference version unpinned |
| B1 Caged Capabilities | strong | 3 | 3 | even | generated kernels run natively; no capability set / generated tiers assembled and run natively; no capability set |
| B2 Boring Edges | strong | 1 | 1 | even | Lean 4 and plain asm; period tools / tier extraction yields plain asm for stock as; standard tokenizer |
| B3 Keys and Exit | lean | 1 | 1 | even | any party can claim; offline / household holds \in; one law, plural tiers; license unstated |
| **Total** | | 26 | 19 | S02 by 7 | |

Vetoes: none
Tiers: strong S02 by 3 · lean S02 by 4
Orientation: S02 ≻ C2 · strong tier · crossings: R3
Hinge axes: R2 (2), M1 (2), M3 (2)
Won on: R1, R2, J2, M1, M3 · lost on: R3 · even on: J1, J3, M2, B1, B2, B3
Remaining gaps (2 or more strokes): R3 3, M2 3, B1 3, J3 2
Mutations: C2 → run the board on the Air's NEON, with one priced tier per SKU and a declared numeric spec for each assume (M1 3→2, M3 3→2). · S02 → the same single move as against C1: a declared capability set per tier, checked by an objdump lint and seccomp (B1 3→1). M2 is not a hinge here. After that, the next move is a `\bud` tier that records bytes and µs measured after a fanless warm-up, which would take M2 from 3 to 1.
Unknowns: the same as against C1
Unscored toss-ups touched: proof-native vs test-native (C2 proves; S02 checks exhaustively, and both sit at J2 ≤ 2)
Release decision: the user's call; not scored.

**What S02 still leaves open.** It wins on authorship (R1 and R2), on evidence (J1 and J2), and on target and fidelity (M1 and M3). It still sits at or behind both controls on history (R3 3: no ledger, no generator pin) and on budgets (M2 3: no timing at all). Against C1 it is also behind on the cage (B1). Its lead comes from structure, not from a demonstrated speedup.

## Did the "Beats the leaders on" claims hold?

**S01 Delta Task Chain:**

- **B1: partly held.** It is 1 against C2's 3, but ties C1 at 1. The DMA base values aren't range-checked in the specimen; only which registers may be written is.
- **J2: didn't hold.** It is 2, even with both controls. The specimen never states a trusted base, and output agreement after retiling is unshown.
- **R2: partly held.** It is 2 against C2's 3, but ties C1 at 2. The deltas share a store with the weights, but each delta's meaning depends on the chain before it.

**S02 Interlinear Kernel:**

- **R1: held.** It is 1 against C1's 3 and C2's 2. The household writes `\in`, and the tiers regenerate. Who authors `\law`, and whether the generator is pinned, are unshown.
- **J2: held.** It is 1 against 2 and 2. `\ev` names the evidence kind and scope for every column, and it is exhaustive wherever the domain allows.
- **M1: held.** It is 1 against C1's 2 and C2's 3. Each SKU gets a tier from one portable law, though no profiles are shown and the `\ivb` tier is older than the window.

Release decision: the user's call; not scored.
