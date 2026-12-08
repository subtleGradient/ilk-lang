# exotic-muonic-nuc-1-1 — muonic deuterium (μ⁻d)

Draw 1 of [seed 20261218](../samples/draws-20261218.csv) · stratum `existence` · category `exotic_atom` · tags `exotic_hyper` · p(draw) ≈ 1.6e-2 (boosted)
Value kinds ([provenance](../notes/provenance.md)): 🍌 measured · 🥝 systematics · 🍋 semi-empirical · 🍊 theory-calc quoted by a data source · 🍎 conventional model (named) · 🍏 Binyamin-derived · 🍍 fitted.

**Verdict: exists. CREMA's laser spectroscopy of μd (2016) gave a deuteron charge radius 7.5σ smaller than the CODATA-2010 value. That extended the proton-radius puzzle to the deuteron.**

## Observed and measured

Pohl et al. (CREMA) measured three 2S–2P transitions in μd. The deuteron radius r_d they obtained "is 2.7 times more accurate but 7.5σ smaller than the CODATA-2010 value". It is also "3.5σ smaller than the r_d value from electronic deuterium spectroscopy". Combined with the electronic isotope shift, it "yields a 'small' proton radius r_p, similar to the one from muonic hydrogen" ([Science 353, 669 (2016)](https://doi.org/10.1126/science.aaf2468)). The numerical r_d did not survive in the abstract text I retrieved, so it is **not transcribed**.

## Look away and look back

- **Like μp** ([exotic-muonic-nuc-1-0](exotic-muonic-nuc-1-0.md)): μ⁻ decay with τ = 🍌 2.1969811(22) µs ([PDG 2026](https://pdgapi.lbl.gov/summaries/S004T)) frees the deuteron. Rare muon capture on d gives two neutrons.
- **In D₂/T₂ mixtures:** μd can form ddμ or dtμ molecules and catalyse fusion (general; the `exotic-dtmu` hand-list card).

## Measured properties

| Property | Value | Who / when |
|---|---|---|
| three 2S–2P transition frequencies | measured (values not transcribed) | CREMA 2016 |
| r_d | measured, 7.5σ below CODATA-2010 (value not transcribed) | CREMA 2016 |

## Why conventional theory finds this hard / expensive

Tag `exotic_hyper`. Extracting r_d needs the deuteron's polarizability contribution (two-photon exchange). That is computed with nuclear potentials or chiral EFT, and it is the leading theory uncertainty (the abstract names polarizability as a benchmark quantity). See [exotic atoms](../notes/exotic-atoms.md).

## Theory (Binyamin's asymmetric metric/continuum mechanics)

What the property machines in [`../../theory/`](../../theory/) give for this card today (upstream rev `d2bda8d`). 🍏 = derived without this card's measured value; 🍍 = fitted. The "±" on block-bond values is the machine's per-A-band q68 error, earned over *all* measured nuclides including this one (flag `unc_calibrated_on_card`), so a z-score here is not an independent test.

No machine covers this kind of card (exotic atoms, hypernuclei, antimatter and Rydberg atoms are not yet in the [property map](../../theory/property-map.md)'s built machines).

Not yet derived: everything else on this card (half-life, decay modes, spin, moments, levels). Gap-fill assumptions are listed in [assumptions.md](../../theory/assumptions.md).

## Sources

R. Pohl et al. (CREMA), Science 353, 669 (2016); PDG 2026.
