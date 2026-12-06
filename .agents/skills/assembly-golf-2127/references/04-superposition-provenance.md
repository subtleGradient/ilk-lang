# Superposition provenance

**Par** is the overlap of two independent hyperslice runs on the same seeds,
made on 2026-12-05. Neither run saw the other's notes until this skill was
built, which makes the overlap an inter-rater measurement of sorts. In the
hyperslice skill's terms, slices found independently earn "Pro credit".

## Source notes

Paths are relative to the project root. The notes live in dated bundles under
`log/2026/12/`.

| Short ref | File |
|---|---|
| opus 1122 | `2026-12-05-1116-assembly-syntax-and-ai-fitness/2026-12-05-1122-hyperslice-assembly-syntax-space-opus-5.5.md` |
| opus 1129 | `2026-12-05-1116-assembly-syntax-and-ai-fitness/2026-12-05-1129-hyperslice-ai-assembly-fitness-opus-5.5.md` |
| sol 1116 | `2026-12-05-1116-assembly-syntax-and-ai-fitness/2026-12-05-1116-assembly-syntax-hyperslice-sol-6.2.md` |
| sol 1122 | `2026-12-05-1116-assembly-syntax-and-ai-fitness/2026-12-05-1122-assembly-ai-fitness-hyperslice-sol-6.2.md` |
| opus 1204 | `2026-12-05-1159-human-needs/2026-12-05-1204-hyperslice-human-needs-certainty-novelty-growth-contribution-opus-5.5.md` |
| sol 1159 | `2026-12-05-1159-human-needs/2026-12-05-1159-human-needs-hyperslice-sol-6.2.md` |
| m1 guide | `2026-12-05-1204-m1-open-weight-models/2026-12-05-1204-m1-open-weight-model-guide.md` |
| m1 survey | `2026-12-05-1204-m1-open-weight-models/2026-12-05-1205-m1-open-weight-model-survey.md` |
| opus 1229 | `2026-12-05-1220-software-engineering-class-elimination/2026-12-05-1229-hyperslice-software-engineering-problems-super-solutions-evil-twins-opus-5.5.md` |
| sol 1220 | `2026-12-05-1220-software-engineering-class-elimination/2026-12-05-1220-software-engineering-class-elimination-hyperslice-sol-6.2.md` |
| opus 1316 | `2026-12-05-1311-2127-retro-future-and-culture/2026-12-05-1316-hyperslice-retro-future-code-2127-on-2015-2020-macs-opus-5.5.md` |
| sol 1311 | `2026-12-05-1311-2127-retro-future-and-culture/2026-12-05-1311-retro-future-code-2127-sol-6.2.md` |
| opus 1347 | `2026-12-05-1311-2127-retro-future-and-culture/2026-12-05-1347-hyperslice-time-traveler-dunk-2127-code-lands-in-2026-opus-5.5.md` |
| opus 1407 | `2026-12-05-1311-2127-retro-future-and-culture/2026-12-05-1407-hyperslice-read-the-code-holy-war-and-2127-intent-history-opus-5.5.md` |
| opus 1425 | `2026-12-05-1311-2127-retro-future-and-culture/2026-12-05-1425-hyperslice-the-end-of-the-ai-monolith-plural-minds-and-independence-opus-5.5.md` |

The opus 1347, 1407, and 1425 notes have no sol-6.2 counterpart. Their axes
(R3, J1, J3, B2) still have independent sol support, from sol 1220 and sol
1311 (see the next table).

## Inter-rater map (which run found each axis)

| Axis | opus-5.5 | sol-6.2 | Agreement |
|---|---|---|---|
| R1 Intent Primacy | 1316 S02; 1407 V01; 1425 M08 | 1311: intent and effect contracts linked to machine source; "conversation is a work surface, not the only durable spec" | both |
| R2 Faithful Lenses | 1122 W2, E5; 1316 S03, S17 | 1116: compact exact transport plus a structural authoring view, edits preserved; 1311: "one reviewed meaning has different faithful views" | both, nearly verbatim |
| R3 Assertion Ledger | 1407 V01–V18 | 1220: executable history plus its total-recall twin; 1311: acceptance records evidence and the right to back out | both |
| J1 Independent Judges | 1407 H02; 1425 M05–M16; 1229 S28 | 1220: diversity of failure; 1122: a reference implementation can decide; 1311: the proposing AI must not change the oracle | both |
| J2 Fitted Evidence | 1229 S25–S29, Q7 | 1220: evidence table; 1311: three claims never merged into one green indicator | both |
| J3 Witnessability | 1347 S05, S03 | 1311: "you already have the tools you need to call my bluff"; the skeptic measures on their own hardware | both, with the same scene |
| M1 Target Specificity | 1316 S04, S01 | 1311: two actual targets with separate profiles; lowering to target-specific paths | both |
| M2 Budgets and Conservation | 1316 S13, S14 | 1311: explicit degradation with budgets and fallback; "the physics that keep this honest" | both |
| M3 Determinism and Authenticity | 1316 S10, S12; 1347 S06, S17 | 1311: exact reference cases plus labeled approximation profiles | both |
| B1 Caged Capabilities | 1316 S09, S22 | 1311: model output is a candidate score, never a device command; inert model packs | both |
| B2 Boring Edges | 1347 S01 ("alien in the middle, boring at the edges") | 1311: compatibility vs familiarity; no 2127 runtimes, protocols, or models shipped | both |
| B3 Keys and Exit | 1229 S06, §7.4 hinge | 1220: power to exit; 1311: centralized veto as an "uglier distribution of fear" | both |

