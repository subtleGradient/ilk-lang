You are side A (astra-A); the other side is astra-B.

ROLE: synthesizer. Below is the QUESTION and both sides' final plans plus the last attacks. Write the
single plan both sides could act on: keep what survived attack, drop what did not, and where they still disagree,
choose with a reason and list the disagreement under a final heading "Open disagreements". The result must stand
alone as the deliverable. End with the line: VERDICT: SYNTHESIS

Repository root: /home/tom/Work/tries/2026-12-05-assembly-code-wt/nuclear. Run directory (read-only for you): log/2026/12/2026-12-06-astrapair-gan-inverse-visible-lines.

Your final message must contain your complete reply; it is saved verbatim.


===== QUESTION =====
# How can a small optical-line inverse test distinguish unique, ambiguous and absent candidates?

Decide the benchmark for `task-nuclear-measurement-inference` before scoring.
Do not run or tune a classifier on reference measurements now. Prior: use a
bounded classroom spectroscopy problem (ordinary visible Balmer lines in neutral
hydrogen), analytic Rydberg response, not a broad search across all nuclides.
Allow several candidate transitions and abstention. An unresolved doublet,
calibration offset, undeclared use of reference wavelengths in templates, or
air/vacuum error can produce a confident wrong answer.

Specify the exact candidate roster, wavelength/frequency convention, primary
or evaluated measurement rows (do not claim Ritz-calculated rows are measured),
permitted constants and exposure, rank statistic, error model and calibration
sensitivity, prior choices, rule for plausible sets and abstention. Give
synthetic unique/ambiguous/out-of-model fixtures and a held-out test split;
if uncontaminated measured inputs cannot be pinned, say so and distinguish
synthetic evidence from a reference catalogue sanity check. Set tolerances,
CPU resource limits and gas treatment in advance. Prefer stdlib or C99 on
one worker. Require a replayable receipt with per-candidate scores, raw inputs,
uncertainties, timings and all failures. Do not broaden the domain to justify
success. `nuclear/working-decisions.md` and `nuclear/solutions/v1/template.md`
give the provisional rules; this is never a claim of predicting new lines.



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



===== CONTEXT FILE .tasks/task-nuclear-measurement-inference.md =====
---
id: task-nuclear-measurement-inference
level: low
status: pending
blocked_by: ["task-nuclear-pilot-nucleus"]
---

# Rank plausible explanations for a measured spectrum

Start with a bounded spectroscopy example: infer which transitions or
isotopes best explain measured lines. Declare the candidate set, forward
response, noise and calibration uncertainty, and any prior assumptions.
Report ranked hypotheses with goodness of fit and sensitivity to assumptions.
Include ambiguous and out-of-model fixtures, and allow several plausible
answers or no adequate explanation.

Done when reproducible synthetic fixtures and held-out reference measurements
check ranking, ambiguity and abstention, with uncertainty, gas and wall time
recorded under the solution standard.



===== PLAN A (astra-A) =====
**Objection ledger**

1. **Held-out is not blind — conceded.** An unused acquisition group can earn held-out credit with documented selection and exposure. Only *blind* credit requires external evidence that output preceded disclosure. The four catalogue rows qualify for neither.
2. **Boundary and invalid-input tests — fixed.** Add exact equality tests for both decision boundaries. Reject invalid uncertainties before ranking; missing evidence is not spectroscopic ambiguity.
3. **Launcher availability — conceded; preflight required.** Test isolation, deadline enforcement, child reaping and failure capture on `tosh` before admitting a benchmark trial. Those controls are not yet verified.

## Benchmark to freeze: `balmer-inverse/v1`

**Scope.** Given one rest-frame **vacuum wavelength in nm**, identify which, if any, of four neutral-protium Balmer emission families are consistent with it: α \(3\to2\), β \(4\to2\), γ \(5\to2\), δ \(6\to2\). Reject air wavelengths, unspecified media, frequencies, pixels, known cross-family blends and unbounded frame corrections. A position consistent with one family does not exclude a coincident emitter outside the roster.

