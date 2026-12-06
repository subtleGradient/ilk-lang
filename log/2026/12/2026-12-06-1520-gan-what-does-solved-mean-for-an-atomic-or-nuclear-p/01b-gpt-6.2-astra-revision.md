<!-- openai/gpt-6.2-astra#xhigh · revise · ses_db2ec3cf3ffeqjgiRWiRp7jpl1 · 200 s -->

### Objection ledger

- **B1 — fixed in part.** Gate on prediction uncertainty as well as residual; set accuracy by case, not method. Score a frozen catalogue of input editions. Reject a universal “null must fail” rule: two methods can both meet a use requirement. A passing null does, however, defeat a claim that the test distinguishes the added physics.
- **B2 — conceded.** A public table cannot be blinded by hashing it. Separate retrospective tests from witnessed blind predictions.
- **B3 — distinction fixed; proposed waiver rejected.** A shared calibration is not the target. A precise target-free alternative does not make a contaminated central value independent: run the alternative and credit *that* receipt.
- **B4 — fixed.** Archive sensitivities, editions, choices, uncertainty components and null outputs before scoring.
- **M1 — fixed.** Define independent measurement groups; distinguish exhaustive finite coverage from sampling. No population bound for a handpicked roster.
- **M2 — conceded.** Separate solver receipts and flag selection exposure, including upstream.
- **M3 — fixed.** A decisive miss is permanent; changing the method cannot restore the same holdout.
- **M4 — fixed.** Upstream fitting and evidence of blindness are separate ratification choices.
- **M5 — fixed.** Name a pilot accuracy and check the scale of an omitted term below.

### Definition — UNRATIFIED v0.2

**Solved for a stated use** means a replayable method meets a case’s advance accuracy and cost requirements against independent physical evidence. The unit is one receipt: **case contract** (system, state, observable, domain, use, reference, scoring rule and budgets) × **method revision, frozen inputs and attempt**. Alternatives share the contract, not the receipt. An answer may be a point, interval, distribution or candidate set. Derivation and numerical cross-check are separate evidence; neither establishes agreement with nature. Public-data transfer can establish retrospective accuracy, not forecast priority. Completion means every scheduled cell has evidence or a documented gap. It does not mean every cell passed.

| Label | Necessary conditions | Does **not** claim |
|---|---|---|
| **Derived** | Explicit hypotheses and conclusion; replayable symbolic certificate or pinned proof check. | Physical hypotheses are true. |
| **Cross-checked** | Separate implementations of distinct algorithms agree under the same frozen model and numerical tolerance. | Independent experiment. |
| **Open** | No valid determination: `not-run`, `not-applicable`, `no-route`, `unmeasured`, `too-uncertain`, `audit-incomplete` or `prereg-violated`. | Refutation. |
| **Missed** | Valid comparison decisively outside tolerance. | Other uses or methods fail. |
| **Fitted** | Pass; target or equivalent observations entered a parameter adjustment, here or upstream. | Independent accuracy. |
| **Reproduced** | Pass by lookup, replay or target-exposed method selection; not fitted to target. | Held-out test. |
| **Retrodicted** | Pass on a public reference; positive audit excluding target from inputs, tuning and method selection; frozen before repository comparison. | Blindness of an agent or historical priority. |
| **Predicted and tested** | Same clean pass, with independently evidenced concealment or later measurement until after output commitment. | Coverage beyond this case. |

First two are flags. Assign one empirical label: invalid/missing test → open; otherwise apply the numerical decision below; on a pass apply **fitted → reproduced → retrodicted or predicted and tested**. Unknown required provenance → open, not independent by default. Preserve exposure, fitting, point residual and budget status even on failures. Only the last two labels plus a successful replay and both cost passes qualify for “solved for use.”

**Eight edge decisions**

1. H 1S–2S with target-adjusted CODATA constants: **fitted upstream** if it passes, regardless of how the energy levels were derived.
2. Muonic or scattering radius → electronic line: eligible independent transfer *conditional on the radius*, if its extraction passes audit; no radius prediction.
3. Closed form versus independent solver: **cross-checked**; possibly derived; no physical test.
4. Potential calibrated on deuteron binding: **fitted** there, not a binding prediction.
5. Zero-parameter decisive discrepancy: **missed**; keep the failed prediction.
6. Tolerance chosen after seeing the result: **open: prereg-violated**, even inside tolerance.
7. Checked Lean identity: **derived** under the named hypotheses; no empirical pass.
8. Indistinguishable candidates: report **underdetermined**. A frozen set-valued test can pass; unique identification cannot. Score both truth inclusion and set size so “all candidates” cannot win by default.

### Registration and scoring

1. Commit the common case contract, development/holdout roster, measurement-group IDs, reference edition and row, allowed inputs, cutoff, accuracy rungs, primary rung, null and budgets. For genuinely hidden data, register the acquisition rule or custodian’s salted commitment instead of the answer.
2. Commit **F**: executable method and checker, dependency graph, all literals and discrete choices with sources, prior comparisons, uncertainty propagation, seeds and edition-selection rule. Enumerate editions from a named catalogue through the cutoff; score each eligible variant, designating the primary by rule, never by residual.
3. Run a clean checkout with only allowlisted inputs, offline. Commit **P**: unrounded primary, variants, null, uncertainties and failures. Blind credit requires a custodian’s independently retained acknowledgment of P before release, or an externally timestamped P preceding availability of the measurement. Local Git dates alone suffice for neither.
4. Commit **R**: references, reveal evidence and scores for *all* registered cells. Verify distinct F→P→R with `git log --first-parent`, `git merge-base --is-ancestor`, manifest hashes and `git diff --exit-code F R -- <frozen-paths>`. Check the attempt index across method ancestors for earlier comparisons. Undeclared access, dropped cases or changed frozen files invalidate the attempt. A documented target-independent bug found before reveal/comparison requires a new F and P; after comparison, a changed method on that group is development, never a fresh holdout. Retain both attempts.

