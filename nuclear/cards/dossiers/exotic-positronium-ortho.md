# exotic-positronium-ortho — ortho-positronium (e⁺e⁻, spin triplet ³S₁)

Draw 9 of [seed 20261224](../samples/draws-20261224.csv) · stratum `existence` · category `exotic_atom` · tags `exotic_hyper` · p(draw) ≈ 2.5e-2 (boosted)
Value kinds ([provenance](../notes/provenance.md)): 🍌 measured · 🥝 systematics · 🍋 semi-empirical · 🍊 theory-calc quoted by a data source · 🍎 conventional model (named) · 🍏 Binyamin-derived · 🍍 fitted.

**Verdict: exists. This is the spin-1 ground state of the electron–positron atom: bound by 6.8 eV, it lives 142 ns before annihilating into three photons. Its decay rate was the subject of a roughly 6σ theory–experiment discrepancy in the 1990s (the "orthopositronium lifetime puzzle"), which later measurements resolved.**

## Measured

- **Decay rate:** 🍌 7.0401 ± 0.0007 µs⁻¹, the combined value of Kataoka et al. (Tokyo) with the three previous results. It is consistent with the second-order QED correction and differs from the first-order calculation by 2.6σ ([PLB 671, 219 (2009)](https://doi.org/10.1016/j.physletb.2008.12.008)). That gives τ = 142.04 ns (our arithmetic).
- **History:** Nico, Gidley et al. measured 🍌 7.0482 ± 0.0016 µs⁻¹ by the vacuum technique. It "corroborates at the 6.2σ level the discrepancy between theory and a recent 200-ppm measurement of λ_T in gases" ([PRL 65, 1344 (1990)](https://doi.org/10.1103/PhysRevLett.65.1344)). Later vacuum and powder measurements came down to the QED value. That resolution is per the 2009 abstract's "consistent with the last three results".
- **Ground-state hyperfine splitting (ortho − para):** 🍌 203.3942 ± 0.0016 (stat) ± 0.0013 (syst) GHz. It "favors the QED prediction within 1.2 s.d. and disfavors the previous experimental average by 2.6 s.d." (Ishida et al., [PLB 734, 338 (2014)](https://doi.org/10.1016/j.physletb.2014.05.083)).
- **Binding energy:** 🍎 6.803 eV = R∞hc/2 (Bohr model with reduced mass m_e/2; our arithmetic).

## Look away and look back

- **100 ns:** about half remains (τ = 142 ns).
- **1 µs:** gone, into three γ rays sharing 1022 keV (C-parity forbids two). The atom lives about 1100 times longer than para-Ps because of this ([exotic-positronium-para](exotic-positronium-para.md)).

## How to make one

Stop positrons in matter (porous silica, MgO, gases). They form ortho- and para-Ps in a 3 : 1 spin ratio (general).

## Measured properties

| Property | Value | Who / when |
|---|---|---|
| decay rate λ_T | 🍌 7.0401(7) µs⁻¹ | Kataoka et al. 2009 (combined) |
| HFS (o − p) | 🍌 203.3942(16)(13) GHz | Ishida et al. 2014 |

See [exotic atoms](../notes/exotic-atoms.md).

## Theory (Binyamin's asymmetric metric/continuum mechanics)

What the property machines in [`../../theory/`](../../theory/) give for this card today (upstream rev `d2bda8d`). 🍏 = derived without this card's measured value; 🍍 = fitted. The "±" on block-bond values is the machine's per-A-band q68 error, earned over *all* measured nuclides including this one (flag `unc_calibrated_on_card`), so a z-score here is not an independent test.

No machine covers this kind of card (exotic atoms, hypernuclei, antimatter and Rydberg atoms are not yet in the [property map](../../theory/property-map.md)'s built machines).

Not yet derived: everything else on this card (half-life, decay modes, spin, moments, levels). Gap-fill assumptions are listed in [assumptions.md](../../theory/assumptions.md).

## Sources

Y. Kataoka et al., PLB 671, 219 (2009); J.S. Nico et al., PRL 65, 1344 (1990); A. Ishida et al., PLB 734, 338 (2014).
