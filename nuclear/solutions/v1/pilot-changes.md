# What the calibration pilots changed about the v1 format: UNRATIFIED

## 2026-12-07: atomic, transfer and deuteron pilots

The [v1 template](template.md) had not changed since `972f312`. The pilots were H 1S–2S
([H-A6-replay-v1](../../cases/H-A6-replay-v1/contract.md)), the H→D transfer
([D-A5-transfer-v1](../../cases/D-A5-transfer-v1/contract.md)) and the deuteron
([D-Bd-cal-v1](../../cases/D-Bd-cal-v1/registration-v2.md)). Each lesson below is marked:

- **adopted**: it is now in the template. This commit makes three one-phrase row edits.
- **covered**: the template already required it, and a pilot confirmed it.
- **proposed**: it is still open and needs a decision before scale-up.

Everything here is pending a ratified standard.

| # | Lesson | Source receipt | Change | Status |
|---|---|---|---|---|
| 1 | The scalar kernels are tiny, and cake's monotonic clock returned 0 ns warm trials. The frozen whole-receipt scorer aborted, so cake has no aggregate assessment. | [H-A6 C](../../cases/H-A6-replay-v1/receipts/C-v1a.md), [U](../../cases/H-A6-replay-v1/receipts/U-v1a.md) | The Contract timing row now asks for timer resolution and a frozen evaluations-per-batch, so near-tick kernels are batched before running. | **adopted** |
| 2 | The frozen scorer should report a zero-tick trial as `unresolved` rather than abort, and must never invent durations. | same | No template edit: this is scorer behaviour for each case. | **proposed** |
| 3 | A reference taken from a CODATA adjustment, or an exposed target, cannot validate independent prediction. | [pilot-atom Evidence](../../../.tasks/task-nuclear-pilot-atom.md#evidence), [D-A5 receipts](../../cases/D-A5-transfer-v1/exposed_reduced_mass-v1a.md) | The template already traces reference ancestry ("unknown ancestry is not target exclusion") and states exposure separately. | covered |
| 4 | Pin the fitted parameter bank by bytes and decode it in the timed trial. | [D-Bd v2 result](../../cases/D-Bd-cal-v1/runs/v2/result.md), [pilot-nucleus Evidence](../../../.tasks/task-nuclear-pilot-nucleus.md#evidence) | Covered by "Immutable inputs" and "Fit/holdout". The fitted reproduction is labelled as such, not as a prediction. | covered |
| 5 | A grid, mesh or channel-mixing regulator is part of the method. A mesh-change diagnostic is evidence, not a correction. | D-Bd v2 result (C mesh diagnostic 0.381 keV) | No template edit, because the row "Model, assumptions, derivation/algorithm" holds it. A nuclear contract checklist could name the regulators. | **proposed** |
| 6 | The answer must be the intended root. C matched exactly across hosts but could not certify that its lowest level was the ground state (endpoint counts (1,1)), so it is `unresolved`, not a miss. | [D-Bd C grade](../../cases/D-Bd-cal-v1/runs/v2/grade-C.json), D-Bd v2 result | The receipt row "independent same-model check" now includes certification of the selected root or state, such as an eigenvalue index. | **adopted** |
| 7 | Matrix assembly needs its own error bound, separate from the solve. In D-Bd the verifier bounds the band by row bounds. | pilot-nucleus Evidence | Covered by the uncertainty row ("justified bounds", `ΣB_i`). | covered |
| 8 | Gas totals need primitive counts. Both D-Bd methods recorded only partial counts, and the receipt said "Gas total and cap compliance unknown" without pricing what it had. T was priced afterwards: a recorded 1,330,747, bounded at ≤ 63,784,748 per evaluation. | D-Bd v2 result, [T gas note](../../cases/D-Bd-cal-v1/runs/v2/gas-T.md) | The receipt gas row now asks for pricing on the named schedule: a metered total, or the recorded subtotal plus a stated bound for unmetered work. | **adopted** |
| 9 | A pricing rule is needed for opaque or adaptive library work, such as MPFR's directed exp and its precision retries, or Fortran potential calls. | T gas note | No template edit. This is a schedule question for [working decisions](../../working-decisions.md#meter-calibration-only), not a receipt field. | **proposed** |
| 10 | A lower gas count without passing accuracy is not a cost-to-tolerance winner. | H-A6 C, [F](../../cases/H-A6-replay-v1/receipts/F-v1a.md), U receipts | Implied by the assessment rules. A ranking rule may want to state it outright. | **proposed** |
| 11 | No pilot receipt filled in the template's tables row by row. All are compact prose receipts linked to raw JSON, contracts and registrations, and they were still replayable. | all receipts above | Open question: keep the long-form tables as a checklist, or define a compact receipt form that links the rows. | **proposed** |

The template edits are one phrase each, in the rows for lessons 1, 6 and 8, plus a link to this page. No
earlier receipt is rewritten. Appending a reassessment, as for gas in lesson 8, follows the template's
"Append retrospective reassessments" rule.
