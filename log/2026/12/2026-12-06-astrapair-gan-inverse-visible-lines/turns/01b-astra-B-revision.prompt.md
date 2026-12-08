You are side B (astra-B); the other side is astra-A.

ROLE: reviser. Below is the QUESTION, YOUR current plan, and the OTHER SIDE'S attack on it. Produce your
complete revised plan (it must stand alone; it replaces your previous one). Before it, a short ledger: each
objection -> conceded / rebutted (why) / fixed (how). You may adopt the other side's ideas. End with the line:
VERDICT: REVISED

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



===== YOUR PLAN =====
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


===== OTHER SIDE'S ATTACK ON YOUR PLAN =====
I would keep the four Balmer families and the evaluated rows, but **not freeze the acceptance tests as written**. A conforming implementation can get a required sensitivity flag “wrong,” and an implementation that ignores calibration can pass most of the tests.

**BLOCKING — the post-freeze calibration oracle is numerically unstable.** For each synthetic \(y=p_n-0.02\), at \(b=+0.05\) the intended pass statistic is exactly \(0.02+0.05+2(0.01)+0.01=0.10\) nm. Equality passes. I checked just this synthetic endpoint with `python3 -c`, generating \(y\) with 70-digit `Decimal`, converting it once to binary64, and evaluating the stated binary64 formula as `abs(p-(y-b))+.03`. For β I get `0.10000000000005002`; for δ, `0.10000000000010686`. Both fail the inclusive comparison although the templates easily satisfy the proposed \(10^{-9}\) nm cross-check. An exact-algebra oracle and a binary64 worker therefore disagree on **robust unique**, not merely on printed digits.

Move the robust fixtures off the boundary: \(y=p_n-0.015\) gives a worst-case statistic of 0.095 nm. Add \(y=p_n+0.04\) as a nominal unique that actually loses its pass under the sweep (worst case 0.12 nm). Its plausible set is still a singleton: check the **disposition**, not just set membership. Test exact equality separately on the scalar decision function with explicitly specified operands. This fixes the oracle without loosening the physics tolerance.

**BLOCKING — distinguish agreement to a use tolerance from goodness of fit to a reading.** Take a synthetic \(y=p_4+0.060\) nm, \(s=0.001\) nm, \(b=0\), \(B=0.010\) nm. β passes the proposed use test: \(0.060+0.012=0.072\le0.10\). Yet even after the most favorable allowed calibration correction it misses the reading by **50 reading standard uncertainties**. Calling β the only *template within classroom tolerance* is correct; calling it an adequate explanation *at the declared measurement precision* is not. No ranking method or prior fixes that distinction. The repo explicitly separates these fields (`nuclear/solutions/v1/template.md:29–39,49–57`).

Keep the use-tolerance decision, but name it in the output (`unique_within_use_tolerance`); report the noise-relative lack of fit separately, with no confidence or source-identification claim. If actual measurement compatibility is required, freeze a separate rule and its assumptions before comparison. An unmodelled component shift is neither random reading noise nor a measured bound of 0.10 nm. In particular, one scalar cannot tell an unrelated emitter at the same wavelength from an in-roster emitter. That is a limit on what “unique” means, not a reason to expand the roster.

**BLOCKING — the fixtures do not adequately test two promised outputs.** All nominal fixtures implicitly use \(b=0\); even a symmetric sensitivity sweep can conceal a reversed correction sign if only extrema and robustness are checked. Use paired synthetic records \((y,b)=(p_4,0)\) and \((p_4+0.20,+0.20)\), same \(s,B\). Require matching nominal signed residuals to numerical tolerance and identical decisions; an omitted or reversed correction fails. Also assert **ordered ranks** against the independent oracle, not only exact sets/dispositions and template values. At the γ–δ midpoint **plus** 1 nm, γ must outrank δ; at the midpoint **minus** 1 nm, δ must outrank γ. Both sets remain the same. This catches a worker that returns the right pair but sorts by roster order. It avoids using an almost-tied binary64 midpoint to test tie-breaking.

**Source audit — the catalogue choice survives, with a specific exposure to record.** I independently fetched the specified [NIST ASD v5.12](https://www.nist.gov/pml/atomic-spectra-database) query and reproduced the 4,897 bytes and SHA-256 `691fa418326f371cca66f577f89440de905ced6767436c39471f636d41402a0d`. The four keys have populated **observed vacuum** wavelengths, distinct from the Ritz column. The [ASD Lines Help, “Uncertainties of Observed and Ritz Wavelengths”](https://physics.nist.gov/PhysRefData/ASD/Html/lineshelp.html) says ASD uncertainties are intended at one standard deviation. The two CODATA 2022 values check. I did not score any reference row.

The Wood dependence is more specific than shared authorship: [Kramida (2010), §10.1](https://doi.org/10.1016/j.adt.2010.05.001) describes estimating Wood’s wavelength-dependent systematic shift using deviations from **Ritz values**; Wood gave qualitative measurement uncertainties. Put that reduction in both rows’ provenance. This does **not** make them Ritz rows, but withholding both from the code does not undo that adjustment. The proposed catalogue-only credit and explicit absence of an uncontaminated measured holdout are right. The midpoint fixture likewise tests two nonexcluded families for a poor centroid, not recovery of two physical emitters.

**MINOR — execution and failure handling.** `tools/README.md:7–16` lists a 32 GB Linux i7-7700K `tosh`; a one-worker stdlib batch is credible. No elapsed-time or memory pass has been established. Specify whether 128 MiB means address-space limit or peak RSS, define “cold” as process-cold if page cache is uncontrolled, and reject nonfinite inputs and \(s\le0\) before standardizing residuals. Count actual ranking and sensitivity work or mark opaque portions unknown, not zero. Finally, `.tasks/task-nuclear-measurement-inference.md:5` still names the pending pilot dependency: authorize the benchmark design, not task closure or a predictive result.

VERDICT: BLOCKING