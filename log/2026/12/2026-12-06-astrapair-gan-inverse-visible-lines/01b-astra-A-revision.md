<!-- openai/gpt-6.2-astra#high · revise · ses_db2ba69faffeqP49d1ns2wOktT · 59 s -->

**Objection ledger**

- **Reference admissibility — conceded.** The observable for the catalogue check is the evaluated feature *as published*. Its listed uncertainty is not an uncertainty budget for transferring it to an at-rest lamp. No physical pass or miss from that check.
- **Rank and correction sign — fixed.** Add a nonzero independent correction and test all four signed residuals, scores, ranks and decisions at every calibration setting against a separate arithmetic oracle.
- **Split independence — conceded.** The sealed synthetic split tests conformance, not generalization. Two labels behind identical coarse readings count as one distinct scorer input.
- **Execution limits — fixed in the contract, not yet verified on hardware.** Pin and test the launcher, stage only allowlisted bytes, enforce isolation and limits, and retain every trial disposition.

## Revised benchmark: `balmer-inverse/v1`

**Question and response.** Given one line position, which of four neutral-protium emission families at rest are consistent with it? The roster is exactly \(n\to2\) for \(n=3,4,5,6\) (α, β, γ, δ). Input is **vacuum wavelength in nm**. Reject air, unspecified medium, frequency, or pixel coordinates; do not infer units from magnitude. Known cross-family blends and unbounded frame corrections are unsupported. An unrecognized coincident emitter is indistinguishable by position alone.

