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
### Objection ledger

- **A squash trailer is not an archive — conceded and fixed.** A force-push followed by a dry run can leave a cited commit unreachable, even while the local calculation still replays. Retain evidence refs before fetching; verify a portable bundle when transferring a receipt.
- **A valid measurement may be invalid scorer input — conceded and fixed.** Register a component-by-component reduction and test that the scorer evaluated it. Exit zero, exact replay and even a nonempty candidate set do not prove that the true family was identified.
- **The upstream parent still requires recurring updates — conceded and fixed.** Closure requires an approved amendment in both parent and child, not merely a note beside the pull command.

### Revised policy

**Report scoped results now, check upstream at decision points, and keep the measured optical test open.** Stop rescoring unchanged evidence. No issue closes today; this recommendation neither ratifies a standard nor authorizes a push, recurring job, purchase or outside contact.

**1 — Say what passed, for which use.** Apply the [working decisions](../../../../nuclear/working-decisions.md) and [V1 standard](../../../../nuclear/solutions/v1/template.md) provisionally. Before comparison freeze the case, cells, observable, inputs, authorized reference bytes or sealed selection procedure, use tolerance, comparator and resource caps. Bind implementation, recipe and artifact roster. Record derivation under assumptions, independent same-model check, target adjustment, exposure, registration, replay, accuracy, gas and wall time separately per attempt. Preserve failures and gaps; a missing reference is not a numerical miss.

For \(d=p-r\), use \(u_d^2=u_p^2+u_r^2-2\operatorname{cov}(p,r)\) and \(U=2u_d+\sum B_i\), counting each contribution once. Bound unknown correlation conservatively or withhold a pass. Pass if \(|d|+U\le\epsilon\); miss if \(|d|-U>\epsilon\); otherwise unresolved. Use a frozen native comparator for sets or distributions. Registered accuracy requires intact registration and independent replay. Count shared observations once: a measured isotope shift and an absolute frequency constructed from that shift are not two tests.

