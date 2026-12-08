<!-- openai/gpt-6.2-astra#high · revise · ses_db2ba6a2fffe3NPpGv72rkMKKY · 72 s -->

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
