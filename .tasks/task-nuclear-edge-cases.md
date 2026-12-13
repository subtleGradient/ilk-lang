---
id: task-nuclear-edge-cases
level: low
status: pending
blocked_by: ["task-source-release"]
---

# Collect physics edge cases and file them as issues for Binyamin (standing)

Follow [the edge-case protocol](../nuclear/edge-cases/README.md). Standing task, re-run as new
results land.

**First batch:** today's findings that need his physics. For each, draft
`nuclear/edge-cases/<slug>.md` from the results files, check for duplicates against his open
issues #103–#112 (comment on an existing issue instead of opening a new one when it already covers
the point), then post and record the issue link in the README index.

1. **Uncorrelated exported states.**
   - The A=3 moments come out exactly at the free nucleon values, with D-state 0%.
   - The ⁴He form-factor zero is at 22.65 vs about 10 fm⁻².
   - The correlator questions are in the [corr-states audit](../nuclear/theory/results/corr-states-audit.md).
2. **¹⁴C GT hindrance:** B_GT is 4.05, or 1.17 × 10⁶ times the strength inferred from measured
   log ft. The decay comes out at 1.83 d against 5,700 y. Do the #106 three- and four-body
   spectator terms act inside these states? See the [¹⁴C GT result](../nuclear/theory/results/c14-gt.md).
3. **M04 `03af72a` Hoyle and ¹³C:**
   - Hoyle 2.80 MeV below the model's own 3α threshold
   - ¹³C neutron-unbound (S_n = −1.474 MeV)
   - see the [final-M05 audit](../nuclear/theory/results/m05-final-audit.md), M04 section
4. **Single-particle spectrum:**
   - ¹⁷O *and* ¹⁷F inverted (1/2⁺ below 5/2⁺)
   - spin–orbit splittings 30–40% small near ¹⁶O/⁴⁰Ca
   - ⁵⁶Ni ± 1 overbound by 6–8 MeV, with the f splitting about 11–12 vs 7.2–7.5 MeV
   - see [odd-spins](../nuclear/theory/results/odd-spins-score.md)
5. **Typed β knobs:**
   - the ³H |M_GT|² computed from his own states is 2.894 / 2.995 (typed: 3)
   - his typed Σ moves T½ away from the measurement (Σ = 0 gives 12.30 y vs 12.32 measured)
   - see [gt-matrix](../nuclear/theory/results/gt-matrix.md)
6. **α decay of odd-A nuclei:** no hindrance factor, so M05 loses to Royer on odd-A/odd–odd
   ([alpha-chartwide](../nuclear/theory/results/alpha-chartwide.md)). Is a hindrance mechanism
   intended?
7. **A=7:** ⁷Li line 454.65 keV printed vs 474.1 in the NG text; mirror shift 24 vs 48.5 keV
   (already asked on #110; comment there only if there is something new).
8. **Free α-shape minima below the hand-picked shapes:** ²⁰Ne −165.762 vs −161.815 MeV in
   E_LOCV4 (more overbinding). The original −161.72 MeV reference is the E_C3 column.
   Fold this into the existing #105 shape-list question as a comment; see the
   [free-shape replay](../nuclear/theory/results/alpha-shape-gen-replay.md).

**Pace:** post at most four new issues per day; queue the rest in the README index as "drafted",
for the next day. Lead each with what held up.

Done for this batch when every item is posted (or folded into an existing issue) and indexed.
Leave the task pending afterwards as the standing queue.

## Evidence

- First batch complete on 2026-12-07: eight entries with receipts in the
  [edge-case index](../nuclear/edge-cases/README.md). Two new issues (#113, #114), four
  comments (#105, #107, #108, #111), and two findings already covered (#105, #110).
- Used `gh issue view N -R lilalittle/asymmetric-tensor --json title,comments` for #103–#112
  and checked their issue bodies. Published with `gh issue create` and `gh issue comment`
  from the drafts in `978899b`.
- Checked the Markdown links and replayed the committed A=3 moments and odd-spins scorers
  locally. The posts cite the original run hosts and settings through their results links;
  no new physics calculations were needed.

## Next batch (queued 2026-12-07)

1. **Heavy-anchor stress reading, with the stakes now measured:** comment on #105, where the
   open-choice question already sits. Our frozen forecast of his #105 recipe (`659d9b2`) depends
   heavily on how pair stress enters. Full quartic: mass RMS 620 MeV, radius RMS 0.71 fm (radii
   0.36–0.97 fm small, nuclei overbound). Scalar secant: 225 MeV and 0.089 fm. Which is intended,
   and is `poly[ch](Σ)` meant to be used past its calibrated Σ range? Lead with what held up: the
   calculator is bounded, variational and fast (1.4 s per evaluation at i13/2).
   Source: [anchor-forecast](../nuclear/theory/results/anchor-forecast.md).
2. **The M04 fast-kernel draft:** review the
   [AMT charge-operator basis](../nuclear/edge-cases/m04-be2-amt-basis.md) and post it
   if it asks a physics question.

### Evidence for the second batch

- [#105 follow-up](https://github.com/lilalittle/asymmetric-tensor/issues/105#issuecomment-7497986637)
  gives the full-quartic and secant RMS errors on identical open rows and asks
  for the intended stress response. No lockbox rows were opened.
- [#115](https://github.com/lilalittle/asymmetric-tensor/issues/115) asks which operator M04's
  AMT weight represents, since rotating occupied orbitals leaves the states and bare
  B(E2) fixed but moves the weighted result.
- Rechecked #103–#114 for duplicates using `gh issue view`, posted with `gh issue comment`
  and `gh issue create`, and verified both bodies with `gh api`. Draft commit: `10aaf47`.
