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