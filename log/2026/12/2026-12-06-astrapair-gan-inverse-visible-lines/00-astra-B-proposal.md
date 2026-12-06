<!-- openai/gpt-6.2-astra#high · propose · ses_db2bef5a7ffe6yP1G54imzbev2 · 169 s -->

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
