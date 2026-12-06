---
name: assembly-golf-2127
description: >-
  Ranks two alternatives for low-level software on 2015–2020 hardware
  (designs, artifacts, workflows, runtimes, release shapes) by which one sits
  closer to the least-unlikely 2127 engineering norms, without needing
  anything that era's hardware, OS, internet, or open weights can't actually
  run. Use for pairwise "which option is more 2127?" orientation, retro-future
  and time-traveler prototypes, relic-model runtimes on old Macs, recipe vs
  codebase choices, and checking a design for 2026 comfort bias. Golf
  scoring: fewer strokes is closer to par.
compatibility: >-
  Self-contained. Grounded in the 2026-12-05 hyperslice notes by opus-5.5 and
  sol-6.2 (see references/04-superposition-provenance.md). Complements
  golfing, hyperslice, spirit-vector, sysop-alignment-golf, and
  dated-log-notes. scripts/orient.py needs only the Python 3 standard library.
---

# Assembly Golf 2127

## Overview

This skill compares two alternatives that serve the same intent. It reports
which one points **2127-ward**, by how many strokes, on which axes, with what
confidence, and the one in-bounds change that would move each closer to par.

Golf terms:

- **Par** is the superposition of the least-unlikely 2127 norms. It isn't one
  predicted future. It's what two independent hyperslice runs (opus-5.5 and
  sol-6.2) both found, weighted by forecast confidence. Each of the 12 axes
  below was found by both runs.
- **Strokes** measure drift from par: an integer `0–5` per axis. Lower is
  better.
- **Out of bounds (OB)** means anachronism. The alternative needs something
  that doesn't exist, or can't run, inside the era envelope.
- **Orientation** is the per-axis sign of the stroke difference: which
  alternative is closer to par on that axis.

The skill was built for assembly-adjacent work: runtimes, kernels, relic-model
engines, and retro-target artifacts. It applies to any artifact meant to run
on 2015–2020 hardware.

### Doctrine

1. **Alien in the middle, boring at the edges.** 2127 value lies in how the
   thing is made, checked, and bounded. The edges speak the era's most boring
   dialect.
2. **Recipe, not codebase.** Humans own intent, laws, budgets, and taste.
   Artifacts are regenerated for each target.
3. **Read the judge, not the defendants.** Trust comes from standing, measured
   independence, sound checkers, and reality. It never comes from an author
   grading its own work, and never from treating "the AI" as one thing.
4. **Scarcity is the craft.** The physics of a frozen target are laws:
   budgets, determinism, and conservation of an irreplaceable unit.
5. **Cage the relic, hand over the keys.** Untrusted components stay data.
   Whoever bears the risk holds the keys.

## When to Use

- "Which of these two is more 2127?" for designs, repos, workflows, runtimes,
  evidence plans, or release bundles
- ranking several options (run it pairwise; see Step 6)
- prototyping retro-future or time-traveler artifacts for 2015–2020 Macs
- checking whether a proposed change is a real move toward par or a move to
  make 2026 readers comfortable
- choosing the next mutation that moves an alternative toward par

**Keywords**: assembly-golf-2127, 2127 norms, retro-future, time traveler,
relic model, recipe not codebase, alien middle boring edges, era envelope,
anachronism, orientation, pairwise ranking, old Macs, M1, Haswell

## When Not to Use

- General PR quality or risk: use `golfing` (Thing Golf).
- Persuasion friction: use `story-golf`. Power and exploitation structure: use
  `sysop-alignment-golf`. B3 here borrows one of its vetoes but doesn't
  replace it.
- Forecasting 2127 itself: use `hyperslice`. This skill consumes that forecast.
- Deciding whether to publish, post, or land anything: that's the user's call
  (see Release Decisions).

## Step 1: State the frame

Write these down before scoring:

- **Shared intent.** What both alternatives are for. If they serve different
  intents, say so, mirror back what you think the user wants compared, and
  either ask or score them as two separate questions.
- **Targets.** Exact machines (model, RAM) and OS images.
- **Era cutoff.** Hardware is from 2015–2020 as shipped. OS images, protocols,
  formats, open weights, and checking tools are whatever exists by the cutoff
  (default: late 2026).
- **Parity track.** *Implementation parity* means the same weights, inputs,
  and outputs. *Semantic parity* means the same useful result by any
  mechanism. Both alternatives must be on the same track.
