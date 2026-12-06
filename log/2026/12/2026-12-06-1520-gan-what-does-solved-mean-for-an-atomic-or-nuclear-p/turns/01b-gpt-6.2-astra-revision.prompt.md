You are side B (gpt-6.2-astra); the other side is fable.

ROLE: reviser. Below is the QUESTION, YOUR current plan, and the OTHER SIDE'S attack on it. Produce your
complete revised plan (it must stand alone; it replaces your previous one). Before it, a short ledger: each
objection -> conceded / rebutted (why) / fixed (how). You may adopt the other side's ideas. End with the line:
VERDICT: REVISED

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



===== YOUR PLAN =====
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


===== OTHER SIDE'S ATTACK ON YOUR PLAN =====
## Attack on side B's plan (v0.1)

**What I checked.** The plan's repository citations are accurate: `Nuclear Geometry.tex:134`, `trefoil_00_build_step12_bank.py:416,436`, `docs/verification.md`. Its CODATA 2022 citations are accurate too (arXiv:2409.03787 HTML, fetched 2026-12-06): Table 11 items A5/A6/A7, §II.2 neutron mass, eq. 69. I also read CODATA Table 16 and arXiv:2212.13782v5 (RMP 96, 015001). Arithmetic is float64 from CODATA 2022 constants. Not checked: git history (shell denied), He⁺ 1S–2S measurement status and AME2020 rows (web search returned HTTP 402). `repos/AGENTS.md` is empty.

**What the plan gets right.** Receipt as the unit, with derived and cross-checked as flags beside one empirical label. H replay as fitted upstream: CODATA lists A6/A7 as inputs and adjusts additive theory corrections δ_th. Scoring the shift, not the absolute D line. Barring the joint r_d²−r_p² (eq. 69: "mainly" A5). The careful AME wording. Cost kept apart from science.

### BLOCKING

**B1. The pass gate ignores the prediction's own uncertainty, and the first milestone breaks it.** The plan's "worked" D example has no numbers. With them, using the leading size coefficient 1.369 MHz/fm² for 1S–2S and U_r = 30 Hz:

| Target-free radius edition | r_d²−r_p² (fm²) | 1σ input uncertainty on the shift | Residual vs A5-implied 3.82036(41) |
|---|---|---|---|
| μH 2013 + μD 2016: 0.84087(39), 2.12562(78) | 3.8112(34) | 4.6 kHz | 12.5 kHz |
| CODATA 2022 rerun excluding A5: r_d = 2.1266(13), with complete-adjustment r_p | 3.8156(56) | 7.7 kHz | 6.6 kHz |
| RMP 2024 eq. 120: 0.84060(39), 2.12758(78) | 3.8200(7)(30) | 4.6 kHz | 0.5 kHz |

Under `|p−r|+U_r ≤ ε` this gives four failures:

- **The label follows the edition, not the physics.** At ε = 20 kHz all three pass, at 10 kHz two, at 5 kHz one.
- **A pass the inputs cannot support.** At ε = 1 kHz the 2024 edition passes with a 4.6 kHz input uncertainty. That is luck labelled "predicted and tested". The plan guards only the reference side (U_r > ε).
- **The outcome is visible before freezing.** RMP 2024 prints its own comparison with the electronic value ("perfect agreement", eqs. 120–121). One frozen F cannot detect an agent choosing that edition.
- **ε has no anchor.** No downstream use of a hydrogen line exists in this repository. Reduced-mass Rydberg scaling alone misses the shift by 12.7 MHz, so at ε ≥ 13 MHz a method with no nuclear size and no QED earns the top label.

Fix, four lines:

1. F declares U_p (numerical, propagated inputs, named omitted terms). Require U_p + U_r ≤ ε, else `too-uncertain`, decided before reveal. A larger U_p makes passing harder, so "cannot buy a pass" survives.
2. Every target-free edition of a material input is registered and scored; the cell shows each.
3. A declared null predictor must fail at ε, or the label is capped at reproduced.
4. ε comes from a fixed ladder in the standard and attaches to the case, so both theories face the same ε. The plan's unit puts "acceptance test" on the method side.

**B2. "Predicted and tested" requires conditions no agent can meet or verify.**

- **Salted commitments to withheld data.** Every starter reference is a printed table row; A5 appears in CODATA Table 11. Nothing is withheld.
- **"A prediction worker not exposed to A5."** Hosted models have seen it in training, and exposure is invisible to `git log`. The plan concedes its own review "inspected that table".
- **Witness.** `tools/` holds only `gan`, `gold-slot`, `ilk-remote`, `subtree-pull`. `AGENTS.md` leaves pushing to the human, so no external timestamp exists. A second agent's acknowledgement in the same repository adds nothing beyond ancestry.

