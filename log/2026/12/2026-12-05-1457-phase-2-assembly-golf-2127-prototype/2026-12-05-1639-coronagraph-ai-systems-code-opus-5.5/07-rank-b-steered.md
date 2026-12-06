Source: [[log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5|coronagraph: AI systems code]]

# Rank B, steered: Assembly Golf 2127 over the r3s candidates

This is rater lane B (opus-5.5), scored without seeing lane A's work. It uses the same frame, skill, and calibration as the first pass ([`07-rank-b.md`](07-rank-b.md)). The scores are in `.rank-b-steered.json`, and every pairwise orientation is in `07-rank-b-steered.orient.txt`.

**What's in the field:**

- **Controls.** C1 is empty-cell: Δ-ISA Phylogeny (A25 in the first pass), and C2 is rorys-six: Lemma Bounty Board (A19). Their scores, bites, `ob`, and vetoes are copied byte for byte from `.rank-b.json`; a script checked that they match and nothing was re-scored. In the first pass C2 ≻ C1 was only *slight*, and that holds here.
- **Candidates.** [`06-decay-r3s.md`](06-decay-r3s.md) lists two, and they're keyed in reverse order: S01 is r3s-alien-eye: Interlinear Kernel (candidate 2), and S02 is r3s-narrowband: Delta Task Chain (candidate 1).
- **Stacks.** None of the seven stacks (O–U) has a stacked-candidate verdict. The decay log says all seven "stand on satellites or catalog stars, so none produces a stacked candidate", and each one's core is a par line restated. So no stack enters the field, and there are no stack slots to put last.
- **Steering.** The observers had seen the rubric. Each "Beats the leaders on:" line is treated as a claim, and only the specimen was scored.

## Envelope

There are no OB alternatives, so no nearest in-bounds mutation is owed. Gray-zone and frame notes:

| Alternative | Item | Scored on | Nearest in-bounds edit for the frame |
|---|---|---|---|
| S02 Delta Task Chain | The run path goes through the reverse-engineered ANE (accel) driver. The engine sits behind a DART IOMMU, as the specimen says. | B2 4, M1 1, J3 2 | none needed for bounds. Moving the ANE off the *required* path (fall back to NEON or Vulkan) would move B2. |
| S01 Interlinear Kernel | The `\ivb` tier targets Ivy Bridge. That points to a 2012 Mac mini, which is older than the 2015–2020 window and isn't a frame target. An older machine isn't an anachronism, and the M1 claim (`\t8103`) doesn't depend on it. | not scored | Retarget that tier to the Late 2014 mini (Haswell). |
| S01 Interlinear Kernel | The reference is r50k, a period tiktoken encoding, so a skeptic already has the checker. | J3, M3 | none needed |

## Firewall

**Discarded as comfort:**

- "A field linguist's interlinear text isn't a program format."
- "A 4 KB ANE program is a stunt."
- "A household writing intent in plain words is naive."
- "The register deltas are unreadable."

**No weirdness credit.** The interlinear costume earns strokes only for what it carries: an intent tier (R1), per-SKU tiers hanging from one law (M1), and a scoped evidence tier (J2). Delta-chain compression earns nothing on its own.

**Steering.** "The observers wrote to the rubric" isn't scored as such. Each Beats line was compared with its specimen, and only what the specimen shows counts.

**Routed:**

| Objection | Alternative | Routed to |
|---|---|---|
| who checks the generated tiers? | S01 | J1 |
| `as` can't read an interlinear file | S01 | B2 (one extraction step: 1) |
| padding and reshaping the layers changes the model | S02 | M3 |
| a reverse-engineered ANE sits on the run path | S02 | B2, M1 |
| the delta chain is modal | S02 | R2 |
| no history is shown | S01, S02 | R3 (scored `?` on both) |

## Ranking

