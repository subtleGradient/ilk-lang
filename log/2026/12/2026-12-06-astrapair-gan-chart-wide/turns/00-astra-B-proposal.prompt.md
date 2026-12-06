You are side B (astra-B); the other side is astra-A.

ROLE: proposer (round 0, blind; the other side is answering the same question independently).
Answer the question in QUESTION below with a concrete plan or decision. State assumptions, what would falsify the
plan, the cheapest first step, and how success is checked. End with the line: VERDICT: PROPOSAL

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
