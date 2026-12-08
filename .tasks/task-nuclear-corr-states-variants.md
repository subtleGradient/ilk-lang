---
id: task-nuclear-corr-states-variants
level: low
status: done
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

## Evidence

1. [Variant freeze](../nuclear/theory/results/corr-variants.md) `08ae8f6`: one primary and six one-change alternatives, zero fitted numbers.
2. [Development movement](../nuclear/theory/results/corr-variants-dev.md) `abd0981`: primary ⁴He first zero 22.65 → 9.92 fm⁻²; both A=3 charge medians worsened, magnetic shifts ≈0.001 μN, ¹⁴C GT movement unresolved even after changing the importance sampler.
3. [Preregistration and published data](../nuclear/theory/results/corr-variants-prereg.md) `0625f75`, before exporting or computing any validation observable.
4. [⁶Li](../nuclear/theory/results/corr-variants-6Li.json) and [¹²C](../nuclear/theory/results/corr-variants-12C.json) raw estimates `eaefca3`; all 8 states × 8 replicate means per isotope checked for completeness and finiteness before committing.
5. [Score, commands and resources](../nuclear/theory/results/corr-variants-score.md): no validation credit (0/3 primary rows). Numerical gates failed for both nuclei. Used Python on cake and tosh, cleaned both `corr-var` lanes. No M04 ¹⁶O packet, no unmeasured forecast, no holdout or lockbox score. No new author state prescription on #105/#106 during the run.

6. Requested precision rerun: [diagnosis and frozen numerical deviations](../nuclear/theory/results/corr-variants-precision-deviations.md) `1cfb6c7`; raw arrays `94c14e6`; [separate score and reproduction](../nuclear/theory/results/corr-variants-precision.md). Both identity norms passed (⁶Li 3.0713 ± 0.0370 vs 3.0516; ¹²C 0.9898 ± 0.0060 vs 1.0042). All three primary validation rows now pass the numerical gates and fail the physics comparisons. No forecast; both remote lanes cleaned.
