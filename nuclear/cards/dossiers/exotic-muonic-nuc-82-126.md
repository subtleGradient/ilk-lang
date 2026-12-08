# exotic-muonic-nuc-82-126 — muonic lead-208 (μ⁻ bound to ²⁰⁸Pb)

Draw 10 of [seed 20261217](../samples/draws-20261217.csv) · stratum `existence` · category `exotic_atom` · tags `exotic_hyper` · p(draw) ≈ 1.5e-2 (boosted)
Value kinds ([provenance](../notes/provenance.md)): 🍌 measured · 🥝 systematics · 🍋 semi-empirical · 🍊 theory-calc quoted by a data source · 🍎 conventional model (named) · 🍏 Binyamin-derived · 🍍 fitted.

**Verdict: exists. Muonic X-rays from lead have been measured for decades. In μ⁻ ²⁰⁸Pb the muon's 1s orbit lies largely *inside* the nucleus, which makes these X-rays a standard tool for nuclear charge radii. The muon ends by nuclear capture or decay within about 100 ns (not verified).**

## Facts

- **Muon mass:** about 207 m_e, so the Bohr radius for Z = 82 is about 3 fm, smaller than the ²⁰⁸Pb radius. The point-Coulomb picture fails, and transition energies depend strongly on the charge distribution (general; [exotic atoms](../notes/exotic-atoms.md)).
- **Charge radius:** ²⁰⁸Pb has rms charge radius 🍌 5.5012(13) fm (Angeli & Marinova 2013 compilation, via `data/measured/properties.csv`). Muonic-atom X-rays are among its inputs; the specific inputs were not traced ([charge-radius](../notes/charge-radius.md)).
- **Known puzzle (general knowledge, not verified this pass):** the fine-structure splitting of the 2p levels in muonic Pb has long disagreed with theory. Nuclear-polarisation corrections are the suspected cause. My INSPIRE search did not retrieve a source, so this is **not asserted as a card fact**.

## Look away and look back

- **< 1 ns:** cascade to 1s with X-ray emission. The muon spends its life in 1s.
- **~70–80 ns (not verified):** in heavy nuclei, muon capture μ⁻p → nν dominates over muon decay (free τ_μ = 🍌 2.1969811(22) µs, [PDG 2026](https://pdgapi.lbl.gov/summaries/S004T)). Capture leaves an excited ²⁰⁸Tl that emits neutrons, giving Tl isotopes.
- **1 day:** those Tl isotopes have β⁻-decayed back toward Pb (²⁰⁸Tl → ²⁰⁸Pb in minutes; not re-checked).

## Measured properties

| Property | Value | Who / when |
|---|---|---|
| muonic X-ray energies | measured (not transcribed) | — |
| muon capture rate in Pb | blank (not looked up) | — |

## Why conventional theory finds this hard / expensive

Tag `exotic_hyper`. Extracting radii needs QED (vacuum polarisation is large at Z = 82) and nuclear polarisation, both computed with nuclear models. Their uncertainty can dominate.

## Theory (Binyamin's asymmetric metric/continuum mechanics)

What the property machines in [`../../theory/`](../../theory/) give for this card today (upstream rev `d2bda8d`). 🍏 = derived without this card's measured value; 🍍 = fitted. The "±" on block-bond values is the machine's per-A-band q68 error, earned over *all* measured nuclides including this one (flag `unc_calibrated_on_card`), so a z-score here is not an independent test.

No machine covers this kind of card (exotic atoms, hypernuclei, antimatter and Rydberg atoms are not yet in the [property map](../../theory/property-map.md)'s built machines).

Not yet derived: everything else on this card (half-life, decay modes, spin, moments, levels). Gap-fill assumptions are listed in [assumptions.md](../../theory/assumptions.md).

## Sources

PDG 2026 (muon lifetime). Other statements are general and flagged.
