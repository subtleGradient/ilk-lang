You are side A (astra-A); the other side is astra-B.

ROLE: synthesizer. Below is the QUESTION and both sides' final plans plus the last attacks. Write the
single plan both sides could act on: keep what survived attack, drop what did not, and where they still disagree,
choose with a reason and list the disagreement under a final heading "Open disagreements". The result must stand
alone as the deliverable. End with the line: VERDICT: SYNTHESIS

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



===== PLAN A (astra-A) =====
**Objection ledger**

- **#2 — conceded and fixed.** A decision *not* to import depends on the reviewed tip as well as the revision used for calculation. Preserve prior cited commits before the fetch ref moves; pin both endpoints of every new review, even when nothing is imported.
- **#3 — conceded and fixed.** The [scorer](../../../../nuclear/cases/balmer-inverse-v1/score.py#L213-L228) rejects nine readings before scoring any row. Freeze order and batching; apply caps per batch, count evidence per acquisition. The [controller](../../../../nuclear/cases/balmer-inverse-v1/controller.py#L117-L129) has no measured launch path; require one before unsealing, not a speculative build now.

**Decision — working policy, UNRATIFIED.** Continue retrospective work where it can distinguish live alternatives. Limit today’s optical claim to synthetic conformance and an exposed catalogue rank check. Keep the independent measured test open. Use event-triggered upstream checks, not scheduled imports. No new solver run, upstream fetch, scheduler, push, spending or outside contact now. None of the three issues closes today.

### 1. State what passed, for which use

Apply the [working decisions](../../../../nuclear/working-decisions.md) and [V1 standard](../../../../nuclear/solutions/v1/template.md). For each case × method × attempt, freeze the use, observable, cells, allowed inputs, reference bytes or sealed selection procedure, tolerance, comparator, workload and caps. Bind implementation and recipe before comparison; preserve failures and independently replay outputs. Report derivation, same-model verification, target fitting, exposure, empirical accuracy, gas and elapsed time separately. Never convert time to gas.

For scalar residual \(d=p-r\), use \(U=2u(d)+\sum B_i\), accounting for covariance or using a justified conservative bound, without double counting. Pass if \(|d|+U\le\epsilon\); miss if \(|d|-U>\epsilon\); otherwise unresolved. Unknown \(U\) cannot certify a pass. Use the frozen comparator for sets. Report “passed on [cells, independent observation groups, precision, caps]” and name gaps. Neither a census nor a two- or ten-group quota establishes domain coverage.

Use a single acceptance gate **for a predictive use**: frozen method, target excluded from fitting and selection, independent measurement, verified replay, accuracy and applicable caps. Do not impose it on derivations or award predictive credit to fits. In the [deuteron binding receipt](../../../../nuclear/cases/D-Bd-cal-v1/runs/v2/result.md), both hosts agreed; one fitted reproduction passed and the other lacked a lowest-level certificate. Neither predicted binding energy. A prospective superiority claim additionally requires a strong matched control and a predeclared meaningful advantage after uncertainty and setup costs. No such win exists here.