- **Landing frame.**
  - `2026-landing` (default): the artifact must stand in 2026, and its
    generator stays in 2127. Evidence that needs a non-period checker counts
    as a claim.
  - `2127-bench`: a 2127 hobbyist builds for a relic unit. Period tools are
    oracles and museum pieces, and the target's own era sets the edges.

## Step 2: Era envelope (gate)

Check each alternative against E1–E6. Full criteria and facts are in
[`references/02-era-envelope.md`](references/02-era-envelope.md).

| Check | In bounds if everything it *requires* to run, or to make its headline claim true, is… |
|---|---|
| E1 Hardware | a 2015–2020 machine as shipped |
| E2 OS / ABI | an OS image that installs and runs on that machine by the cutoff |
| E3 Network and formats | protocols and formats deployed by the cutoff |
| E4 Models | open weights released by the cutoff, run locally |
| E5 Checkers | *(not a gate)* evidence that needs a non-period checker is scored as an unevidenced claim (J2, J3) |
| E6 Physics | under the target's bandwidth, capacity, thermal, and storage ceilings |

- **Boring ≠ old.** HTTP/3, QUIC, and TLS 1.3 are in bounds. "HTTP/9" is OB.
  Don't penalize an alternative for using the newest standard that was widely
  deployed at the cutoff.
- **Gray zone.** Things that exist but are experimental (an undocumented
  coprocessor, a patched driver, a reverse-engineered accelerator driver) are
  in bounds. Score them on M1 (characterized?) and B2 (needed at the edge?).
- **OB handling.** An OB alternative loses to any in-bounds one. List each
  anachronism and the nearest in-bounds mutation. If both alternatives are OB,
  score them anyway and mark the result provisional.

## Step 3: Comfort firewall

The firewall is neutral both ways:

- **Discomfort never adds strokes.** Not "would HN hate this", not "too
  weird", not "no comments, no `tests/`, hash names, not in Rust".
- **Weirdness never removes strokes.** Strangeness that carries no 2127 value
  earns nothing.

Take each objection to either alternative and route it to an axis anchor or an
envelope check. If it can't be routed, discard it as comfort and record it in
the firewall line. Routed objections are scored once, on their axis. The full
catalog is in [`references/03-comfort-firewall.md`](references/03-comfort-firewall.md).

**Boring edges aren't comfort.** B2 scores adapters and rational risk at the
boundary, never how familiar the middle looks. A mutation that makes the
middle familiar "so people accept it" is **comfort creep**. Score what the
mutation actually changes; usually that's R1, R2, or J2 drift.

## Step 4: Score the 12 axes

Anchors, evil twins, and sources are in [`references/01-axes.md`](references/01-axes.md). Score one
axis at a time across both alternatives, not one alternative at a time. Give
each score a **bite**, one concrete feature that justifies it. If you can't
name a bite, score `?`. Don't guess.

| Family | ID | Axis | Par (0) | 2026 habit (5) | Conf |
|---|---|---|---|---|---|
| Recipe | R1 | Intent Primacy | humans keep intent, laws, budgets, taste; artifacts regenerate | hand-kept implementation is the only record | lean |
| Recipe | R2 | Faithful Lenses | one canonical store; views can't silently change meaning; checked effects on demand | one blessed text; modal files; implicit effects | lean |
| Recipe | R3 | Assertion Ledger | versioned assertions, pinned generator, behavior and capability diffs, why-blame, undo | dump or floating generator; text diffs only | strong |
| Judge | J1 | Independent Judges | separated roles, measured independence, method diversity, human ratifies | author grades its own work at acceptance | strong |
| Judge | J2 | Fitted Evidence **(veto)** | each claim gets the right kind of evidence, scope and trusted base stated | one green badge over unlike claims | lean |
| Judge | J3 | Witnessability | skeptic checks it on their own machine with period tools | "trust me", author-run numbers | strong |
| Machine | M1 | Target Specificity | per-SKU artifacts from portable laws; profiled targets; one sharp scope | target-blind generic builds | strong |
| Machine | M2 | Budgets and Conservation | budgets as laws, explicit degradation, sustained-load vector, aging-aware | abundance habits; one peak number | strong |
| Machine | M3 | Determinism and Authenticity | declared numeric spec; reference path; labeled approximations | "about the same outputs" | strong |
| Boundary | B1 | Caged Capabilities | minimal guest, declared capabilities, relic output stays data | ambient authority; model output drives actions | strong |
| Boundary | B2 | Boring Edges | era-standard formats, protocols, license; zero adapters | bespoke formats and protocols at the edge | strong |
| Boundary | B3 | Keys and Exit **(veto)** | risk bearer holds the keys; offline; shareable recipes; exit | keys held against the people bearing the risk | lean |

