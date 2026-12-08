You are side A (astra-A); the other side is astra-B.

ROLE: synthesizer. Below is the QUESTION and both sides' final plans plus the last attacks. Write the
single plan both sides could act on: keep what survived attack, drop what did not, and where they still disagree,
choose with a reason and list the disagreement under a final heading "Open disagreements". The result must stand
alone as the deliverable. End with the line: VERDICT: SYNTHESIS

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



===== PLAN A (astra-A) =====
**Objection ledger**

- **Replay completeness — conceded and fixed.** Reconciling 3,558 chart cells cannot detect a missing calculation on an already-covered nuclide. Release the replay overlay only after reconciling *source observations* as well as nuclides: every indexed ground-energy candidate needs a disposition, including internal comparators and variants not chosen for the monograph.
- **Baseline denominator — conceded and verified.** I counted the binding field in the SHA-matched AME file. Three identities are outside the proposed domain: the neutron, ¹H and ³Li. The last is also estimated. Keep both flags; expect **2,548 eligible baseline rows**.
- **Runtime — agreed.** Time the map from cached evidence, not a solver replay. The [Module 04 receipt](nuclear/upstream/replay/cb149d3/cake/trefoil_04_part2_quantum_gcm_z3_to_z7.receipt.txt) records 1,975 seconds for that solver alone.

**Revised plan**

Build a **3,558-row ground-state binding map** with a conventional liquid-drop residual on every eligible row and a separate, sparse upstream overlay. The baseline answers a chart-wide question; the overlay describes what the replay actually calculated. Neither is blind validation. No residuals were calculated for this plan.

