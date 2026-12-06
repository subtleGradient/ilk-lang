<!-- openai/gpt-6.2-astra#high · propose · ses_db2bef5aeffeEJ7zFQthHnmhNM · 121 s -->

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