**Templates and exposure.** Use the reduced-mass Rydberg response in binary64:
\[
p_n=\frac{10^9(1+1/q)}{R_\infty(1/4-1/n^2)}\ {\rm nm}.
\]
The only physical constants are CODATA 2022 [\(R_\infty=10973731.568157(12)\ {\rm m}^{-1}\)](https://physics.nist.gov/cgi-bin/cuu/Value?ryd) and [\(q=m_p/m_e=1836.152673426(32)\)](https://physics.nist.gov/cgi-bin/cuu/Value?mpsme). They are adjusted, exposed inputs, not demonstrably independent of hydrogen spectroscopy. No fitted offsets, catalogue positions, fine-structure tables, component weights or intensity priors enter the scorer. The formula gives a gross-structure position, not an exact unresolved-doublet centroid.

**Ranking and decision.** Let \(x\) be the raw position and \(c\) an independent calibration estimate defined as *instrument minus standard*. Compute \(y=x-c+s\) for \(s=0,-0.020,+0.020\) nm. The latter two settings are bias stresses, not additional observations or uncertainties. Rank all candidates by increasing \(|d_n|\), where \(d_n=p_n-y\); give exact ties equal rank and display them in \(n\) order. Priors are equal conditional on roster membership; no membership probability or posterior odds are asserted.

Freeze the use tolerance at \(\epsilon=0.100\) nm. For each signed difference use \(U_n=2u(d_n)+\sum_i B_i\), with \(u^2=J\Sigma J^\top\) and separately justified absolute bounds \(B_i\). For unknown correlations use the conservative sum of absolute sensitivity-weighted standard uncertainties. Do not double-count calibration or rounding, or add model discrepancy to excuse a miss. Missing, negative or nonfinite uncertainty, invalid covariance or nonfinite operands yield `unsupported`, not a plausible set.

| Candidate verdict | Test |
|---|---|
| Pass | \(|d_n|+U_n\le\epsilon\) |
| Miss | \(|d_n|-U_n>\epsilon\) |
| Unresolved | Otherwise |

Retain all non-misses. One pass and three misses means `unique`; multiple retained means `ambiguous`; four misses means `none`; one unresolved singleton means `abstain`, naming the survivor. Report every setting and withhold unconditional identification if the status or set changes. `none` excludes only the declared roster at this tolerance.

**Synthetic conformance.** Treat constants as exact generator definitions. Model independent Gaussian repeatability and calibration-estimation errors, each with standard uncertainty 0.005 nm; the latter is shared within a calibration group. Use fixed realizations, not estimated success rates. Unless specified, \(c=0\) and \(B=0\).

| Public input | Required result |
|---|---|
| \(x=p_4+0.145,\ c=+0.080\) nm | Unique β throughout. Worst pass slack is \(0.100-0.085-2\sqrt{2}(0.005)=0.0008578644\) nm. |
| 420 nm, rounded to nearest 30 nm, \(B=15\) nm | Rank δ, γ, β, α; retain {δ, γ}, neither certified. Center distance ranks the printed reading, not the emitters within its bin. |
| 550 nm | `none` throughout |
| \(x=p_4+0.085\) nm | Nominal unique β; \(s=+0.020\) gives unresolved β alone. Flag sensitivity. |
| Fine α tagged `air`; separate inputs with missing, negative and nonfinite uncertainty | `unsupported` for each |

Unit-test the shared comparator with exactly representable \((|d|,U,\epsilon)\): \((0.0625,0.0625,0.125)\) must pass; \((0.1875,0.0625,0.125)\) must be unresolved. These tests do not replace the science tolerance.

Reserve eight assessor-ordered rows: one \(p_n\pm0.010\) per family, a rounded 420 nm reading generated once from γ and once from δ, and fine readings at 520 and 580 nm. Seal signs, order, truth and hashes before execution. Require four correct unique identities, the same two-member set twice and two empty sets at every setting. An independent 50-digit stdlib `Decimal` oracle, reading the serialized inputs without importing scorer code, checks every template, corrected center, signed residual, score and margin to \(10^{-9}\) nm absolute, and every ordering, verdict, set and sensitivity flag exactly. Report together: **synthetic conformance; eight reserved rows, seven distinct inputs, no held-out acquisition**.

**Exposed catalogue check, after freeze.** The [NIST ASD v5.12 H I query (2024)](https://physics.nist.gov/cgi-bin/ASD/lines1.pl?spectra=H+I&low_w=409&upp_w=657&unit=1&format=0&show_obs_wl=1&unc_out=1&show_av=3&bibrefs=1&allowed_out=1&conf_out=on&term_out=on) gives these evaluated **observed vacuum wavelengths**, selecting bare principal-number configurations with blank terms, not Ritz or component rows:

| Family | Published nm ± listed standard uncertainty | Line reference |
|---|---:|---|
| α | 656.460 ± 0.003 | L7400c29, Mitchell |
| β | 486.271 ± 0.005 | L7439c30, Dyson |
| γ | 434.1692 ± 0.0006 | L7436c29, Wood |
| δ | 410.2892 ± 0.0006 | L7436c29, same Wood source |

Archive query, exact table bytes, notes and reduction references before comparison; fail closed on mismatch. Report descriptive distances and ranks only. ASD describes the unresolved positions as pertinent to solar-corona observations; its listed uncertainties do not bound transfer to an at-rest lamp. All share an evaluation; deeper calibration ancestry is unknown. No reference row was scored here. **The measured cell remains open:** it needs an unused acquisition/reduction group with documented selection, frame, feature definition, independent labels, calibration, uncertainties and exposure. External pre-disclosure proof is additional for blind credit only.

**Execution and receipt.** Follow `nuclear/solutions/v1/template.md`: freeze `nuclear/solutions/v1/balmer-inverse/contract.md` at K; bind implementation, independent checker, launcher, runtime and manifest at F. On Linux `tosh`, stage verified allowlisted blobs outside the synced worktree. Preflight the frozen launcher with harmless probes: controller sentinel unreadable, network isolated, limits active, forced timeout killed and reaped with its failure record retained. Failure blocks execution, not spectroscopy.

Expose only pinned runtime, `score.py` and anonymous stdin. Run `python3 -I score.py`, one process on one CPU, 128 MiB address-space limit, 2 CPU seconds, 3 s monotonic launch-through-exit deadline per batch of ≤8. Require every unmetered trial within caps: first fresh process, then five fresh processes with warm caches; no cold-disk claim.

Meter setup, uncertainty, scoring and ordering separately under `nuclear/working-decisions.md`; record primitive counts, weighted kernel gas **uncapped**, exclusions and opaque work. Never convert time to gas. Require metered/unmetered decision-byte agreement. Register outputs at O and receipt at R; preserve raw inputs, uncertainty components, separate truth, per-candidate unrounded results, provenance, commands, hashes, host, ordered timings, exits and every failure. Independently replay canonical decision bytes excluding timing metadata. Report accuracy, coverage, exposure, gas and cap compliance separately. No hardware pass, measured identification or prediction of new lines is claimed.

VERDICT: REVISED


===== PLAN B (astra-B) =====
**Objection ledger**

- **Sweep membership — conceded and fixed.** Replace the \(p_4+.060\) fixture with \(p_4+.075\) at \(s=.001\) nm. Its sweep must change both membership and disposition: absent → inconclusive β → passing β. Holding the nominal set fixed now fails.
- **Uncertainty regime — conceded and fixed.** Make the regime a mandatory batch argument bound to the manifest. Test identical synthetic bytes under both regimes; neither wavelength, \(B\), nor row order selects the uncertainty model.

### Contract: `HI-Balmer-family-v1`

**Scope and inputs.** Given one emission-feature position, rank exactly four neutral-protium Balmer families: α, β, γ, δ, respectively \(n=3,4,5,6\to2\). A result identifies at most a family within a classroom wavelength tolerance, not a component, isotope, or unique emitter. An unresolved same-family doublet gets one template, with no assumed intensity weights. A coincident unrelated line or inter-family blend cannot be diagnosed from one position.

Inputs are vacuum wavelength \(y\), known zero point \(b\) (reading minus corrected position), reading standard uncertainty \(s>0\), and residual calibration bound \(B\ge0\), in nm. Require finite values, declared units and medium, and \(400\le y-b\le680\) nm. Invalid records are not absent candidates. Score wavelength only; if displaying raw frequency, use \(299792458/(10^{-9}y)\) Hz, not angular frequency.

Use binary64 reduced-mass Rydberg templates
\[
p_n=\frac{10^9(1+1/M)}{R_\infty(1/4-1/n^2)}\ {\rm nm}.
\]
The only physical parameters are CODATA 2022 [\(R_\infty=10973731.568157(12)\ {\rm m}^{-1}\)](https://physics.nist.gov/cgi-bin/cuu/Value?ryd) and [\(M=m_p/m_e=1836.152673426(32)\)](https://physics.nist.gov/cgi-bin/cuu/Value?mpsme). These adjusted constants are exposed. No empirical line tables, Ritz templates, fitted shifts, air conversion, Doppler search or intensity priors.

**Ranking and abstention.** Use equal prior weights conditional on roster membership; assign no prior odds to “other.” Rank all four by increasing \(|d_n|\), \(d_n=p_n-(y-b)\); break exact ties in roster order. Report signed \(d_n/s\) and best-calibration discrepancy \(\max(0,|d_n|-B)/s\). These measure lack of fit against reading noise, not posterior probability. Assume zero-mean reading error with stated standard deviation plus bounded residual calibration error; claim no Gaussian coverage.

Require `--regime shared_generator_constants|adjusted_constants`; missing or unrecognized regime fails the batch. In the shared regime the generator uses identical fixed constants, so \(u_d=s\). In the adjusted regime conservatively bound first-order \(u_d\) by \(s+p_n u_R/R_\infty+p_n u_M/[M(M+1)]\), without assuming independence. Use that bound in the margin. Omitted fine structure is a limitation of the template, not an uncertainty allowance.

Freeze \(\epsilon=.100\) nm and \(U_n=2u_d+B\). Pass if \(|d_n|+U_n\le\epsilon\); exclude if \(|d_n|-U_n>\epsilon\); otherwise retain as unresolved. Unknown uncertainty coverage cannot certify physical accuracy. Return the nonexcluded set: empty → `absent_within_use_tolerance`; multiple → `ambiguous`; one passing member → `unique_within_use_tolerance`; one unresolved member → `inconclusive_singleton`.

Separately vary the common zero point by \(t\in[-.050,+.050]\) nm, retaining \(B\). Report signed endpoint residuals and every interval and boundary disposition. Solve \(|d_n+t|=\epsilon+U_n\) and, when nonnegative, \(\epsilon-U_n\); assign equality analytically, not by re-evaluating a rounded root. Robust unique means the same passing singleton throughout.

**Reference authorization and split.** Use only these evaluated *observed vacuum* H I features from [NIST ASD v5.12 (2024)](https://physics.nist.gov/PhysRefData/ASD/index.html), `conf_i=2`, blank terms/J, columns `obs_wl_vac(nm)` and `unc_obs_wl`:

| `conf_k` | `line_ref` | \(y\pm s\), nm | Source |
|---:|---|---:|---|
| 3 | L7400c29 | 656.460 ± .003 | Mitchell 1947, eclipse |
| 4 | L7439c30 | 486.271 ± .005 | Dyson 1906, eclipse |
| 5 | L7436c29 | 434.1692 ± .0006 | Wood 1922 |
| 6 | L7436c29 | 410.2892 ± .0006 | Wood 1922 |

Before comparison archive the query, headers, reference comments and retrievable 4,897-byte TSV, SHA-256 `691fa418326f371cca66f577f89440de905ced6767436c39471f636d41402a0d` (previously reproduced in the debate, not reverified here). Missing or changed bytes block catalogue scoring. Never substitute Ritz values. [ASD Lines Help](https://physics.nist.gov/PhysRefData/ASD/Html/lineshelp.html) gives the intended one-standard-deviation convention. Use corrected coordinates, adjusted regime, \(b=B=0\): no *additional* instrument term. Record the systematic-shift and wavelength-scale revisions; [Kramida (2010), §10.1](https://doi.org/10.1016/j.adt.2010.05.001) used Ritz deviations in estimating Wood’s shift.

Develop only on synthetic records. Reserve both Wood rows together for post-freeze catalogue assessment; report the two solar checks separately. Strip labels, keys and ordering clues from worker inputs. These rows were seen during design: no uncontaminated measured holdout is pinned. Report identity agreement separately from scalar pass/miss/unresolved; neither earns blind credit.

**Synthetic acceptance.** Generate positions independently with 70-digit Decimal arithmetic; round once for worker input. Defaults: shared regime, \(s=.010,\ b=0,\ B=.010\) nm. Development: \(p_3+.010\) unique α; \(p_4+.075\) inconclusive β; 550 absent; air-tagged and nonfinite inputs invalid. Reserve these declared checks for post-freeze execution:

- Each \(p_n-.015\): robust unique \(n\). \(p_4+.040\): nominal unique β loses pass during sweep.
- \((y,b)=(p_4,0),(p_4+.200,+.200)\): matching signed residuals and decisions.
- \((p_5+p_6)/2\pm1,\ s=7\): exactly {γ,δ}, γ first for plus and δ first for minus. This is poor positional precision, not doublet detection. 575: absent.
- \(p_4+.075,\ s=.001\): nominal passing β despite best discrepancy **65** reading standard deviations. With \(U=.012\), the sweep is empty on \([-.050,-.037)\), unresolved β on \([-.037,-.013)\), passing β on \([-.013,+.050]\). Roots shown rounded; test both inclusions.
- \(p_3+.080-5\times10^{-10},\ b=B=0,\ s=.010\): identical input passes α under shared constants but retains α unresolved under adjusted constants. Scalar equality tests: \(d=\epsilon,U=0\) passes; \(d=2\epsilon,U=\epsilon\) remains unresolved.

Require exact ordered ranks, sets, dispositions and sweep flags against the independent oracle on serialized inputs; compare templates, residuals and root locations within \(10^{-9}\) nm, discrepancy 65 within \(10^{-8}\). No tolerance slack in decisions.

**Receipt and resources.** Freeze `nuclear/cases/HI-Balmer-family-v1/contract.md` at K; bind fixture bytes, regime, recipe, implementation and allowlist at F. Follow `nuclear/solutions/v1/template.md` for O/R ancestry, clean staging and independent exact answer-byte replay. Offline stdlib worker on `tosh`, one pinned logical CPU, no subprocesses, 128 MiB `RLIMIT_AS`. One process-cold batch plus five fresh-process repeats, cache uncontrolled; every slot ≤2 s monotonic launch through output close and exit. Keep timings outside answer bytes. Separately meter identical workload/output under `nuclear/working-decisions.md`: gas uncapped, primitive counts by precision and phase including setup, sorting and sweep; opaque work unknown, never inferred from time.

Preserve raw inputs, reductions, exposure, source groups, uncertainty components, every candidate score and boundary, commands, hashes, environment, ordered timings and all failed attempts. No reference row was scored this turn. No resource pass, new-line prediction or task closure is claimed; the pilot dependency remains.

VERDICT: REVISED


===== LAST ATTACK ON A =====
**No blocking objection to freezing this as a synthetic conformance benchmark.** The revision fixes the earlier objections about equality at the decision boundaries, invalid uncertainties, and the distinction between held-out and blind measurements. It does not close the measured-inference task.

**Falsification checks.** I checked the [NIST ASD v5.12 H I query (2024)](https://physics.nist.gov/cgi-bin/ASD/lines1.pl?spectra=H+I&low_w=409&upp_w=657&unit=1&format=0&show_obs_wl=1&unc_out=1&show_av=3&bibrefs=1&allowed_out=1&conf_out=on&term_out=on). The four bare-\(n\) rows match the proposed values, uncertainties and reference codes in the **observed vacuum wavelength** column. ASD explicitly says these unresolved wavelengths are pertinent to solar-corona observations. The plan is right not to treat their listed uncertainties as bounds on a lamp centroid. The proposed [Rydberg constant](https://physics.nist.gov/cgi-bin/cuu/Value?ryd) and [proton/electron mass ratio](https://physics.nist.gov/cgi-bin/cuu/Value?mpsme) also match CODATA 2022. I did not score any reference measurement.

Using `python3 -c` on the synthetic definitions, I get \(p_5=434.1730201\) and \(p_6=410.2935040\) nm. Both actually round to 420 nm on the declared 30 nm grid. Thus a scorer that always returns the nearest family would be wrong on the ambiguous fixture even with perfect arithmetic. For the nonzero-calibration β fixture, the stated worst-case pass slack of \(0.0008578644\) nm also checks out.

**Remaining objections, ranked MINOR:**

1. **A tolerance pass is not a good Gaussian fit.** The corrected nominal β fixture is \(0.145-0.080=0.065\) nm from the template: **9.19 combined standard uncertainties** under the stated synthetic error model. `unique` is the correct contractual result because the question is consistency *at 0.100 nm use tolerance*, not whether Gaussian noise plausibly generated that residual. Label it “unique within tolerance” in the receipt; show the signed residual and \(u(d)\) separately. Do not present this deliberately chosen stress input as a typical noise realization or its pass as a likelihood claim.

2. **The air-tag rejection tests metadata enforcement, not medium detection.** A correctly tagged air input is rejectable; a numerical value falsely tagged `vacuum` need not be distinguishable from an actual vacuum reading by this scorer. For a future measured cell, require the acquisition record or documented conversion to establish the medium. For now, say “rejects declared non-vacuum inputs,” not “detects air/vacuum errors.” The same limitation applies to an unreported blend.

3. **Execution and completion remain separate gates.** `tools/README.md:9–15,28–32` supports Linux `tosh` as the dev host but says the wrapper syncs working files, including untracked files. It does not establish launcher isolation or timing compliance. The proposed preflight and separate verified staging address that; neither has been verified here. Also, `.tasks/task-nuclear-measurement-inference.md:4–5,17–19` still lists a prerequisite and requires held-out reference measurements. The defensible result headline is the proposed one: **eight reserved synthetic rows, seven distinct inputs, no held-out acquisition**. A perfect replay does not change the last clause.

VERDICT: NO-BLOCKING-OBJECTIONS


===== LAST ATTACK ON B =====
**No blocking objection to freezing the benchmark.** The revision fixes both earlier defects: a worker that holds the plausible set fixed during calibration now fails, and the uncertainty regime can no longer be inferred from the wavelength or row order. I recommend design sign-off, not a catalogue score or task closure.

**Falsification checks.** I used `python3 -c` with 70-digit Decimal synthetic positions rounded to binary64. I did not score a reference measurement.

- For \(y=p_4+.075,\ s=.001,\ B=.010\) nm, the two sweep boundaries are \(-.0370000000000682\) and \(-.0130000000000682\) nm. At the first boundary β enters the set as unresolved; at the second it passes. The nominal best-calibration discrepancy is **64.99999999993** reading standard deviations. This fixture tests three dispositions and demonstrates why “unique within .100 nm” must not be reported as a good fit at the reading precision.
- On the identical α regime-test input, I get \(|d|+U=0.0999999995000462\) nm with shared constants and \(0.1000000009482270\) nm with adjusted constants: pass and unresolved, respectively. Both outcomes follow the registered predicate without numerical slack. The four intended robust singletons have worst-case statistics near .095 nm, safely off the .100 nm boundary. The midpoint perturbations reverse the γ/δ ranks without changing their set.
- The [NIST ASD v5.12 H I output (2024)](https://physics.nist.gov/cgi-bin/ASD/lines1.pl?spectra=H+I&low_w=409&upp_w=657&unit=1&format=0&show_obs_wl=1&unc_out=1&show_av=3&bibrefs=1&allowed_out=1&conf_out=on&term_out=on) confirms the four positions, quoted uncertainties and reference codes in the **observed vacuum** column. Its note says the bare principal-number rows correspond to completely unresolved fine structure; it does not establish a universal laboratory centroid. Both constants and their uncertainties match NIST’s CODATA 2022 entries for [\(R_\infty\)](https://physics.nist.gov/cgi-bin/cuu/Value?ryd) and [\(m_p/m_e\)](https://physics.nist.gov/cgi-bin/cuu/Value?mpsme). My raw TSV request returned HTTP 403, so I did **not** independently reproduce the digest this turn. Enforce the proposed archive gate: a rendered table verifies row selection, not authorized bytes (`nuclear/solutions/v1/template.md:49–57`).

**MINOR — boundary of the input contract.** Finite operands need not produce finite scores: even a valid in-band \(y\) paired with a positive subnormal \(s\) can overflow \(d_n/s\). None of the registered fixtures approaches this regime. For a reusable worker, specify a tagged diagnostic for an unrepresentable score; do not silently emit invalid JSON or relabel a numerical failure as “absent.”

**Practical and stakeholder audit.** `tools/README.md:7–16` lists a Linux i7-7700K with 32 GB on `tosh`. A one-worker, four-template stdlib batch is credible there; neither the 128 MiB address-space cap nor the 2 s deadline has been demonstrated. Label the five fresh-process repeats as such: page-cache state is uncontrolled, and these are not warm-interpreter timings. The main trust risk is presenting the two previously seen Wood rows as independent held-out successes. Grouping them, recording their shared reduction, and explicitly calling the result an exposed catalogue check resolves that objection. The uncontaminated measured-evidence gap and pilot dependency remain (`.tasks/task-nuclear-measurement-inference.md:5,17–19`).

VERDICT: NO-BLOCKING-OBJECTIONS