# Ground-state nuclide census (first pass)

**First full-chart benchmark:** the [Geant4 liquid-drop residual map](binding/control/results/chart.svg)
scores 2,548 non-extrapolated AME binding references. The [per-band table](binding/control/results/summary.csv)
shows a much wider error tail for light nuclei: 90th-percentile absolute error
2.336 MeV/nucleon at A=1–19 versus 0.119 overall. This is a cheap conventional
control, not a precision mass model or an upstream prediction. Importantly,
the upstream ground-energy candidates lie entirely in this difficult light
band: use the control on matching keys when comparing methods.

[One row per (Z,A)](ground-states.csv) · [counts](counts.json) · [parser with pinned SHA-256s](census.py).

Universe: all entries with state index 0 in F.G. Kondev et al., *Chinese Physics C* 45, 030001 (2021), [NUBASE2020](https://www-nds.iaea.org/amdc/ame2020/nubase_4.mas20.txt), joined to the neutral atomic masses of [AME2020](https://www-nds.iaea.org/amdc/ame2020/mass_1.mas20.txt), W.J. Huang et al. and M. Wang et al., CPC 45, 030002/030003 (2021). Includes the free neutron as the tables do. Byte hashes freeze the edition. Reproduce by downloading those two files under their original names and running `python3 -B nuclear/atlas/census.py DOWNLOAD_DIR nuclear/atlas`.

Mass values are in micro-u, not binding energies. `#` is an estimated value; no `#` means a non-extrapolated evaluation, **not necessarily a direct mass measurement** (carbon-12 defines the scale). Lifetime raw values, units and uncertainty strings preserve the original asymmetric uncertainties/limits. `stable` is a category, not a measured infinite lifetime. The mass and lifetime counts overlap and must not be added. The additional 2,285 non-ground-state rows are not 2,285 additional nuclides. These are literature reference results, not new predictions.

Coverage join (`coverage.csv`, git-ignored; regenerate with `python3 -B nuclear/atlas/join.py`): it maps 124 values/variants to **15** identities; **3,543** have no indexed output in this replay. The latter means absent from these transcripts, not impossible for the theory. See the [variant and provenance ledger](upstream/observations.csv). No direct ground-state half-life output or neutral atomic mass appears in that ledger. The nuclear binding-energy comparison needs its own conventions and denominator.

[Reference overlap](reference-overlap.csv) counts all eight availability combinations without double-counting identities (`python3 -B nuclear/atlas/overlap.py`). “Finite lifetime” excludes stable states, bounds and estimates; lack of a finite lifetime is not necessarily lack of information. Radius means the published rms column of the [charge-radius census](charge-radii/README.md); preliminary-only values and signed neutron mean-square radius are separate.

Nuclide chart (`coverage.svg`, git-ignored; regenerate with `python3 -B nuclear/atlas/plot_coverage.py`): fill shows reference availability; red outlines identify the sparse upstream replay, not errors or passes.

[Binding dashboard](binding/index.html) · [light-nuclide table](binding/replay/results.md): 31 scored variant–identity pairs on 12 distinct nuclides, excluding the deuteron calibration. M04 ordinary GCM is closer than the geometric liquid-drop control on four of its ten keys, farther on six; its median error is higher and its 90th-percentile error lower. These exposed comparisons do not establish superiority to precision nuclear theory.
