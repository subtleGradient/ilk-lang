# exotic-protonium — protonium (p p̄, the proton–antiproton atom)

Draw 5 of [seed 20261217](../samples/draws-20261217.csv) · stratum `existence` · category `exotic_atom` · tags `exotic_hyper` · p(draw) ≈ 9.3e-3 (boosted)
Value kinds ([provenance](../notes/provenance.md)): 🍌 measured · 🥝 systematics · 🍋 semi-empirical · 🍊 theory-calc quoted by a data source · 🍎 conventional model (named) · 🍏 Binyamin-derived · 🍍 fitted.

**Verdict: exists. It is made when antiprotons stop in hydrogen, and was later made in vacuum at very low energy in the ATHENA trap. Metastable states live about a microsecond. It ends in annihilation into pions.**

## Observed?

- **In a trap:** ATHENA (CERN AD) "synthesised protonium atoms in vacuum at very low energies" via the reaction p̄ + H₂⁺ in a nested Penning trap. The atoms had kinetic energies of 40–700 meV and were "metastable with mean lifetimes of the order of 1 µs" ([Venturelli et al., NIM B 261, 40 (2007)](https://doi.org/10.1016/j.nimb.2007.04.135)).
- **X-rays from stopped p̄:** protonium X-ray spectroscopy from antiprotons stopped in hydrogen gas at LEAR is general history, not traced in this pass.

## Look away and look back

- **1 µs:** metastable states are decaying. The antiproton reaches low-ℓ orbits and annihilates with the proton, giving on average several pions (general).
- **1 s:** pions → muons → electrons, positrons and neutrinos.

## Why conventional theory finds this hard / expensive

Tag `exotic_hyper`. Energy shifts and widths of the low protonium levels probe the N̄N interaction at threshold. That interaction is dominated by annihilation into many channels and is described by phenomenological optical potentials or coupled-channel models with many parameters (general; [exotic atoms](../notes/exotic-atoms.md)).

## Measured properties

| Property | Value | Who / when |
|---|---|---|
| metastable lifetime (ATHENA trap conditions) | 🍌 of order 1 µs | Venturelli et al. 2007 |
| kinetic energy at formation | 🍌 40–700 meV | Venturelli et al. 2007 |
| 1s/2p strong shifts and widths | not transcribed | — |

## Theory (Binyamin's asymmetric metric/continuum mechanics)

What the property machines in [`../../theory/`](../../theory/) give for this card today (upstream rev `d2bda8d`). 🍏 = derived without this card's measured value; 🍍 = fitted. The "±" on block-bond values is the machine's per-A-band q68 error, earned over *all* measured nuclides including this one (flag `unc_calibrated_on_card`), so a z-score here is not an independent test.

No machine covers this kind of card (exotic atoms, hypernuclei, antimatter and Rydberg atoms are not yet in the [property map](../../theory/property-map.md)'s built machines).

Not yet derived: everything else on this card (half-life, decay modes, spin, moments, levels). Gap-fill assumptions are listed in [assumptions.md](../../theory/assumptions.md).

## Sources

L. Venturelli et al. (ATHENA), NIM B 261, 40 (2007).
