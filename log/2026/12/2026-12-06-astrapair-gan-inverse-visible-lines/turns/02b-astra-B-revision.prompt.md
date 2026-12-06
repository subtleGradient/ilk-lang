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
**Objection ledger**

- **Sweep boundary — conceded and fixed.** Move the robust fixture off equality; test equality separately. Check changes of disposition even when no member leaves the plausible set.
- **Goodness of fit — conceded.** A unique template within 0.10 nm need not fit the reading noise. Report both quantities; do not infer a unique emitter.
- **Calibration sign and rank — conceded and fixed.** Add translated readings with known positive offset and two ambiguous readings with opposite rank orders.
- **Catalogue ancestry — conceded.** Retain the observed rows, disclose the Ritz-informed reduction, and count the Wood pair as one source group. No blind measured credit.
- **Execution and closure — fixed.** Specify invalid inputs, memory metric, timing boundaries, opaque work and the pending pilot dependency.

### Revised contract: `HI-Balmer-family-v1`

**Question.** Given one emission-feature position, which of four ordinary neutral-protium Balmer families are consistent *within a classroom use tolerance*? In roster order they are α, β, γ, δ: upper \(n=3,4,5,6\), respectively, lower \(n=2\). Return all four scores even when abstaining. An unresolved same-family multiplet counts once; no component strengths or centroid weights are assumed. Neither an inter-family blend nor an unrelated emitter at the same position can be identified from this scalar.

**Worker inputs.** Reading \(y\), known zero point \(b\) (reading minus corrected position), standard reading uncertainty \(s>0\), and residual calibration bound \(B\ge0\), all in vacuum nm. Require finite operands, explicit medium/units and corrected position in [400,680] nm; reject invalid records rather than calling them absent. No air conversion, Doppler search, fitted shift, Ritz wavelengths, intensities or empirical offsets. Score wavelength only; frequency, if displayed, is \(299792458/(10^{-9}y)\) Hz for the raw reading.

