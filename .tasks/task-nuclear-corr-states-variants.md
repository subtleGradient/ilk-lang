---
id: task-nuclear-corr-states-variants
level: low
status: in-progress
blocked_by: []
---

# Correlated states as labelled variants (don't wait for the author's answer)

The [corr-states audit](../nuclear/theory/results/corr-states-audit.md) (`01e542c`) stopped
because M04 leaves two choices open:

1. which spectator load Σ a pair sees inside a projected state
2. how the correlator acts on an incoming D wave

Both have been asked upstream. Don't wait: enumerate every principled reading of each choice
(the most literal one per choice, plus each one-change alternative). Freeze them as labelled
variants of *our* extension, F_ij built from M04's own LOCV central and tensor amplitudes at
`03af72a`, with no fitted numbers.

1. Commit the variants. Then commit, as dev movement only, how each moves the four motivating
   observables: the A=3 moments, the ⁴He form-factor zero, the A=3 form factor and ¹⁴C GT. Dev
   only, no credit.
2. Prereg, committed before computing any of them: validation observables, comparators
   (strongest within their range) and pass rules. Candidates:
   - ⁶Li ground-state quadrupole moment and magnetic moment, if M04 supplies ⁶Li states (check)
   - the ¹²C elastic charge form-factor first zero (Sick-style data; transcribe it before computing)
   - the ¹⁶O form-factor zero if a state exists

   Pick the primary variant by principle *before* scoring (state the principle). The others are
   scored alongside and never promoted.
3. Compute, then score, in separate commits.

If an author answer arrives on #105/#106 first, add it as its own variant and keep the frozen
prereg.

Done when committed in order with a verdict. Add any forecast for something unmeasured to
[`nuclear/forecasts/README.md`](../nuclear/forecasts/README.md).
