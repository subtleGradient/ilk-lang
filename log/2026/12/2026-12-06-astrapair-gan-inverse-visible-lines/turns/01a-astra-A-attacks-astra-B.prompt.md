You are side A (astra-A); the other side is astra-B.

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
**Freeze `HI-Balmer-family-v1`: identify a principal-quantum-number family from one reported line position, not an isotope or a fine-structure component.** Return a ranked list of all four families, a plausible set, and a disposition. “Absent” means *none of these four explains this reading at the declared precision*, not “there is no hydrogen.” I inspected source rows to establish feasibility; I did not score them or fit a classifier.

**Observable and templates.** One input is one emission feature in the 400–680 nm window, with vacuum wavelength \(y\) in nm, standard uncertainty \(s\), and calibration metadata. The roster, in tie-break order, is ordinary neutral protium \(3,4,5,6\to2\) (α, β, γ, δ). Each family has **one** gross-structure template:
\[
p_n=\frac{10^9(1+1/M)}{R_\infty(1/4-1/n^2)}\ {\rm nm}.
\]
Only physical inputs: [CODATA 2022 \(R_\infty\)](https://physics.nist.gov/cgi-bin/cuu/Value?ryd) \(=10973731.568157(12)\ {\rm m}^{-1}\) and [\(M=m_p/m_e\)](https://physics.nist.gov/cgi-bin/cuu/Value?mpsme) \(=1836.152673426(32)\). Use binary64, no rounded line list, lookup corrections, fitted offset, intensities, or energy-level tables. If reporting frequency, use \(299792458/(10^{-9}y)\) Hz, not angular frequency; score only in wavelength. Reject air, unspecified medium, unknown uncertainty, and mixed units as invalid input, not absent candidates. An unresolved same-family multiplet gets a family answer only; no assumed component weights. This does not identify contributors to an inter-family blend. No Doppler/redshift search.

**Reference authorization and split.** The following are the four *evaluated observed* gross-feature rows I found in [NIST ASD, SRD 78, v5.12 (November 2024)](https://physics.nist.gov/PhysRefData/ASD/index.html). Select on `conf_i="2"`, `conf_k` as shown, blank terms/J, exact `line_ref`, nonempty `obs_wl_vac(nm)` and `unc_obs_wl`. Never fill a blank from `ritz_wl_vac(nm)`.

| `conf_k` | `line_ref` | observed nm | quoted uncertainty nm | ancestry |
|---|---|---:|---:|---|
| 3 | L7400c29 | 656.460 | 0.003 | Mitchell, eclipse spectrum (1947) |
| 4 | L7439c30 | 486.271 | 0.005 | Dyson, eclipse spectra (1906) |
| 5 | L7436c29 | 434.1692 | 0.0006 | Wood, Balmer spectrum (1922) |
| 6 | L7436c29 | 410.2892 | 0.0006 | same Wood source |

ASD's reference comments identify Kramida (2010) systematic-shift corrections (`c29`) and wavelength-scale revision (`c30`). The solar rows are **not** lab lamp measurements. Reproduce via `https://physics.nist.gov/cgi-bin/ASD/lines1.pl?` plus:

```text
spectra=H%20I&output_type=0&low_w=400&upp_w=680&unit=1&format=3&line_out=0&en_unit=0&output=0&page_size=100&show_obs_wl=1&show_calc_wl=1&show_av=3&unc_out=1&bibrefs=1&conf_out=on&term_out=on&J_out=on&allowed_out=1&forbid_out=1
```

I get 4,897 TSV bytes, SHA-256 `691fa418326f371cca66f577f89440de905ced6767436c39471f636d41402a0d`. **Cheapest first step:** archive and verify these bytes, headers, four row keys, uncertainty definition and reference comments, *without running inference*. A changed export is not an authorized substitute.

Development uses synthetic inputs only. Reserve both Wood rows together for post-freeze lab-catalogue testing; report the two solar rows separately as catalogue checks, not extra lamp trials. Strip row keys, order clues and labels before execution. This split withholds rows from fitting, **not from human exposure**. The evaluator corrections and H-spectroscopy ancestry of adjusted constants preclude an independence claim. I have not pinned an uncontaminated measured holdout; the task's independent measured-evidence gap remains open.

**Statistic and decision.** Equal prior weights conditional on membership; no learned class frequencies or prior probability of “other.” For known additive zero point \(b\) (reading minus corrected position), \(d_n=p_n-(y-b)\). Rank by increasing \(|d_n|\); also print signed residual and standardized residual relative to the stated reading noise (not a posterior). Use tolerance \(\epsilon=0.10\) nm for this classroom use. Unknown component displacement is an error of the tested gross-position approximation, not a free fit or a reason to enlarge ε.

For synthetic inputs use the stated centroid noise \(s\), fixed generating constants, and a separate hard zero-point bound \(B=0.010\) nm. For catalogue inputs use published corrected coordinates, \(b=0\), published standard uncertainty if verified, no additional synthetic instrument error. Use \(U=2u_d+B\); absent a covariance certificate conservatively upper-bound \(u_d\) by \(s+\sum_j|\partial p/\partial c_j|u_j\) for the two physical constants. Do not charge their uncertainty on shared exact synthetic constants. Missing uncertainty semantics or unaccounted calibration makes a physical accuracy pass unavailable.

Pass a candidate if \(|d|+U\le\epsilon\); exclude if \(|d|-U>\epsilon\); otherwise retain as unresolved. Plausible set = all nonexcluded. Empty → absent; multiple → ambiguous, even with a first-ranked member; singleton → unique **only if it passes**, otherwise inconclusive. As a separate sensitivity scenario impose an additional common calibration error \(b\in[-0.05,0.05]\) nm: report residual extrema and every set change (check candidate decision boundaries as well as endpoints). Flag a nominal unique that is not robust; never optimize \(b\) per line.

**Synthetic acceptance tests.** Freeze an independent decimal generator of the algebraic templates. Development: \(y=p_3+0.01,s=0.01\) → unique α; \(y=(p_5+p_6)/2,s=7\) → exactly {γ,δ} (analytic half-gap 11.940 nm, deliberately poor centroid precision); \(y=550,s=0.02\) → empty. Also \(y=p_4+0.075,s=0.01\) → unresolved singleton; an air-tagged copy must fail validation. Post-freeze synthetic test: each \(p_n-0.02,s=0.01\) unique; midpoint above plus 1 nm, same \(s\), still the pair; \(575,s=0.01\) empty. These are deterministic stress cases, not estimates of population accuracy. Require exact sets/dispositions, including sensitivity flags checked by interval arithmetic; wrong unique, forced nearest match or silent conversion fails. Check templates against decimal to \(10^{-9}\) nm. Score catalogue singleton identities and scalar margins separately; preserve every miss.

**Execution receipt.** Proposed `nuclear/cases/HI-Balmer-family-v1/`, stdlib worker, one pinned CPU on `tosh`, offline, ≤128 MiB, ≤2 s elapsed per complete batch including process startup through output close. One fresh-process cold and five fresh-process warm-cache slots; every slot must finish within cap. Meter a separate identical workload under `working-decisions.md`, counts by primitive, precision and phase including template setup and sensitivity checks; gas uncapped, opaque parsing/I/O identified, never inferred from time. Follow `nuclear/solutions/v1/template.md` K/F/O/R registration: bind allowlisted worker inputs separately from labelled assessor data, commands, runtime, hardware, raw TSV and reductions, signed scores/margins for **every** candidate, calibration scenarios, ordered unmetered timings and failures. Independently replay deterministic answer bytes; keep timing metadata outside that comparator. No implementation or resource pass is claimed today.

VERDICT: PROPOSAL