| Rank | Id | Alternative | Pairwise wins | Strong-tier strokes | Total | Vetoes |
|---|---|---|---|---|---|---|
| 1 | S01 | r3s-alien-eye: Interlinear Kernel | 3 | 11 (R3 ?) | 15 (over 11 axes) | none |
| 2 | C2 | rorys-six: Lemma Bounty Board | 2 | 14 | 21 | none |
| 3 | C1 | empty-cell: Δ-ISA Phylogeny | 1 | 15 | 23 | none |
| 4 | S02 | r3s-narrowband: Delta Task Chain | 0 | 16 (R3 ?) | 24 (over 11 axes) | none |

**All pairs:**

| Pair | Winner | Rule | Strong tier | Lean tier |
|---|---|---|---|---|
| S01 vs S02 | S01 | strong tier | S01 by 5 | S01 by 4 |
| S01 vs C1 | S01 | dominant | S01 by 2 | S01 by 4 |
| S01 vs C2 | S01 | lean tier | S01 by 1 | S01 by 3 |
| S02 vs C1 | C1 | strong tier | C1 by 3 | even |
| S02 vs C2 | C2 | strong tier | C2 by 4 | C2 by 1 |
| C1 vs C2 | C2 | slight | C2 by 1 | C2 by 1 |

**Something beat both controls: S01 Interlinear Kernel.** It dominates C1 and beats C2 by the lean tier. S02 Delta Task Chain loses to both controls by the strong tier.

## S01 Interlinear Kernel against both controls

### Assembly Golf 2127: r3s-alien-eye: Interlinear Kernel (S01) vs empty-cell: Δ-ISA Phylogeny (C1)

Frame: ludicrously fast systems code for the M1 Air with local-model help · M1 MacBook Air 2020, 16 GB, Asahi · cutoff late 2026 · semantic parity · 2026-landing
Envelope: S01 in bounds · C1 in bounds
Firewall: see the Firewall section; nothing in this pair was scored outside its axis

| Axis | Conf | S01 | C1 | Closer | Bite |
|---|---|---|---|---|---|
| R1 Intent Primacy | lean | 1 | 3 | S01 by 2 | household writes \in; every tier below \law regenerates / a drafter model invents and revises the ISA; no human intent shown |
| R2 Faithful Lenses | lean | 1 | 1 | even | one interlinear store; as reads an extracted tier view / proved translators keep every generation's meaning |
| R3 Assertion Ledger | strong | ? | 2 | ? | unknown: no history, generator pin, or undo shown / each ISA generation carries its proved translator file |
| J1 Independent Judges | strong | 2 | 2 | even | glossing checker validates cells against law and r50k; no opposing counsel / Lean checks each translator; chain replayed on the M1 |
| J2 Fitted Evidence | lean | 1 | 2 | S01 by 1 | \ev names evidence kind and scope per cell / translators proved; JIT trusted base unstated |
| J3 Witnessability | strong | 1 | 1 | even | exhaustive checks against period r50k rerun on any machine / translator proofs recheck in Lean 4; replay is scripted |
| M1 Target Specificity | strong | 1 | 2 | S01 by 1 | one tier per SKU from one law; a55 tier adapts / portable Δ-ISA laws JIT to the M1; no profile shown |
| M2 Budgets and Conservation | strong | 3 | 3 | even | no time, RAM, or thermal budget appears / one µs/layer figure; no budgets |
| M3 Determinism and Authenticity | strong | 1 | 1 | even | cut-equal to r50k reference, exhaustively checked per tier / proved translations preserve each kernel's meaning |
| B1 Caged Capabilities | strong | 2 | 2 | even | generated cells enter only after the glossing checker passes them / kernels are eight-op bytecode, limited by the ISA |
| B2 Boring Edges | strong | 1 | 2 | S01 by 1 | one extraction step yields plain .s for as / edges unchanged; .d8 kernels need their own JIT |
| B3 Keys and Exit | lean | 1 | 2 | S01 by 1 | household holds \in; extracted .s needs nothing remote / exit means replaying a bespoke translator chain |
| **Total** (known on both) | | 15 | 21 | S01 by 6 | |

