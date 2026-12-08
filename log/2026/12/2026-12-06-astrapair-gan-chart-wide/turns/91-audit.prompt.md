You are side B (astra-B); the other side is astra-A.

ROLE: auditor. Below is the QUESTION and the SYNTHESIS written by the other side from both plans. Audit it
as an attacker would (falsification, stress test, practical/stakeholder audit), and also check that it did not drop
a correct objection or misrepresent your side's plan. End with exactly one line:
VERDICT: BLOCKING  or  VERDICT: NO-BLOCKING-OBJECTIONS

Repository root: /home/tom/Work/tries/2026-12-05-assembly-code-wt/nuclear. Run directory (read-only for you): log/2026/12/2026-12-06-astrapair-gan-chart-wide.

Your final message must contain your complete reply; it is saved verbatim.


===== QUESTION =====
# Largest useful first residual map for existing ground-state measurements?

Priority is breadth, not more work on a single ion. We have a 3,558-entry ground-state census and are indexing actual upstream replay outputs. Decide the cheapest scientifically interpretable **descriptive** chart-wide comparison before scoring. Prior: mass excess or neutral atomic mass from AME2020 is not directly equal to a model nuclear energy. Use AME's evaluated ground-state binding per nucleon where its own field is non-extrapolated, show the reference convention, no scoring estimated values. Put a pinned conventional public liquid-drop baseline across supported measured/evaluated rows; add actual upstream predictions only where correctly matched. If the source tree has a general formula audit first: do not invent one. Score residual distributions in MeV per nucleon, by broad mass bands, with signed bias, median absolute error, 90th percentile, denominators, all failures and no selection on residual. Include the unscored chart as missing coverage, not failed predictions. Freeze coefficients, source and bins before execution; legacy fitted parameters are a descriptive control, not blind evidence. Pin neutral-atom/electron corrections or explicitly delimit approximations. Include classification of lifetimes separately, not a classifier for radioactive uses. Exclude reaction yields, separation channels, operational/fissile applications, production or materials/device design. Recommend the next *breadth* observable and a stopping point; one CPU stdlib, seconds after data retrieval. No need for optimized native code or more single-nuclide cases. Do not calculate residuals in debate; this is design only.



===== CONTEXT FILE nuclear/atlas/README.md =====
# Ground-state nuclide census (first pass)

[One row per (Z,A)](ground-states.csv) · [counts](counts.json) · [parser with pinned SHA-256s](census.py).