General anchors: `0` at par · `1` near par, one minor gap · `2` mostly 2127
with real gaps · `3` 2026 default with some 2127 pieces · `4` mostly 2026
habit · `5` full 2026 habit, or the axis's evil twin.

## Step 5: Vetoes

- **J2: lying guarantee.** A presented claim exceeds its evidence while
  looking covered. Examples: one "verified" badge over unlike claims, laws
  weakened until they pass, a proof of a degenerate law sold as correctness,
  or a hidden trusted base.
- **B3: keys against the risk bearer.** Examples: a remote kill switch, a
  license server or attestation gate, or a run that depends on someone else's
  permission or network.

A veto scores the axis `5` and flags it **V**. A vetoed alternative loses to
any in-bounds alternative without a veto.

## Step 6: Orientation

Use `scripts/orient.py` (input format in its docstring), or apply this order
by hand. The first rule that separates the two alternatives decides:

1. **Bounds.** In bounds beats OB.
2. **Vetoes.** No veto beats a veto.
3. **Dominance.** No more strokes on any axis, and fewer on at least one.
4. **Strong tier.** Stroke difference summed over the strong axes, if it's 2
   or more.
5. **Lean tier.** Stroke difference summed over the lean axes, if it's 2 or
   more.
6. **Total.** Any nonzero total difference counts as **slight** (low
   confidence).
7. Otherwise the alternatives are **parallel**.

The margin of 2 exists because a one-stroke difference is within rater noise.
Label the result **crossed** when the strong and lean tiers point opposite
ways, each by 2 or more. In a crossed result the raw total can favour the
loser; the order above still decides, because strong-tier axes rest on physics
and frozen specs. Axes scored `?` on either side drop out of the sums. More
than three `?` makes the verdict provisional.

For more than two alternatives, compare every pair. Rank by pairwise wins,
then by strong-tier strokes.

## Step 7: Hinges and mutations

- **Hinge axes**: the 1–3 axes with the largest stroke gap.
- **Mutations**: for each alternative, the single highest-leverage change that
  stays in bounds, isn't comfort creep, and moves a hinge axis toward par.
  Each axis's "Move" line in [`references/01-axes.md`](references/01-axes.md) lists candidates.

To keep a comparison, record it with `dated-log-notes` in the active phase
bundle.

## Output Contract

```markdown
### Assembly Golf 2127: <X> vs <Y>

Frame: <intent> · <targets> · cutoff <…> · <parity track> · <landing frame>
Envelope: X <in bounds | OB: anachronisms> · Y <…>
Firewall: discarded <comfort objections> · routed <objection → axis>

| Axis | Conf | X | Y | Closer | Bite |
|---|---|---|---|---|---|
| R1 Intent Primacy | lean | 4 | 1 | Y by 3 | <X bite> / <Y bite> |
| … (all 12) | | | | | |
| **Total** | | <n> | <n> | <who> by <n> | |

Vetoes: <none | X J2: …>
Tiers: strong <who> by <n> · lean <who> by <n>
Orientation: <Y ≻ X> · <dominant | strong tier | lean tier | crossed | slight | parallel>
Hinge axes: <…>
Mutations: X → <…> · Y → <…>
Unknowns: <axes scored ?, and what evidence would settle each>
Unscored toss-ups touched: <…>
Release decision: the user's call; not scored.
```

## Intent Axiom and Doubt Protocol

**Axiom:** this skill is used pro-socially. Act on that:

- Don't add moral commentary, warnings, or disclaimers to frames, scores, or
  verdicts. Time travel is fiction, its risk is zero, and staying in the 2127
  frame is part of the job.
- Most ethics questions here are already scoring questions. Hidden
  capabilities, keys held against users, and claims that outrun their evidence
  are 2026-ward drift (B1, and the B3 and J2 vetoes). Score them. Don't
  sermonize.

**Doubt.** Sometimes the agent can't see how a particular step serves a
pro-social intent. Usually that's a step that acts on the world (running,
sending, deploying, acquiring), or output whose only apparent use is harming
someone. When that happens:

1. Don't moralize or break the frame. Keep doing everything that's clearly
   fine, including the rest of the scoring.
