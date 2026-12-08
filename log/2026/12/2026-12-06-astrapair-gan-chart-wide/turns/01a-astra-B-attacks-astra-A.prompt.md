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
**Make two maps of the same 3,558 ground states:** a liquid-drop residual map wherever AME2020 supplies a non-extrapolated binding per nucleon, and a replay map with a residual only where an actual upstream calculation matches that observable. A blank replay cell means “no comparable output,” not “bad prediction.” Compare methods only on their common rows.

**Cheapest first step: audit coverage without computing residuals.** The [census parser](nuclear/atlas/census.py) reads the *atomic mass* field, not binding. Its 2,550 non-extrapolated and 1,008 estimated masses are checks on the census, not denominators to copy into the binding analysis. On the model side, the [vendored nuclear source directory](repos/asymmetric-tensor/Nuclear%20Geometry/) contains Modules 00–04 and `temp.py`. The monograph names Module 05 for its heavier-nucleus ladder, but that file is absent; the [revision audit](nuclear/upstream/changes-cb149d3-to-d2bda8d.md) distinguishes the `d2bda8d` text from the `cb149d3` replay. I found no chart-wide executable binding formula there. Before scoring, record the searched revision, paths and any candidate's actual inputs, units, calibration and domain. Finding a genuine general evaluator would falsify the *sparse-only* upstream assumption: audit and freeze it as a separate method before using it. Do not turn the ladder into a mass formula.

**Freeze this reference and control:**

- Verify both input byte hashes in `census.py`. Join `state_index=0` NUBASE2020 to [AME2020 `mass_1.mas20.txt`, 3 March 2021](https://www-nds.iaea.org/amdc/ame2020/mass_1.mas20.txt) by integers `(Z,A)`. Require unique, identical key sets and `N+Z=A`. From the AME header's fixed format, use Python slices `[54:67]` for `BINDING ENERGY/A` and `[68:78]` for its uncertainty. Keep raw strings. Classify the **value field itself**: `#` estimated, `*` or blank unavailable, finite ordinary decimal non-extrapolated; unknown syntax stops the parser. Divide keV/nucleon by 1,000, **not** by \(A\) again. Parser fixtures: ²H reads `1112.2831`; ³Li reads `-2267#`; ¹²C has nonzero binding despite zero mass excess. No uncertainty cut. These are evaluations, not necessarily direct measurements.
- Use only the [`BindingEnergy` formula in Geant4 v11.2.0, `G4NucleiProperties.cc`](https://raw.githubusercontent.com/Geant4/geant4/v11.2.0/source/particles/management/src/G4NucleiProperties.cc), **not `GetBindingEnergy`**, which preferentially looks up tables. Its positive-binding convention in total MeV is
  \[
  B=15.67A-17.23A^{2/3}-93.15(A/2-Z)^2/A-0.6984523Z^2 A^{-1/3}+\delta.
  \]
  For even-even \(N,Z\), \(\delta=+12/\sqrt A\); odd-odd, \(-12/\sqrt A\); otherwise zero. Freeze domain \(A\ge2,\;0<Z<A\); keep both single-nucleon reference zeros as out-of-domain census rows. Include light nuclei despite expected poor accuracy; do not clip negative formula values. This is a legacy fitted control with no local fitting and no claim of blind validation.
- AME's reference is the **neutral-atom mass defect**, \(B_{\rm at}=[Z\,m({}^{1}{\rm H})+N m_n-M_{\rm atom}]c^2\). Geant4's `AtomicMass` uses its liquid-drop \(B\) in this same hydrogen-atom convention; compare \(B/A\) directly. For an upstream ground energy \(E_0\) in MeV relative to separated bare nucleons, \(B_{\rm nuc}=-E_0\). Convert to the reference convention by **adding** \(B_e(Z)-Z B_e(1)\), then dividing by \(A\), with \(B_e\) positive total electronic binding. Freeze the approximation in the same Geant4 revision's `NuclearMass`: \(B_e(Z)=(14.4381Z^{2.39}+1.55468\,10^{-6}Z^{5.35})\) eV, consistently differenced and converted to MeV. This smooth electronic correction is not precision atomic theory; retain the correction and stdout rounding precision alongside each replay residual. Do not apply it twice or interpret sub-correction differences as nuclear accuracy.

**Replay admission.** Freeze a manifest per `(revision, script hash, method/variant, Z, A, state)` with receipt, stdout hash and line/column, printed unit, zero of energy, and source expression establishing computed versus literal. For example, [Module 03 lines 9–12](nuclear/upstream/replay/cb149d3/cake/trefoil_03_part2_fewbody_quantum_a1_to_a5.out) contain computed ground energies beside `Exp` numbers; only the former are candidates. [Module 04 lines 7–19](nuclear/upstream/replay/cb149d3/cake/trefoil_04_part2_quantum_gcm_z3_to_z7.out) distinguish `E_GCM` from `Exp`; verify the state assignment, including the resonance row, rather than accepting every number under the heading. Keep alternative calculations such as the two ⁴He methods separate. Label empirical dependencies; report computed calibration targets separately from prediction summaries. Exclude input literals, excitations, relative thresholds and unresolved assignments. Record the [failed `temp.py` run](nuclear/upstream/replay/cb149d3/cake/temp.receipt.txt) once as a failed run, not thousands of failed predictions.

**Execution and acceptance.** Proposed CLI: `python3 -B nuclear/atlas/binding_map.py DOWNLOAD_DIR --contract binding-v1.json --out OUT`. Freeze that contract, source identities, replay manifest and inclusive \(A\) bands **1–19, 20–59, 60–119, 120–199, 200+** before enabling the scoring step. Emit a sorted all-key CSV, replay provenance/failure ledger and per-band summary. For each method report census count, usable references, supported rows, attempted, failed and scored; account separately for every unscored row. Report unweighted mean signed \(r=(B/A)_{\rm model}-(B/A)_{\rm AME}\) (positive = overbinding), median \(|r|\), and sorted \(|r|\) at one-based rank \(\lceil0.90n\rceil\), all in MeV/nucleon, per band and overall. Repeat baseline statistics on each replay method's exact scored keys. Empty groups get `n=0, NA`. No selection on sign, magnitude, lifetime or closeness to experiment.

Success is reconciled counts, reproducible output and retained misses, **not** a small error. A bad hash, duplicate key, failed fixture, scored estimate or undocumented energy convention invalidates the affected comparison. Keep the [eight lifetime categories and counts](nuclear/atlas/counts.json) as a separate census, with original bounds, units and uncertainties; `stable` is not a numeric lifetime. No lifetime classifier or operational use.

Stop after one single-process stdlib pass and a reproducibility check; target under ten seconds per pass on one development CPU after retrieval and manifest preparation (budget, not measured). No new solver run. Next breadth observable: **evaluated ground-state rms charge radius in fm**, starting with a coverage-only join to Angeli & Marinova, *ADNDT* 99 (2013), 69–95; distinguish absolute charge radii from isotope shifts, matter radii and point-proton radii before admitting any replay comparison. No reaction, production, separation-channel or device analysis is needed.

VERDICT: PROPOSAL