**Scalar rule.** Freeze absolute \(\epsilon\) or a fixed relative denominator. For \(d=p-r\), compute \(U=2\sqrt{J\Sigma J^\top}+\sum b_i\), using the Jacobian of the *difference*, joint input/reference covariance and separate absolute bounds on numerical error and omitted terms. Do not count any component twice. Use a frozen propagation checker for nonlinearities; unknown bounds preclude certification. Pass if \(|d|+U\le\epsilon\); **missed** if \(|d|-U>\epsilon\); otherwise **open: too-uncertain**. Report theory consistency separately. Increasing theory uncertainty cannot purchase a pass. For nonscalar answers freeze an executable loss and threshold.

**Independence.** Trace both sides to primary observations, including aliases, fitted constants, preprocessing and model selection. A target-bearing path disqualifies that input even at coarse accuracy; remove it, substitute a clean determination, or demonstrate exact cancellation in the scored quantity. Shared nontarget calibrations enter covariance. For mass defects, [AME2020 I, §2 and Table I (2021)](https://doi.org/10.1088/1674-1137/abddb0) identifies the capture-gamma input; audit the actual mass combination, not the table title. [CODATA 2022, §II.2](https://arxiv.org/html/2409.03787v1) explicitly derives the neutron mass from that measurement; I did not verify an individual AME influence coefficient for the deuteron.

**First milestone.** Replay H against CODATA Table 11 A6 (10 Hz standard uncertainty); A6/A7 contribute to the adjustment of \(R_\infty\). Use **100 kHz** as the proposed portable spectroscopy benchmark, with 10 and 1 kHz diagnostic rungs for both methods. These are engineering targets, not experimental precision. An unresolved precision rung stays unresolved.

For D, freeze the same line convention and compute \(\nu_D=\nu_H^{\rm measured}+\Delta_{\rm model}\); score the shift against A5 (15 Hz standard uncertainty), not H+A5 as a second independent observation. Use target-free mass ratios and radii; exclude D-line combinations and CODATA Eq. 69, determined mainly by A5. Register reduced-mass scaling as null. [Pachucki et al., v5 (2024), Table 1 and Eqs. 120–121](https://arxiv.org/html/2212.13782v5) reports both older and revised radius extractions **and the electronic comparison**; choosing the better-looking edition is exposed. Eq. 120’s radius-difference uncertainty alone contributes about **4.2 kHz standard** at CODATA Eq. 50’s leading size coefficient. CODATA Eq. 55 gives **+19.06(19) kHz** for the D 1S–2S two-photon polarizability contribution. Thus a lucky 1 kHz residual is not a 1 kHz certificate. These are scale checks, not a D solver result; pilot choices informed by this comparison cannot earn blind credit.

### Coverage and durable evidence

Apply identical contracts to both frameworks. At subtree `cb149d3ba7d35b41749ba769be4ae56bf76b13db`, `Nuclear Geometry.tex:134` identifies Part I’s \(E_d,Q_d,r_d,a_{np}\) calibration; `trefoil_00_build_step12_bank.py:416,436` fits Part II to \(E_d,a_{np}\). Audit its radius and magnetic-moment literals (`:51–53,420,446`). Keep the two ⁴He solvers separate; the ⁵He projector comparison is already exposed (`.tex:1451–52`). Neither “untuned” nor a green Lean check establishes prediction. No executable route → **open: no-route**.

After H/D, extend to ³He⁺/⁴He⁺ where measured, isotope differences, neutral helium ionization and its isotope difference, then binding and radii. Require one frozen method, **every** case of the predeclared finite domain held out and passing, and at least two distinct cases from independent groups. Group references sharing target observations, campaigns or residual correlated systematics; aliases and host replays never increase the count. For a sample, say only “tested on.” Run portable C99/NumPy on cake or tosh; gold only explicitly via `tools/gold-slot`.

> “As of [date], [method@revision] passed [observable/use, ε or score] on exactly [roster; group IDs; retrospective/blind status], within [gas cap/schedule] and [wall-time cap/statistic] per case on [host/backend]; [exhaustive finite domain solved for this use / sample only]; [development, missing and untested cells] are outside this claim.”

**Receipt fields:** schema/policy version; contract, hypotheses and limitations; F/P/R hashes, ancestry, commands, attempts and witnesses; source dates, editions, rows, units, conventions, values, uncertainties, covariance and dependency edges; fit/selection flags, knobs, candidate editions, target-free alternatives and sensitivities; uncertainty components and bounds; raw predictions, reference, null, variants, residuals, candidate scores/samples and proof/check logs; environment, precision, seeds, operation histogram including library work, gas schedule, setup and individual cold/warm times, host and threads. Version classifications separately. Rescore archived evidence without remeasurement; never backdate a threshold or infer missing evidence.

**Pilot falsifiers:** too lax if either binding calibration gets predictive credit or D and its shift count twice; too strict if an exactly canceled calibration blocks transfer; unworkable if two agents cannot independently regenerate labels, changed-threshold scores and cost decisions from the receipts.

**Ratify or amend — recommended choice first**

1. Receipt-level evidence columns, not one flag per nucleus.
2. Count upstream target adjustment as fitting, not independent reproduction.
3. Distinguish public retrodiction from witnessed blind prediction, rather than trusting Git dates.
4. Use a common use-driven tolerance guarded by uncertainty, not agreement within adjustable theory error.
5. Require exhaustive finite coverage, two independent groups and both cost caps; otherwise report tested cells only.

VERDICT: REVISED