Report **“passed on [cells, independent groups, precision, caps]”**, listing gaps. Neither two nor ten groups establishes an unspecified domain. A fit can pass reproduction without predicting its target. Where a deployment needs yes/no, require the conjunction of *that use’s* frozen requirements. Compare methods only at matched accuracy, inputs, controls and charged setup; no prospective SOTA win is established. **Close [#1](../../../../.tasks/task-nuclear-define-solved.md)** only when the intent holder ratifies or revises the rule and the decision is recorded in the task and standard. Append reassessments; they cannot restore registration or blindness.

**2 — Preserve first, check second, import selectively.**

1. For historical replay, use the receipt’s pin offline. For a temporal test, give the selecting analyst only verified cutoff-era artifacts; freeze method, reductions, selection and stopping before revealing later evidence. Audit prior access and observation ancestry. A later paper may reuse earlier measurements. Keep current-review logs out of selection; if already exposed, label the result **exposed historical reconstruction**.
2. For a current-upstream claim, review before freezing the case, asserting freshness or acting on a relevant correction. Serialize reviews. Before advancing the fetch ref, retain the old tip and all available cited upstream commits. For each verified full commit `U`, set `E=refs/evidence/asymmetric-tensor/$U`; if absent, `git update-ref "$E" "$U" ""`; if present, require its exact value to be `U`. Never overwrite a mismatch ([Git 2.46.0](https://git-scm.com/docs/git-update-ref/2.46.0)). Run [`tools/subtree-pull --dry-run`](../../../../tools/subtree-pull), then retain the reviewed commit the same way before relying on it. Record UTC, full **imported, reviewed and actually used** IDs, relevant paths including prose, and disposition. Fetch failure means freshness unknown. Custom refs cost storage for otherwise unreachable history; for transfer, include cited refs in a self-contained local bundle and verify restoration offline.
3. Even on “no change,” require successful, equal `git rev-parse --verify "$SNAP:repos/asymmetric-tensor"` and `git rev-parse --verify "$OLD^{tree}"` for the claimed local snapshot and import. Stage only verified frozen blobs. A missing upstream object warrants **local replay; upstream identity not independently reverified**. A mismatch blocks attribution and import.
4. Import only between attempts for a named change needed in an equation, implementation, input or claim. Require empty `git status --porcelain`, unchanged reviewed base, and successful `git merge-base --is-ancestor "$OLD" "$REVIEWED"`. Run `git subtree merge --prefix=repos/asymmetric-tensor "$REVIEWED" --squash` locally; abort on conflict and verify post-merge prefix equality. Never refetch mutable `main` for this merge. Keep old receipts; changed prose can merit reassessment without a run, changed numerical inputs or implementation require a new attempt.

The [update task](../../../../.tasks/task-nuclear-asymmetric-tensor-updates.md) records `37cc9ff` importing `d2bda8d83b861568d0b79c8ab5d3c7d25769c766`, tree equality and a no-change check. This is procedure evidence; I did not verify present reachability or the live tip. At the same revision scheduled and triggered checks tie scientifically. A deadline to detect corrections *while idle* would favor an authorized scheduled **check**, not automatic imports. **Close #2** only after the owner approves event cadence in the child and [parent](../../../../.tasks/task-nuclear-upstream.md), with command, pin and verified retention/check procedure recorded.

**3 — Keep the measurement requirement; narrow today’s claim.** The [receipt](../../../../nuclear/cases/balmer-inverse-v1/receipt-v1a.md) establishes synthetic conformance on eight rows (seven distinct inputs) and exposed rank checks on four catalogue rows. The [focused search](../../../../nuclear/inference-sources/balmer-lamp-search.md) admitted none: Curtis reused observations in a series adjustment; Romero Castellanos supplied neither certified vacuum centers nor their standard uncertainties. FWHM is not center uncertainty.

Resume intake on a concrete acquisition or authoritative reduction. Log the pool and exclusions; take the first eligible by publication year then author, never by precision or residual. Require stationary neutral-protium emission, independent family labels, feature rules, certified vacuum scale or conversion, zero point, center uncertainty, bounded residual effects and lineage excluding reuse in relevant fits and evaluations. An eligible archive can answer the same **separate-acquisition** question more cheaply than a new experiment. Label it retrospective and disclose access. Blind credit additionally requires external evidence binding output before first truth disclosure.

Before comparison map every significant correction, standard uncertainty and residual bound exactly once into scorer fields. [V1](../../../../nuclear/cases/balmer-inverse-v1/score.py#L145) accepts only residual calibration and rounding as bound keys. For hypothetical α with \(|d|=.040\) nm and \(s=.004\) nm, I checked that a separate `.006` nm source-shift bound moves the worst-offset sum from `.09800000145` to `.10400000145` nm, crossing `.100`. Do not omit or rename it: if V1 cannot represent it honestly, record incompatibility and freeze a compatible revision, not a replacement acquisition.

After admission, register a measured controller/verifier, anonymous input, separate assessor truth and output roster; the existing pair expects synthetic/catalogue lanes. On `tosh` use `python3 -I score.py --regime adjusted_constants`, `report: full`, frozen sandbox/caps and independent replay. Verify execution separately from identification. For each sweep interval and boundary report truth excluded, retained but not identified, or uniquely passing; a robust correct singleton requires \(|d|+.050+U\le.100\) nm and no surviving rival throughout. Preserve wrong, ambiguous, absent, inconclusive and unsupported outcomes. **Close [#3](../../../../.tasks/task-nuclear-inverse-heldout.md)** on a valid evaluated measured-group receipt, including a miss—not an all-unsupported replay—or explicit owner revision of [parent scope](../../../../.tasks/task-nuclear-inference.md) as *superseded, not validated*.

**Exploration trigger:** the [ledger](../../../../nuclear/atlas/upstream/observations.csv) already separates Module 00’s \(+.0098\) fm² from Module 01’s fitted \(+.2858\). Another unchanged replay cannot decide that attribution better. Restart separate exploration only with a live alternative, matched control, and outcomes that change an action; rank by expected discrimination per preparation, execution **and review** minute.

[NIST TN 1297 (1994), §§5.1–5.2](https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty) supports accounting for corrections and covariance; [COS](https://www.cos.io/initiatives/prereg) distinguishes planned tests from exploration and asks for prior-access disclosure; [Software Citation Principles (2016)](https://doi.org/10.7717/peerj-cs.86) supports version specificity. The guard band, evidence refs, cadence, witness rule and closure gates are project choices.

VERDICT: REVISED