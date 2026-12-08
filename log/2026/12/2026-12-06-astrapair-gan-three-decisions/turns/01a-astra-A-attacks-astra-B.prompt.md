You are side A (astra-A); the other side is astra-B.

ROLE: attacker. Below is the QUESTION and the OTHER SIDE'S current plan. Attack it, quads-prep style:
1. Falsification: facts, files or published measurements that contradict it (check them; cite them).
2. Stress test: what-ifs and edge cases that break it (be creative, then judge which are real).
3. Practical and stakeholder audit: will it actually run on the available hardware and budget, and will the intent
   holder accept it? Name unstated fears or trust objections if they would sink it.
Rank objections as BLOCKING (the plan is wrong or unsafe to act on until fixed) or MINOR. Say what the plan gets
right too, briefly. End with exactly one line: VERDICT: BLOCKING  or  VERDICT: NO-BLOCKING-OBJECTIONS

Repository root: /home/tom/Work/tries/2026-12-05-assembly-code-wt/nuclear. Run directory (read-only for you): log/2026/12/2026-12-06-astrapair-gan-three-decisions.

Your final message must contain your complete reply; it is saved verbatim.


===== QUESTION =====
# Eliminate options on issues 1–3; recommend one executable policy

Prior: rapid retrospective exploration is valuable, but replay is not physical
validation. A reproducible version pin matters more than an update timer. A
synthetic fixture can falsify code; it cannot certify a measured holdout. Do
not assume this prior wins. Use independent blind sides (both Astra, no Fable).

Decide jointly: what counts as solved, how to track upstream, and what to do
without an admissible held-out optical measurement. Compare the actually
plausible packages, including event-triggered versus scheduled checks,
checking versus importing, temporal or retrospective holdouts versus blind
acquisitions, continuing separate exploration versus reducing the scientific
claim. Make the selectors operational. Include strongest counterexample,
cost, reversibility, evidence label, and change-of-decision trigger. Pick
one policy now; do not punt choices back to Tom. Explain genuine conditional
ties rather than manufacturing consensus. Cite real scientific guidance with
stable URLs and distinguish its requirements from project-specific choices.

Read the [working decisions](../working-decisions.md), [solution standard](../solutions/v1/template.md),
[published-data search](../inference-sources/balmer-lamp-search.md), upstream
update task, ratification task and held-out task. The census and code replays
are documented; no prospective SOTA win or qualifying acquisition exists.
Constraints: no push, recurring job, external spending or outside contact;
no invented evidence, no unilateral ratification, no silent cancellation of a
measured-test requirement. Favor expected discriminating evidence per wall
minute, not novelty at the expense of controls. Spell out what can take
effect now, what would actually close each issue and what remains open.



===== CONTEXT FILE nuclear/working-decisions.md =====
# Working decisions — UNRATIFIED

These are the lane's provisional choices, not `tools/gan` final audits. The two
paired runs at `3c23185` ended during attacks. At the intent holder's request
Astra continued from those transcripts without a Fable reply.

## What we will claim

Source: `log/2026/12/2026-12-06-1520-gan-*/`, then Astra xhigh continuation
`ses_db2d82c39ffeYTZb4Q6L8zjdtZ`. Follow Astra on the **uncertainty of the
difference**, since testing a residual against a larger theory error would
otherwise reward less precise methods. Given a frozen use tolerance ε, signed
residual d, and margin U (twice the joint standard uncertainty of d plus
justified absolute bounds, without double counting), pass if |d|+U ≤ ε,
miss if |d|−U > ε, otherwise unresolved. Unknown U cannot certify a pass.

Keep derivation, same-model cross-check, target adjustment, exposure, accuracy,
and resource caps as separate fields for each case × method × attempt. A fit
can miss. A known-data replay can agree without predicting anything. For public
retrodiction audit all inputs, reductions, model and threshold selection;
reserve blind credit for external evidence that output preceded disclosure.
Register the contract and implementation before comparison, preserve failures,
and count shared target observations once. A git timestamp proves neither
ignorance nor independent data.

Do not resolve the proposed two- versus ten-group domain minimum by fiat:
say “passed on [enumerated cells, independent groups, precision and caps]”
and name missing or failed cells. No generic “solved” or predictive label.

