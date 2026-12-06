Source: [[log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5|coronagraph: AI systems code]]

# Rank, lane A (assembly-golf-2127)

Scores: `.rank-a.json`. Every pairwise verdict: `07-rank-a.orient.txt` (351 pairs, produced by `orient.py`). This lane is one rater from the same model lineage as the observers. Its independence from them is assumed, not measured; lane B is the check on it.

## 1. Frame and envelope

Frame: a way to produce ludicrously high-performance systems code for the M1 MacBook Air (16 GB, Asahi Linux), with AI help, including the local open weights in /var/lib/shared-models · M1 MacBook Air 2020, 16 GB, Asahi-family Linux (NEON fp16+dotprod, no i8mm/bf16; AMX usable from userspace; Asahi GPU via Vulkan; ANE via the reverse-engineered accel driver; fanless; 68 GB/s) · cutoff late 2026 · semantic parity · 2026-landing

**How the alternatives were built (27 in all).** Round 1 gives three stacked-candidate rows (A, B, K) and 15 lone candidates. Round 2 gives one stacked-candidate row (L) and 7 lone candidates. The control is C0. Same-Ears Succession, Hours-on-the-Line Assembly, and What-Count carry round-2 stack tags (B echo, K echo, M), but those rows are attractors or satellite stacks, not stacked-candidate verdicts, so each is scored as its own alternative. Each stack is scored on its strongest member's specimen:

| Stack | Scored on | Members passed over, and why |
|---|---|---|
| 1-A | Figured-Bass Realization | Hollow Kernel Derby: its draft total was 30 against 27. It times skeletons well, but it has no separated checker and the realized math is never shown being checked. |
| 1-B | Starter Share | Session-Grown Kernel: the served model rewrites its own matvec, and no correctness check is shown. Sourdough Model: its specimen is a 2018 i7 MacBook Pro, not the M1. |
| 1-K | Explain-or-Delete | Mason's Marks: its draft total was 30 against 29. Explain-or-Delete's specimen is AVX2; that is scored on M1, not as OB. |
| 2-L | Rumor of a Faster Neighbor | Testimony-Only Author is a halo member, and its specimen isn't in the sections this lane may read. |

**Envelope (E1–E4, E6).** 26 alternatives are in bounds and one is OB:

| Alternative | Anachronism | Nearest in-bounds mutation |
|---|---|---|
| A07 empty-cell: Wanted Poster Profile | E1: the poster puts 6% of a P-core profile on `BFMLAL`. That needs FEAT_BF16, which no 2015–2020 Apple core has, and the frame says no bf16. | Redraw the poster around FCVTL plus FMLA on fp16 data, or FMLAL only after a probe confirms FEAT_FHM. Profile with `perf stat` on Asahi instead of Instruments. |

In bounds but off the frame's M1 or OS, and scored on M1 and B2 rather than as OB:

- Five specimens are x86: Explain-or-Delete (scored as stack 1-K), Lemma Bounty Board, Eval Bar, Glance Reward, and Grammar Fitted to the Drafter. 2015–2020 x86 Macs are in E1, and each method carries over to NEON.
- Two use macOS tools on an Asahi frame: Fog-Bounded Approximation uses Metal, and Wanted Poster uses Instruments.
- Six run on fleets or other workloads: phones and other devices (stack 2-L, Cross-Family Phrasebook, Last Rites Bench), audio (Same-Ears, Hours-on-the-Line, What-Count), and compression (Found Decoder, Bulls and Cows).

No claim exceeds an E6 ceiling. Found Decoder's 38 GB/s is under the 68.25 GB/s bus. Starter Share's 58.8 tok/s doesn't name its model, so its ceiling can't be checked (see Unknowns).

## 2. Firewall