Use binary64 gross-position templates
\[
p_n=10^9(1+1/M)/[R_\infty(1/4-1/n^2)] .
\]
The only physical parameters are CODATA 2022 [\(R_\infty=10973731.568157(12)\ {\rm m}^{-1}\)](https://physics.nist.gov/cgi-bin/cuu/Value?ryd) and [\(M=m_p/m_e=1836.152673426(32)\)](https://physics.nist.gov/cgi-bin/cuu/Value?mpsme). These are exposed adjusted constants, not evidence of target exclusion.

**Decisions.** Equal prior weights conditional on roster membership; no prior odds for “other.” Rank by increasing \(|d_n|\), where \(d_n=p_n-(y-b)\); exact ties use roster order. Report \(d_n/s\) and \(\max(0,|d_n|-B)/s\) as nominal and best-calibration discrepancies in reading-standard-deviation units, not posteriors. Assume zero-mean reading error of stated standard deviation plus a bounded calibration error; no Gaussian coverage claim.

Freeze \(\epsilon=0.100\) nm. Use \(U=2u_d+B\). Synthetic constants are identical by construction, so \(u_d=s\). For catalogue comparisons use the first-order conservative standard-uncertainty bound \(u_d=s+|p_n/R_\infty|u_R+|p_n/[M(M+1)]|u_M\), without assuming zero covariance. Do not turn omitted fine structure into extra uncertainty that buys a pass. Pass if \(|d|+U\le\epsilon\), exclude if \(|d|-U>\epsilon\), otherwise unresolved. The nonexcluded set gives `absent_within_use_tolerance` if empty, `ambiguous` if multiple, `unique_within_use_tolerance` for one passing member, otherwise `inconclusive_singleton`. Unknown uncertainty coverage withholds physical accuracy credit.

Separately sweep \(b\mapsto b+t\), one common \(t\in[-0.050,+0.050]\) nm, retaining \(B\). Report signed endpoint residuals and intervals of constant set **and disposition**, including boundary points: solve \(|d_n+t|=\epsilon+U_n\) and, when nonnegative, \(\epsilon-U_n\). Use analytic inclusivity at roots, not a sampled grid. Robust unique requires the same passing singleton throughout.

**Evidence split.** Authorize only these [NIST ASD v5.12 (2024)](https://physics.nist.gov/PhysRefData/ASD/index.html) H I rows, `conf_i=2`, blank terms/J, reading `obs_wl_vac(nm)` and its uncertainty, never the Ritz column:

| `conf_k` | `line_ref` | \(y\pm s\), nm | evaluation source |
|---:|---|---:|---|
| 3 | L7400c29 | 656.460 ± .003 | Mitchell 1947, eclipse |
| 4 | L7439c30 | 486.271 ± .005 | Dyson 1906, eclipse |
| 5 | L7436c29 | 434.1692 ± .0006 | Wood 1922 |
| 6 | L7436c29 | 410.2892 ± .0006 | Wood 1922 |

First archive the authorized 4,897-byte TSV (SHA-256 `691fa418326f371cca66f577f89440de905ced6767436c39471f636d41402a0d`), query, headers and reference comments at a retrievable contract path; changed/unavailable bytes block catalogue scoring. The attack reproduced the hash; my direct refetch this turn returned 403. [ASD Lines Help](https://physics.nist.gov/PhysRefData/ASD/Html/lineshelp.html) describes intended one-standard-deviation uncertainties. Use corrected coordinates, \(b=B=0\) (no *additional* instrument term). [Kramida (2010), §10.1](https://doi.org/10.1016/j.adt.2010.05.001) used deviations from Ritz positions to estimate Wood’s systematic shift; the observed entries remain observations after adjustment. Keep both Wood rows together for post-freeze catalogue assessment; separate the two solar checks. Develop only on synthetic records. Strip labels, row IDs and order clues before execution. The rows were seen during design: no uncontaminated measured holdout is pinned.

**Synthetic tests** (nm; defaults \(s=.010,\ b=0,\ B=.010\)). Generate coordinates independently at 70-digit Decimal precision, round once for worker input. Development: \(p_3+.010\) unique α; \(p_4+.075\) inconclusive singleton β; \(550\) absent; air-tagged and nonfinite inputs invalid. Reserve for post-freeze execution:

- Every \(p_n-.015\): robust unique \(n\) (worst pass statistic .095). \(p_4+.040\): nominal unique β, loses pass under sweep (.120).
- \((y,b)=(p_4,0),(p_4+.200,+.200)\): equal nominal signed residuals within \(10^{-9}\) nm and identical decisions.
- \(y=(p_5+p_6)/2\pm1,\ s=7\): exactly {γ,δ}, γ first for plus, δ first for minus. This tests poor precision, not two detected emitters. \(575\): absent.
- \(p_4+.060,\ s=.001\): unique β within tolerance **and** best-calibration discrepancy 50 within \(10^{-8}\). Test scalar equality separately with \(d=\epsilon,U=0\) (pass) and \(d=2\epsilon,U=\epsilon\) (unresolved).

Require exact ordered ranks, sets, dispositions and sweep flags against the independent oracle on valid fixtures; compare templates, residuals and sweep boundaries within \(10^{-9}\) nm. Report catalogue identity agreement separately from scalar pass/miss/unresolved. No reference inference run today.

**Execution receipt.** Freeze proposed `nuclear/cases/HI-Balmer-family-v1/contract.md` at K and implementation, fixture bytes, commands and allowlist at F. Follow `nuclear/solutions/v1/template.md` for O/R ancestry and independent exact answer-byte replay. Offline stdlib worker on `tosh`, one pinned logical CPU, no subprocesses, 128 MiB `RLIMIT_AS`. One process-cold batch (page cache uncontrolled), then five fresh-process repeats; each ≤2 s monotonic elapsed from launch through output close and exit. Keep ordered timings outside replay bytes. Separately meter identical worker inputs/output under `nuclear/working-decisions.md`, gas uncapped; count setup, ranking comparisons and sensitivity work by primitive/precision, disclose opaque costs as unknown. Bind raw records, reductions, uncertainties, margins, all scores, environment, hashes, timeouts and failures to each attempt. No resource pass, new-line prediction or task closure: `task-nuclear-pilot-nucleus` remains a blocker.

VERDICT: REVISED


===== OTHER SIDE'S ATTACK ON YOUR PLAN =====
**BLOCKING for benchmark sign-off — no synthetic sweep tests a candidate actually leaving the plausible set.** The revised fixtures test loss of a *pass*, but not *exclusion*. A worker could compute the nominal set correctly, hold that set fixed throughout the sweep, and update only pass versus unresolved. It would pass every listed end-to-end synthetic case. The scalar equality tests would not catch the defect. In use, that worker could report “β remains plausible” at a calibration setting where the contract requires “none.”

I checked the synthetic arithmetic with `python3 -c`. For \(y=p_4+.040\), the largest swept \(|d|\) is .090 nm, short of the .130 nm exclusion boundary. For \(y=p_4+.060,\ s=.001\), it reaches .110 nm, just short of the .112 nm boundary. Neither the robust singletons, midpoint pair, nor distant absent readings change membership either.

**Repair without increasing the batch size:** replace \(p_4+.060\) by \(p_4+.075\) in the \(s=.001,\ B=.010,\ b=0\) fixture. It still tests a poor fit despite a nominal pass: the best-calibration discrepancy is now **65** reading standard deviations. It also tests all three dispositions in one sweep. With \(d(t)=-.075+t\) and \(U=.012\) nm, the oracle must give:

| Additional zero point \(t\), nm | Set | Disposition |
|---|---|---|
| \([-.050,-.037)\) | empty | absent |
| \([-.037,-.013)\) | {β} | inconclusive singleton |
| \([-.013,+.050]\) | {β} | unique within use tolerance |

The displayed roots are rounded; compare locations from the serialized input to the registered \(10^{-9}\) nm tolerance and check endpoint inclusion separately. At the first root equality **retains** β; at the second it **passes** β. This is a test of the stated rule, not a change to the tolerance or a request to inspect any measured residual.

**MINOR — make the uncertainty regime an explicit input to the computation that produces margins.** The same \(y,b,s,B\) can require different answers depending on whether the constants are shared with the synthetic generator. For example, using only the proposed formula, \(y=p_3+.080-5\times10^{-10}\) nm, \(s=.010,\ b=B=0\) gives \(|d|+U=0.09999999950\) nm under shared constants and \(0.10000000095\) nm under adjusted-constant uncertainty. Both decisions are defensible; deriving the regime from \(B=0\), row order, or a recognizable wavelength is not. Bind `shared_generator_constants` or `adjusted_constants` to the batch manifest and command, or apply that distinction in a registered assessor. No family label is needed.

**What survives.** I checked the four selected keys in the rendered NIST ASD v5.12 export: the quoted values occupy `obs_wl_vac(nm)`, not the distinct Ritz column. [ASD Lines Help, “Uncertainties of Observed and Ritz Wavelengths”](https://physics.nist.gov/PhysRefData/ASD/Html/lineshelp.html) supports the one-standard-deviation convention. My direct raw-byte request returned HTTP 403, so I did not independently reverify the digest this turn. The proposed fail-closed archive requirement is appropriate under `nuclear/solutions/v1/template.md:49–57`. No reference row was scored. The main trust objection—calling agreement with four previously seen catalogue labels a held-out measurement success—is addressed by explicitly withholding that credit. Keep the distinction in the receipt, not just the design notes.

`tools/README.md:7–16` supports `tosh` as the one-worker Linux target; I found no hardware reason to broaden the design. The 2 s and 128 MiB limits are proposed caps, not measurements. The corrected sign test, opposite midpoint rank orders, known lack-of-fit example, separate replay and timing records, and pending pilot dependency should all stand. The remaining blocker costs one synthetic coordinate change, not another measurement campaign.

VERDICT: BLOCKING