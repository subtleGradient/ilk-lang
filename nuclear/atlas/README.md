# Ground-state nuclide census (first pass)

[One row per (Z,A)](ground-states.csv) · [counts](counts.json) · [parser with pinned SHA-256s](census.py).

Universe: all entries with state index 0 in F.G. Kondev et al., *Chinese Physics C* 45, 030001 (2021), [NUBASE2020](https://www-nds.iaea.org/amdc/ame2020/nubase_4.mas20.txt), joined to the neutral atomic masses of [AME2020](https://www-nds.iaea.org/amdc/ame2020/mass_1.mas20.txt), W.J. Huang et al. and M. Wang et al., CPC 45, 030002/030003 (2021). Includes the free neutron as the tables do. Byte hashes freeze the edition. Reproduce by downloading those two files under their original names and running `python3 -B nuclear/atlas/census.py DOWNLOAD_DIR nuclear/atlas`.

Mass values are in micro-u, not binding energies. `#` is an estimated value; no `#` means a non-extrapolated evaluation, **not necessarily a direct mass measurement** (carbon-12 defines the scale). Lifetime raw values, units and uncertainty strings preserve the original asymmetric uncertainties/limits. `stable` is a category, not a measured infinite lifetime. The mass and lifetime counts overlap and must not be added. The additional 2,285 non-ground-state rows are not 2,285 additional nuclides. These are literature reference results, not new predictions.

[Coverage join](coverage.csv): `python3 -B nuclear/atlas/join.py` maps 124 values/variants to **15** identities; **3,543** have no indexed output in this replay. The latter means absent from these transcripts, not impossible for the theory. See the [variant and provenance ledger](upstream/observations.csv). No direct ground-state half-life output or neutral atomic mass appears in that ledger. The nuclear binding-energy comparison needs its own conventions and denominator.
