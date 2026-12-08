You are side B (astra-B); the other side is astra-A.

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