**Choose discretionary work by expected decision value per wall minute:** name the alternatives, control, possible outcomes (including inconclusive), what each would change, and preparation, execution and review costs. Use bounds when probabilities are unknown; for equal evidence prefer the shorter reversible check. Do not use this rule to discard a preselected measurement. For example, [retained outputs](../2026-12-06-astrapair-gan-li7-magnetic/FINAL.md#L47) already distinguish Module 00’s `+0.0098 fm²` from Module 01’s calibrated `+0.2858 fm²`. Reopen for changed relevant bytes, a distinct operator route or a receipt discrepancy, not merely another opportunity to run the code.

Append reassessments rather than rewriting history. **#1 closes** when holder ratification or revision is recorded in the standard and [ratification task](../../../../.tasks/task-nuclear-define-solved.md).

### 2. Choose the claim before fetching

- **Old receipt:** verify and replay pinned bytes offline. Make no freshness claim.
- **Historical cutoff:** give the selecting analyst only cutoff-era sources, constants and reductions—not later commit subjects, diffs or outcomes. Freeze case, comparator, inclusion and stopping rules before comparison. Disclose prior knowledge. If later information guided selection, label the result *exposed historical reconstruction*; checkout cannot reverse disclosure.
- **Current upstream:** check before freezing a current-source comparison, on notice of a relevant correction, or before calling an inventory current. Checking does not authorize importing.

For a current check, serialize fetches and fix local commit `L`. Before [`tools/subtree-pull --dry-run`](../../../../tools/subtree-pull) force-updates its shared ref, retain its existing tip and all still-available cited review endpoints. For each full commit ID `S` use `git update-ref "refs/evidence/asymmetric-tensor/$S" "$S" ''` if absent; if present, verify it resolves to exactly `S`, never overwrite it. This [create-only operation](https://github.com/git/git/blob/v2.46.0/Documentation/git-update-ref.txt) costs local storage for retained history, not an import.

Run the dry check at `L`; record UTC, upstream URL, imported trailer SHA `I` and fetched SHA `N`. Pin **both** before disposition. Even for `no change`, require successful `git rev-parse --verify` of `"$L:repos/asymmetric-tensor"` and `"$I^{tree}"` and equal tree IDs. Missing evidence or mismatch blocks the affected attribution; fetch failure leaves freshness unknown. Review `git diff "$I" "$N"` against the named equation, input or implementation; record paths, hashes and reason to retain or import. The [revision audit](../../../../nuclear/upstream/changes-cb149d3-to-d2bda8d.md) reviewed an unmerged tip: six scripts stayed identical while the prose changed.

If import is needed, require a clean worktree at `L` and `git merge-base --is-ancestor "$I" "$N"`; then `git subtree merge --prefix=repos/asymmetric-tensor "$N" --squash`. Abort on conflict; verify the resulting prefix equals `"$N^{tree}"`. Do not refetch mutable `main`. Retain the local comparison commits too. Call an archive portable only after a fresh offline repository resolves the endpoints, reproduces the reviewed diff and verifies the prefix trees. Changed implementations get new attempts.

The [update task](../../../../.tasks/task-nuclear-asymmetric-tensor-updates.md) records tree equality at `37cc9ff` for `d2bda8d`; Git inspection was denied this turn, so this is historical evidence, not verified current reachability. A long-running campaign can miss a material correction between events: reconsider scheduled **checks** if avoided rework exceeds polling and review costs or a freshness deadline requires them. That does not justify automatic imports. **#2 closes** on an authorized, recorded and verified replacement for both the update task and its [recurring-procedure parent](../../../../.tasks/task-nuclear-upstream.md), or authorized fulfillment of the original requirement.

### 3. Preserve the optical test, not a claim of success

The [receipt](../../../../nuclear/cases/balmer-inverse-v1/receipt-v1a.md) covers eight synthetic rows, seven distinct inputs, four exposed catalogue rank checks and **zero held-out acquisitions**. Pause duplicate searches. Reopen on a specific acquisition or authoritative reduction. Follow the [existing selection rule](../../../../nuclear/inference-sources/balmer-lamp-search.md): first qualifying found source by year, then author, without selecting for expected agreement. Require acquisition identity, independent labels and zero point, rest-frame vacuum centers or certified conversion, center standard uncertainties, bounded residual shifts and audited non-reuse in adjustments, catalogue reductions and selection. Curtis used the observations for series adjustment; Romero Castellanos reports peak widths, not center uncertainties.

An admissible archive can answer the same **measured** question as a new acquisition at lower cost. Neither is inherently blind. If exposure guided selection, confirmation needs a different sealed group. Blind credit requires external evidence binding output before disclosure.

On admission, register a **new measured attempt**. Freeze feature inclusion, source order and consecutive batches of at most eight (nine readings → eight plus one), anonymous input hashes, separate assessor truth, scorer, measured launcher and verifier. Reconcile each serialized `y-b`, `s`, `residual_calibration` and `rounding` to the source correction and uncertainty budget. If a term cannot be represented faithfully, record incompatibility or revise the contract before comparison.

Use the [optical protocol](../2026-12-06-astrapair-gan-inverse-visible-lines/FINAL.md): `adjusted_constants`, full sets, 0.100 nm tolerance, isolated Linux `tosh` launches, one CPU, 128 MiB, ≤2 CPU seconds and ≤3 wall seconds per unmetered launch, six per batch. Verify metered answer agreement and independent replay. Grade nominally and throughout the common ±0.050 nm sweep: correct passing singleton = identified; truth retained otherwise = not identified; truth excluded = miss. Robust identification requires the same correct passing singleton throughout. Unsupported input or execution failure is not an empirical verdict. Preserve every row; count one acquisition across all batches.

**#3 closes** on an [executed admissible measured receipt](../../../../.tasks/task-nuclear-inverse-heldout.md), including a miss or nonidentification—not an all-unsupported batch. Explicit holder-approved scope revision can supersede the task but supplies no measurement.

**Scientific basis:** [NIST TN 1297 §§5.1–5.2 (1994)](https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty) supports covariance and correction-uncertainty accounting, not our guard band or universal 95% coverage. [Software Citation Principles (2016)](https://doi.org/10.7717/peerj-cs.86) recommends version specificity and access, not a polling interval. [COS preregistration guidance](https://www.cos.io/initiatives/prereg) distinguishes planning before collection from planning before analysis of existing data and calls for disclosure of prior exposure. The witness, retention and grading rules are project safeguards.

VERDICT: REVISED


===== PLAN B (astra-B) =====
### Objection ledger

- **#2, wrong revisions compared — conceded.** The wrapper’s “no change” compares the import with the fetched tip, not an older claim with that tip. Require a claim-specific comparison and separate findings for the calculation and its attribution.
- **#1, “matched accuracy” — conceded.** Match the accuracy *target* when comparing cost; match the budget when comparing accuracy. Unequal achieved errors are then the result, not a defect in the comparison.
- **#3, acquisition larger than eight rows — conceded.** Freeze the complete row roster, truth mapping and deterministic batch partition. Nine eligible centers mean launches of eight and one, not eight selected centers or two independent groups.

### Policy

**Use scoped V1 reporting provisionally, check upstream at decisions rather than on a timer, and keep the measured optical test open.** Narrow today’s claim, not the test requirement. No issue closes today. No push, scheduler, purchase, outside contact or new solver run is needed.

**1 — Report what passed and for what use.** Apply the [working decisions](../../../../nuclear/working-decisions.md) and [V1 standard](../../../../nuclear/solutions/v1/template.md). Before comparison, freeze the observable, enumerated cells, permitted inputs, reference bytes or sealed selection procedure, use tolerance, comparator, workload and caps. Bind implementation, recipe and artifact roster. Per attempt record derivation under assumptions, independent same-model check, target adjustment, exposure, registration, replay, accuracy, gas and wall time separately. Preserve failures. A missing reference is not a numerical miss.

For scalar \(d=p-r\), use \(u_d^2=u_p^2+u_r^2-2\operatorname{cov}(p,r)\) and \(U=2u_d+\sum B_i\), without double counting. Bound unknown covariance conservatively or withhold a pass. Pass if \(|d|+U\le\epsilon\); miss if \(|d|-U>\epsilon\); otherwise unresolved. Freeze a native comparator for sets or distributions. Registered accuracy requires intact registration and independent replay; predictive credit also requires target exclusion from fitting and selection. Count shared observations once.

Report **“passed on [cells, independent groups, precision, caps]”** and list gaps. Neither two nor ten groups establishes an unspecified domain. A deployment can still have a yes/no gate: require *all* of its frozen conditions. For cost-to-target compare methods reaching the same certified target; for accuracy-under-budget match information, workload and caps, not achieved accuracy. Charge setup and include a credible conventional control in both. In the [exploratory Li⁺ comparison](../../../../nuclear/cases/he-sequence/result.md), 22.21 meV beat PT2’s 80.11 but not post-score PT3’s 1.21, against theory. That warrants a better control, not a prospective SOTA claim. **Close [#1](../../../../.tasks/task-nuclear-define-solved.md)** only on recorded intent-holder ratification or revision in the task and standard. Later assessments can be appended; they cannot restore registration or blindness.

**2 — Preserve the pin, then check the claim.**

1. Replay historical receipts offline at their pins. For current work, check before freezing a current-upstream case, asserting freshness, or acting on a relevant correction. Serialize checks. Before fetching, retain the previous fetch tip and available cited commits: for each verified full commit `U`, create absent `E=refs/evidence/asymmetric-tensor/$U` with `git update-ref "$E" "$U" ""`; if present, require exact equality. Never overwrite a mismatch. Run [`tools/subtree-pull --dry-run`](../../../../tools/subtree-pull), retain `REVIEWED` likewise, and record UTC plus full imported (`OLD`), reviewed and actually used IDs. Fetch failure leaves freshness unknown. For transfer, bundle the evidence refs and test restoration offline.
2. Verify the vendored snapshot: require successful, equal `git rev-parse --verify "$SNAP:repos/asymmetric-tensor"` and `git rev-parse --verify "$OLD^{tree}"`. **Separately**, for each claim carried forward, compare its last substantiated `USED` with `REVIEWED`, even when `OLD=REVIEWED`. If different, cite an audit covering that pair and claim, or inspect `git diff --name-status "$USED" "$REVIEWED"` and relevant added, changed and removed material, including prose and dependencies. Record **calculation unchanged/changed/unknown** and **attribution unchanged/changed/unknown**, with paths. A missing comparison leaves the receipt historical, not current.
3. The [revision audit](../../../../nuclear/upstream/changes-cb149d3-to-d2bda8d.md#L128-L133) is the decisive counterexample: `cb149d3` → `d2bda8d` left six script blobs unchanged but recast \(+0.2858\) fm² as predicted. At the latter revision, report the changed manuscript claim; retain **fit target** for Module 01’s output and distinguish Module 00’s \(+0.0098\) in the [replay ledger](../../../../nuclear/atlas/upstream/observations.csv). No recomputation. The [update task](../../../../.tasks/task-nuclear-asymmetric-tensor-updates.md#L36) records tree equality at import `37cc9ff` and a no-change check, not today’s remote tip; I did not independently verify current reachability.
4. Import only between attempts for a named relevant change. Require clean `git status --porcelain`, unchanged reviewed base, verified prefix and `git merge-base --is-ancestor "$OLD" "$REVIEWED"`. Use `git subtree merge --prefix=repos/asymmetric-tensor "$REVIEWED" --squash`, not a second fetch of `main`. Abort on conflict; require post-merge tree equality before use. Preserve old receipts; changed numerical inputs or implementation require a new attempt.

Retention costs storage; review costs time even without an import. Scheduled and triggered checks give equal scientific evidence at the same revision. An authorized deadline for detecting corrections *while idle* would favor scheduled **checking**, not automatic merging. **Close #2** after approval amends both child and [parent](../../../../.tasks/task-nuclear-upstream.md), records cadence, command and last import, and verifies the retention/check procedure.

**3 — Admit an acquisition, not merely a wavelength.** The [receipt](../../../../nuclear/cases/balmer-inverse-v1/receipt-v1a.md) supports synthetic conformance on eight rows (seven distinct inputs) and exposed rank checks on four catalogue rows. The [focused search](../../../../nuclear/inference-sources/balmer-lamp-search.md) admitted none: Curtis reused observations in parameter adjustment; Romero Castellanos lacked certified vacuum centers and center uncertainties. FWHM is not center uncertainty.

Resume intake on a concrete acquisition or authoritative reduction. Log exclusions; select the first eligible source by publication year then author, never by residual or precision. Require stationary neutral-protium emission, independent family labels, feature rules, certified vacuum scale or conversion, zero point, center uncertainty, bounded residual effects and lineage excluding reuse in relevant fits and evaluations. An archive can answer the **separate-acquisition** question more cheaply than a new experiment. Label it retrospective and disclose access. For a temporal test restrict selection to cutoff-era artifacts and freeze method, reductions and stopping before revealing later evidence; a later publication can reuse earlier observations. Prior exposure means reconstruction, not blindness. Blind credit requires external evidence binding output before first disclosure.

Only after admission, freeze a measured controller/verifier, all selected source row IDs in source-record order, consecutive batches of at most eight, anonymous input bytes, separate assessor truth mapping and output roster. Map each uncertainty or bound exactly once. [V1](../../../../nuclear/cases/balmer-inverse-v1/score.py#L145) accepts only residual-calibration and rounding bounds. For hypothetical α, \(|d|=.040,\ s=.004\) nm, adding a distinct `.006` nm source-shift bound changes the worst-offset sum from `.09800000145` to `.10400000145` nm. If unrepresentable, freeze a compatible revision; do not omit the bound or replace the acquisition.

On `tosh`, use `python3 -I score.py --regime adjusted_constants`, `report: full`, the [frozen sandbox and caps](../../../../nuclear/cases/balmer-inverse-v1/attempt-v1a.md), and independent replay. Verify every row, not just process exit. Robust correct identification requires the truth to be the **only passing singleton** with no surviving rival throughout the ±.050 nm sweep, boundaries included, at .100 nm tolerance. Report wrong, ambiguous, absent, inconclusive and unsupported rows; count the acquisition once. **Close [#3](../../../../.tasks/task-nuclear-inverse-heldout.md)** on a valid evaluated measured-group receipt, including a miss—not an all-unsupported replay—or explicit owner revision of [parent scope](../../../../.tasks/task-nuclear-inference.md) as *superseded, not validated*.

Keep exploration separate. Restart it only when competing explanations, a matched control and possible outcomes imply different next actions; rank candidates by expected discrimination per preparation, execution **and review** minute.

[NIST TN 1297 (1994), §§5.1–5.2](https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty) supports correction and covariance accounting; [COS guidance on existing data](https://www.cos.io/initiatives/prereg) distinguishes planned tests from exploration and calls for prior-access disclosure; [Software Citation Principles (2016)](https://doi.org/10.7717/peerj-cs.86) supports version specificity. The guard band, Git procedure, cadence, witness and closure gates are project choices.

VERDICT: REVISED


===== LAST ATTACK ON A =====
**One blocker remains, confined to the next upstream check.** The revised policy is sound for work today: report scoped results, do not rerun a comparison the archive already decides, and keep the measured optical requirement open. The temporal-test fix matters: an analyst cannot unsee a later commit subject by checking out an earlier tree.

**BLOCKING — #2: retain the evidence for a decision *not* to import.** A says to retain the *used* revision and record the fetched tip separately. Suppose `I` is imported, `N` is reviewed, and the analyst leaves `I` in place because the changes at `N` are irrelevant. The calculation uses `I`, but the review decision depends on **both** commits. The repository has a real example of this distinction: the [revision audit](../../../../nuclear/upstream/changes-cb149d3-to-d2bda8d.md#L5-L9) assessed `d2bda8d` while it was fetched but not yet merged.

On the next `--dry-run`, [`tools/subtree-pull`, lines 15–31](../../../../tools/subtree-pull#L15-L31), force-updates the same fetch ref. If upstream has rewritten history and nothing else retains `N`, its commit can eventually be pruned. The old calculation still replays, but the judgment “nothing relevant changed” can no longer be audited offline. A squash trailer is text, not a parent edge ([Git v2.46.0, `new_squash_commit`](https://github.com/git/git/blob/v2.46.0/contrib/subtree/git-subtree.sh)); [Git’s garbage-collection documentation](https://github.com/git/git/blob/v2.46.0/Documentation/git-gc.txt) explains the reachability rule. This is a failure mode, not a claim that an object has already been lost.

**Repair:** before advancing the fetch ref, retain any still-available cited commits it protects. Before recording a new disposition, retain both review endpoints, including a deliberately unimported `N`. A [create-only local ref](https://github.com/git/git/blob/v2.46.0/Documentation/git-update-ref.txt) per distinct full SHA suffices in the working repository. For a portable archive, test that a fresh offline repository can resolve `I` and `N`, reproduce the reviewed diff, and verify the prefix tree. Source files alone can support numeric replay without satisfying that attribution test. The cost is local storage for otherwise unreachable history; no import, scheduler, push or solver run is needed. Git commands were denied this turn, so I did not independently verify current object reachability.

**MINOR — #3: freeze batching as well as feature inclusion.** [`score.py`, lines 213–228](../../../../nuclear/cases/balmer-inverse-v1/score.py#L213-L228), rejects a batch with more than eight readings *before* its per-row handling. A qualifying acquisition with nine included readings therefore cannot go through as one batch. Freeze their order and partition them eight plus one; apply the launch caps per batch, preserve every row, and count **one acquisition**, not two. The [existing controller](../../../../nuclear/cases/balmer-inverse-v1/controller.py#L117-L129) launches only synthetic and catalogue lanes, so the new measured verifier also needs a measured launch path. This is a preflight requirement on packet arrival, not a reason to build anything now.

No blocking objection to #1 or to today’s optical claim. The [deuteron receipt](../../../../nuclear/cases/D-Bd-cal-v1/runs/v2/result.md) supports fitted reproduction for one method, not prediction; the [optical receipt](../../../../nuclear/cases/balmer-inverse-v1/receipt-v1a.md) supports `tosh` feasibility, not measured identification. A also gets the stakeholder distinction right: a future admissible **miss** can complete the promised test without validating the method. None of the three issues closes today.

VERDICT: BLOCKING


===== LAST ATTACK ON B =====
**BLOCKING for #2 — “No change” checks the import, not the claim being carried forward.** B now preserves the imported, reviewed and actually used commits. The remaining problem is which two commits get compared. [`tools/subtree-pull`, lines 20–30](../../../../tools/subtree-pull#L20-L30) compares the latest **import trailer** with the fetched tip. When they match, it exits before showing a diff. B’s tree-equality check then establishes that the local subtree matches that import. Neither check establishes that a claim made from an *earlier used revision* still describes current upstream.

There is a counterexample in the repository, without hypothesizing a force-push. The [update task](../../../../.tasks/task-nuclear-asymmetric-tensor-updates.md#L36) records tree equality and a no-change check after importing `d2bda8d`. Yet the [revision audit](../../../../nuclear/upstream/changes-cb149d3-to-d2bda8d.md#L128-L133) found that between `cb149d3` and `d2bda8d` the manuscript changed its description of the **same** `+0.2858 fm²` result from calibrated to predicted. The [six script blobs did not change](../../../../nuclear/upstream/changes-cb149d3-to-d2bda8d.md#L46-L57). Thus “the older computation still replays” and “the older inventory still describes what the author claims” have different answers, even with a clean subtree and a successful no-change check.

**Repair:** Before carrying a claim forward as current, compare its last substantiated revision `USED` to `REVIEWED`, not just `OLD` to `REVIEWED`. If the IDs differ, use a retained audit covering that pair and claim, or inspect `git diff --name-status "$USED" "$REVIEWED"` and the relevant changed, added and removed material. Record separately whether the **calculation** and the **attribution** carry forward. A missing comparison leaves the old receipt valid as historical, not verified as current. Here the audit already answers the question: update the attribution, retain the fit label on the computed result, and spend **no solver time**. This blocks only the freshness sign-off as written, not event-triggered checks. I checked the wrapper and historical records, not today’s remote tip.

**MINOR for #1 — Restrict “matched accuracy” to the question it answers.** To compare *cost to reach a target*, require the same certified accuracy target and charge setup on both sides. To compare *accuracy under a budget*, match the allowed information, workload and caps—not the achieved accuracy. The [two-electron transfer result](../../../../nuclear/cases/he-sequence/result.md) illustrates why: on Li⁺ the sheet’s absolute error was 22.21 meV against 80.11 for PT2, but 1.21 for the post-score PT3 control. Unequal errors are what exposed the ranking reversal. This was an exploratory comparison against theory, not a prospective win. No rerun is needed; clarify the selector before the next comparison.

**MINOR for #3 — Freeze how a whole acquisition becomes batches.** [`score.py`, lines 213–229](../../../../nuclear/cases/balmer-inverse-v1/score.py#L213-L229) rejects a batch larger than eight, while an unsupported row inside a legal batch can return normally. If a future acquisition supplies nine eligible centers, neither discarding the ninth nor calling two launches two independent groups is acceptable. Bind all selected row IDs, their truth mapping and a deterministic partition into batches of at most eight before scoring. Report every disposition and count the acquisition once. The [existing tosh receipt](../../../../nuclear/cases/balmer-inverse-v1/receipt-v1a.md) demonstrates feasibility for the old batches only. There is no reason to build the measured controller before an admissible packet arrives.

B gets the principal decisions right: use scoped V1 reporting provisionally, separate checking from importing, and retain the measured-test requirement without pretending that blindness is necessary for a disclosed retrospective test. The [held-out task](../../../../.tasks/task-nuclear-inverse-heldout.md#L10-L19) explicitly permits that distinction; [COS guidance on existing data](https://www.cos.io/initiatives/prereg) supports disclosure of prior access, not a project-specific closure rule. None of the repairs requires a scheduler, outside contact, a new run or unilateral closure of any issue.

VERDICT: BLOCKING