You are side A (astra-A); the other side is astra-B.

ROLE: synthesizer, repair pass. Below is the QUESTION, your SYNTHESIS, and the other side's AUDIT. Produce the
complete corrected synthesis (it replaces the previous one). Fix what is right in the audit; for anything you still
reject, list it under "Open disagreements" with both positions stated fairly. End with the line: VERDICT: SYNTHESIS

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



===== SYNTHESIS =====
Freeze **`balmer-inverse/v1` as a synthetic conformance benchmark**, with a separate, exposed catalogue check. The test asks which of four hydrogen line families remain consistent with one position at a tolerance of **0.100 nm**. It does not ask which emitter is most probable. No reference measurement was scored, no classifier was tuned, and no resource pass is claimed here.

### Input and forward model

Accept one rest-frame **vacuum wavelength** \(y\) in nm, an independently supplied zero point \(b=\text{reading}-\text{corrected position}\), reading standard uncertainty \(s>0\), and itemized absolute bounds totaling \(B\ge0\) for residual calibration or rounding. Require \(400\le y-b\le680\) nm. Missing or nonfinite quantities, invalid uncertainties, undeclared media, air, frequency, pixels, known cross-family blends and unbounded frame corrections are `unsupported`, not evidence of absence. A false vacuum tag or undeclared blend need not be detectable from the number.