H 1S–2S with CODATA-adjusted R∞ is a calibration replay. For D the isotope
shift and the sum of that shift with a measured H frequency do not supply two
tests. Even a muonic radius can depend on electronic spectroscopy through
the theory used to extract it. Trace each edition to observations before
claiming target exclusion. The public reduced-mass comparison is exposed.

## Meter calibration only

Source: `log/2026/12/2026-12-06-1522-gan-*/`, then Astra high continuation
`ses_db2d82c24ffe7sPp9Aux2HIht2`. Follow Astra's single finite-difference
ground-state workload rather than ranking three solvers: it exercises loops,
division, precision, a pivot guard and a missing-level branch on six known
inputs without requiring a physical measurement.

Count executed binary64 source additions, subtractions, products and comparisons
at 1 each, explicit FMA 2, divide/sqrt 4, exp/log/sin/cos/general real power
32. Store distinct primitive counts. Binary32 half price; ≤64-bit integer
data arithmetic/bit operations 1. Negation, abs, conversion, control, ordinary
memory, I/O and meter overhead omitted. Charge problem-specific setup/tables
separately; opaque library work has no exact total. No clock is converted to gas.
Store cold time and warm trials from unmetered execution. W0 is a retrospective
test of numerical accuracy and cost, **not** a ranking or physical prediction.
Cross-host parity and all proposed costs remain to be verified.



===== OTHER SIDE'S PLAN =====
**Choose scoped claims, event-triggered checks, and a separate exploration lane.** Use the V1 receipt provisionally. Keep the measured optical test open but spend no more time rescoring known Balmer rows. This policy can govern the next attempt without closing any issue, installing a job, contacting anyone, or changing a historical receipt.

### 1 — Say what passed, not that a nucleus is “solved”

Use one row per **case revision × observable × method × attempt**. Freeze the use, cells, permitted inputs, reference bytes or sealed selection procedure, output form, tolerance, comparator and inclusive gas/wall caps before comparison. Record derivation under assumptions, independent same-model check, target adjustment, exposure, registration, replay, accuracy and cost separately. A derivation need not wait for a measurement to be correct under its assumptions; a useful empirical method need not have a first-principles derivation. Neither warrants a blanket physics claim.

For a scalar, use \(d=p-r\), \(u_d^2=u_p^2+u_r^2-2\operatorname{cov}(p,r)\), and \(U=2u_d+\sum B_i\) with justified, nonduplicated residual bounds. Pass if \(|d|+U\le\epsilon\); miss if \(|d|-U>\epsilon\); otherwise unresolved. Unknown covariance needs a justified bound, not substitution of zero. Missing uncertainty cannot certify a pass. For sets or distributions use the frozen native comparator, not distance to a favored point. A missing route is not a numerical miss. Keep every attempt.

Report **“passed on these cells, at this precision and cost, against this evidence.”** Registered accuracy requires intact registration and independent replay per the [V1 template](../../../../../nuclear/solutions/v1/template.md). Independent physical-test credit additionally requires lineage excluding the target from inputs, calibration and selection; blind credit requires evidence of output before truth disclosure. Count shared acquisitions once. Neither two nor ten groups implies domain coverage. Compare cost-to-target only among methods that meet the same target and applicable caps, charging setup; beating a cheap control is not beating SOTA.

The strongest case for one binary gate is a deployment decision: a consumer either can or cannot use the answer. Give that consumer a conjunction of its frozen requirements, **derived from** the row, not substituted for it. The deuteron pilot already distinguishes a successful fitted reproduction from a conventional calculation with host parity but no certified lowest eigenvalue. A single “solved/not solved” discards both lessons. **Close #1** only upon recorded intent-holder ratification or amendment in the task and solution standard. Reassess old facts append-only; no later rule restores blindness.

### 2 — Check when a decision depends on freshness; import only a reviewed SHA

For an old receipt, use its old pin offline. Before freezing a **new upstream-dependent case**, asserting “current upstream,” or acting on a reported relevant correction, run `tools/subtree-pull --dry-run`. Record UTC, imported and fetched full SHAs, affected paths and disposition. This fetch updates a local ref, not HEAD or the vendor tree. If unavailable, label freshness unknown; historical work can continue. If no equation, executable, input, attribution or missing route relevant to the intended case changed, **do not import**.

