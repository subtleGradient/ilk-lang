---
id: task-nuclear-inference
level: medium
status: done
blocked_by: ["task-nuclear-measurement-inference"]
---

# Rank explanations from atomic or nuclear measurements

Done when the inverse benchmark shows which candidate explanations the
measurements distinguish, which are ambiguous, and when the method abstains.

## Evidence

Closed 2026-12-07 on the scope the intent holder narrowed in
[GitHub issue #3](https://github.com/subtleGradient/ilk-lang/issues/3): synthetic and exposed-catalogue results stand
with their labels, and no measured holdout is claimed (`task-nuclear-inverse-heldout` is stale).

- Benchmark: [balmer-inverse-v1 receipt](../nuclear/cases/balmer-inverse-v1/receipt-v1a.md) at `c4c7d58`. It uses
  contract `f6fdf0b`, recipe `63dcc74`, and raw output `29d4ee6` (tosh, i7-7700K, one core, bwrap sandbox).
- Re-verified on gold (cheap, no compute):
  `python3 -B nuclear/cases/balmer-inverse-v1/verify.py 63dcc74a… 29d4ee61… c4c7d58… nuclear/cases/balmer-inverse-v1/receipt-v1a.md`
  gave rc=0. Both output hashes matched the receipt: `tosh.json` 6016…fdf6 and `replay.json` 70e2…bb91.
- What the replayed scorer decides on the eight reserved synthetic rows (seven distinct inputs), all matching an
  independent Decimal oracle:
  - **Distinguishes:** 4 rows are `unique_within_tolerance` (α, β, γ, δ at their shifted centers).
  - **Ambiguous:** 2 rows (420 nm, twice) are `ambiguous` with the set {γ, δ}. δ ranks first nominally.
  - **Abstains:** 2 rows (580 nm and 520 nm) are `absent_within_roster` with an empty set.
  - The rule is in the [GAN FINAL](../log/2026/12/2026-12-06-astrapair-gan-inverse-visible-lines/FINAL.md) line 29.
    An empty set means absent. Several survivors mean ambiguous. A singleton counts as unique only if it passes;
    otherwise it is `inconclusive_singleton`. A calculation failure is never turned into `absent`.
- The four exposed ASD catalogue rows are a nominal rank sanity check only. Each line ranks its own candidate
  first, with distance ≤0.0043 nm.
- Cost: synthetic used 1499 weighted source ops per batch, catalogue 189. Six unmetered launches per batch each
  finished within 3 s.

Limits: the evidence is synthetic plus exposed catalogue data. No independent measured acquisition was scored, so
this shows the method's ranking, ambiguity and abstention behavior, not predictive accuracy on unseen measurements.