The m1 guide and survey add the physics and evidence facts: bandwidth
ceilings, ISA gaps, the bit-reproducible reference path, the unfitness vector,
and the implementation-parity vs semantic-parity tracks used in Step 1.

## Divergences, and how par resolves them

| # | opus-5.5 | sol-6.2 | Resolution |
|---|---|---|---|
| D1 | The 2026 release ships `LAWS`, proofs, lenses, `TRUSTED.md`, and `./reproduce`. | The editable project stays in the future. Ship binaries, fingerprints, profiles, fixtures, and symbols. | This is a release decision, so it's the user's call and isn't scored. Axes score what the artifact allows. |
| D2 | The main line is proof-native (F1). | A small proven runtime plus transparent tests may beat bespoke verified kernels. | J2 is method-agnostic and labeled lean. Whether 2127 is proof-native or test-native is an unscored toss-up. |
| D3 | Artifacts are caches that are never maintained. | Machine source stays linked and editable, and you can pin one instruction. | R1 gives score 1 to linked machine source with retained reconstruction, and 0 to pure regeneration. Pinning an instruction is an island. |
| D4 | The relic OS is kept in its own era, offline or bridged (2127 bench). | The late-2026 OS image is frozen per target. | B2 scores edges native to the target's era. On the 2127 bench, the bridge is the edge. |
| D5 | Ceiling-level speed is the flex. | Results are modest ("still a mediocre drum machine"), and a skeptic's better baseline erases most of the lead. | E6 is a gate and J3 is an axis. Neither run claims to beat physics. |
| D6 | Same weights on every target, as a law. | If the same weights are required, pick the common feasible model first; otherwise choose per target. | The parity track is fixed in Step 1. |

## Confidence labels

- **Strong:** R3, J1, J3, M1, M2, M3, B1, B2. These follow from physics and
  frozen targets, or they survive all the alternate futures.
- **Lean:** R1, R2, J2, B3. These are long trends, or norms the future could
  fail to adopt. The sol 1311 failure mode is "the 2127 future merely
  automated the old politics".

Under each alternate future from opus 1316 §8:

- **F1, proof-native:** par as written.
- **F2, vibes-native:** J2 shifts from proof toward massive testing. It stays
  method-agnostic, so the anchors survive. R3 and M3 grow *more* important,
  because regeneration-heavy worlds need pins and determinism.
- **F3, collapse:** M1's twin and archive anchors weaken. The rest hold.
- **F4, total delegation:** the R1 twin becomes common. Par still treats it as
  drift, because ratification without standing is intent authored by nobody.

## Unscored toss-ups (never decisive)

- whether minds can hold standing of their own (opus 1425 M13)
- whether lumping minds together sounds imprecise or disrespectful in 2127
  (opus 1425 M14)
- whether base models consolidate, in a monoculture vs ecology split (opus
  1425 M19)
- 2127 relic ethics and licensing norms (opus 1316 S25)
- whether intent blame serves learning or blame culture (opus 1407 V13)
- whether artifacts persist at rest or are generated on demand (opus 1407 V15)
- whether 2127 is proof-native or test-native (D2)

## Corrections carried into this skill

- **There's no 2015 Mac mini.** The Late 2014 model was sold until 2018 (opus
  1316 already says so).
- **The 2018 Mac mini's last official macOS is 15 Sequoia, not 26 Tahoe.**
  Tahoe supports only four Intel models (2019 16-inch MacBook Pro, 2020
  four-port 13-inch MacBook Pro, 2020 iMac, 2019 Mac Pro), and no Intel Mac
  mini. macOS 27 Golden Gate (September 2026) is Apple silicon only. The opus
  1316 table row for the 2018 mini is wrong on this point. Checked against
  Wikipedia's macOS Tahoe article on 2026-12-05. Per project convention, the
  old note is left unchanged.