Vetoes: none
Tiers: strong S01 by 2 · lean S01 by 4 (R3 drops out: ? on S01)
Orientation: S01 ≻ C1 · dominant · crossings: none
Hinge axes: R1 (2), J2 (1), M1 (1); tied at 1: B2, B3
Won on: R1, J2, M1, B2, B3 · even: R2, J1, J3, M2, M3, B1
Remaining gaps (2+ strokes): J1 2, M2 3, B1 2 · R3 unknown
Mutations: S01 → an opposing-counsel lane from a second lineage attacks every tier with inputs outside its `\ev` domains, and the household ratifies `\law` after reading that report (J1 2 → 1) · C1 → the intent holder writes the GDN-update laws and ratifies each new Δ-ISA generation against them; drafter models only propose (J1 2 → 1, R1 3 → 1)
Unknowns: S01 R3 (see Unknowns) · C1 none
Unscored toss-ups touched: artifacts at rest vs generated on demand (every tier below `\law` regenerates)
Release decision: the user's call; not scored.

### Assembly Golf 2127: r3s-alien-eye: Interlinear Kernel (S01) vs rorys-six: Lemma Bounty Board (C2)

Frame: ludicrously fast systems code for the M1 Air with local-model help · M1 MacBook Air 2020, 16 GB, Asahi · cutoff late 2026 · semantic parity · 2026-landing
Envelope: S01 in bounds · C2 in bounds
Firewall: see the Firewall section; nothing in this pair was scored outside its axis

| Axis | Conf | S01 | C2 | Closer | Bite |
|---|---|---|---|---|---|
| R1 Intent Primacy | lean | 1 | 2 | S01 by 1 | household writes \in; every tier below \law regenerates / invariants are posted laws; the kernel is generated against them |
| R2 Faithful Lenses | lean | 1 | 2 | S01 by 1 | one interlinear store; as reads an extracted tier view / each assume links to its checked Lean proof |
| R3 Assertion Ledger | strong | ? | 2 | ? | unknown: no history, generator pin, or undo shown / bounty ledger records claimant, checker, merge per invariant |
| J1 Independent Judges | strong | 2 | 1 | C2 by 1 | glossing checker validates cells against law and r50k; no opposing counsel / any party proves; Lean kernel checks; rival teams included |
| J2 Fitted Evidence | lean | 1 | 2 | S01 by 1 | \ev names evidence kind and scope per cell / proofs for invariants, cycles measured; Lean-to-binary seam unstated |
| J3 Witnessability | strong | 1 | 1 | even | exhaustive checks against period r50k rerun on any machine / claimed lemmas recheck in period Lean 4 |
| M1 Target Specificity | strong | 1 | 3 | S01 by 2 | one tier per SKU from one law; a55 tier adapts / cycle prices from one target, unprofiled |
| M2 Budgets and Conservation | strong | 3 | 3 | even | no time, RAM, or thermal budget appears / cycles priced per check; no thermal or RAM budget |
| M3 Determinism and Authenticity | strong | 1 | 1 | even | cut-equal to r50k reference, exhaustively checked per tier / checks become assumes only after proofs |
| B1 Caged Capabilities | strong | 2 | 2 | even | generated cells enter only after the glossing checker passes them / outside parties contribute only kernel-checked proofs |
| B2 Boring Edges | strong | 1 | 1 | even | one extraction step yields plain .s for as / ordinary assembly out; Lean 4 alongside |
| B3 Keys and Exit | lean | 1 | 1 | even | household holds \in; extracted .s needs nothing remote / any party may claim; nothing remote |
| **Total** (known on both) | | 15 | 19 | S01 by 4 | |