**1. Freeze the reference and denominator.** Use the [census parser’s SHA-256 pins](nuclear/atlas/census.py) for NUBASE2020 and [AME2020 `mass_1.mas20.txt`, 3 March 2021](https://www-nds.iaea.org/amdc/ame2020/mass_1.mas20.txt). Require unique identical integer `(Z,A)` key sets for NUBASE state index zero and AME, and verify `N+Z=A`. Read AME’s own `BINDING ENERGY/A` value and uncertainty at Python slices `[54:67]` and `[68:78]`; preserve both raw fields. Classify the **value**, not the atomic mass or a neighboring field: `#` estimated, `*` or blank unavailable, ordinary finite decimal non-extrapolated; reject unknown syntax. Divide keV/nucleon by 1,000. No mass-excess substitution, second division by \(A\), or uncertainty cut. Non-extrapolated means evaluated, not necessarily directly measured.

Parser fixtures: ²H `1112.2831`, ³Li `-2267#`, ¹²C `7680.1446` despite zero mass excess. Require 2,550 non-extrapolated values and 1,008 estimates. Freeze baseline domain \(A\ge2,\ 0<Z<A\). With reference status taking precedence, the additive census tally is **1,008 estimated + 2 non-extrapolated outside domain + 2,548 eligible = 3,558**.

**2. Freeze one control and the energy convention.** The [general-law audit](nuclear/atlas/general-law-audit.md) found no whole-chart `(Z,N)` binding evaluator at `d2bda8d`: the recursive Hamiltonian needs anchor energies, fields and a solution, not just shell counts. The [revision audit](nuclear/upstream/changes-cb149d3-to-d2bda8d.md) distinguishes that text from the `cb149d3` replay. Do not invent a ladder formula or attribute the external baseline to upstream. A newly located evaluator would need its own source, input-dependence and domain audit.

Transcribe **`BindingEnergy`**, not table-backed `GetBindingEnergy`, from [Geant4 v11.2.0, `G4NucleiProperties.cc`](https://raw.githubusercontent.com/Geant4/geant4/v11.2.0/source/particles/management/src/G4NucleiProperties.cc). Its total binding in MeV is
\[
B=15.67A-17.23A^{2/3}-93.15(A/2-Z)^2/A-0.6984523Z^2A^{-1/3}+\delta ,
\]
with \(\delta=+12/\sqrt A\) for even-even \(N,Z\), \(-12/\sqrt A\) for odd-odd, zero otherwise. No refit, light-nucleus exception or clipping. These legacy fitted coefficients are a descriptive control.

The AME reference is \(B_{\rm at}/A=[Z m({}^{1}\mathrm H)+N m_n-M_{\rm atom}]c^2/A\). Geant4’s `AtomicMass` uses its formula binding with that hydrogen-atom convention; compare \(B/A\) directly. For a replay energy \(E_0\) in MeV relative to separated **bare nucleons**, compare
\[
[-E_0+10^{-6}(B_e(Z)-Z B_e(1))]/A,
\qquad B_e(Z)=14.4381Z^{2.39}+1.55468\,10^{-6}Z^{5.35}\ \mathrm{eV}.
\]
This uses the same revision’s smooth electronic-binding approximation, not precision atomic structure. Store the applied correction and printed energy precision. Unknown energy zero means no comparison.

**3. Freeze the replay manifest before subtraction.** I checked the [observation index](nuclear/atlas/upstream/observations.csv), SHA-256 `89eab0c0d12ded0f84ad0b93054af7e7437ef856df48bc4bff81dc0993a0e103`: 124 observations on 15 identities; 38 `ground_energy_relative_to_free_nucleons` candidates on 13 identities, labeled 33 `descriptive`, four `fit_target`, one `model_reference`. These are inventory counts, not score counts.

Require exactly one disposition per candidate ID (index hash plus row): **admitted under named method/variant, calibration-only, internal comparator, duplicate of named result, or rejected with reason**. Review the remaining observable labels and cached transcripts for omissions; version any additions with source evidence before scoring. For each admission verify successful receipt, revision, script and stdout hashes, exact printed field and precision, source expression, ground-state counterpart, unit, energy zero and empirical inputs. The [identity join](nuclear/atlas/join.py) checks a nonempty line, not its meaning.

Completeness fixtures: retain Module 01’s ³H, ³He and ⁴He calculations, including −13.853 MeV, separately from Module 03’s. Module 03’s −22.42 MeV ⁴He is the [restricted-basis `e4_sub16` comparator](repos/asymmetric-tensor/Nuclear%20Geometry/trefoil_03_part2_fewbody_quantum_a1_to_a5.py#L1066-L1075), not another primary prediction. Inspect Module 04’s ordinary table **and** sections 19–20, including the distinct [single-matrix ¹⁴N calculation](repos/asymmetric-tensor/Nuclear%20Geometry/trefoil_04_part2_quantum_gcm_z3_to_z7.py#L3556-L3581). Decide section 20’s internal cluster energies field by field, not by the `Thresholds` heading. Label ground-resonance counterparts explicitly. Exclude experimental literals, excitations and relative thresholds; never choose a variant by agreement. Preserve the [exceptions ledger](nuclear/atlas/upstream/exceptions.csv), counting the failed `temp.py` receipt once at run level.

**4. Report and stop.** Proposed command: `python3 -B nuclear/atlas/binding_map.py DOWNLOAD_DIR --contract binding-v1.json --out OUT`. Freeze source hashes, coefficients, dispositions and inclusive \(A\) bands **1–19, 20–59, 60–119, 120–199, 200+** first. Emit a sorted all-key CSV, linked variant/disposition table, failure ledger and summary. For each method, per band and overall, give census, usable-reference, supported, attempted, failed and scored counts; mark missing coverage explicitly. Report unweighted mean signed \(r=(B/A)_{\rm model}-(B/A)_{\rm AME}\) (positive = overbinding), median \(|r|\), and sorted \(|r|\) at rank \(\lceil0.90n\rceil\), in MeV/nucleon. Empty groups: `n=0, NA`. Repeat the control on each variant’s exact scored keys; do not pool alternatives or count calibration as prediction.

Keep the [eight lifetime categories and counts](nuclear/atlas/counts.json) separate, preserving units, limits and uncertainties. `stable` is categorical; there is no ground-state half-life classifier. Release the baseline once its hashes, fixtures and counts pass; withhold the overlay if any candidate lacks a disposition. Success is reproducible accounting, not small error. Target under ten seconds per cached stdlib pass on one development CPU; verify by a second byte-identical run. No solver reruns or native optimization.

Next breadth observable: **evaluated ground-state rms charge radius in fm**. Start with a coverage-only join to Angeli & Marinova, *ADNDT* 99 (2013), 69–95; distinguish absolute radii from shifts, matter radii and point-proton radii. Stop this pass at the binding map. Reaction yields, separation channels, production, fissile applications and materials/device design are outside scope.

VERDICT: REVISED


===== PLAN B (astra-B) =====
### Objection ledger

- **Omitted replay outputs — conceded and fixed.** A balanced census does not prove a complete replay inventory. Require two reconciliations: one for every candidate output and one for every census key. Deleting any candidate’s disposition must fail the first check even if the second still passes.
- **“Thresholds” and `ground_resonance` — conceded and fixed.** Match the generating expression and physical state, not the line heading or the literal string `gs`. Keep internal-cluster calculations distinct from standalone calculations, and retain the ⁸Be ground-state counterpart regardless of whether a variant binds it.
- **Revision labels and failures — conceded and fixed.** Verify script bytes against the upstream commit and pin transcript bytes separately. The two `temp` exception records document one failed run, not two failed predictions.
- **AME denominator — accepted.** Use the proposed binding-field counts as regression tests after checking the byte hash. I checked the published format and light-row fixtures, not the full-file count in Python this turn. No residuals were calculated.

### Revised plan

**Make one chart of all 3,558 ground-state identities, with a conventional liquid-drop layer on the expected 2,548 eligible composite nuclei and separate replay layers only at verified matches.** The first layer supplies breadth; the others show what upstream actually calculated. Neither is blind validation.

**1. Freeze the reference and comparison convention.** Reproduce the [census](nuclear/atlas/README.md) with `python3 -B nuclear/atlas/census.py DOWNLOAD_DIR OUT_DIR` in an existing output directory. Verify both SHA-256 pins in [census.py](nuclear/atlas/census.py). Require unique `(Z,A)` keys, identical AME and NUBASE state-index-zero key sets, and \(N+Z=A\).

Read `BINDING ENERGY/A` from [AME2020 `mass_1.mas20.txt`, 3 March 2021](https://www-nds.iaea.org/amdc/ame2020/mass_1.mas20.txt), Python slice `[54:67]`, uncertainty `[68:78]`. Preserve both raw fields. Convert a finite non-extrapolated central value from keV/nucleon to MeV/nucleon by dividing by 1,000 **once**. A `#` in the binding value means estimated; `*` or blank means unavailable; malformed syntax is a parser failure. Flags in unrelated fields do not veto the row. Require two finite zero-binding \(A=1\) rows, 2,548 finite composite references and 1,008 estimated references. Fixtures: carbon-12 has zero mass excess but binding **7680.1446 keV/nucleon**; helium-3 has numeric binding despite `#` elsewhere. These are non-extrapolated *evaluations*, not necessarily direct mass measurements.

Use AME’s tabulated atomic convention, \([Z m({}^{1}\mathrm H)+N m_n-M_{\rm atom}]c^2/A\). Electron rest masses cancel; the reference exceeds bare nuclear binding per nucleon by \([B_e(Z,A)-ZB_e({}^{1}\mathrm H)]/A\), with electronic binding \(B_e\) positive. Apply no electronic correction or fitted offset. Label nuclear-to-atomic comparisons approximate; do not interpret discrepancies at the omitted electronic-binding or replay-rounding scale.

**2. Freeze the broad control.** Use “Least-squares fit (2)” from the [SEMF table, revision 1383527853, 3 November 2026](https://en.wikipedia.org/w/index.php?title=Semi-empirical_mass_formula&oldid=1383527853), attributed there to Alonso & Finn (1969), p. 297. Total binding in MeV is
\[
B=15.76A-17.81A^{2/3}-0.711Z(Z-1)A^{-1/3}
-23.702(N-Z)^2/A+s\,34A^{-3/4},
\]
where \(s=+1\) for even-even, \(-1\) for odd-odd and zero for odd \(A\). Compare \(B/A\) on **every** eligible \(A\ge2\) key; the two single nucleons are convention checks, not liquid drops. Keep negative calculated binding and poor light-nucleus results. These legacy fitted coefficients are a descriptive control, not independent evidence. Do not refit.

**3. Audit upstream before assigning coverage.** Inspect the pinned tree at `cb149d3ba7d35b41749ba769be4ae56bf76b13db` for a general ground-energy formula, its inputs, energy zero and supported domain. The [revision audit](nuclear/upstream/changes-cb149d3-to-d2bda8d.md) distinguishes unchanged scripts from a later qualitative ladder and an absent Module 05. Neither supplies chart-wide predictions. If a general route is found, document and freeze it separately before evaluation; do not invent it or fill missing replay cells from prose.

Start the replay manifest from the byte-pinned [observations index](nuclear/atlas/upstream/observations.csv). It contains **38** `ground_energy_relative_to_free_nucleons` records across **13** keys: 33 tagged `descriptive`, four `fit_target`, one `model_reference`. These are candidates, not 38 independent tests. Review the other indexed observables and the [cached transcripts](nuclear/upstream/replay/cb149d3/cake/) for omissions; list additions separately. Require exact candidate-ID set equality between inventory and disposition ledger, not just equal totals. Give each candidate one disposition: admitted under a named method, calibration, comparator, duplicate linked to primary, or excluded with source-backed reason.

For each admission record script revision, receipt, script and stdout hashes, one-based line and exact token, generating expression, state, units, approximation, variant and empirical dependencies. [replay.sh](nuclear/upstream/replay.sh) accepts a caller-supplied revision label; compare actual script bytes to the named revision. [join.py](nuclear/atlas/join.py) verifies a nonempty line, not its contents. Match the indexed number to the designated model token at printed precision. Only a computed total ground energy \(E\) relative to free nucleons becomes \(-E/A\); never substitute `Exp`, a component, excitation, energy difference or hard-coded restatement.

Three admission checks matter:

- [Module 04](repos/asymmetric-tensor/Nuclear%20Geometry/trefoil_04_part2_quantum_gcm_z3_to_z7.py), lines 3259–3260 and 3562–3563, solves and prints the triton and helion energies on stdout line 93. Account for **all four** cluster tokens individually; do not reject them by heading or take the parenthesized comparators.
- Preserve the [documented ⁸Be state mapping](nuclear/atlas/upstream/README.md) across variants without choosing by binding status. Keep Module 03’s box comparator and calibrated targets out of primary distributions.
- Link both `temp` [exception records](nuclear/atlas/upstream/exceptions.csv) to the [single exit-1 receipt](nuclear/upstream/replay/cb149d3/cake/temp.receipt.txt), including its source hash, trim and run hash. Assign no inferred nuclide prediction.

**4. Freeze, then summarize.** Before subtraction, freeze input hashes, dispositions, method groups, formula and inclusive \(A\) bands **1–19, 20–59, 60–119, 120–199, 200+**. Proposed command: `python3 -B nuclear/atlas/binding_map.py DOWNLOAD_DIR MANIFEST OUT_DIR`. Emit keyed CSVs, a full-census \((N,Z)\) map, candidate and failure ledgers, and band summaries. Use one CPU and Python stdlib on cached inputs; time the generation pass against a seconds-scale budget, excluding retrieval and manual audit. No solver reruns or native code.

For each method, overall and per band, report census, reference-eligible, applicable-domain, and scored denominators; distinguish unknown upstream domain from known absence in the transcripts. Reconcile scored plus mutually exclusive unscored dispositions to census totals. Show estimated/unavailable reference, outside domain, no replay output, rejected candidate and actual failure distinctly; none gets a residual. Preserve secondary flags and run-level failures separately.

Use equal weight per distinct nuclide within each method. Report mean signed \(r=(B/A)_{\rm model}-(B/A)_{\rm AME}\) (positive means overbinding), median \(|r|\), and nearest-rank 90th percentile of \(|r|\), all in MeV/nucleon; empty sets are `NA`. Show the control also on each upstream method’s exact scored keys. No pooled best variant, clipping, uncertainty cut or selection by residual. Broken pins, unexplained counts, missing dispositions or nonreproducible tables block release—not large errors.

Keep the eight [NUBASE lifetime categories](nuclear/atlas/counts.json) in a separate inventory with raw units, limits and uncertainties; `stable` is not a numerical lifetime. Stop after this release. Next breadth observable: a coverage-only join to a pinned evaluation of **ground-state rms charge radii in fm**, distinguishing absolute charge radii from isotope differences, matter radii and signed mean-square radii. No lifetime classifier, yields, separation channels, production, fissile applications or materials/device design.

VERDICT: REVISED


===== LAST ATTACK ON A =====
**No blocking objection remains.** The revision fixes the earlier replay-completeness problem: deleting Module 01’s ⁴He result would leave chart coverage unchanged, but it would now leave a candidate without a disposition and block the overlay. That is the right failure test. The baseline can proceed independently.

I checked the binding-value field in the SHA-matched [AME2020 file dated 3 March 2021](https://www-nds.iaea.org/amdc/ame2020/mass_1.mas20.txt) with Python. These are useful acceptance counts before calculating any residual:

| \(A\) band | Census | Non-extrapolated binding value | Baseline eligible |
|---|---:|---:|---:|
| 1–19 | 100 | 95 | 93 |
| 20–59 | 457 | 333 | 333 |
| 60–119 | 883 | 665 | 665 |
| 120–199 | 1,297 | 989 | 989 |
| 200+ | 821 | 468 | 468 |
| **Total** | **3,558** | **2,550** | **2,548** |

The [Geant4 v11.2.0 source](https://raw.githubusercontent.com/Geant4/geant4/v11.2.0/source/particles/management/src/G4NucleiProperties.cc) supports the coefficients, pairing signs and hydrogen-atom convention. In particular, `AtomicMass` subtracts the formula binding from the hydrogen-plus-neutron mass sum. Adding an electronic correction to that baseline would be wrong; A correctly reserves the approximate correction for energies relative to bare nucleons.

**MINOR — make the provenance check distinguish a calculated value from a later literal with exactly the same digits.** In [Module 04 at `cb149d3`](repos/asymmetric-tensor/Nuclear%20Geometry/trefoil_04_part2_quantum_gcm_z3_to_z7.py#L2678-L2684), `e8_sol` is solved on the full basis and `e8_sol_r` on a restricted one. The [section 19 print expression](repos/asymmetric-tensor/Nuclear%20Geometry/trefoil_04_part2_quantum_gcm_z3_to_z7.py#L2764-L2769) identifies which quantity is the printed ⁸Be \(E_0\). Later, [line 3575](repos/asymmetric-tensor/Nuclear%20Geometry/trefoil_04_part2_quantum_gcm_z3_to_z7.py#L3573-L3575) reuses `-56.574` as a literal input to a different observable. The first print is a calculated model output; the later use is **not a second calculation**. Record the full-basis approximation and the evaluated ground-resonance counterpart separately. A’s source-expression rule handles this without branch selection or another solver run.

**MINOR — distinguish replay coverage from theoretical support in the summary.** I verified the [observation index](nuclear/atlas/upstream/observations.csv) hash and counted 38 energy candidates on 13 identities, all at \(A\le14\). In the four heavier bands, “zero indexed ground-energy candidates” is established; “the theory supports zero nuclides” is not. Use `unknown` for an unestablished applicability domain. Report the [failed `temp.py` run](nuclear/upstream/replay/cb149d3/cake/temp.receipt.txt) once outside the nuclide counts. This prevents the headline from implying either 2,548 upstream predictions or thousands of upstream failures.

The seconds target is credible for a cached stdlib pass, not measured here. The [1,975-second Module 04 receipt](nuclear/upstream/replay/cb149d3/cake/trefoil_04_part2_quantum_gcm_z3_to_z7.receipt.txt) rules out requiring solver reproduction in that budget. Keep the lifetime inventory separate and stop at the binding map; charge-radius coverage is a next pass, not a release dependency. No residuals were calculated.

VERDICT: NO-BLOCKING-OBJECTIONS


===== LAST ATTACK ON B =====
**No blocking objection.** The revision fixes the omission that mattered: a complete census is not proof of a complete replay inventory. Requiring a disposition for every known candidate, separately from accounting for every census key, makes that distinction testable.

I checked the two denominators independently. The [AME2020 file dated 3 March 2021](https://www-nds.iaea.org/amdc/ame2020/mass_1.mas20.txt) matched the SHA-256 in [census.py](nuclear/atlas/census.py). Reading the proposed binding field, not the atomic-mass field, gave **2,548 numeric composite rows, two numeric \(A=1\) rows, and 1,008 estimated rows**. The carbon-12 and helium-3 fixtures also agree with the file. A separate Python count of [observations.csv](nuclear/atlas/upstream/observations.csv) gave **38 ground-energy candidates on 13 keys**: 33 descriptive, four fit targets, one model reference. Neither 38 nor 13 is a primary scoring denominator.

Two implementation risks remain, both **MINOR**:

1. **Candidate IDs must distinguish identical printed values on the same line.** Rows 15–16 of [observations.csv](nuclear/atlas/upstream/observations.csv) point to the same Module 01 stdout line, the same deuteron, and the same printed `−2.225`, but one is the 1D fit and the other the 3D cross-check. An ID of `(path, line, nuclide, value)` collapses them *before* the proposed set-equality test. Use `(frozen index hash, CSV record number)` for inventory identity and a token position or column label for source identity. Test that deleting either record fails. For the scored table, separately require uniqueness of `(method, Z, A)`; two physical variants must not become one averaged prediction.
2. **Apply “calibration” to the target as well as the specific solve.** The [calibration history](nuclear/upstream/history-light-results.md) establishes that the Part II bank was calibrated to the deuteron energy. Module 04 [solves again in a cluster basis at line 3250](repos/asymmetric-tensor/Nuclear%20Geometry/trefoil_04_part2_quantum_gcm_z3_to_z7.py) and prints a different deuteron energy on [stdout line 93](nuclear/upstream/replay/cb149d3/cake/trefoil_04_part2_quantum_gcm_z3_to_z7.out). That token is an actual calculation worth retaining, but the changed value does not make it a new prediction of an unused target. Mark it as a same-target cross-check under a different approximation, outside the primary distribution. This implements the plan’s calibration rule without discarding the adjacent triton and helion calculations.

The [pinned SEMF table, revision 1383527853](https://en.wikipedia.org/w/index.php?title=Semi-empirical_mass_formula&oldid=1383527853), supports the stated coefficients, pairing exponent and signs. The atomic-versus-nuclear convention has the correct correction sign; leaving it unapplied is acceptable with the stated precision limit. The important reader-facing distinction is **2,548 conventional-control comparisons, not 2,548 upstream predictions**. Keep that label and the observed replay coverage on the chart itself.

A cached stdlib pass is credible, though I did not benchmark it. The [Module 04 receipt](nuclear/upstream/replay/cb149d3/cake/trefoil_04_part2_quantum_gcm_z3_to_z7.receipt.txt) records 1,975 seconds on `cake` for the solver alone, so the no-rerun condition is substantive. No residuals were calculated. I would proceed with the frozen map and stop there; the proposed charge-radius coverage inventory is a separate breadth task.

VERDICT: NO-BLOCKING-OBJECTIONS