So either no pilot cell can ever earn the label, or it is granted by waiving conditions, which is a judgment call. The plan itself says public-data tests are "retrospective holdouts, never forecasts", then gives them the forecast label.

Fix: split the label.

- `retrodicted`: public reference. Protection is structural: clean material inputs, a knob inventory, the method hash frozen before any comparison on that reference cluster, null fails, all editions scored.
- `predicted`: reference unavailable to every agent at freeze (human-held, synthetic-blind, or published after a human-pushed freeze).

Checks reduce to `git merge-base --is-ancestor`, an empty `git diff F R -- method inputs contract`, and no earlier compare commit for that lineage and cluster. Keep commitments only for genuinely withheld data, such as blind inverse tests.

**B3. The dependency audit is binary, with no materiality threshold.** The plan says "constants excluding D-line/shift information" and "unknown ancestry blocks predictive credit", yet also "common nuisance calibrations require covariance, not automatic disqualification". Nothing separates the two. In a joint least-squares adjustment every constant is formally downstream of A5; CODATA says A5 links the μH and μD theory. Strictly applied, CODATA R∞, α and m_e/m_p are barred and the agent rebuilds constants from primary papers. Otherwise the rule is waived by judgment.

The leaks are tiny:

- R∞ (1.1e-12) moves the shift by 0.7 Hz.
- CODATA's own no-muonic-data R∞ differs by 1.1e-11, which is 7 Hz.
- m_e/m_p (1.7e-11) moves it by 11 Hz.

The same binary rule makes the H replay "fitted" at every tolerance. At rungs far coarser than R∞'s precision that contamination is immaterial, and the replay could be a genuine retrospective test of the Lamb-shift terms (it needs a pinned clean R∞ from other transitions; unverified here).

Fix: a contaminated input is admissible only if a cited target-free determination exists with |∂p/∂x|·2u_free ≤ ε/10. The test must use u_free, not the adjusted uncertainty. CODATA's r_d²−r_p² uncertainty of 0.00041 fm² maps to 0.56 kHz, which looks immaterial at ε = 10 kHz, yet that number is the target itself.

**B4. Receipts omit the facts the likeliest revisions need.** The plan says a newly required unrecorded fact is "unknown, never retroactively preregistered". Its field list lacks:

- per-input ∂p/∂x, with the target-free alternative and u_free;
- U_p components frozen in F;
- the null value;
- outputs for each registered input edition;
- publication dates of the reference and the inputs;
- a classified inventory of literals and discrete choices.

Adopting any of B1–B3 after the pilots would therefore force re-runs, and a re-run cannot be preregistered again. That breaks the hard constraint that relabelling must not redo measurements. Recording these now costs a few finite-difference runs.

### MINOR

- **M1. Domain rule at n = 2.** Two passes with zero failures bound the pass rate only above 0.05^(1/2) = 0.22. The template's main verb is still "solved", which is the "handful" the task fears. Use "passed on" below about ten independent clusters and print the bound. "Family" is also undefined: A5, A6 and A7 are all MPQ, and CODATA gives r(A6,A7) = 0.7069. Define a cluster as references sharing a primary measurement or campaign.
- **M2. The item-7 audit stops at A = 2.** The "untuned A ≥ 3" results carry selection exposure without fitting:
  - two ⁴He solvers, −25.951 MeV (−8.3 %) and −28.262 MeV (−0.19 %), at `.tex:1451`;
  - Π⁺ "restored" because pure Wigner attraction "falsely binds" ⁵He, at `.tex:1452`;
  - empirical literals `MU_P_EMP`/`MU_N_EMP` (`trefoil_00:53`, used at `:446`) and `RE2_N = -0.11699` (`:52`, used at `:420`, provenance unstated).

  Add a `selection-exposed` flag distinct from `fitted`, and give each solver its own receipt.
- **M3. Misses are filed under `open`.** A preregistered miss sits beside `unmeasured` and `not-run`, which invites re-running until it passes. Make `missed` top-level and permanent. Also state that a lineage is burned for that reference cluster: "a fresh holdout" does not exist on a four-nuclide roster.
- **M4. Ratification line 2 bundles two decisions.** Upstream-fit counting and the witness requirement should be separate choices.
- **M5. No rung is named for the conventional baseline.** A portable code omitting deuteron polarizability carries a bias of roughly 19 kHz on the shift (from memory, unverified). The first honest rung is probably near 100 kHz, where the 5.23 MHz size term is tested at about 2 %. The plan should say this instead of leaving ε open.

VERDICT: BLOCKING