Universe: all entries with state index 0 in F.G. Kondev et al., *Chinese Physics C* 45, 030001 (2021), [NUBASE2020](https://www-nds.iaea.org/amdc/ame2020/nubase_4.mas20.txt), joined to the neutral atomic masses of [AME2020](https://www-nds.iaea.org/amdc/ame2020/mass_1.mas20.txt), W.J. Huang et al. and M. Wang et al., CPC 45, 030002/030003 (2021). Includes the free neutron as the tables do. Byte hashes freeze the edition. Reproduce by downloading those two files under their original names and running `python3 -B nuclear/atlas/census.py DOWNLOAD_DIR nuclear/atlas`.

Mass values are in micro-u, not binding energies. `#` is an estimated value; no `#` means a non-extrapolated evaluation, **not necessarily a direct mass measurement** (carbon-12 defines the scale). Lifetime raw values, units and uncertainty strings preserve the original asymmetric uncertainties/limits. `stable` is a category, not a measured infinite lifetime. The mass and lifetime counts overlap and must not be added. The additional 2,285 non-ground-state rows are not 2,285 additional nuclides. These are literature reference results, not new predictions.



===== SYNTHESIS =====
**Build one binding-energy map with all 3,558 ground-state identities.** Show a conventional liquid-drop residual on the 2,548 eligible rows. Put verified upstream calculations in separate, sparse layers on the same chart. Label the layers on the chart itself: **2,548 is the control denominator, not the number of upstream predictions.** This is a descriptive comparison, not blind validation. No residuals have been calculated for this plan.

### 1. Freeze the reference and denominator

Use the [census parser’s SHA-256 pins](nuclear/atlas/census.py) for NUBASE2020 and [AME2020 `mass_1.mas20.txt`, 3 March 2021](https://www-nds.iaea.org/amdc/ame2020/mass_1.mas20.txt). Require unique, identical integer `(Z,A)` key sets for NUBASE state index zero and AME, with \(N+Z=A\). Include the free neutron.

Read AME’s **`BINDING ENERGY/A`** value and uncertainty at Python slices `[54:67]` and `[68:78]`; preserve both raw fields. Classify the binding **value**: `#` means estimated, `*` or blank means unavailable, and an ordinary finite decimal means non-extrapolated. Reject malformed syntax. Divide keV/nucleon by 1,000 **once**. Do not substitute mass excess or neutral atomic mass, inherit another field’s estimate flag, or cut on uncertainty. Non-extrapolated means evaluated, not necessarily directly measured. Parser fixtures: ²H `1112.2831`, ³Li `-2267#`, and ¹²C `7680.1446` despite zero mass excess.

Freeze the control domain at \(A\ge2,\ 0<Z<A\). Use these independently reported binding-field counts as acceptance tests against the pinned bytes:

| Inclusive \(A\) band | Census | Non-extrapolated binding | Control eligible |
|---|---:|---:|---:|
| 1–19 | 100 | 95 | 93 |
| 20–59 | 457 | 333 | 333 |
| 60–119 | 883 | 665 | 665 |
| 120–199 | 1,297 | 989 | 989 |
| 200+ | 821 | 468 | 468 |
| **Total** | **3,558** | **2,550** | **2,548** |

The 1,008 estimates stay on the map without residuals. The neutron and ¹H are zero-binding convention checks, not liquid drops. ³Li is both estimated and outside domain; retain both flags but count the row only once.

### 2. Freeze one control and its energy convention

The [general-law audit](nuclear/atlas/general-law-audit.md) found no whole-chart binding evaluator at `d2bda8d`: shell counts do not supply the anchor energies, fields and solved ground state required by the proposed Hamiltonian. The [revision audit](nuclear/upstream/changes-cb149d3-to-d2bda8d.md) distinguishes that text from the `cb149d3` replay and confirms the scripts did not change. Do not manufacture predictions from the ladder. A newly identified evaluator needs a separate input, revision and domain audit.

Use the analytic **`BindingEnergy`** function in [Geant4 v11.2.0, `G4NucleiProperties.cc`](https://raw.githubusercontent.com/Geant4/geant4/v11.2.0/source/particles/management/src/G4NucleiProperties.cc), **not** the table-backed `GetBindingEnergy`. Total binding in MeV is
\[
B=15.67A-17.23A^{2/3}-93.15(A/2-Z)^2/A-0.6984523Z^2A^{-1/3}+\delta ,
\]
with \(\delta=+12/\sqrt A\) for even-even \(N,Z\), \(-12/\sqrt A\) for odd-odd, zero otherwise. Apply it on every eligible row, including light nuclei and negative calculated bindings. No refit or clipping.

AME’s reference is \([Zm({}^{1}\mathrm H)+Nm_n-M_{\rm atom}]c^2/A\). Geant4’s `AtomicMass` subtracts its formula binding from the hydrogen-atom-plus-neutron sum, so compare the control’s \(B/A\) directly. **Only** for a verified replay total \(E_0\) in MeV relative to separated bare nucleons, compare
\[
\frac{-E_0+10^{-6}[B_e(Z)-ZB_e(1)]}{A},\qquad
B_e(Z)=14.4381Z^{2.39}+1.55468\,10^{-6}Z^{5.35}\ {\rm eV}.
\]
Record the correction and printed energy precision. This is the pinned source’s smooth electronic-binding approximation, not precision atomic structure. An unknown energy zero precludes comparison.

### 3. Reconcile replay outputs independently of chart cells

The [observation index](nuclear/atlas/upstream/observations.csv), SHA-256 `89eab0c0d12ded0f84ad0b93054af7e7437ef856df48bc4bff81dc0993a0e103`, lists 124 observations on 15 identities. Its 38 ground-energy candidates cover 13 identities, all at \(A\le14\): 33 labeled descriptive, four fit targets, one model reference. None of these counts is a scoring denominator.

Review the other labels and [cached transcripts](nuclear/upstream/replay/cb149d3/cake/) for omissions; version additions before subtraction. Require **exact candidate-ID set equality** between inventory and disposition ledger. Identify indexed records by `(index hash, CSV record number)`, not printed value. Assign each exactly one disposition: admitted under a named method/variant, calibration-only, internal comparator, duplicate linked to its calculation, or rejected with reason.

For admission, verify script bytes against the upstream commit, successful receipt, stdout hash, one-based line, designated token at printed precision, generating expression, nuclide, physical state, units, energy zero and empirical inputs. The existing [identity join](nuclear/atlas/join.py) checks only that a cited line is nonempty. Require unique `(method/variant,Z,A)` among scored records. In particular:

- Deleting either same-line Module 01 deuteron record must fail reconciliation: the 1D fit and 3D check print identical digits. Keep Module 01’s ³H, ³He and ⁴He calculations separate from Module 03’s. Module 03’s restricted-basis ⁴He comparator is not another primary prediction.
- Inspect Module 04’s ordinary table and sections 19–20, including single-matrix ¹⁴N. On [stdout line 93](nuclear/upstream/replay/cb149d3/cake/trefoil_04_part2_quantum_gcm_z3_to_z7.out#L93), trace all four cluster tokens individually. Retain the deuteron as a same-calibration-target cross-check outside primary distributions; distinguish internal-cluster calculations from standalone methods. Do not take parenthesized references.
- Match the calculated full-basis ⁸Be result to the evaluated ground-resonance counterpart regardless of whether the variant binds it. Later reuse of the same digits as a literal is not another calculation. Exclude excitations, relative thresholds and experimental literals.
- Preserve the [exceptions ledger](nuclear/atlas/upstream/exceptions.csv). Its two `temp.py` failure records describe **one failed run**; retain source and trimmed-run hashes, without imputing failed nuclides.

### 4. Publish and stop

Before subtraction, freeze source hashes, coefficients, bands, method groups and dispositions in `binding-v1.json`. Proposed command: `python3 -B nuclear/atlas/binding_map.py DOWNLOAD_DIR --contract binding-v1.json --out OUT`. Emit a sorted all-key CSV, an \((N,Z)\) chart, linked variant and failure ledgers, and band summaries.

Per method, overall and per band, report census, usable reference, applicable domain (or `unknown`), documented attempts, failures and scored keys. Reconcile scored plus mutually exclusive unscored reasons to the census; preserve secondary flags. **No replay output is missing coverage, not a failed prediction or proof of theoretical nonapplicability.**

Weight each scored nuclide once per method. Report mean signed \(r=(B/A)_{\rm model}-(B/A)_{\rm AME}\) (positive means overbinding), median \(|r|\), and sorted \(|r|\) at rank \(\lceil0.90n\rceil\), all in MeV/nucleon. Empty groups: `n=0, NA`. Repeat the control on each replay variant’s exact scored keys. Never pool alternatives or select by residual.

Release the control when pins, fixtures, counts and byte-identical repeat generation pass. Withhold the overlay if any candidate lacks a disposition. Target under ten seconds per cached stdlib pass on one development CPU; benchmark it, excluding retrieval and manual audit. No solver reruns or native optimization. Large residuals are reportable results, not release failures.

Keep the [eight NUBASE lifetime categories](nuclear/atlas/counts.json) separate, preserving raw units, limits and uncertainties; `stable` is categorical. No lifetime classifier, reaction yields, separation channels, operational/fissile applications, production or materials/device design. **Stop at the binding map.** Next breadth task: a coverage-only join to evaluated absolute ground-state rms charge radii in fm (Angeli & Marinova, *ADNDT* 99, 2013, 69–95), not isotope shifts, matter radii or signed mean-square radii.

### Open disagreements

Choose Geant4 over the alternative Alonso–Finn coefficient table because one versioned primary implementation fixes both the formula and its atomic convention. Choose the explicit electronic correction over leaving the replay convention mismatch uncorrected because it is inexpensive and auditable. Neither choice depends on which yields smaller residuals; no blocking disagreement remains.

VERDICT: SYNTHESIS