Vetoes: none
Tiers: strong S01 by 1 · lean S01 by 3 (R3 drops out: ? on S01)
Orientation: S01 ≻ C2 · lean tier · crossings: J1
Hinge axes: M1 (2), R1 (1), R2 (1); tied at 1: J1, J2
Won on: R1, R2, J2, M1 · lost on: J1 · even: J3, M2, M3, B1, B2, B3
Remaining gaps (2+ strokes): J1 2, M2 3, B1 2 · R3 unknown
Mutations: S01 → an opposing-counsel lane from a second lineage attacks every tier with inputs outside its `\ev` domains, and the household ratifies `\law` after reading that report (J1 2 → 1) · C2 → publish `TRUSTED.md` naming the Lean-to-binary seam, and pair each claimed lemma with an on-M1 seam test (litmus runs for every dropped fence) (J2 2 → 1)
Unknowns: S01 R3 (see Unknowns) · C2 none
Unscored toss-ups touched: artifacts at rest vs generated on demand (every tier below `\law` regenerates)
Release decision: the user's call; not scored.

**S01 overall:**

- **Hinges.** Against C1 it's R1 (2), with J2, M1, B2, and B3 at 1. Against C2 it's M1 (2), with R1, R2, J1, and J2 at 1.
- **Remaining gaps.** M2 is the largest at 3: no time, RAM, or thermal budget appears anywhere in the specimen, even though the intent is "ludicrously high-performance". J1 and B1 are at 2, and R3 is unknown.
- **Mutation.** One in-bounds move covers the one axis it loses to C2: an opposing-counsel lane from a second lineage attacks every tier outside its `\ev` domains, and the household ratifies `\law` after reading the report (J1 2 → 1). With that, S01 would dominate C2 on every known axis.

## "Beats the leaders on" claims

**S01 Interlinear Kernel:**

- **R1, held.** The household writes `\in` and every tier below `\law` regenerates (1, against C1 3 and C2 2). No ratifier or generator pin is shown, so it isn't 0.
- **J2, held.** `\ev` names an evidence kind and scope for each cell, such as `exh 2^24 trigrams` and `corpus 30 d` (1, against 2 and 2). No timing claim is made, so none is left uncovered.
- **M1, held in part.** There's one tier per SKU from one law (1, against 2 and 3), but the specimen shows tier names, not the claimed "profiled" target profiles.

**S02 Delta Task Chain:**

- **B1, held.** Writes stay inside a 61-register whitelist on a DART-caged engine (1, against 2 and 2).
- **J2, didn't hold.** It ties both leaders at 2. The whitelist and checker are a stated trusted base for *safety*, but output accuracy after the layers are reshaped has no evidence.
- **R2, didn't hold.** It ties C2 at 2 and loses to C1's 1. Deltas and weights do share a file, but each delta means something only after the chain before it, which is modal. C1's proved translators keep meaning more faithfully.

## Unknowns

- **R3 is `?` on S01 and S02.** Neither specimen shows history, a generator pin, or undo. A versioned `\in` and `\law` with a pinned generator and seed would settle it for S01.
- **How sensitive S01's win is to R3.** This was re-run with `orient.py`'s compare:
  - R3 = 2: S01 still dominates C1 and still beats C2 by the lean tier.
  - R3 = 3 or 4: S01 beats both by the lean tier.
  - R3 = 5 (a bare dump from an unknown generator): C2 takes their pair by the strong tier, so S01 would beat only C1.

  S02 loses to both controls at every R3 value.
- **S01 doesn't state how fast it is.** No µs per token, bytes per cycle, or warm-up figure appears. A per-tier `\cost` row measured after a fanless warm-up would move M2, and R2 with it (checked costs on demand).
- **S02 has no output check.** Comparing greedy tokens or logits between the reshaped, padded model and the unpadded reference would settle M3 and J2.
- **Shared lineage.** This rater and every r3s observer are the same model lineage, and the observers were steered by the rubric this rater applies. That's the same-weights caveat from the first pass, made stronger.

Release decision: the user's call; not scored.
