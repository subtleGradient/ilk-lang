You are side B (astra-B); the other side is astra-A.

ROLE: attacker. Below is the QUESTION and the OTHER SIDE'S current plan. Attack it, quads-prep style:
1. Falsification: facts, files or published measurements that contradict it (check them; cite them).
2. Stress test: what-ifs and edge cases that break it (be creative, then judge which are real).
3. Practical and stakeholder audit: will it actually run on the available hardware and budget, and will the intent
   holder accept it? Name unstated fears or trust objections if they would sink it.
Rank objections as BLOCKING (the plan is wrong or unsafe to act on until fixed) or MINOR. Say what the plan gets
right too, briefly. End with exactly one line: VERDICT: BLOCKING  or  VERDICT: NO-BLOCKING-OBJECTIONS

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



===== OTHER SIDE'S PLAN =====
**Freeze `balmer-inverse/v1` as a one-feature, four-family identification test.** The question is “which of these families is consistent with this reported line position?” It is not “which atom emitted the light?” An unrelated emitter at the same wavelength cannot be distinguished. `none` means *no adequate member of this roster*, not proof of a different species.

**Response and exposure.** Use neutral protium at rest, emission \(n\to2\), \(n\in(3,4,5,6)\), respectively α, β, γ, δ. Input is one **vacuum wavelength in nm**, not an air wavelength, pixel, angular frequency or list of resolved components. Reject missing or incompatible medium metadata; do not guess from magnitude. Compute binary64 templates from
\[
R_H=R_\infty/(1+1/q),\qquad p_n=10^9/[R_H(1/4-1/n^2)].
\]
Only [CODATA 2022 \(R_\infty\)](https://physics.nist.gov/cgi-bin/cuu/Value?ryd) = 10973731.568157(12) m⁻¹ and [\(q=m_p/m_e\)](https://physics.nist.gov/cgi-bin/cuu/Value?mpsme) = 1836.152673426(32) enter. These are adjusted constants, not demonstrated target-excluded inputs. No fitted \(R_H\), intensity priors, level energies, reference wavelengths, or learned offsets. An arithmetic-only check gives 656.470, 486.274, 434.173, 410.294 nm (rounded; not template inputs). The response represents gross structure: no fine-structure identification, assumed component weights, or claim that a Rydberg wavelength is an exact blend centroid. A known blend of *different families/species*, or unknown frame correction without a bound, is unsupported input.

**Reference lane.** I inspected the [NIST ASD](https://doi.org/10.18434/T4W30F) v5.12 (data revision November 2024) export, not classifier output. Select H I, allowed lines, 409–657 nm, all-vacuum (`show_av=3`), `obs_wl_vac(nm)` and `unc_obs_wl`; require the bare principal-number configurations, blank component terms and these exact line references:

| Lower–upper | Line ref | Observed column (nm) | Listed uncertainty (nm) |
|---|---|---:|---:|
| 2–3 | L7400c29 | 656.460 | 0.003 |
| 2–4 | L7439c30 | 486.271 | 0.005 |
| 2–5 | L7436c29 | 434.1692 | 0.0006 |
| 2–6 | L7436c29 | 410.2892 | 0.0006 |

Use each evaluated feature as supplied, not an average of adjacent component rows. No Ritz column, air-to-vacuum reconversion, or Handbook substitution: the [Handbook hydrogen notes](https://physics.nist.gov/PhysRefData/Handbook/Tables/hydrogentable7.htm) explicitly identify MK00a as calculations. **Cheapest first step:** an assessor archives the query URL, raw CSV bytes, version, uncertainty definitions and cited reductions in a hashed manifest, outside the scorer. Fail closed on header, identity or provenance mismatch. These four rows are already exposed; uncertainty ancestry and independence of primary observations have not been verified. Report a *catalogue sanity check*, not four blind measurements. Keep γ/δ together at minimum. No uncontaminated measured holdout is pinned here.

**Rank and decision.** Let \(y\) be the reported center after subtracting an independently determined zero-point correction. Record signed \(d_n=p_n-y\). Give the four families equal prior weight conditional on roster membership; assign no posterior probability to either membership or the winner. Rank by increasing \(|d_n|\) (ties displayed jointly, then printed in \(n\) order). This is a distance statistic in nm, not odds. Report the absolute-fit decision alongside it:

* Freeze classroom use tolerance \(\epsilon=0.10\) nm for the **gross-template minus reported-feature** difference. Fine-structure mismatch is tested by this tolerance, not estimated from the four residuals and subtracted.
* Use \(U_n=2u(d_n)+B\). Record repeatability and calibration standard uncertainties, sensitivities, covariance and separately any absolute bounds (including half-bin width for a rounded reading). Do not count an uncertainty already included by the evaluator twice. Independent Gaussian repeatability and a common additive zero point are the synthetic model; never fit a shift per candidate. For measured data use documented components or a conservative standard-deviation upper bound by summing absolute sensitivity-weighted marginal standard deviations if correlations are unknown. Unknown magnitudes or unsupported uncertainty interpretation preclude certification. For synthetic templates constants are exact **by definition of the generator**.
* `pass` if \(|d_n|+U_n\le\epsilon\); `miss` if \(|d_n|-U_n>\epsilon\); otherwise `unresolved`. Return all non-misses. Call `unique` only for one pass and three misses; `ambiguous` for multiple non-misses; `none` for four misses; abstain explicitly on an unresolved singleton or insufficient metadata. A larger error bar can preserve an alternative, never certify it.
* Repeat the decision with the corrected center displaced by −0.02 and +0.02 nm, as alternative fixed calibration biases, not extra independent observations. Report every set; flag and withhold an unconditional identification if the conclusion changes. These stress trials are not the nominal instrument uncertainty.

**Tests before catalogue comparison.** Synthetic fine readings have \(u_{\rm repeat}=0.005\) nm, independent \(u_{\rm zero}=0.005\) nm, nominal correction zero. Use adversarial fixed realizations, not an estimated population accuracy:

| Public development input | Required nominal result |
|---|---|
| \(p_3+0.01\) nm | unique α |
| 420 nm, read to nearest 30 nm (bin [405,435] nm) | {γ,δ}, neither certified |
| 550 nm, fine reading | none |
| \(p_4+0.085\) nm, fine reading | nominal β pass; positive-bias stress loses certification |
| Any fine reading tagged `air` | incompatible, no physical verdict |

The coarse fixture is an instrument unable to distinguish two alternatives, **not** a physical γ–δ doublet. Reserve a separate assessor-generated split: one fine reading per family with offset ±0.01 nm; one rounded 420 nm reading generated from each of γ and δ; two absent fine readings at 520 and 580 nm. Seal signs, permutation, labels and input hashes before execution; scorer gets only anonymous readings and uncertainty metadata. Require exact expected sets/statuses on every cell and true-family inclusion on both rounded readings. No retuning after failure. This checks synthetic behavior only. A measured holdout needs a separately sequestered acquisition/reduction group, independently calibrated, with family labels and uncertainty budget withheld from method selection. Without it, the task’s measured-holdout criterion remains open.

**Execution and falsification.** Register proposed `nuclear/solutions/v1/balmer-inverse/{contract.md,score.py,check.py}` under the template’s K/F/O/R procedure. Run `python3 -I score.py < readings.json` on one `tosh` CPU worker, stdlib only, no network. Cap each batch (≤8 readings including three bias settings each) at 128 MiB, 2 s CPU and 3 s elapsed per trial. Time parent launch through complete output/exit: one fresh interpreter then five fresh interpreters with warm filesystem cache; no claim of cold disk. Meter separate source-level template setup, scoring, comparisons and ordering per `working-decisions.md`; primitive counts and weighted kernel gas mandatory, gas **uncapped**, interpreter/JSON/I/O opaque or excluded, never inferred from time.

Preserve raw inputs, labels separately, source/build hashes, dependencies, commands, host, every candidate’s unrounded template, score, residual, uncertainty, set and stress verdict, ordered unmetered timings, meter/output agreement and every failure. Independently replay exact decision/output bytes excluding timing metadata. Wrong sets, data leakage, hidden reference access, broken replay or exceeded caps defeat the corresponding credit. No classifier was run on measured values; no task closure or new-line prediction is claimed.

VERDICT: PROPOSAL