If relevant, inspect the actual diff, including prose: `cb149d3` → `d2bda8d` changed claims while the six nuclear scripts kept their blobs. Between attempts, require a clean `git status --porcelain` and `git merge-base --is-ancestor "$OLD" "$REVIEWED"` success. Use `git subtree merge --prefix=repos/asymmetric-tensor "$REVIEWED" --squash` locally; abort on conflict. Do not review one dry-run SHA then blindly invoke the no-argument wrapper: that invocation fetches again. Verify `HEAD:repos/asymmetric-tensor` equals `"$REVIEWED^{tree}"`; record the local commit and run affected comparisons as **new attempts**, retaining the former pin. A dirty skip is not an import even if the wrapper exits zero.

The [update task](../../../../../.tasks/task-nuclear-asymmetric-tensor-updates.md) documents `37cc9ff` importing `d2bda8d83b861568d0b79c8ab5d3c7d25769c766`, tree equality and a no-change dry run. That is procedure evidence, not proof of today's remote tip. Weekly or daily **checks** can beat event checks if a correction must be detected while nobody is using the repository. There is no such latency requirement now. With the same observed SHA before use the scientific result ties; scheduling adds idle fetches, auto-import adds review and regression costs. If a detection deadline is adopted, recommend an authorized check interval no longer than that deadline, still not automatic merges. **Close #2** when the owner records event cadence as the replacement for the recurring-pull requirement, alongside command, last pin and verified procedure; otherwise the original task remains open.

### 3 — Narrow today's statement, not the parent requirement

The [inverse receipt](../../../../../nuclear/cases/balmer-inverse-v1/receipt-v1a.md) has eight reserved synthetic rows, seven distinct inputs, and four exposed catalogue rows. Labels: **synthetic conformance** and **exposed rank check**. The [source search](../../../../../nuclear/inference-sources/balmer-lamp-search.md) is a focused negative search, not proof no measurement exists. Curtis’s measured wavelengths precede his series fit but the observations enter that adjustment. Romero Castellanos used independent Hg calibration, but neither paper establishes the required vacuum reduction and center uncertainties; FWHM is not one. No substitute scorer row.

Reopen intake on a concrete acquisition or authoritative reduction. Select the first eligible source by the recorded year/author rule, never by residual. Require group identity, stationary neutral-protium emission, independent family labels, calibrated vacuum centers or certified conversion, zero point, center standard uncertainties, bounded shifts/drift/rounding, and independence from fitted and evaluated inputs. In a new registered run bind input and separate truth, feature rules, scorer, caps and exposure before scoring. Retain the 0.100 nm predicate and common-offset stress; report wrong, absent, ambiguous and inconclusive results as readily as correct robust singletons.

A later publication date alone does not exclude an old observation re-reduced in a new edition. A temporal test must freeze the cutoff for **all** inputs and method choices and audit acquisition ancestry. A qualifying public archive can tie a new acquisition for the narrower question “does this fixed method work on a separately acquired group?” and cost less. Label it retrospective. For the stronger blind claim require independent custody or other external evidence binding output before first truth disclosure; neither local Git order nor acquiring a new frame establishes that alone. Exposure is irreversible. **Close #3** on an admissible executed measured receipt, even a miss, or record explicit owner revision of parent scope as *superseded, not validated*. Do neither now.

**Cheapest first action:** use the retained cake outputs as a source-consistency control. Module 00 line 5 prints bare \(Q_d=+0.0098\) fm²; Module 01 line 38 prints \(+0.2858\) as calibrated; the newer monograph line 861 calls \(+0.2858\) a two-input prediction. This already rejects attributing the printed monograph value to that Module 00 replay. It does not decide which model agrees independently with nature. No new solve is needed. For subsequent exploration require a named competing explanation, matched conventional control, and two possible outcomes that change the next action; take the least wall-time test including preparation and review. Stop if neither outcome changes a decision. I inspected the records; shell execution was denied, so I did not independently rerun them.

**Guidance versus policy:** [NIST TN 1297 (1994), Appendix A](https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty) includes covariance; [§6](https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty) explains why factor two does not universally imply 95% coverage. [COS preregistration guidance](https://www.cos.io/initiatives/prereg) distinguishes planned tests from exploration and calls for disclosure of prior access to existing data. [FORCE11’s software citation principles (2016)](https://doi.org/10.7717/peerj-cs.86) call for specificity about the version used. Our guard band, optical tolerance, witness rule, receipt graph and fetch triggers are project choices, not mandates from these sources.

VERDICT: PROPOSAL