Rank exactly neutral-protium Balmer emission families α, β, γ, δ: respectively \(n=3,4,5,6\to2\). Compute in binary64
\[
p_n=\frac{10^9(1+1/M)}{R_\infty(1/4-1/n^2)}\ {\rm nm}.
\]
Use only CODATA 2022 [\(R_\infty=10973731.568157(12)\ {\rm m}^{-1}\)](https://physics.nist.gov/cgi-bin/cuu/Value?ryd) and [\(M=m_p/m_e=1836.152673426(32)\)](https://physics.nist.gov/cgi-bin/cuu/Value?mpsme). These adjusted constants are exposed; target independence is not established. One gross-structure position represents each family, not a resolved component or universal intensity-weighted centroid. No empirical wavelength templates, fitted offsets, component weights or intensity priors. Use equal weights conditional on roster membership; assign no odds to membership itself.

### Ranking, plausible set and calibration

At zero-point stress \(t\), use \(d_n=p_n-[y-(b+t)]\). Rank by increasing \(|d_n|\); give exact ties equal rank, displayed in roster order. Report signed \(d_n\), \(d_n/s\), and \(\max(0,|d_n|-B)/s\). The last quantity measures discrepancy remaining after allowing the bound, in reading standard deviations. None is a posterior probability. Tag diagnostic overflow explicitly; never serialize infinity or convert a calculation failure into `absent`.

Bind the uncertainty regime to the batch manifest, never infer it from a row. Under `shared_generator_constants`, the constants define synthetic truth exactly, so \(u_d=s\). Under `adjusted_constants`, use the conservative first-order upper bound \(u_d=s+p_nu_R/R_\infty+p_nu_M/[M(M+1)]\) when correlations are unknown. Assume zero-mean reading error with stated standard deviation; claim no Gaussian coverage. Set \(U_n=2u_d+B\). Count each uncertainty once; do not add omitted fine structure to excuse model error.

| Candidate decision | Predicate, \(\epsilon=0.100\) nm |
|---|---|
| Pass | \(|d_n|+U_n\le\epsilon\) |
| Exclude | \(|d_n|-U_n>\epsilon\) |
| Unresolved | Otherwise |

Return every nonexcluded candidate. Four exclusions mean `absent_within_roster`; multiple survivors mean `ambiguous`; a singleton is `unique_within_tolerance` only if it passes, otherwise `inconclusive_singleton`. Report nominal results and the entire common-offset stress \(t\in[-.050,+.050]\) nm. Solve \(|d_n(0)+t|=\epsilon+U_n\) and, when nonnegative, \(\epsilon-U_n\); report dispositions on intervals **and at boundaries**, assigning equality analytically. This stress is not another uncertainty term. Claim robust identification only for the same passing singleton throughout.

### Synthetic split and acceptance

Defaults: \(s=.010,\ b=0,\ B=.010\) nm (residual calibration), shared regime. Generate positions independently with 70-digit stdlib `Decimal`, rounding once to binary64 for input. Development checks:

- \(p_3+.010\): robust unique α. The pair \((y,b)=(p_4,0),(p_4+.200,+.200)\) must agree in decisions and corrected position to numerical tolerance. At 550 nm the set is empty.
- \(p_4+.075,\ s=.001\): as \(t\) increases, absence changes to unresolved β near \(-.037\), then passing β near \(-.013\) nm; each boundary belongs to the new state. Nominal β passes despite a **65-standard-deviation** remaining discrepancy. Tolerance agreement is not a good noise fit.
- Identical \(p_3+.080-5\times10^{-10}, B=0\) input must pass α nominally under shared constants but leave α unresolved under adjusted constants. Reject missing regime, air tags and invalid uncertainties. Test comparator equality with exactly representable \((|d|,U,\epsilon)=(.0625,.0625,.125)\) (pass) and \((.1875,.0625,.125)\) (unresolved).

Reserve eight assessor-ordered rows: one \(p_n\pm.010\) per family; γ and δ each independently rounded to the nearest multiple of 30 nm (both yield **420 nm**, \(B=15\) rounding only); and 520 and 580 nm. Seal signs, permutation, serialized bytes and truth separately before execution. Throughout the sweep require four correct passing singletons, two identical sets {δ, γ} with δ nearest, and two empty sets. These are **seven distinct inputs**, not eight independent acquisitions. An independent Decimal oracle consuming the serialized inputs checks templates, corrected centers, residuals, margins and roots within \(10^{-9}\) nm, standardized diagnostics within \(10^{-8}\), and ranks, sets, dispositions and boundary inclusions exactly. No numerical slack in decisions.

### Reference authorization and missing measured test

Select only the following [NIST ASD v5.12 (2024) evaluated observed **vacuum** wavelengths](https://physics.nist.gov/cgi-bin/ASD/lines1.pl?spectra=H+I&low_w=409&upp_w=657&unit=1&format=0&show_obs_wl=1&unc_out=1&show_av=3&bibrefs=1&allowed_out=1&conf_out=on&term_out=on): bare principal-number configurations, blank terms/J, lower configuration 2. Never substitute Ritz or component rows.

| Upper \(n\) | Observed nm ± listed uncertainty | Line reference |
|---|---:|---|
| 3 | 656.460 ± .003 | Mitchell, L7400c29 |
| 4 | 486.271 ± .005 | Dyson, L7439c30 |
| 5 | 434.1692 ± .0006 | Wood, L7436c29 |
| 6 | 410.2892 ± .0006 | Wood, L7436c29 |

I verified the rendered rows and constants, not the export digest (HTTP 403). Before comparison archive the exact TSV query from `00-astra-B-proposal.md` in the named run, headers, notes, reduction references and matching 4,897 bytes, SHA-256 `691fa418326f371cca66f577f89440de905ced6767436c39471f636d41402a0d`. Otherwise record `no-reference`. Report catalogue distances and ranks only. ASD explicitly qualifies the unresolved positions as pertinent to solar-corona observations. Count Wood once; all four share an evaluation.

**No uncontaminated measured holdout is pinned.** A future measured cell requires a previously unused acquisition/reduction group, independent labels, documented medium, frame, feature selection, calibration, uncertainty and exposure, authorized before comparison. Blind credit additionally requires external evidence of output before disclosure. Neither synthetic replay nor catalogue agreement closes the task or clears `task-nuclear-pilot-nucleus`.

### Execution and receipt

Follow `nuclear/solutions/v1/template.md`: freeze `nuclear/cases/balmer-inverse-v1/contract.md` at K; bind recipe, implementation, oracle, launcher, runtime and manifests at F. On Linux `tosh`, stage verified allowlisted blobs outside the synced worktree. Preflight denied network and controller-file access, CPU affinity, limits, timeout, reaping and failure capture. Failure blocks execution. Run `python3 -I score.py --regime REGIME` on anonymous stdin, one worker, one logical CPU, no subprocesses, 128 MiB address space, ≤2 CPU seconds and ≤3 monotonic seconds launch through exit per batch of ≤8. Require every unmetered slot within caps: first fresh process plus five fresh-process repeats; cache state uncontrolled.

Gas is **uncapped**: record primitive counts by precision for setup, uncertainty, scoring, ordering and sweep under `nuclear/working-decisions.md`; identify exclusions and opaque costs. Never infer gas from time. Require metered/unmetered answer-byte agreement and independent exact replay excluding timing metadata. Register artifacts at O and receipt at R with the template’s ancestry checks. Preserve raw inputs, separate truth, all candidate scores and uncertainties, exposure, commands, hashes, host, ordered timings, exits and every failure. Report coverage, accuracy, replay and resource compliance separately.

### Open disagreements

Use the continuous calibration sweep rather than three samples: it locates where membership changes. Use the rounded-bin ambiguity fixture because distinct families then give literally identical input. Keep catalogue results descriptive rather than awarding physical passes: listed uncertainties do not bound transfer to a classroom lamp.

VERDICT: SYNTHESIS


===== AUDIT =====
**One blocker before freezing the synthetic split:** the reserved α row can be an exact copy of a development row. `90-synthesis.md:33` uses \(p_3+.010\) with default metadata for development; line 37 permits precisely that input when the assessor chooses `+` for α. With the specified 70-digit Decimal generator and one binary64 rounding, both readings are `0x1.483d63bd861e7p+9`. Sealing the sign and permuting the rows does not make a development input held out. “Seven distinct inputs” is correct *within* the reserved batch; it does not establish separation from development.

The repair is small: fix the reserved α offset to **−.010 nm**, retain the assessor’s sign choice for the other families, and have the controller reject overlap between canonical development and reserved scorer inputs before launch. Compare the values and metadata the scorer receives, not row IDs or hashes of differently formatted files. Permit the intentional **within-batch** 420 nm duplicate and keep both truth labels. Call this post-freeze synthetic conformance, not unseen-data accuracy: the rounded-bin answer was already public in `02b-astra-A-revision.md`. No tolerance, roster or resource change is needed.

**One clarification about the sweep:** the stated roots partition *candidate dispositions*, not necessarily *rankings*. At \(y=(p_5+p_6)/2+.020,\ b=0,\ s=7,\ B=.010\) nm, γ and δ both survive throughout. Their order reverses near \(t=+.020\) without a disposition change. If the receipt gives ranks only at nominal calibration, say so. If it claims ranks on whole intervals, include in-range pairwise midpoint crossings and give equal rank at the crossing. This does not affect the eight specified reserved outcomes.

**The other material objections are resolved.** Using `python3 -c` on synthetic inputs only, I reproduced the β entry and pass boundaries near −.037 and −.013 nm, the nominal discrepancy of 65 reading standard deviations, and the α regime test’s pass statistics of 0.09999999950 and 0.10000000095 nm on opposite sides of the threshold. The synthesis correctly distinguishes tolerance agreement from noise fit and a nearest candidate from an identified emitter.

I checked the four observed-vacuum rows and the unresolved-feature qualification in [NIST ASD v5.12 (2024)](https://physics.nist.gov/cgi-bin/ASD/lines1.pl?spectra=H+I&low_w=409&upp_w=657&unit=1&format=0&show_obs_wl=1&unc_out=1&show_av=3&bibrefs=1&allowed_out=1&conf_out=on&term_out=on), and the [Rydberg constant](https://physics.nist.gov/cgi-bin/cuu/Value?ryd) and [mass ratio](https://physics.nist.gov/cgi-bin/cuu/Value?mpsme) against CODATA 2022. My exact TSV request returned HTTP 403; I did not verify the digest or score any measurement. Restricting those exposed rows to descriptive catalogue checks is justified, not a misrepresentation of side B. The synthesis also correctly leaves launcher isolation, resource compliance, independent replay, the measured holdout and the pilot prerequisite unverified. The blocker concerns the proposed split, not the spectroscopy model.

VERDICT: BLOCKING