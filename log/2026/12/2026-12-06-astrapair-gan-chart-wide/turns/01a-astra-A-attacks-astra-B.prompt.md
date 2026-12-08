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
**Use one full-census map with two prediction layers:** a frozen liquid-drop control on every eligible composite nucleus, and a sparse upstream layer containing only traceable ground-state replay outputs. The first layer answers “where does a conventional mass formula overbind or underbind?” The second answers “where do we actually have a comparable upstream result?” Neither establishes blind predictive accuracy.

**Cheapest first step: produce a coverage ledger without computing a residual.** Reproduce the [census](nuclear/atlas/README.md) with `python3 -B nuclear/atlas/census.py DOWNLOAD_DIR OUT_DIR`, verifying the two byte hashes in [census.py](nuclear/atlas/census.py). Left-join onto its 3,558 unique ground-state `(Z,A)` keys, including the neutron. The [recorded counts](nuclear/atlas/counts.json) of 2,550 non-extrapolated and 1,008 estimated refer to **atomic mass**, not to eligibility for this comparison.

1. **Reference.** Read the fixed-width `BINDING ENERGY/A` field from [AME2020 `mass_1.mas20.txt`, 3 March 2021](https://www-nds.iaea.org/amdc/ame2020/mass_1.mas20.txt): Python slice `[54:67]`, uncertainty `[68:78]`, both in keV per nucleon. Preserve raw strings. Accept a finite numeric central value; classify `#` **in that field** as estimated, `*` or blank as unavailable, and unexpected syntax as a parser failure. Do not reject an otherwise valid reference because a different column contains `#`. Divide by 1,000 once; do not divide the AME value by \(A\) again. Require identical census and AME key sets, no duplicates and \(N+Z=A\). Parser fixtures from the pinned table: both \(A=1\) entries have zero binding; carbon-12 has zero mass excess but **7680.1446 keV/nucleon** binding; helium-3 has numeric binding despite a `#` elsewhere in its row. Non-extrapolated means evaluated, not necessarily directly measured.

2. **Reference convention.** Use the published field as-is, corresponding to \([Z\,m({}^{1}\mathrm H)+N m_n-M_{\rm atom}(Z,A)]c^2/A\). Electron rest masses cancel. This atomic convention exceeds bare nuclear binding per nucleon by \([B_e(Z,A)-Z B_e({}^{1}\mathrm H)]/A\), where \(B_e\) is positive total electronic binding energy. For this first descriptive pass **apply no electronic-binding correction**: explicitly label nuclear-model residuals as approximate comparisons to the atomic convention, not precision nuclear mass discrepancies. Do not interpret differences at the scale of that omitted term or of rounded replay stdout. No mass-excess substitution, fitted offset or electron rest-mass shift.

3. **Frozen conventional control.** Use exactly the “Least-squares fit (2)” column and formula of the [public SEMF table, revision 1383527853](https://en.wikipedia.org/w/index.php?title=Semi-empirical_mass_formula&oldid=1383527853), attributed there to Alonso & Finn (1969), p. 297. In MeV of **total** binding:
   \[
   B=15.76A-17.81A^{2/3}-0.711Z(Z-1)A^{-1/3}
      -23.702(N-Z)^2/A+s\,34A^{-3/4},
   \]
   with \(s=+1\) for even-even, \(-1\) for odd-odd, zero otherwise. Score \(B/A\) for every reference-eligible \(A\ge2\); the two single-nucleon rows are convention checks, not liquid drops. This is the domain of the *screen*, not a claim of uniform physical validity. Retain poor light-nucleus results and negative calculated binding. These are legacy fitted coefficients, not parameters inferred independently of historical mass data. No coefficient search.

4. **Upstream admission.** Audit the pinned tree for a callable general `(Z,A)` ground-state energy formula and its required inputs before declaring coverage. None is established by the [revision inventory](nuclear/upstream/changes-cb149d3-to-d2bda8d.md): the later manuscript names a Module 05 absent from that revision; the ladder discussion is not a table of computed energies. A genuine general implementation would falsify the sparse-only assumption: document its domain and provenance before running it, rather than constructing one from examples.

   For the existing [cake logs](nuclear/upstream/replay/cb149d3/cake/), freeze a manifest of revision, script/run-byte hashes, receipt, stdout line and column, `(Z,A,state)`, method variant, units, zero of energy, and fitted/input dependencies. For example, Module 03 stdout lines 9–10 distinguish computed `E`, `Exp`, and an energy *component* on the same line. Only a computed total ground-state energy relative to free nucleons maps to \(-E/A\); verify that interpretation at the generating code. Never use a literal experimental comparator, excitation, component, docstring or threshold as a total. The modified `temp.py` receipt records exit 1; retain the failed run, not an inferred result. Keep calibrated targets separately labeled, not in the upstream prediction distribution. Report each distinct method variant separately, deduplicate repeat prints, and never select whichever variant fits best.

5. **Freeze and check.** Before computing differences, commit the input identities, equation, admission manifest, and inclusive \(A\) bands **1–19, 20–59, 60–119, 120–199, 200+**. Proposed command: `python3 -B nuclear/atlas/binding_map.py DOWNLOAD_DIR MANIFEST OUT_DIR`. Emit a keyed CSV, a coverage/residual map in \((N,Z)\), a rejection/failure ledger, and band summaries. For each method and band, and overall, give census denominator, reference-eligible count, model-domain count, matched scored count, and counts by unscored reason. Distinguish missing reference, outside domain, absent prediction, rejected observable and actual computation failure. None gets a numerical residual. On scored rows use one equal weight per nuclide: \(r=(B/A)_{\rm model}-(B/A)_{\rm AME}\), positive for overbinding; report mean signed \(r\), median \(|r|\), and nearest-rank 90th percentile of \(|r|\), all in MeV/nucleon. Empty sets give `NA`. Show the baseline on each upstream variant’s exact intersection alongside its full-domain summary. No clipping, uncertainty cut, or residual-based exclusion.

**Success is accounting, not a low error:** every census key has a disposition in each layer, band totals reconcile, all admitted outputs have receipts, and a repeat from frozen inputs reproduces the tables. Broken pins, failed field fixtures or unexplained denominator differences block publication. Generate from cached data and logs on one CPU with Python stdlib; budget seconds, not a rerun of the physical solvers.

Keep the eight existing NUBASE lifetime categories as a **separate coverage table** with original units and limits; `stable` is not a numerical half-life and lifetime status is not a scoring filter. Stop after this release regardless of the residual pattern. Next breadth observable: **ground-state rms charge radius in fm** from a pinned evaluated radius compilation, starting with a coverage-only join that distinguishes absolute charge radii from matter radii and isotope differences. No decay classifier, channel, yield, production or device analysis.

VERDICT: PROPOSAL