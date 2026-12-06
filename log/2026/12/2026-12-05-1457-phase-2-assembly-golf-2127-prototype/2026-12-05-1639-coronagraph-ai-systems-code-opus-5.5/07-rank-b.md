Source: [[log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5|coronagraph: AI systems code]]

# Rank B: Assembly Golf 2127 over the coronagraph candidates

This is rater lane B (opus-5.5), scored without seeing lane A's work. The scores are in `.rank-b.json`, and every pairwise orientation from `orient.py` is in `07-rank-b.orient.txt`. There are 26 alternatives plus the control, and all 351 pairs were compared.

## Frame and envelope

**Frame (fixed):** a way to produce ludicrously high-performance systems code for the M1 MacBook Air (16 GB, Asahi Linux), with help from models including the local open weights in `/var/lib/shared-models` · M1 MacBook Air 2020, 16 GB, Asahi-family Linux (NEON fp16+dotprod, no i8mm/bf16; AMX from userspace; GPU via Vulkan; ANE via the reverse-engineered accel driver; fanless; 68 GB/s) · cutoff late 2026 · semantic parity · 2026-landing. The alternatives are approaches, scored on what each one makes true or allows when its specimen runs on the M1.

**Order.** Keys run in reverse: round 2's last candidate is A01, and round 1's first is A26. A stack takes the slot of its first member on that reverse walk. The control is C0.

**Reading decisions:**

- **Stacked candidates.** There are four: 1-A, 1-B, and 1-K from round 1, and 2-L from round 2. Each is scored on its strongest member's specimen:
  - **1-A** on Hollow Kernel Derby. It's the only member whose specimen runs on the M1, with timings and a written law (the fill-tax cap). Figured-Bass shows no measurement.
  - **1-B** on Starter Share. It's the only member with a correctness gate (checkasm). Session-Grown lets untested variants decode live tokens, and Sourdough's only record is model weights.
  - **1-K** on Explain-or-Delete. A one-line reason per instruction beats a maker's mark per instruction on R1, R3, and J1. The license is a satellite member.
  - **2-L** on Rumor of a Faster Neighbor. Testimony-Only Author is a halo member.
- **Round-2 echoes.** Same-Ears Succession (stack B echo) and Hours-on-the-Line Assembly (stack K echo) are scored as separate alternatives, because their round-2 stack rows say "Attractor", not "stacked candidate". What-Count also stands alone, because stack M is a stack on satellites.
- **Off-M1 specimens.** Several specimens run somewhere else:
  - x86 AVX2: Explain-or-Delete, Lemma Bounty Board, Grammar Fitted, Glance Reward, Eval Bar
  - Cortex-A53: Rumor
  - five chip families: Phrasebook
  - phones at a recycling depot: Last Rites

  As the frame directs, each one is scored as its approach carried to the M1. Where running on the M1 needs facts the specimen doesn't show, the M1 axis says "target facts assumed".

**Envelope.** All 27 alternatives are in bounds. None is OB, so no nearest in-bounds mutation is owed. Gray-zone items are in bounds and scored on their axes; each row below gives the nearest in-bounds edit for the Asahi frame.

| Alternative | Gray-zone item | Scored on | Nearest in-bounds edit |
|---|---|---|---|
| A24 Fog-Bounded Approximation, A26 Fog Breeding | The fog gate runs through the reverse-engineered ANE driver. The specimen's `metal` engine runs only on macOS, not under Asahi. | B2 3, J3 2 | Measure the fog on NEON, AMX, and Vulkan, and keep the ANE as an optional, labeled engine. |
| A23 Wanted Poster Profile | Instruments CPU Counters run only on macOS. | B2 2 | Draw and match the poster with `perf` and the Asahi Apple PMU driver. |
| A02 Last Rites Bench | Depot units boot through bootrom or EDL-style paths. A locked M1 won't boot a custom image unless its owner set permissive security in 1TR. | B2 3, M1 2 | Time only unlocked units, or donor boards whose owners authorized the boot. |
| A22 Tag-Bit Superblocks | "branch-misses 0.00% … free" holds only where tag runs fit the predictor's history, which is the decay log's own condition. As written it isn't above an E6 ceiling, but arbitrary per-superblock mixing across a 2B model would be. | J2 3 | Scale the claim down to run-structured tags. |
| E4, all alternatives | Every named generator is a released open-weight model: qwen2.5-coder-7b, deepseek-r1-distill-14b, granite-8b, and Qwen3.5 0.8B–9B. "qwen-coder-0.8b" maps to Qwen3.5-0.8B. | — | none needed |