Compute binary64 templates \(p_n=10^9(1+1/q)/[R_\infty(1/4-1/n^2)]\) nm. The only physical constants are CODATA 2022 [\(R_\infty=10973731.568157(12)\ {\rm m}^{-1}\)](https://physics.nist.gov/cgi-bin/cuu/Value?ryd) and [\(q=m_p/m_e=1836.152673426(32)\)](https://physics.nist.gov/cgi-bin/cuu/Value?mpsme). These adjusted inputs are exposed, not proven target-excluded. No fitted offsets, catalogue wavelengths, level tables, component weights or intensity priors in templates. This is a gross-structure response, not an exact unresolved-doublet centroid.

**Decision.** For raw position \(x\) and independently estimated instrument offset \(c\) (instrument minus standard), use \(y=x-c+s\). Run \(s=0,-0.020,+0.020\) nm; stresses are alternative fixed biases, not extra observations or uncertainties. Set \(d_n=p_n-y\); rank all four by increasing \(|d_n|\), reporting exact score ties jointly, then printing in \(n\) order. Equal priors conditional on roster membership; no membership prior or posterior odds.

Freeze use tolerance \(\epsilon=0.100\) nm. Use \(U_n=2u(d_n)+\sum B_i\), where \(u(d_n)^2=J\Sigma J^\top\) for the signed difference, and \(B_i\) are separately justified absolute bounds. For unknown correlations use the conservative sum of absolute sensitivity-weighted standard uncertainties; unknown magnitudes preclude certification. Do not double-count evaluator, rounding or calibration contributions. Gross-structure mismatch is tested against \(\epsilon\), not fitted away.

Pass if \(|d_n|+U_n\le\epsilon\); miss if \(|d_n|-U_n>\epsilon\); otherwise unresolved. Return all non-misses: `unique` requires one pass and three misses; `ambiguous` requires multiple non-misses; `none` requires four misses; an unresolved singleton gets `abstain` with that candidate retained. Incompatible metadata gets no physical decision. Report every stress result; withhold unconditional identification if status or plausible set changes. `none` excludes only this roster at this tolerance.

**Synthetic tests.** Constants are exact generator definitions. Model independent Gaussian repeatability and zero-point estimation errors, each with standard uncertainty 0.005 nm (zero point shared within a calibration group). Use fixed test realizations, not sampled accuracy estimates. Unless stated, \(c=0\), rounding bound zero.

| Public input (nm) | Required result |
|---|---|
| \(x=p_4+0.145,\ c=+0.080\) | Unique β at all settings. Worst pass margin uses \(0.085+0.01414214<0.100\); ignoring or adding \(c\) fails. |
| \(x=420\), nearest 30 nm, \(B=15\) | Rank δ, γ, β, α; plausible {γ, δ}, neither certified. Rank measures distance to the **printed center**, not resolution within the bin. |
| \(x=550\) | `none` |
| \(x=p_4+0.085\) | Nominal unique β; \(s=+0.020\) gives unresolved singleton, hence calibration-sensitive abstention. |
| Fine α input tagged `air` | Unsupported |

Reserve eight assessor-ordered conformance rows: one \(p_n\pm0.010\) per family, one 420 nm rounded reading generated from each of γ and δ, and absent fine readings at 520 and 580 nm. Seal signs, permutation, truth and hashes before execution. Require four unique identities, the same two-member set twice, and two empty sets, at all settings. Seven distinct scorer inputs; no claim of seven independent acquisitions. Separately implement a 50-digit stdlib `Decimal` oracle from the contract and serialized inputs, without importing scorer code. Require absolute agreement within \(10^{-9}\) nm for templates, corrected centers, residuals, scores and margins; exact agreement for full ordering, statuses, sets and sensitivity flags. Byte replay alone is not correctness.

**Reference check, after freeze only.** I checked the [NIST ASD v5.12 (2024) all-vacuum H I output](https://physics.nist.gov/cgi-bin/ASD/lines1.pl?spectra=H+I&low_w=409&upp_w=657&unit=1&format=0&show_obs_wl=1&unc_out=1&show_av=3&bibrefs=1&allowed_out=1&conf_out=on&term_out=on). Select only bare principal-number configurations with blank terms. These are evaluated **observed** wavelengths, not Ritz values; [ASD help](https://physics.nist.gov/PhysRefData/ASD/Html/lineshelp.html) specifies one-standard-deviation uncertainties.

| Family | Vacuum nm ± listed uncertainty | Acquisition / evaluation reference |
|---|---|---|
| α | 656.460 ± 0.003 | Mitchell (1947), eclipse; L7400c29, systematic shift corrected |
| β | 486.271 ± 0.005 | Dyson (1906), eclipse; L7439c30, wavelength scale revised |
| γ | 434.1692 ± 0.0006 | Wood (1922); L7436c29, systematic shift corrected |
| δ | 410.2892 ± 0.0006 | Same Wood source and correction reference |

Assessor archives query, CSV, HTML notes, line-reference comments and reduction provenance with retrievable hashes. Fail closed on mismatch. ASD describes these unresolved entries as pertinent to solar-corona observations; that is not an acquisition description for Wood. All share Kramida’s evaluation; deeper calibration ancestry is unknown. Report descriptive distances and ranks to published positions only, physical compatibility `unsupported`. No uncontaminated measured holdout is pinned. That criterion requires a separately sequestered acquisition/reduction group with documented frame, calibration and feature uncertainty, independently assigned labels, and output bound before disclosure. The task remains open.

**Execution and receipt.** Apply `nuclear/solutions/v1/template.md`: freeze `nuclear/solutions/v1/balmer-inverse/contract.md` at K; bind scorer, independent checker, launcher, runtime and manifest at F. On `tosh`, stage verified frozen blobs in an empty sandbox, not the synced worktree. Expose only pinned runtime, `score.py` and anonymous stdin; no labels, oracle, catalogue files or network. Use a network namespace, one CPU affinity slot, one process, `python3 -I score.py`, `RLIMIT_AS=128 MiB`, `RLIMIT_CPU=2 s`, and parent monotonic 3 s kill deadline from launch through output and exit. Fail closed if controls unavailable. Per batch of ≤8 readings, record first fresh-process trial and five fresh-process warm-cache trials; all must meet caps, no cold-disk claim.

Separately meter template setup, uncertainty, scoring and ordering under `nuclear/working-decisions.md`’s source-operation schedule; primitive counts and weighted kernel gas mandatory, **uncapped**. Disclose opaque runtime and exclusions; never convert time to gas. Require metered/unmetered decision-byte agreement. Register artifacts at O and receipt at R per template: preserve raw inputs, labels separately, all per-candidate unrounded values and uncertainty components, exposure, hashes, commands, host, timings, exits, timeouts and failures. Independently replay exact canonical decision bytes excluding timing metadata. Report coverage, accuracy, gas and cap outcomes separately. No reference classifier run, hardware result or new-line prediction is claimed.

VERDICT: REVISED
