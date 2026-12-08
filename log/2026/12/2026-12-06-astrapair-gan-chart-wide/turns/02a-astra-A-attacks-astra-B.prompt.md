You are side A (astra-A); the other side is astra-B.

ROLE: attacker. Below is the QUESTION and the OTHER SIDE'S current plan. Attack it, quads-prep style:
1. Falsification: facts, files or published measurements that contradict it (check them; cite them).
2. Stress test: what-ifs and edge cases that break it (be creative, then judge which are real).
3. Practical and stakeholder audit: will it actually run on the available hardware and budget, and will the intent
   holder accept it? Name unstated fears or trust objections if they would sink it.
Rank objections as BLOCKING (the plan is wrong or unsafe to act on until fixed) or MINOR. Say what the plan gets
right too, briefly. End with exactly one line: VERDICT: BLOCKING  or  VERDICT: NO-BLOCKING-OBJECTIONS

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



===== OTHER SIDE'S PLAN =====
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