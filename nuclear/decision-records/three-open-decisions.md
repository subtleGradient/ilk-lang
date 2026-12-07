# One working policy for the three open decisions

**Status: working decision, not human ratification.** This is the decision
owner's initial elimination record, written separately from the
[adversarial review question](../questions/three-human-decisions.md).

## Selection rule

First reject policies that misstate the evidence or lose its provenance.
Among those left, prefer the policy that can expose a wrong result sooner.
Where two policies would produce the same evidence, prefer the one with less
irreversible work, interruption and maintenance. A scientifically useful
negative result survives this rule; a surprising but circular positive does not.

| Cut | Eliminate | Counterexample that keeps the cut honest | Survivor |
|---|---|---|---|
| Same inputs or independent evidence? | A single “solved” badge for proofs, calibrated replays and tests on unseen observations. | A perfect numerical reproduction can still use a wrong physical model. Conversely a fitted model can make a useful independent prediction on another observable. | Label the claim per observable, roster, inputs, accuracy and cost. Reserve predictive credit for a frozen target-excluded test. |
| Evidence identity or update frequency? | Floating upstream revisions; automatic imports just because time passed; never checking upstream again. | Daily notification could matter during an active upstream rewrite, but a daily timer neither reproduces an old result nor guarantees the revision is checked just before use. | Check upstream when opening a dependent batch or receiving an upstream change notice. Record the revision; review the diff before importing. Past receipts keep their pins. No recurring job. |
| Independent acquisition or merely different rows? | Splitting one calibration catalogue and calling the other rows independent; treating a synthetic pass as experimental validation. | An old public spectrum can still be a valid **retrospective** test if the acquisition and reduction are independent of development and its selection did not depend on agreement. It is not thereby blind. | Deliver the synthetic and catalogue results with their actual labels; keep the measured test explicitly open. Reopen acquisition work on a qualifying dataset, not on a timer. |
| Worth another wall minute? | A larger apparatus that would not distinguish two live explanations any better; repeated data hunts without new access. | A cheap control that makes the lead disappear is not boring: it prevents spending a week on a spurious advantage. | Spend the next exploration batch on the cheapest comparison that can change the scientific conclusion. Preserve misses. |

## What this means for the issues

- [#1](https://github.com/subtleGradient/ilk-lang/issues/1): use separate
  derivation, fidelity, adjustment/exposure, accuracy and cost judgments now.
  No domain-wide “solved” label. Formal adoption requires ratification; new
  claims need new evidence, not relabeling.
- [#2](https://github.com/subtleGradient/ilk-lang/issues/2): manual,
  event-triggered checks and reviewed imports are the selected workflow.
  Neither a permanent schedule nor a new installation is needed. Reconsider
  notification only if a missed upstream change actually impedes a batch.
- [#3](https://github.com/subtleGradient/ilk-lang/issues/3): do not lower the
  measured-test requirement to close an issue. The [source audit](../inference-sources/balmer-lamp-search.md)
  found no qualifying group. Retain a data request with explicit acceptance
  criteria, not a request to choose among methods. An independent labeled
  acquisition, calibrated wavelength and center uncertainty can unlock a new
  registered comparison. No public outreach or spending is implied.

## Expert guidance versus local choices

The National Academies' [*Reproducibility and Replicability in Science*,
ch. 3](https://doi.org/10.17226/25303) distinguishes reproducing results using
the original data and code from obtaining consistent results with new data.
The [International Vocabulary of Metrology](https://www.bipm.org/en/committees/jc/jcgm/publications)
distinguishes a measurement result and its uncertainty from a bare numerical
value. [Software Citation Principles](https://doi.org/10.7717/peerj-cs.86)
calls for identifying the specific version used. None prescribes our accuracy
budgets, a Git update cadence, or what the project calls “solved.” Those are
local choices; the scientific requirement is to state them and not claim more
than the evidence supports.