- **Discarded as comfort:**
  - "Siteswap, figured bass, bee inspectors, and bounty boards are costumes, not engineering." Only the mechanism under each costume is scored. The costume itself earns no credit, because weirdness never removes strokes.
  - "A homemade micro-ISA is NIH." Bespoke formats count only at the edge (B2).
  - "Lean proofs are academic toys."
  - "Burning 61 descendants is wasteful."
  - "Shipping a person's rebuild instead of the machine's champion is sentimental."
  - "There's no `tests/` directory in the specimens."
  - "Obviously slop." That's a category error, so it was sent to J2 and J3 where evidence was actually missing.
- **Weirdness credit blocked:**
  - Sign-bit tags (A08) are clever, and their cleverness earns nothing. The overloaded meaning is scored as R2 and B2 drift.
  - The juggler (A13) earns J1 credit only as a second checking method, not as theatre.
- **Routed:**
  - "x86 specimens don't count for an M1 frame" → M1 (3: no M1 profile), not OB.
  - "Apple will break the AMX and ANE paths" → M1. Frozen silicon gets no updates; Fog Breeding is scored as characterized because it re-measures every day.
  - "Rumors are hearsay" → J3 (re-achievement on the hearer's own chip).
  - "Deleting lines nobody explains is reckless" → J2. Deletion is gated by tests and the bench.
  - "The phrasebook throws away M1-only speed" → M1 (4).
  - "Listening hours and what-counts aren't evidence" → J2, J3, and M3.
  - "The micro-ISA is too weird to adopt" → B2, for its .d8 files and jit-m1 at the edge only.
  - "The tagged GGUF fools period loaders" → R2 and B2.
  - "A speech recognizer listens to every call" → B1.
- **Out of scope:** whether any of this should be published.

## 3. Ranking

Ordered by pairwise wins, then strong-tier strokes. No alternative carries a veto.

| Rank | ID | Alternative | Pairwise wins | Strong-tier strokes | Total | Vetoes |
|---|---|---|---|---|---|---|
| 1 | A05 | empty-cell: Δ-ISA Phylogeny | 26 | 17 | 25 | none |
| 2 | A11 | rorys-six: Lemma Bounty Board | 25 | 18 | 26 | none |
| 3 | A01 | stack 1-A: Memory skeleton first; the arithmetic is poured in afterward (on Figured-Bass Realization) | 23 | 19 | 27 | none |
| 4 | A14 | empty-cell: Honest Forecast Breeding | 23 | 19 | 27 | none |
| 5 | A08 | fish-water-flip: Tag-Bit Superblocks (the branch predictor is the specializer) | 19 | 18 | 29 | none |
| 6 | A13 | wrong-medium: Juggling the Loads | 19 | 20 | 28 | none |
| 7 | A18 | rorys-six: Proof Golf | 19 | 20 | 28 | none |
| 8 | A09 | fish-water-flip: Format Descriptors, Not Kernels | 16 | 21 | 28 | none |
| 9 | A10 | distant-organ: Foulbrood Order | 15 | 19 | 29 | none |
| 10 | A21 | zoom: Cross-Family Phrasebook | 15 | 19 | 29 | none |
| 11 | A26 | role-reversal: Bulls and Cows Against the Champion | 15 | 19 | 29 | none |
| 12 | A03 | stack 1-K: Per-instruction ownership decides what survives (on Explain-or-Delete) | 14 | 20 | 29 | none |
| 13 | A19 | stack 2-L: Only the number travels. The author receives performance testimony, never code, and rebuilds the code from it (on Rumor of a Faster Neighbor) | 14 | 20 | 29 | none |
| 14 | A15 | rorys-six: Eval Bar | 11 | 20 | 30 | none |
| 15 | A04 | empty-cell: Fog Breeding | 11 | 21 | 30 | none |
| 16 | A17 | rorys-six: Grammar Fitted to the Drafter | 11 | 21 | 30 | none |
| 17 | A25 | zoom: Last Rites Bench | 9 | 20 | 31 | none |
| 18 | A12 | empty-cell: Stopwatch Autocomplete | 8 | 21 | 31 | none |
| 19 | A06 | empty-cell: Fog-Bounded Approximation | 8 | 22 | 31 | none |
| 20 | A22 | wide-field: Same-Ears Succession | 7 | 22 | 32 | none |
| 21 | A20 | role-reversal: Found Decoder | 6 | 21 | 33 | none |
| 22 | **C0** | **control: Agentic kernel benchmark loop** | 5 | 23 | 33 | none |
| 23 | A02 | stack 1-B: A living, per-machine or per-context kernel culture that keeps feeding on its own traces and is handed on with its lineage (on Starter Share) | 3 | 23 | 34 | none |
| 24 | A16 | rorys-six: Glance Reward | 3 | 23 | 34 | none |
| 25 | A23 | wide-field: Hours-on-the-Line Assembly | 2 | 24 | 36 | none |
| 26 | A24 | wide-field: What-Count | 1 | 25 | 37 | none |
| 27 | A07 | empty-cell: Wanted Poster Profile (**OB**, E1) | 0 | 22 | 31 | none |

**How firm the order is.** Of the 351 pairs, 47 are decided by dominance, 148 by the strong tier, 55 by the lean tier, 52 are slight, 23 are parallel, and 26 are decided by bounds. 15 are crossed, and none is provisional.

- #1 over #2 is slight: A05 beats A11 by one strong stroke. That's within rater noise.
- #3 and #4 are parallel with each other (A01 ∥ A14), and they share both their win count and their strong-tier strokes. orient.py lists them in input order.
- #5 to #7 tie at 19 wins. A08 takes fifth on strong-tier strokes, and it beats A13 and A18 head to head on the strong tier. Both of those results are crossed: the lean tier favors A13 and A18 by 3.

## 4. Top five against the control

### 4.1 Assembly Golf 2127: control: Agentic kernel benchmark loop (C0) vs empty-cell: Δ-ISA Phylogeny (A05)

Frame: as in §1 (M1 Air 16 GB, Asahi · cutoff late 2026 · semantic parity · 2026-landing)
Envelope: C0 in bounds · A05 in bounds
Firewall: discarded "a homemade ISA is NIH" and "Lean is academic" · routed "too weird to adopt" → B2 (edge files only)

| Axis | Conf | C0 | A05 | Closer | Bite |
|---|---|---|---|---|---|
| R1 Intent Primacy | lean | 3 | 3 | even | kernel text is the record; task prompt sits beside it / micro-ISA kernels are the kept record; M1 code regenerates |
| R2 Faithful Lenses | lean | 3 | 2 | A05 by 1 | one blessed source text; costs and effects implicit / micro-ISA is the store; machine code a proved-translation view |
| R3 Assertion Ledger | strong | 3 | 2 | A05 by 1 | iteration logs kept; generator named, not pinned; text diffs / each ISA generation versioned with a proved parent translator |
| J1 Independent Judges | strong | 3 | 2 | A05 by 1 | one agent writes and iterates against a reference it can game / Lean kernel accepts translators; one drafter writes ISA and proof |
| J2 Fitted Evidence | lean | 3 | 2 | A05 by 1 | allclose on random inputs plus one speedup figure; no scope / translators proved in Lean; JIT trusted but not declared |
| J3 Witnessability | strong | 3 | 2 | A05 by 1 | author-run timings; harness public, rerunnable in principle / Lean proofs check with period tools; JIT run rerunnable |
| M1 Target Specificity | strong | 3 | 2 | A05 by 1 | tuned on whichever machine runs the loop; no target profile / portable micro-ISA; per-machine JIT emits M1 code; no profile |
| M2 Budgets and Conservation | strong | 3 | 3 | even | peak speedup headline; no fanless soak, RSS or write budget / single µs/layer figure; no budgets |
| M3 Determinism and Authenticity | strong | 3 | 2 | A05 by 1 | allclose tolerance; no declared numeric spec or reduction order / formal ISA semantics; translations proved to preserve them |
| B1 Caged Capabilities | strong | 4 | 1 | A05 by 3 | agent holds a shell; generated code runs with ambient authority / kernels confined to an eight-op micro-ISA; no syscall reach |
| B2 Boring Edges | strong | 1 | 3 | C0 by 2 | plain C or asm, ELF, stock toolchain; drops into builds / kernels ship as bespoke .d8 files needing jit-m1 |
| B3 Keys and Exit | lean | 1 | 1 | even | runs offline on local weights; no remote gate / old kernels keep running via the translation chain; offline |
| **Total** | | 33 | 25 | A05 by 8 | |

Vetoes: none
Tiers: strong A05 by 6 · lean A05 by 2
Orientation: A05 ≻ C0 · strong tier · crossings: B2
Hinge axes: B1 (3), B2 (2, against A05), then R2, R3, J1, J2, J3, M1, and M3 tied at 1
Won on: R2, R3, J1, J2, J3, M1, M3, B1 · lost on: B2 · even on: R1, M2, B3
Remaining gaps (2 or more strokes): R1 3, M2 3, B2 3, R2 2, R3 2, J1 2, J2 2, J3 2, M1 2, M3 2
Mutations: C0 → take the shell away from the agent. It emits kernel text only, and a fixed harness builds and runs that text under a seccomp profile (B1 4→2). · A05 → make jit-m1 an ahead-of-time build step that emits one plain ELF object per SKU. The `.d8` kernels and the translator proofs stay in the middle as the source, and the edge becomes ELF (B2 3→1). The JIT also goes into a published `TRUSTED.md` (J2).
Unknowns: whether the Lean semantics fix the DOT2 reduction order (M3) · what sits in jit-m1's trusted base (J2) · 34.2 µs/layer is observer-written, not run
Unscored toss-ups touched: proof-native vs test-native · artifacts kept at rest vs generated on demand (the JIT)
Release decision: the user's call; not scored.

### 4.2 Assembly Golf 2127: control: Agentic kernel benchmark loop (C0) vs rorys-six: Lemma Bounty Board (A11)

Frame: as in §1
Envelope: C0 in bounds · A11 in bounds (x86 specimen; the method carries over to NEON)
Firewall: discarded "bounties are gamification" · routed "you proved a model, not the binary" → J2 · "x86 specimen" → M1

| Axis | Conf | C0 | A11 | Closer | Bite |
|---|---|---|---|---|---|
| R1 Intent Primacy | lean | 3 | 2 | A11 by 1 | kernel text is the record; task prompt sits beside it / invariants stated as lemmas; proofs unlock regenerated code |
| R2 Faithful Lenses | lean | 3 | 3 | even | one blessed source text; costs and effects implicit / kernel text plus board; no checked effect view |
| R3 Assertion Ledger | strong | 3 | 2 | A11 by 1 | iteration logs kept; generator named, not pinned; text diffs / board versions invariants, provers, checks and payouts |
| J1 Independent Judges | strong | 3 | 1 | A11 by 2 | one agent writes and iterates against a reference it can game / any party proves; Lean 4 kernel accepts, not the prover |
| J2 Fitted Evidence | lean | 3 | 2 | A11 by 1 | allclose on random inputs plus one speedup figure; no scope / Lean proofs fit invariants; model-to-binary gap unstated |
| J3 Witnessability | strong | 3 | 2 | A11 by 1 | author-run timings; harness public, rerunnable in principle / Lean proofs recheck anywhere; cycle prices author-run |
| M1 Target Specificity | strong | 3 | 3 | even | tuned on whichever machine runs the loop; no target profile / specimen is x86, not the M1; no target profile |
| M2 Budgets and Conservation | strong | 3 | 3 | even | peak speedup headline; no fanless soak, RSS or write budget / cycle prices per invariant; no thermal or RSS budget |
| M3 Determinism and Authenticity | strong | 3 | 3 | even | allclose tolerance; no declared numeric spec or reduction order / no numeric spec; proved assumes replace checks |
| B1 Caged Capabilities | strong | 4 | 3 | A11 by 1 | agent holds a shell; generated code runs with ambient authority / generated kernels run natively; no capability set |
| B2 Boring Edges | strong | 1 | 1 | even | plain C or asm, ELF, stock toolchain; drops into builds / Lean 4 and plain asm; period tools |
| B3 Keys and Exit | lean | 1 | 1 | even | runs offline on local weights; no remote gate / any party can claim; offline |
| **Total** | | 33 | 26 | A11 by 7 | |

Vetoes: none
Tiers: strong A11 by 5 · lean A11 by 2
Orientation: A11 ≻ C0 · dominant · crossings: none
Hinge axes: J1 (2), then R1, R3, J2, J3, and B1 tied at 1
Won on: R1, R3, J1, J2, J3, B1 · lost on: none · even on: R2, M1, M2, M3, B2, B3
Remaining gaps (2 or more strokes): R2 3, M1 3, M2 3, M3 3, B1 3, R1 2, R3 2, J2 2, J3 2
Mutations: C0 → move the reference and harness out of the agent's reach. A second lineage writes them (J1 3→2). · A11 → before any bounty pays, an opposing-counsel lane from another lineage searches the lemma for degenerate witnesses, and a person ratifies the lemma's statement against the disassembled call sites (J1 1→0 once its independence is measured; J2 2→1).
Unknowns: whether each proof covers the binary or only a model of it (J2) · how the method prices NEON cycles on the Air (M1)
Unscored toss-ups touched: proof-native vs test-native
Release decision: the user's call; not scored.

### 4.3 Assembly Golf 2127: control: Agentic kernel benchmark loop (C0) vs stack 1-A: Memory skeleton first; the arithmetic is poured in afterward (A01, on Figured-Bass Realization)

Frame: as in §1
Envelope: C0 in bounds · A01 in bounds
Firewall: discarded "a figured-bass costume" (no credit either way) · routed "the bass writer could be a model" → R1 (scored as the person's kept artifact)

| Axis | Conf | C0 | A01 | Closer | Bite |
|---|---|---|---|---|---|
| R1 Intent Primacy | lean | 3 | 2 | A01 by 1 | kernel text is the record; task prompt sits beside it / person writes load order and figures; upper voices regenerate |
| R2 Faithful Lenses | lean | 3 | 2 | A01 by 1 | one blessed source text; costs and effects implicit / figured grid shows per-pipe cost; teacher checks the figures |
| R3 Assertion Ledger | strong | 3 | 3 | even | iteration logs kept; generator named, not pinned; text diffs / no ledger in specimen; realized asm versioned as default |
| J1 Independent Judges | strong | 3 | 2 | A01 by 1 | one agent writes and iterates against a reference it can game / realizer never judges; rule-based teacher marks hazards; one method |
| J2 Fitted Evidence | lean | 3 | 3 | even | allclose on random inputs plus one speedup figure; no scope / voice-leading rules checked; correctness and timing evidence unshown |
| J3 Witnessability | strong | 3 | 3 | even | author-run timings; harness public, rerunnable in principle / no reproduce bridge; checks author-run as in default loop |
| M1 Target Specificity | strong | 3 | 2 | A01 by 1 | tuned on whichever machine runs the loop; no target profile / realized for Firestorm's four NEON pipes; profile implicit |
| M2 Budgets and Conservation | strong | 3 | 2 | A01 by 1 | peak speedup headline; no fanless soak, RSS or write budget / each load carries an op budget; prefetch must resolve within two beats |
| M3 Determinism and Authenticity | strong | 3 | 3 | even | allclose tolerance; no declared numeric spec or reduction order / no numeric spec shown; default tolerance assumed |
| B1 Caged Capabilities | strong | 4 | 3 | A01 by 1 | agent holds a shell; generated code runs with ambient authority / realizer output fills fixed slots and passes a checker first |
| B2 Boring Edges | strong | 1 | 1 | even | plain C or asm, ELF, stock toolchain; drops into builds / plain NEON asm out; standard toolchain |
| B3 Keys and Exit | lean | 1 | 1 | even | runs offline on local weights; no remote gate / offline and local; bass lines shareable |
| **Total** | | 33 | 27 | A01 by 6 | |

Vetoes: none
Tiers: strong A01 by 4 · lean A01 by 2
Orientation: A01 ≻ C0 · dominant · crossings: none
Hinge axes: six-way tie at 1 (R1, R2, J1, M1, M2, B1); orient lists R1, R2, J1
Won on: R1, R2, J1, M1, M2, B1 · lost on: none · even on: R3, J2, J3, M3, B2, B3
Remaining gaps (2 or more strokes): R3 3, J2 3, J3 3, M3 3, B1 3, R1 2, R2 2, J1 2, M1 2, M2 2
Mutations: C0 → write the memory schedule and the per-load op budget first, as the kept source, and let the agent fill only the arithmetic (R1 3→2, M2 3→2). · A01 → give the teacher a second method: a seam test that runs every realized kernel against a pinned scalar reference with a fixed reduction order before acceptance (J1 2→1; J2 and M3 also improve).
Unknowns: whether realized kernels are ever run against a reference (J2, M3) · the figures assume four NEON pipes; no per-unit probe is shown (M1)
Unscored toss-ups touched: none
Release decision: the user's call; not scored.

### 4.4 Assembly Golf 2127: control: Agentic kernel benchmark loop (C0) vs empty-cell: Honest Forecast Breeding (A14)

Frame: as in §1
Envelope: C0 in bounds · A14 in bounds
Firewall: discarded "culling fast kernels is wasteful" · routed "forecasts can be gamed by sandbagging" → J2 (culls cover both directions; c190 was culled for being too fast)

| Axis | Conf | C0 | A14 | Closer | Bite |
|---|---|---|---|---|---|
| R1 Intent Primacy | lean | 3 | 3 | even | kernel text is the record; task prompt sits beside it / kernel text is the record; forecasts sit per kernel |
| R2 Faithful Lenses | lean | 3 | 2 | A14 by 1 | one blessed source text; costs and effects implicit / each kernel carries a cost forecast that measurement checks |
| R3 Assertion Ledger | strong | 3 | 3 | even | iteration logs kept; generator named, not pinned; text diffs / judge logs kept; generator unpinned |
| J1 Independent Judges | strong | 3 | 2 | A14 by 1 | one agent writes and iterates against a reference it can game / measurement and an output check judge; forecasts can't self-certify |
| J2 Fitted Evidence | lean | 3 | 2 | A14 by 1 | allclose on random inputs plus one speedup figure; no scope / each kernel's own speed claim measured; liars culled |
| J3 Witnessability | strong | 3 | 3 | even | author-run timings; harness public, rerunnable in principle / author-run judging; no skeptic bridge |
| M1 Target Specificity | strong | 3 | 2 | A14 by 1 | tuned on whichever machine runs the loop; no target profile / forecasts name the M1 bounding resource and bytes per element |
| M2 Budgets and Conservation | strong | 3 | 2 | A14 by 1 | peak speedup headline; no fanless soak, RSS or write budget / per-kernel byte budget forecast and measured; no soak |
| M3 Determinism and Authenticity | strong | 3 | 3 | even | allclose tolerance; no declared numeric spec or reduction order / output check exists; no numeric spec declared |
| B1 Caged Capabilities | strong | 4 | 3 | A14 by 1 | agent holds a shell; generated code runs with ambient authority / bred kernels run natively inside the judge |
| B2 Boring Edges | strong | 1 | 1 | even | plain C or asm, ELF, stock toolchain; drops into builds / plain asm out; stock toolchain |
| B3 Keys and Exit | lean | 1 | 1 | even | runs offline on local weights; no remote gate / local; offline |
| **Total** | | 33 | 27 | A14 by 6 | |

Vetoes: none
Tiers: strong A14 by 4 · lean A14 by 2
Orientation: A14 ≻ C0 · dominant · crossings: none
Hinge axes: six-way tie at 1 (R2, J1, J2, M1, M2, B1); orient lists R2, J1, J2
Won on: R2, J1, J2, M1, M2, B1 · lost on: none · even on: R1, R3, J3, M3, B2, B3
Remaining gaps (2 or more strokes): R1 3, R3 3, J3 3, M3 3, B1 3, R2 2, J1 2, J2 2, M1 2, M2 2
Mutations: C0 → make every kernel open with a forecast that measurement checks (R2 3→2, J2 3→2). · A14 → check every forecast field, not just time. Bytes per element come from PMU counters and the bound resource from a roofline probe, all measured after a fanless warm-up soak (J2 2→1, R2 2→1, M2 2→1).
Unknowns: whether the "bound=DRAM" and "bytes/elem" fields are ever verified (J2) · whether timing runs after warm-up on the fanless Air (M2)
Unscored toss-ups touched: none
Release decision: the user's call; not scored.

### 4.5 Assembly Golf 2127: control: Agentic kernel benchmark loop (C0) vs fish-water-flip: Tag-Bit Superblocks (the branch predictor is the specializer) (A08)

Frame: as in §1
Envelope: C0 in bounds · A08 in bounds (Qwen3.5-2B, local)
Firewall: weirdness credit blocked for "the predictor is the specializer" · routed "the tagged GGUF fools period loaders" → R2 and B2 · "0.00% misses won't hold on big tensors" → J2

| Axis | Conf | C0 | A08 | Closer | Bite |
|---|---|---|---|---|---|
| R1 Intent Primacy | lean | 3 | 2 | A08 by 1 | kernel text is the record; task prompt sits beside it / error budget per superblock authored; model edits only tags |
| R2 Faithful Lenses | lean | 3 | 4 | C0 by 1 | one blessed source text; costs and effects implicit / tags overload Q4_K sign bits; period readers misdecode silently |
| R3 Assertion Ledger | strong | 3 | 3 | even | iteration logs kept; generator named, not pinned; text diffs / tag rewrites unversioned in specimen; default history |
| J1 Independent Judges | strong | 3 | 3 | even | one agent writes and iterates against a reference it can game / tag writer checked only against its own error budget |
| J2 Fitted Evidence | lean | 3 | 3 | even | allclose on random inputs plus one speedup figure; no scope / perf shows 0.00% misses; 'free' claimed beyond tested tensors |
| J3 Witnessability | strong | 3 | 2 | A08 by 1 | author-run timings; harness public, rerunnable in principle / perf stat branch-misses checkable by anyone on Asahi |
| M1 Target Specificity | strong | 3 | 1 | A08 by 2 | tuned on whichever machine runs the loop; no target profile / exploits this M1's predictor, characterized with perf counters |
| M2 Budgets and Conservation | strong | 3 | 2 | A08 by 1 | peak speedup headline; no fanless soak, RSS or write budget / per-superblock error budget; no soak measure |
| M3 Determinism and Authenticity | strong | 3 | 2 | A08 by 1 | allclose tolerance; no declared numeric spec or reduction order / one fixed kernel; mix labeled per superblock by tag |
| B1 Caged Capabilities | strong | 4 | 1 | A08 by 3 | agent holds a shell; generated code runs with ambient authority / model emits only 2-bit tags, never code |
| B2 Boring Edges | strong | 1 | 4 | C0 by 3 | plain C or asm, ELF, stock toolchain; drops into builds / GGUF tensors overload sign bits; period loaders misread them |
| B3 Keys and Exit | lean | 1 | 2 | C0 by 1 | runs offline on local weights; no remote gate / exit needs reconverting tagged tensors to standard types |
| **Total** | | 33 | 29 | A08 by 4 | |

Vetoes: none
Tiers: strong A08 by 5 · lean C0 by 1
Orientation: A08 ≻ C0 · strong tier · crossings: R2, B2, B3
Hinge axes: B1 (3), B2 (3, against A08), M1 (2)
Won on: R1, J3, M1, M2, M3, B1 · lost on: R2, B2, B3 · even on: R3, J1, J2
Remaining gaps (2 or more strokes): R2 4, B2 4, R3 3, J1 3, J2 3, J3 2, M2 2, M3 2, B3 2
Mutations: C0 → take the shell away from the agent and harness-build its text under seccomp (B1 4→2). · A08 → move the tags out of the Q4_K sign bits into a sidecar 2-bit tag tensor, or a registered tensor type. Period loaders then refuse the file or ignore the tags instead of silently misdecoding it, and the predictor trick is unchanged (B2 4→2, R2 4→2, B3 2→1).
Unknowns: whether the miss rate stays near 0% across a whole 9B model's tag sequences, given limited predictor history (J2; settled by `perf stat` over a full decode on Asahi) · how the error budget is measured, and by whom (J1)
Unscored toss-ups touched: none
Release decision: the user's call; not scored.

**Common to all five.** None of them ships a skeptic's bridge: no `./reproduce` that runs against pinned llama.cpp on the skeptic's own M1. None reports a sustained-load vector after a fanless warm-up, and only A05 declares numeric semantics. J3, M2, and M3 are still at 2 or 3 across the top five. One shared move would lift every one of them: a reproduce bridge plus a soak vector, with a fixed reduction order on the reference path.

## 5. Where the control lands

C0 ranks **22 of 27**, with 5 wins.

- **It beats five:**
  - What-Count (dominant).
  - Hours-on-the-Line (lean tier).
  - Glance Reward (slight).
  - stack 1-B, Starter Share (slight).
  - Wanted Poster (bounds only, since it is OB).
- **It loses to 21:**
  - By dominance, 9: A01, A03, A11, A12, A13, A14, A15, A18, A26.
  - By the strong tier, 10: A04, A05, A08, A09, A10, A17, A19, A20 (crossed), A21, A25.
  - Slight, 2: A06, A22.

Its worst axis is B1 (4): the agent holds a shell. That is the axis most dark alternatives beat it on, either by turning model output into data (tags, descriptors, siteswaps, micro-ISA) or by putting a checker or a person between the model's output and execution. Its edges (B2 1, B3 1) are near par, and those are the axes it wins back from the data-format alternatives (A05, A08, A20). The alternatives below it gave up a reference path or witnessability (M3 and J3 at 4: Hours-on-the-Line, What-Count), or let a production kernel rewrite itself (Starter Share), or paid the judge for speed of approval (Glance Reward).

## 6. Unknowns

- **No axis scored `?`, and no pair is provisional.** Where a specimen is silent on an axis, the alternative inherits the default loop's score, and the bite says "default". Each of those is a place where a fuller specimen could move a score.
- **Specimens are observer-written, not run.** No number has been witnessed: 34.2 µs/layer, 0.00% branch misses, 38 GB/s, 58.8 tok/s, 1.00x champion. Running any of them on the Air would settle its J3 bite.
- **Specific open questions:**
  - A05: what is in jit-m1's trusted base, and do the Lean semantics fix the reduction order?
  - A11: do the proofs cover the binary or a model of it?
  - A01: are realized kernels ever reference-checked?
  - A14: are the non-time forecast fields ever verified?
  - A08: does predictor capacity hold across whole models?
  - A02: which model is the 58.8 tok/s for, and what is its E6 ceiling?
  - A20: how was surjectivity established?
  - A25: do locked phones boot the 45-second image?
  - A19: can a Moto G5 host a model that rediscovers variants?
  - A06 and A07: their tools need macOS on an Asahi frame.
  - The five x86 specimens (A03's Explain-or-Delete, A11, A15, A16, A17): a NEON specimen would settle M1.
- **Prior art.** It was checked from memory, because search returned HTTP 402. That affects which glimpses became candidates, not these scores.
- **Rater independence.** This lane and the observers share one lineage. Lane B is the only diversity of method here, and its agreement with this lane hasn't been measured.

Unscored toss-ups touched across the run:

- proof-native vs test-native (A05, A11, A18)
- artifacts kept at rest vs generated on demand (A05's JIT, A19's per-device regeneration, A02's living culture)
- base-model lineage consolidation (A10 relies on lineage diversity)

## 7. Release decision

Release decision: the user's call; not scored.
