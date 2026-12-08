You are side A (fable); the other side is gpt-6.2-astra.

ROLE: attacker. Below is the QUESTION and the OTHER SIDE'S current plan. Attack it, quads-prep style:
1. Falsification: facts, files or published measurements that contradict it (check them; cite them).
2. Stress test: what-ifs and edge cases that break it (be creative, then judge which are real).
3. Practical and stakeholder audit: will it actually run on the available hardware and budget, and will the intent
   holder accept it? Name unstated fears or trust objections if they would sink it.
Rank objections as BLOCKING (the plan is wrong or unsafe to act on until fixed) or MINOR. Say what the plan gets
right too, briefly. End with exactly one line: VERDICT: BLOCKING  or  VERDICT: NO-BLOCKING-OBJECTIONS

Repository root: /home/tom/Work/tries/2026-12-05-assembly-code-wt/nuclear. Run directory (read-only for you): /home/tom/Work/tries/2026-12-05-assembly-code-wt/nuclear/log/2026/12/2026-12-06-1520-gan-what-does-solved-mean-for-an-atomic-or-nuclear-p.

Your final message must contain your complete reply; it is saved verbatim.


===== QUESTION =====
# What does "solved" mean for an atomic or nuclear physics problem in this repository?

Task: `.tasks/task-nuclear-define-solved.md` (read it; it holds the intent holder's seed game plan, which they
liked for its progressive shape). The answer becomes the UNRATIFIED working standard for every nuclear task in
`.tasks/task-nuclear-*.md` until the intent holder ratifies or revises it.

## Decision needed

A ratification-ready definition of "solved", short enough that one person can approve or amend it in five minutes,
plus the operating rules that make it checkable by an agent without further judgment calls:

1. Is "solved" a single gate, or separate claims per evidence type (formal derivation, numerical reproduction,
   fit, independent prediction)? What exactly is the unit a label attaches to (case? case × method? observable ×
   domain × accuracy × cost)?
2. The closed label set and the rule for assigning each label. The seed has **reproduced**, **fitted**,
   **predicted and tested**, **open**. Is that set complete and unambiguous? Decide at least these edge cases:
   - a first-principles conventional calculation (e.g. Dirac + recoil + QED for H 1S–2S) whose inputs (Rydberg
     constant, proton radius, alpha) were themselves extracted by CODATA from data that include the very
     transition being "predicted";
   - a calculation that uses a nuclear charge radius measured by a different experiment (muonic atoms, electron
     scattering) to predict an electronic line;
   - a closed-form result checked against an independent numerical solver under the same model (agreement of two
     codes, no measurement involved);
   - a potential model whose parameters were fitted to the deuteron binding energy and then "reproduces" it;
   - a framework formula with zero free parameters that lands outside tolerance (a clean miss);
   - a result inside tolerance where the tolerance was chosen after seeing the number;
   - a Lean theorem that proves an algebraic identity under physical hypotheses, with no number computed;
   - "the measurements cannot distinguish the candidates" in an inverse problem.
3. What "preregistered" means operationally in a git repository worked by agents (what is committed, in what
   order, what counts as a violation, what happens to a result after a violation, whether a re-run after fixing
   a bug is still a prediction).
4. How tolerance is set before comparison: relative to experimental uncertainty, to the method's own stated
   theory uncertainty, or to a declared use-driven accuracy target? What if the reference is 1e-15 relative
   (H 1S–2S) and no portable baseline can get near it?
5. What "independent" means for the reference measurement, and how a dependency audit of inputs is recorded
   (e.g. CODATA Rydberg depends on H 1S–2S; the AME mass of the deuteron depends on the n–p capture gamma).
6. When a *domain* (not a case) may be called solved to a stated accuracy: how many independent cases, what
   holdout rule, what cost (gas and wall-time) condition on available hardware, and what wording prevents a
   handful of passing cells from being read as blanket coverage.
7. How conventional physics and asymmetric-tensor (`repos/asymmetric-tensor/`, subtree of upstream
   `cb149d3ba7d35b41749ba769be4ae56bf76b13db`) are held to the same rule, including when the upstream supplies
   no route to the observable, or supplies one only through parameters tuned on the same data.
8. What relabelling on ratification is allowed to do: it may change labels; it should not force measurements to
   be redone. What must each receipt record now so that any plausible revision of the rule can be applied later
   without re-running?

## My prior (the orchestrator's; attack it)

- Not a single gate. A label attaches to a **receipt**: (case = observable × system × stated domain, method,
  frozen inputs, tolerance, reference). Coverage is reported as a matrix of cells, never as a count of passes.
- Evidence types are tracked as separate columns, never summed: `derivation` (formal or closed-form, conditional
  on stated hypotheses), `cross-check` (two independent codes agree under one model; says nothing about nature),
  `reproduced` (agrees with a reference that the inputs or method selection could have seen), `fitted`
  (a parameter was tuned to this target or to data that determine it), `predicted and tested` (inputs, method,
  tolerance and reference frozen in a commit that precedes the comparison commit; reference not in the
  dependency closure of the inputs; inside tolerance), `open` with a mandatory reason code (`missed`,
  `too-uncertain`, `unmeasured`, `no-route`, `not-run`, `prereg-violated`).
- I expect the hardest part to be the dependency audit: nearly every "first-principles" atomic calculation uses
  CODATA constants adjusted against hydrogen spectroscopy. My prior is that H 1S–2S can therefore only ever be
  **reproduced** with CODATA inputs, and the genuine tests are differences and transfers (H→D isotope shift using
  a radius difference from muonic atoms, or predicting D 1S–2S from H 1S–2S plus mass ratios from Penning traps).
