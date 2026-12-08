# Can M04 predict a gamma pattern, not just one selected line?

Planning question, not a preregistration. Keep the dataset paused. For the
observational side run `python3 nuclear/theory/gamma_lines.py Li --mass 7`
from the root; omit `--mass` for all represented isotopes, or add `--level`
with the initial level index to isolate a state. The [catalogue](../cards/data/ensdf/README.md)
contains adopted transitions, not source-specific photon yields. Frequency
is photon energy divided by Planck's constant, not an independent test.

**Prior:** the A=7 mirror M1 pair in [M04](../../repos/asymmetric-tensor/Nuclear%20Geometry/trefoil_04_part2_quantum_gcm_z3_to_z7.py)
(`01ada1f`, `lab_rows`) is a tractable replay, not an unseen spectrum. Trace
the two calculated energies and M1 matrix elements separately from literals
used for comparison. Test whether the mirror shift as well as the absolute
energies is right. Do not count a capture cascade sum, E0 excitation or
particle-dominated resonance as a single bright photon at the level spacing.
The [previous rotor](../theory/results/cluster-rotor.md) missed all 16 held-out first-2+ energies.

**Decision requested before building:** choose one light system and preparation
with multiple identifiable branches, a pinned conventional shell-model
interaction/operator and published line assignments independent of the fit.
Can the continuum Hamiltonian generate initial and final states without using
their measured energies? Specify recoil treatment, transition operators,
multipole mixing, competing channels and which inputs were calibrated. Compare
branching within the same initial state; require explicit populations and
detector response before comparing peak heights across initial states.

**Required review output:** commit a fixed energy window, line eligibility,
one-to-one matching rule, energy and relative-strength thresholds, treatment
of unresolved or unplaced lines and upper limits, a cost budget and stop rule
before scoring. Penalize both missing and extra detectable lines. If it beats
the comparator, freeze a forecast for a separate uncertain assignment:
energy interval, multipolarity and a companion branch that could distinguish
two level schemes. Record what observation would rule it out. Ask Binyamin
which ambiguity a spectroscopy measurement could actually resolve, without
using the eventual comparison spectrum to choose tolerances.

Asked upstream in [asymmetric-tensor #110](https://github.com/lilalittle/asymmetric-tensor/issues/110).

## Context added 2026-12-07, before the design debate

- Binyamin's [#110 reply](https://github.com/lilalittle/asymmetric-tensor/issues/110) proposes ¹¹B/¹¹C bound states (presence or absence of companion lines; primary) and ¹⁰B 1⁺ vs 2⁺ (relative intensity, with a double-escape trap; secondary). It also supplies an exposure ledger. A=11 is in our ENSDF snapshot (76 gamma rows), so label it model-unseen, not blind. The evaluated J^π are public.
- The [A=7 replay](../theory/results/gamma-a7-replay.md) found ⁷Li computed at 454.65 vs 477.595 keV, mirror shift 24.1 vs 48.5 keV. B(M1) comes from a closed form, not a wavefunction matrix element. Any branching prediction therefore needs a transition operator acting on computed states, which may be our addition.
- The [gap-loop rules](../gap-loop/README.md) apply: committed forecasts are the real test.

