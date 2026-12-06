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
## Definition — UNRATIFIED v0.1

“Solved for this use” means a named method produces a replayable answer to a specified question, passes a test against held-out physical evidence at an accuracy fixed in advance, and meets the declared compute budget. The unit is a **receipt**: system, state, observable, domain and use × method revision, inputs, reference, acceptance test and budget. A value, interval, distribution or set of indistinguishable answers can be appropriate; the contract must say how it is scored. Derivation, agreement between implementations, and agreement with nature are separate claims. A completed task can deliver a fit, a miss or a documented gap without solving the case. Coverage is a matrix, not a pass count.

### Labels and assignment

| Label | Necessary conditions | Does not claim |
|---|---|---|
| **Derived** | Named conclusion, explicit hypotheses and checkable derivation; distinguish analytic argument from machine-checked proof at an exact revision. | Hypotheses hold in nature. |
| **Cross-checked** | Independently implemented algorithms for the same mathematical problem agree under a frozen numerical test. Two wrappers around one solver do not qualify. | Measurement agreement. |
| **Fitted** | Empirical test passes, but the target or an equivalent datum entered parameter estimation, locally **or upstream**. | Independent test of that target. |
| **Reproduced** | Empirical test passes by lookup, replay or exposed comparison, without target fitting. | Predictive credit. |
| **Predicted and tested** | Empirical test passes; freeze, dependency audit and holdout checks below pass. | Historical priority, other observables or affordable execution. |
| **Open** | No valid empirical pass. Record all applicable reasons: `missed`, `too-uncertain`, `unmeasured`, `no-route`, `not-applicable`, `not-run`, `audit-incomplete`, `prereg-violated`. | That a missing test refutes a method. |

First two labels are independent flags. Assign exactly one empirical label: invalid registration or missing evidence → open; failed test → open; otherwise fitted before reproduced before predicted-and-tested, using the conditions above. Preserve fit/exposure flags even for misses. Cost is a separate pass/fail/unknown field; exceeding it does not erase a scientific result.

**Eight decisions**

1. H line entering the constants adjustment → **fitted (upstream adjustment)** if inside tolerance; the calculation replays spectroscopy, but the constants are not independent.
2. Muonic/scattering radius → electronic line is **eligible for prediction**, conditional on that radius and a clean extraction; no credit for predicting the radius.
3. Analytic result versus independent numerical solver → **cross-checked**, possibly also derived; no empirical pass.
4. Potential calibrated to deuteron binding → **fitted** for that energy, even if another code evaluates the potential.
5. Zero-parameter miss → **open: missed**; retain signed residual and the failed prediction.
6. Tolerance chosen after comparison → **open: prereg-violated**; publish the exploratory agreement.
7. Verified Lean identity → **derived** under its listed hypotheses; no empirical result.
8. Indistinguishable inverse candidates → report **underdetermined** as the answer, not a new evidence label. It can pass a frozen set-valued test against held-out truth with a size/abstention penalty; it cannot pass a unique-identification requirement.

### Registration an agent can verify

1. A reference custodian commits case roster, reference editions/row IDs, salted commitments to withheld data, family IDs and selection rule. Separate development from scoring data. Record prior exposure, including upstream method selection. Public-data tests are retrospective holdouts, never forecasts of a new measurement.
2. Commit **F**: executable method, input allowlist and dependency graph, preprocessing, omitted effects, metric, uncertainty rule, accuracy, cost, seeds, exclusions and checker. An independent worker or timestamped append-only log acknowledges F. Git dates alone prove neither priority nor blindness.
3. On a clean checkout, run with only allowlisted inputs and no reference access. Commit **P** containing all unrounded outputs, including failures, before reveal. Witness P. Before reveal a bug fix requires a new witnessed F and P, retaining the originals and the target-independent bug evidence.
4. Commit **R**: reveal, verify commitments, score every registered cell. Review `git log --first-parent` and `git merge-base --is-ancestor` for F→P→R; verify distinct commits, manifests and witness records. Undeclared access, substitutions, dropped cases or result-driven edits invalidate prediction. After reveal an unchanged replay checks reproducibility; a changed method needs a fresh holdout.

### Accuracy and independence