- Tolerance: declared per receipt as max(k × reference uncertainty, method's declared theory uncertainty), with a
  separate, also preregistered, "use" accuracy target; a result can be "inside method uncertainty but short of the
  use target", which is reported as such rather than as solved.
- A domain is "solved to accuracy ε at cost C" only when a method frozen before seeing the holdout meets ε and C
  on every case of a declared holdout drawn by a stated rule, and the statement always carries its ε, C, roster
  and date. I would not use the bare word "solved" anywhere without those qualifiers.
- Both theories go through the same receipt template; "no route" is a first-class outcome for either.

## Hard constraints

- Agents do the work; the human ratifies. Rules must be mechanically checkable from git history and receipts.
- Available hardware: cake (M4 mac mini), tosh (i7-7700K, GTX 1080, 32 GB), gold (M1 Air, last resort). No
  cluster. Portable C99/NumPy baselines; gas (abstract operation count) and wall time both recorded.
- Never invent a measurement or citation. Published values carry source, edition, uncertainty.
- Keep conditional mathematics, fitted numbers and independent tests apart for both theories.
- The definition must not need rework of measurements if the human later changes labels or thresholds.
- Starter roster and order are in the task file (¹H, ²H, ³He, ⁴He; one-electron line → isotope differences →
  second electron → nuclear properties). The first milestone is: replay H 1S–2S, freeze inputs and tolerance for
  D without using its line or a radius extracted from it, predict it, report the isotope shift.

## Evidence available

- `.tasks/task-nuclear-define-solved.md` (seed rule and game plan), the other `.tasks/task-nuclear-*.md`.
- `repos/asymmetric-tensor/README.md` and `docs/` (the upstream's own separation of formal results from physical
  claims), `repos/asymmetric-tensor/Nuclear Geometry/` (a manuscript and Python scripts for nuclear binding
  energies and radii; check what is fitted there before answering item 7).
- Published practice you can cite: CODATA adjustment (which data determine R∞ and r_p), AME2020 mass evaluation,
  preregistration practice in other fields, blind analyses in particle physics.

## The answer must contain

1. The definition (≤ 150 words) and the label table (label, necessary conditions, what it does NOT claim).
2. A decision for each edge case in item 2, one line each.
3. The preregistration protocol as a numbered checklist an agent can follow and a reviewer can verify with
   `git log`.
4. The tolerance rule and the independence/dependency-audit rule, with the H 1S–2S and D 1S–2S examples worked.
5. The domain-level rule and the exact sentence template for a coverage claim.
6. The list of fields every receipt must record so later relabelling needs no re-run.
7. A five-line ratification proposal for the human: the choices they are actually making, with the recommended
   option first.
8. What would falsify this standard (signs, after the pilots, that it is too strict, too lax or unworkable).



===== CONTEXT FILE .tasks/task-nuclear-define-solved.md =====
---
id: task-nuclear-define-solved
level: low
status: in-progress
blocked_by: ["task-needs-attention-2026-12-06"]
---

# Define what “solved” means for an atomic or nuclear problem

Proposed acceptance rule to ratify: a case is solved for a declared observable,
input domain and use when its answer is reproducible, meets a tolerance or
uncertainty criterion fixed in advance against independent evidence, and has
documented assumptions and failure modes. Accepted answers may be a value, a
range, several equivalent solutions, or a distribution, as appropriate.

Track formal derivation, numerical agreement, and independent prediction as
separate evidence. A lookup or fit can pass a reproduction case. Predictive
credit requires measurements excluded from fitting and method selection.
“Underdetermined” is a valid reported outcome if the measurements cannot
distinguish candidates. Track coverage by observable and domain so a handful
of passing examples cannot be read as blanket coverage.

## Seed game plan (from the 2026-12-06 planning conversation; the intent holder liked the progressive shape)

Solve one aspect of a small "starter" set at a time, then widen: one case to get a calculation working, the same
observable across the roster to test transfer, then a new observable on the same familiar cases.

Starter roster: ¹H, ²H, ³He, ⁴He (as atoms, ions or bare nuclei, to vary one piece of physics at a time).

1. One electron, one line: 1S–2S in H, then D, then ³He⁺/⁴He⁺ where an independent measurement exists.
2. Isotope differences: the H–D shift, and the helium isotope shift where data permit (absolutes can agree while
   the much smaller difference is wrong).
3. Second electron: first ionization energy of neutral ⁴He, then the ³He–⁴He difference.
4. Properties of the nucleus itself: deuteron binding energy, then ³He/⁴He binding energies and charge radii.

Cells with no meaningful observable or no independent measurement are recorded as open tests, not passes or
failures. Before each run, freeze the exact quantity, permitted inputs, reference and uncertainty, accuracy target
and compute budget (gas and wall time). Labels: **reproduced**, **fitted** (no predictive credit for that target),
**predicted and tested** (inputs and tolerance fixed before comparison, independent measurement, inside tolerance),
**open** (missed, too uncertain, unmeasured, or no applicable prediction; say which). Run the conventional model and
asymmetric-tensor on the same observable and reference; an input taken from measurement (e.g. a radius) earns no
credit for predicting it. A round is complete when every applicable starter cell has a replayable result or a
documented gap; a domain is solved to a stated accuracy only when a frozen method meets preregistered accuracy and
cost targets on independent cases. Then: one well-measured unstable light nuclide; blind inverse tests; and, for
new stable nuclides, a historical blind test with a frozen data cutoff, defining "stable against what" first.
First milestone: replay hydrogen 1S–2S, freeze inputs and tolerance for deuterium without using its line or a
radius extracted from it, predict it, and report the isotope shift (related evidence, not two independent wins).

Done when the intent holder ratifies or revises this rule, including whether
`solved` is a single gate or separate claims for those evidence types. Record
the decision in the solution-document standard.



===== OTHER SIDE'S PLAN =====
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