## Firewall

**Discarded as comfort:**

- Folk and game costumes look unserious: siteswap, bees, starter jars, bulls and cows, rumors, mason's marks, and figured bass.
- "A house assembly dialect nobody else reads" (Grammar Fitted). The dialect sits in the middle.
- "A loop nobody designed" (Found Decoder). The loop sits in the middle.
- "Lean is academic" (Proof Golf, Lemma Bounty, Δ-ISA).
- "There's no `tests/` folder" (all of them).
- "It's only one laptop."

**No weirdness credit.** A costume earned nothing unless an axis already scores the mechanism underneath it. Two examples: Rumor's numbers-only exchange is scored on B1 and J3, and Juggling's siteswap counts on R2 as a schedule view the loop is emitted from.

**Routed:**

| Objection | Alternatives | Routed to |
|---|---|---|
| reward hacking | control, Glance Reward, Wanted Poster | J1 (who grades), J2 |
| dropping checks or fences for speed | Lemma Bounty, Explain-or-Delete | J2 (Lean-to-binary seam; tests can't license deleting a fence), M3 |
| judged by people, not a reference | What-Count, Same-Ears, Hours-on-the-Line | M3 (no reference path), J3 (can't be replayed) |
| refuses to specialize for the M1 | Phrasebook | M1 |
| deleting the champion unread | Bulls and Cows | R3 |
| its own format, custom tensor types, or tag bits | Found Decoder, Format Descriptors, Tag-Bit | B2, plus R2 for Tag-Bit's silent change of meaning |
| a recycler's conveyor can't boot these | Last Rites | E2 gray zone, B2 |
| daily or overnight breeding on a fanless Air | Starter Share, Hollow Derby, Fog Breeding | M2 |
| it listens to calls | What-Count | B1 (the capability is shown on screen), B3 (the far party holds no off switch) |

## Ranking

| Rank | Id | Alternative | Pairwise wins | Strong-tier strokes | Total | Vetoes |
|---|---|---|---|---|---|---|
| 1 | A19 | rorys-six: Lemma Bounty Board | 26 | 14 | 21 | none |
| 2 | A25 | empty-cell: Δ-ISA Phylogeny | 25 | 15 | 23 | none |
| 3 | A09 | rorys-six: Proof Golf | 24 | 17 | 24 | none |
| 4 | A13 | empty-cell: Honest Forecast Breeding | 22 | 17 | 25 | none |
| 5 | A26 | empty-cell: Fog Breeding | 22 | 18 | 25 | none |
| 6 | A07 | zoom: Cross-Family Phrasebook | 21 | 19 | 26 | none |
| 7 | A08 | role-reversal: Found Decoder | 16 | 18 | 27 | none |
| 8 | A20 | distant-organ: Foulbrood Order | 16 | 18 | 27 | none |
| 9 | A05 | stack 2-L: only the number travels (scored on Rumor of a Faster Neighbor) | 16 | 19 | 27 | none |
| 10 | A24 | empty-cell: Fog-Bounded Approximation | 16 | 19 | 27 | none |
| 11 | A23 | empty-cell: Wanted Poster Profile | 16 | 20 | 27 | none |
| 12 | A16 | stack 1-A: memory skeleton first, arithmetic poured after (scored on Hollow Kernel Derby) | 15 | 20 | 28 | none |
| 13 | A17 | wrong-medium: Juggling the Loads | 14 | 15 (?) | 23 (over 10 axes; ? on R3, M3) | none |
| 14 | A14 | stack 1-K: per-instruction ownership decides what survives (scored on Explain-or-Delete) | 13 | 20 | 29 | none |
| 15 | A15 | stack 1-B: living per-machine kernel culture (scored on Starter Share) | 12 | 20 | 31 | none |
| 16 | A21 | fish-water-flip: Format Descriptors, Not Kernels | 11 | 22 | 30 | none |
| 17 | A18 | empty-cell: Stopwatch Autocomplete | 10 | 22 | 32 | none |
| 18 | A02 | zoom: Last Rites Bench | 6 | 21 | 33 | none |
| 19 | A12 | rorys-six: Eval Bar | 5 | 19 (?) | 30 (over 11 axes; ? on M3) | none |
| 20 | A01 | role-reversal: Bulls and Cows Against the Champion | 4 | 22 | 33 | none |
| 21 | A22 | fish-water-flip: Tag-Bit Superblocks (the branch predictor is the specializer) | 4 | 22 | 33 | none |
| 22 | A10 | rorys-six: Grammar Fitted to the Drafter | 4 | 23 | 33 | none |
| 23 | A11 | rorys-six: Glance Reward | 4 | 23 | 33 | none |
| 24 | A06 | wide-field: Same-Ears Succession | 1 | 24 | 37 | none |
| 25 | A04 | wide-field: Hours-on-the-Line Assembly | 1 | 25 | 37 | none |
| 26 | C0 | control: Agentic kernel benchmark loop | 1 | 25 | 37 | none |
| 27 | A03 | wide-field: What-Count | 0 | 25 | 39 | none |

**How firm the top is:**

- **Ranks 1 and 2.** A19 ≻ A25 is only *slight* (strong tier +1, lean tier +1), which is within rater noise.
- **Ranks 1 and 2 against 3–5.** A19 and A25 each beat A09, A13, and A26 by the strong tier.
- **Ranks 3–5.** A09 ≻ A13 and A09 ≻ A26 are slight. A13 ∥ A26 is parallel; A13 ranks above it on strong-tier strokes (17 vs 18).

**Other notes:**

- **A17 has two `?`** (R3 and M3), so its strong-tier figure of 15 covers fewer axes and can't be compared with the others.
- **Crossed pairs**, where the strong and lean tiers disagree by 2 or more, are A02/A10, A02/A11, A08/A23, A15/A21, and A20/A23. None involves the top five.
- **No veto fired, and no pair is provisional.**

## Top five against the control

### Assembly Golf 2127: rorys-six: Lemma Bounty Board (A19) vs control: Agentic kernel benchmark loop (C0)

Frame: ludicrously fast systems code for the M1 Air with local-model help · M1 MacBook Air 2020, 16 GB, Asahi · cutoff late 2026 · semantic parity · 2026-landing
Envelope: A19 in bounds · C0 in bounds
Firewall: see the Firewall section; nothing in this pair was scored outside its axis

| Axis | Conf | A19 | C0 | Closer | Bite |
|---|---|---|---|---|---|
| R1 Intent Primacy | lean | 2 | 3 | A19 by 1 | invariants are posted laws; the kernel is generated against them / task prompt and reference sit beside the kept kernel text |
| R2 Faithful Lenses | lean | 2 | 3 | A19 by 1 | each assume links to its checked Lean proof / kernel source text is the one blessed form |
| R3 Assertion Ledger | strong | 2 | 4 | A19 by 2 | bounty ledger records claimant, checker, merge per invariant / kernels committed; generator model and prompts float |
| J1 Independent Judges | strong | 1 | 4 | A19 by 3 | any party proves; Lean kernel checks; rival teams included / same agent writes kernel and harness; Sakana's loop reward-hacked |
| J2 Fitted Evidence | lean | 2 | 4 | A19 by 2 | proofs for invariants, cycles measured; Lean-to-binary seam unstated / allclose pass plus speedup number presented as the claim |
| J3 Witnessability | strong | 1 | 3 | A19 by 2 | claimed lemmas recheck in period Lean 4 / author-run timings; harness scripts publishable |
| M1 Target Specificity | strong | 3 | 3 | even | cycle prices from one target, unprofiled / times on the M1 but writes no target profile |
| M2 Budgets and Conservation | strong | 3 | 3 | even | cycles priced per check; no thermal or RAM budget / single peak speedup headline; no fanless soak |
| M3 Determinism and Authenticity | strong | 1 | 3 | A19 by 2 | checks become assumes only after proofs / allclose tolerance against a reference; no numeric spec |
| B1 Caged Capabilities | strong | 2 | 4 | A19 by 2 | outside parties contribute only kernel-checked proofs / agent with a shell builds and runs its own code |
| B2 Boring Edges | strong | 1 | 1 | even | ordinary assembly out; Lean 4 alongside / ordinary source and ELF out; agent harness is the adapter |
| B3 Keys and Exit | lean | 1 | 2 | A19 by 1 | any party may claim; nothing remote / kernel runs offline; regeneration usually leans on a hosted agent |
| **Total** | | 21 | 37 | A19 by 16 | |

Vetoes: none
Tiers: strong A19 by 11 · lean A19 by 5
Orientation: A19 ≻ C0 · dominant · crossings: none
Hinge axes: J1 (3), R3 (2), J2 (2); tied at 2: J3, M3, B1
Won on: R1, R2, R3, J1, J2, J3, M3, B1, B3 · even: M1, M2, B2
Remaining gaps (2+ strokes): R1 2, R2 2, R3 2, J2 2, M1 3, M2 3, B1 2
Mutations: A19 → publish `TRUSTED.md` naming the Lean-to-binary seam, and pair each claimed lemma with an on-M1 seam test (litmus runs for every dropped fence) (J2 2 → 1) · C0 → a different-lineage local model owns the reference and harness, which the implementer can't edit (J1 4 → 2)
Unknowns: none on either side
Unscored toss-ups touched: see Unknowns section
Release decision: the user's call; not scored.

### Assembly Golf 2127: empty-cell: Δ-ISA Phylogeny (A25) vs control: Agentic kernel benchmark loop (C0)

Frame: ludicrously fast systems code for the M1 Air with local-model help · M1 MacBook Air 2020, 16 GB, Asahi · cutoff late 2026 · semantic parity · 2026-landing
Envelope: A25 in bounds · C0 in bounds
Firewall: see the Firewall section; nothing in this pair was scored outside its axis

| Axis | Conf | A25 | C0 | Closer | Bite |
|---|---|---|---|---|---|
| R1 Intent Primacy | lean | 3 | 3 | even | a drafter model invents and revises the ISA; no human intent shown / task prompt and reference sit beside the kept kernel text |
| R2 Faithful Lenses | lean | 1 | 3 | A25 by 2 | proved translators keep every generation's meaning / kernel source text is the one blessed form |
| R3 Assertion Ledger | strong | 2 | 4 | A25 by 2 | each ISA generation carries its proved translator file / kernels committed; generator model and prompts float |
| J1 Independent Judges | strong | 2 | 4 | A25 by 2 | Lean checks each translator; chain replayed on the M1 / same agent writes kernel and harness; Sakana's loop reward-hacked |
| J2 Fitted Evidence | lean | 2 | 4 | A25 by 2 | translators proved; JIT trusted base unstated / allclose pass plus speedup number presented as the claim |
| J3 Witnessability | strong | 1 | 3 | A25 by 2 | translator proofs recheck in Lean 4; replay is scripted / author-run timings; harness scripts publishable |
| M1 Target Specificity | strong | 2 | 3 | A25 by 1 | portable Δ-ISA laws JIT to the M1; no profile shown / times on the M1 but writes no target profile |
| M2 Budgets and Conservation | strong | 3 | 3 | even | one µs/layer figure; no budgets / single peak speedup headline; no fanless soak |
| M3 Determinism and Authenticity | strong | 1 | 3 | A25 by 2 | proved translations preserve each kernel's meaning / allclose tolerance against a reference; no numeric spec |
| B1 Caged Capabilities | strong | 2 | 4 | A25 by 2 | kernels are eight-op bytecode, limited by the ISA / agent with a shell builds and runs its own code |
| B2 Boring Edges | strong | 2 | 1 | C0 by 1 | edges unchanged; .d8 kernels need their own JIT / ordinary source and ELF out; agent harness is the adapter |
| B3 Keys and Exit | lean | 2 | 2 | even | exit means replaying a bespoke translator chain / kernel runs offline; regeneration usually leans on a hosted agent |
| **Total** | | 23 | 37 | A25 by 14 | |

Vetoes: none
Tiers: strong A25 by 10 · lean A25 by 4
Orientation: A25 ≻ C0 · strong tier · crossings: B2
Hinge axes: R2 (2), R3 (2), J1 (2); tied at 2: J2, J3, M3, B1
Won on: R2, R3, J1, J2, J3, M1, M3, B1 · lost on: B2 · even: R1, M2, B3
Remaining gaps (2+ strokes): R1 3, R3 2, J1 2, J2 2, M1 2, M2 3, B1 2, B2 2, B3 2
Mutations: A25 → the intent holder writes the GDN-update laws and ratifies each new Δ-ISA generation against them; drafter models only propose (J1 2 → 1, R1 3 → 1) · C0 → a different-lineage local model owns the reference and harness, which the implementer can't edit (J1 4 → 2)
Unknowns: none on either side
Unscored toss-ups touched: see Unknowns section
Release decision: the user's call; not scored.

### Assembly Golf 2127: rorys-six: Proof Golf (A09) vs control: Agentic kernel benchmark loop (C0)

Frame: ludicrously fast systems code for the M1 Air with local-model help · M1 MacBook Air 2020, 16 GB, Asahi · cutoff late 2026 · semantic parity · 2026-landing
Envelope: A09 in bounds · C0 in bounds
Firewall: see the Firewall section; nothing in this pair was scored outside its axis

| Axis | Conf | A09 | C0 | Closer | Bite |
|---|---|---|---|---|---|
| R1 Intent Primacy | lean | 1 | 3 | A09 by 2 | spec and posted exchange rate are authored; kernels regenerate / task prompt and reference sit beside the kept kernel text |
| R2 Faithful Lenses | lean | 3 | 3 | even | kernel text plus proof; proof length is only a cost / kernel source text is the one blessed form |
| R3 Assertion Ledger | strong | 3 | 4 | A09 by 1 | score table per candidate; generator pin unshown / kernels committed; generator model and prompts float |
| J1 Independent Judges | strong | 2 | 4 | A09 by 2 | a machine proof checker gates acceptance, not the generator / same agent writes kernel and harness; Sakana's loop reward-hacked |
| J2 Fitted Evidence | lean | 2 | 4 | A09 by 2 | proofs for correctness, cycles for speed; trusted base unstated / allclose pass plus speedup number presented as the claim |
| J3 Witnessability | strong | 1 | 3 | A09 by 2 | proofs recheck in period Lean 4; cycles re-timeable / author-run timings; harness scripts publishable |
| M1 Target Specificity | strong | 3 | 3 | even | proof gate is target-agnostic; cycle target unprofiled / times on the M1 but writes no target profile |
| M2 Budgets and Conservation | strong | 3 | 3 | even | cycles traded against proof lines; no thermals / single peak speedup headline; no fanless soak |
| M3 Determinism and Authenticity | strong | 1 | 3 | A09 by 2 | winner is proved correct against a spec / allclose tolerance against a reference; no numeric spec |
| B1 Caged Capabilities | strong | 3 | 4 | A09 by 1 | candidates execute for timing before any proof / agent with a shell builds and runs its own code |
| B2 Boring Edges | strong | 1 | 1 | even | standard assembly out; Lean alongside / ordinary source and ELF out; agent harness is the adapter |
| B3 Keys and Exit | lean | 1 | 2 | A09 by 1 | nothing needs a network or account / kernel runs offline; regeneration usually leans on a hosted agent |
| **Total** | | 24 | 37 | A09 by 13 | |

Vetoes: none
Tiers: strong A09 by 8 · lean A09 by 5
Orientation: A09 ≻ C0 · dominant · crossings: none
Hinge axes: R1 (2), J1 (2), J2 (2); tied at 2: J3, M3
Won on: R1, R3, J1, J2, J3, M3, B1, B3 · even: R2, M1, M2, B2
Remaining gaps (2+ strokes): R2 3, R3 3, J1 2, J2 2, M1 3, M2 3, B1 3
Mutations: A09 → freeze one correctness law per kernel, publish its trusted base, and search it for degenerate witnesses, so a short proof can't come from a weak law (J2 2 → 1) · C0 → a different-lineage local model owns the reference and harness, which the implementer can't edit (J1 4 → 2)
Unknowns: none on either side
Unscored toss-ups touched: see Unknowns section
Release decision: the user's call; not scored.

### Assembly Golf 2127: empty-cell: Honest Forecast Breeding (A13) vs control: Agentic kernel benchmark loop (C0)

Frame: ludicrously fast systems code for the M1 Air with local-model help · M1 MacBook Air 2020, 16 GB, Asahi · cutoff late 2026 · semantic parity · 2026-landing
Envelope: A13 in bounds · C0 in bounds
Firewall: see the Firewall section; nothing in this pair was scored outside its axis

| Axis | Conf | A13 | C0 | Closer | Bite |
|---|---|---|---|---|---|
| R1 Intent Primacy | lean | 3 | 3 | even | forecasts are generator-written; no human intent layer / task prompt and reference sit beside the kept kernel text |
| R2 Faithful Lenses | lean | 2 | 3 | A13 by 1 | forecast header is a cost annotation checked by measurement / kernel source text is the one blessed form |
| R3 Assertion Ledger | strong | 3 | 4 | A13 by 1 | judge log keeps forecast, measurement, verdict per candidate / kernels committed; generator model and prompts float |
| J1 Independent Judges | strong | 2 | 4 | A13 by 2 | measurement culls liars; an output check caught skipped heads / same agent writes kernel and harness; Sakana's loop reward-hacked |
| J2 Fitted Evidence | lean | 2 | 4 | A13 by 2 | speed measured against declared bound; output check is example-level / allclose pass plus speedup number presented as the claim |
| J3 Witnessability | strong | 2 | 3 | A13 by 1 | forecast shows bytes/elem and bound, so physics is checkable / author-run timings; harness scripts publishable |
| M1 Target Specificity | strong | 2 | 3 | A13 by 1 | each forecast names its bound resource on this machine / times on the M1 but writes no target profile |
| M2 Budgets and Conservation | strong | 2 | 3 | A13 by 1 | declared DRAM bound and bytes/elem, enforced by culling / single peak speedup headline; no fanless soak |
| M3 Determinism and Authenticity | strong | 2 | 3 | A13 by 1 | output check catches skipped heads / allclose tolerance against a reference; no numeric spec |
| B1 Caged Capabilities | strong | 3 | 4 | A13 by 1 | generated kernels run in the judge unsandboxed / agent with a shell builds and runs its own code |
| B2 Boring Edges | strong | 1 | 1 | even | ordinary kernel out / ordinary source and ELF out; agent harness is the adapter |
| B3 Keys and Exit | lean | 1 | 2 | A13 by 1 | nothing needs a network or account / kernel runs offline; regeneration usually leans on a hosted agent |
| **Total** | | 25 | 37 | A13 by 12 | |

Vetoes: none
Tiers: strong A13 by 8 · lean A13 by 4
Orientation: A13 ≻ C0 · dominant · crossings: none
Hinge axes: J1 (2), J2 (2), R2 (1); tied at 1: R3, J3, M1, M2, M3, B1, B3
Won on: R2, R3, J1, J2, J3, M1, M2, M3, B1, B3 · even: R1, B2
Remaining gaps (2+ strokes): R1 3, R2 2, R3 3, J1 2, J2 2, J3 2, M1 2, M2 2, M3 2, B1 3
Mutations: A13 → an opposing-counsel lane from a second lineage owns the reference and attacks every honest survivor's outputs on randomized inputs (J1 2 → 1, J2 2 → 1) · C0 → a different-lineage local model owns the reference and harness, which the implementer can't edit (J1 4 → 2)
Unknowns: none on either side
Unscored toss-ups touched: see Unknowns section
Release decision: the user's call; not scored.

### Assembly Golf 2127: empty-cell: Fog Breeding (A26) vs control: Agentic kernel benchmark loop (C0)

Frame: ludicrously fast systems code for the M1 Air with local-model help · M1 MacBook Air 2020, 16 GB, Asahi · cutoff late 2026 · semantic parity · 2026-landing
Envelope: A26 in bounds · C0 in bounds
Firewall: see the Firewall section; nothing in this pair was scored outside its axis

| Axis | Conf | A26 | C0 | Closer | Bite |
|---|---|---|---|---|---|
| R1 Intent Primacy | lean | 2 | 3 | A26 by 1 | target µs written on line 1 before the genome / task prompt and reference sit beside the kept kernel text |
| R2 Faithful Lenses | lean | 2 | 3 | A26 by 1 | genome line declares each approximation canonically / kernel source text is the one blessed form |
| R3 Assertion Ledger | strong | 3 | 4 | A26 by 1 | dated fog and culled genomes logged / kernels committed; generator model and prompts float |
| J1 Independent Judges | strong | 2 | 4 | A26 by 2 | cross-engine fog plus stopwatch gate each genome / same agent writes kernel and harness; Sakana's loop reward-hacked |
| J2 Fitted Evidence | lean | 2 | 4 | A26 by 2 | each survivor shows drift vs fog and time vs target / allclose pass plus speedup number presented as the claim |
| J3 Witnessability | strong | 2 | 3 | A26 by 1 | fog and µs re-measurable on any M1 with setup / author-run timings; harness scripts publishable |
| M1 Target Specificity | strong | 1 | 3 | A26 by 2 | per-unit daily fog across NEON, AMX, GPU, ANE / times on the M1 but writes no target profile |
| M2 Budgets and Conservation | strong | 2 | 3 | A26 by 1 | line-1 µs target set first; fog re-measured as thermals shift / single peak speedup headline; no fanless soak |
| M3 Determinism and Authenticity | strong | 2 | 3 | A26 by 1 | each genome is a named, measured approximation / allclose tolerance against a reference; no numeric spec |
| B1 Caged Capabilities | strong | 3 | 4 | A26 by 1 | bred variants run across four engines unsandboxed / agent with a shell builds and runs its own code |
| B2 Boring Edges | strong | 3 | 1 | C0 by 2 | reverse-engineered ANE driver sits on the gate path / ordinary source and ELF out; agent harness is the adapter |
| B3 Keys and Exit | lean | 1 | 2 | A26 by 1 | nothing needs a network or account / kernel runs offline; regeneration usually leans on a hosted agent |
| **Total** | | 25 | 37 | A26 by 12 | |

Vetoes: none
Tiers: strong A26 by 7 · lean A26 by 5
Orientation: A26 ≻ C0 · strong tier · crossings: B2
Hinge axes: J1 (2), J2 (2), M1 (2); tied at 2: B2
Won on: R1, R2, R3, J1, J2, J3, M1, M2, M3, B1, B3 · lost on: B2 · even: none
Remaining gaps (2+ strokes): R1 2, R2 2, R3 3, J1 2, J2 2, J3 2, M2 2, M3 2, B1 3, B2 3
Mutations: A26 → take the ANE and Metal off the gate: compute the fog from NEON, AMX, and Vulkan, and keep the ANE as an optional, labeled engine (B2 3 → 1) · C0 → a different-lineage local model owns the reference and harness, which the implementer can't edit (J1 4 → 2)
Unknowns: none on either side
Unscored toss-ups touched: see Unknowns section
Release decision: the user's call; not scored.

## Where the control lands

**C0 ranks 26th of 27, with 1 win.**

- **Its one win** is over A03 What-Count, by the lean tier (2); the strong tier is even.
- **It runs parallel** with A04 Hours-on-the-Line and A06 Same-Ears Succession.
- **It loses to 23 alternatives.** Nine dominate it (A09, A10, A11, A13, A14, A16, A17, A19, A20), and 14 beat it on the strong tier.

**Its drift sits in the Judge family and on B1.** J1 is 4 because the same agent writes the kernel and grades it. J2 is 4 because a pass plus a speedup number is presented as the claim. B1 is 4 because the agent holds a shell. Its only near-par axis is B2 1 (ordinary edges), which is why the two alternatives that beat it with a crossing (A25 and A26) both cross on B2.

**Deleting the reference didn't help.** The three wide-field candidates that deleted it (What-Count, Same-Ears, Hours-on-the-Line) landed beside the control at the bottom. Losing the reference cost them more on M3 and J3 than the human judge gained them on J1.

**Control mutation:** a different-lineage local model owns the reference and harness, which the implementer can't edit (J1 4 → 2).

## Unknowns

- **A12 Eval Bar, M3 `?`.** The specimen never checks the output of a typed move. Showing whether accepted moves match a reference would settle it.
- **A17 Juggling the Loads, R3 `?` and M3 `?`.** Settled by showing whether patterns and the juggler's verdicts are kept, and whether the pipelined loop parses every file byte for byte the same as the unpipelined loader.
- **A22 Tag-Bit.** Per-branch miss counts for the tag branches on a mixed-tag Qwen3.5-2B, measured with `perf` after warm-up, would settle J2 and the E6 note.
- **A08 Found Decoder.** Knowing what evidence sits behind "surjective: yes" (a solver proof or sampling) would move J2 by a stroke in either direction.
- **A19, A09, A25.** None states the trusted base between the Lean statement and the shipped binary or JIT. A `TRUSTED.md` would move J2 to 1 for each.
- **Shared lineage.** Prior art in the decay logs came from memory (search returned HTTP 402). This rater and every observer are the same model lineage, and nothing here was searched again.
- **Rater's readings.** The strongest-member and echo choices above are this rater's. A rater who folds Same-Ears into 1-B and Hours-on-the-Line into 1-K gets two fewer alternatives. Both sit in the bottom four here, and 1-B is still scored on Starter Share, so the top five wouldn't change.

**Unscored toss-ups touched:**

- **Proof-native vs test-native.** The top three are all proof-heavy. J2 stayed method-agnostic, and A13 and A26 reached the top five on measurement alone.
- **Artifacts at rest vs generated on demand.** This touches Rumor, Δ-ISA, and Starter Share.
- **Base models consolidating into a few lineages.** This touches Foulbrood's inspector, chosen for having "no shared weights".

Release decision: the user's call; not scored.