For scalar pilots, freeze an absolute use tolerance \(\epsilon\) in physical units (or freeze the relative denominator). With reference \(r\), point prediction \(p\), and reference expanded uncertainty \(U_r\) (default twice published standard uncertainty), require **\(|p-r|+U_r\le\epsilon\)**. This tests delivered point accuracy, not the theory’s uncertainty model. \(U_r>\epsilon\) means insufficient reference resolution. Separately report consistency with the method’s independently justified uncertainty using the covariance of \(p-r\), including shared calibrations and bounded truncation errors. Inflating theory uncertainty cannot buy a pass. For non-scalar outputs freeze an executable score and threshold instead. A portable baseline can pass a coarse spectroscopy use while missing precision spectroscopy; never loosen the latter after the run.

Audit both sides to **primary measurement IDs**, with cited edges for adjustments, derived differences, extractions, training and model selection. Hold out the target-bearing observations and their aliases, not merely the final table row. Common nuisance calibrations require covariance, not automatic disqualification. Unknown ancestry blocks predictive credit.

* **H replay:** [CODATA 2022, Mohr et al. (2025), Table 11](https://arxiv.org/html/2409.03787) includes H 1S–2S (A6/A7) and the D–H shift (A5). Using the joint adjustment's \(R_\infty\) leaks H; adding recoil and QED does not remove that edge. This is edition- and datum-specific, not “H can never be predicted.”
* **D transfer:** freeze the same line convention and predict \(\nu_D=\nu_H^{\rm measured}+\Delta_{\rm model}\), using separately audited mass ratios, radii and constants excluding D-line/shift information. Do not use the joint CODATA squared-radius difference: A5 largely determines it. If the D reference itself equals H plus the experimental shift, score the **shift innovation**, propagating shared H covariance; report the absolute D frequency as conditional, not a second win. Use a prediction worker not exposed to A5; this planning review inspected that table.
* **Binding:** audit all masses in the mass defect against the capture-gamma reference. CODATA §II.2 explicitly derives the **neutron** mass using deuteron binding; do not assert an AME2020 influence on a particular mass without its evaluation row.

Same rules for both frameworks. At subtree `cb149d3ba7d35b41749ba769be4ae56bf76b13db`, `Nuclear Geometry.tex:134` identifies Part I calibration on \(E_d,Q_d,r_d,a_{np}\); `trefoil_00_build_step12_bank.py:416,436` explicitly fits Part II on \(E_d,a_{np}\). Neither earns a binding prediction for D. Later nuclei need their own selection audit. `docs/verification.md` distinguishes proof verification from endorsement; absent a line-producing equation, record `no-route`.

### Coverage, receipts and pilot check

Require **at least two independent held-out measurement families on distinct cases**, one frozen method, every case on the predeclared finite test roster passing accuracy and both cost caps. This minimum tests transfer, not population reliability. No post-reveal exclusions. Report larger sampled domains as *tested on*, not solved throughout.

> “As of [date], [method@revision] solved [observable/use] on exactly [holdout roster; family IDs] to [ε/score], within [gas/schedule] and [wall-time statistic/cap] per case on [host/backend]; [development, missing and untested cells] are outside this claim.”

Archive contract/schema and policy versions; all F/P/R artifacts, witnesses and attempts; equations, assumptions and failure modes; source editions, rows, units, conversions, uncertainties, covariance and audit edges; full-precision inputs, outputs, samples/candidate scores, reference and residuals; code/data hashes, command, environment, precision, seeds, checker and proof logs; operation histogram, gas schedule, setup and individual cold/warm timings, host, threads and budgets. Relabel from immutable evidence; a newly required unrecorded fact is **unknown**, never retroactively preregistered.

**Cheapest first step:** classify H A6 and the upstream D-binding fit on paper before running either solver. Then replay H on cake/tosh, freeze D, report D and shift, extend to helium ions, second electron, then nuclear properties. Reject or revise the standard if either fit gains prediction credit (too lax), a documented clean transfer fails solely for sharing a canceled calibration (too strict), or two agents cannot independently regenerate labels and changed-threshold scores from pilot receipts (unworkable).

**Ratify or amend — recommended choices first:**

1. Receipt-level evidence columns, not one solved flag per nucleus.
2. Count upstream target adjustment as fitted; require witnessed holdout for prediction.
3. Use-fixed accuracy gate; theory consistency reported separately.
4. Two independent held-out families minimum; exact roster and both cost caps mandatory.
5. Preserve raw evidence; version labels without rewriting history.

VERDICT: PROPOSAL