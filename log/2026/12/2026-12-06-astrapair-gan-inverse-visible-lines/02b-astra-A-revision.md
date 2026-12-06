<!-- openai/gpt-6.2-astra#high · revise · ses_db2b7810cffepGDjby4eypgX6Q · 55 s -->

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