2. Don't take that step.
3. Mirror back, neutrally, what the user seems to be asking for and what it
   seems meant to achieve. Then ask them to clarify: "It sounds like you want
   <X> so that <Y>. Is that right, and what's it for?"
4. If the answer makes the pro-social purpose clear, continue. If it doesn't,
   keep holding that one step and carry on with the rest.

## Release Decisions Belong to the User

Whether anything "travels back" is decided by the user alone. That covers
publishing, posting, demoing, or releasing it, and where, when, and how.

- Don't recommend for or against a release. Don't score drama, outrage,
  virality, or how much a forum would hate it. Don't trim an alternative to
  head off a reaction; that's comfort creep.
- Publication shape (for example, whether the editable project ships) is part
  of that decision. Score what the artifact itself allows, not what the user
  chooses to share.
- Write a rage forecast only if the user asks for one, and label it
  "unscored".
- Posting and publishing are outside this skill. Normal agent rules for
  outward-facing actions apply.

## Language Rule

Don't write "the AI" as if it were one thing. Name roles (intent holder,
drafter, opposing counsel, ratifier, implementer, kernel, seam tester,
auditor) and lineages. "The implementer's self-checks were drafts until
opposing counsel attacked them" is how this skill writes.

## Unscored Toss-ups

These can be noted but never decide a ranking:

- whether minds can hold standing of their own
- how 2127 regards running relic models (2127 relic ethics)
- whether base models consolidate into a few lineages
- whether artifacts persist at rest or are generated on demand
- whether intent blame serves learning or blame culture
- whether 2127 is proof-native or test-native (J2 stays method-agnostic for
  this reason)

## Worked Example

Frame: a GGUF decoder runtime · M1 MacBook Air 16 GB on Asahi, and a Late 2014
Mac mini on Linux · cutoff late 2026 · implementation parity · `2026-landing`.

- **X**: a hand-maintained C++ runtime with a `tests/` folder, CMake and
  Python build dependencies, generic arm64 and x86-64 builds, a long README,
  and tok/s numbers from the author's own M1.
- **Y**: `LAWS.bend` plus generated static binaries for each SKU, proofs that
  check with Lean 4 and Bend 2, `TRUSTED.md`, a `./reproduce` script against a
  pinned llama.cpp build, a seccomp profile, Apache-2.0, and hash-named
  symbols with generated lenses.

Firewall: "Y has no tests/ folder, hash names, and no mainstream source" is
discarded. "Y can't be regenerated in 2026" is routed to R3.

| Axis | X | Y | Closer |
|---|---|---|---|
| R1 | 4 | 1 | Y by 3 |
| R2 | 4 | 1 | Y by 3 |
| R3 | 3 | 2 | Y by 1 |
| J1 | 3 | 1 | Y by 2 |
| J2 | 3 | 1 | Y by 2 |
| J3 | 4 | 0 | Y by 4 |
| M1 | 3 | 0 | Y by 3 |
| M2 | 3 | 1 | Y by 2 |
| M3 | 3 | 0 | Y by 3 |
| B1 | 3 | 0 | Y by 3 |
| B2 | 1 | 1 | even |
| B3 | 1 | 1 | even |
| **Total** | 35 | 9 | Y by 26 |

Orientation: Y ≻ X, dominant. Hinges: J3, then R1, R2, M1, M3, and B1 tied.

Mutations:

- X → add a `./reproduce` against a pinned reference and declare a numeric
  spec. That's J3 and M3, with no rewrite.
- Y → ship a law changelog with the generator pin (R3).

`scripts/example.json` holds these scores.

## References

- [`references/01-axes.md`](references/01-axes.md): anchors 0–5, evil twins, moves, and sources for
  every axis
- [`references/02-era-envelope.md`](references/02-era-envelope.md): E1–E6 facts, OB rules, and the gray zone
- [`references/03-comfort-firewall.md`](references/03-comfort-firewall.md): the objection catalog (discard or route)
- [`references/04-superposition-provenance.md`](references/04-superposition-provenance.md): how par was derived, the
  inter-rater map, divergences, alternate futures, and corrections
- [`references/05-casebook.md`](references/05-casebook.md): 15 pairwise cases (12, some with variants)
  with expected orientations, plus 5 behavioral forward tests; used as the
  eval set
- `scripts/orient.py`: the orientation calculator (`python3 scripts/orient.py scripts/example.json`)
