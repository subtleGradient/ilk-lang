# exotic-antiprotonic-helium — antiprotonic helium (p̄He⁺: He nucleus + antiproton + electron)

Draw 2 of [seed 20261216](../samples/draws-20261216.csv) · stratum **`expensive`** · subclass `exotic_hyper` · p(draw) ≈ 7.3e-3 (hole-boosted, B = 4)
Value kinds ([provenance](../notes/provenance.md)): 🍌 measured · 🥝 systematics · 🍋 semi-empirical · 🍊 theory-calc quoted by a data source · 🍎 conventional model (named) · 🍏 Binyamin-derived · 🍍 fitted.

**Verdict: exists. It is a metastable three-body atom: about 3 % of antiprotons stopped in helium survive for microseconds instead of annihilating at once. That is long enough for laser spectroscopy precise enough to give the antiproton-to-electron mass ratio to about 10⁻⁹.**

## Observed and measured

- ASACUSA describes it as "a three-body atom consisting of a normal helium nucleus, an electron in its ground state and an antiproton occupying a Rydberg state with high principal and angular momentum quantum numbers … n ∼ ℓ ∼ 38" ([Hori et al., Nature 475, 484 (2011)](https://doi.org/10.1038/nature10260)).
- **2001:** six laser transitions measured at the CERN Antiproton Decelerator. Comparing them with QED calculations showed that the antiproton and proton charges and masses agree "to within 6 × 10⁻⁸" (90 % CL) ([Hori et al., PRL 87, 093401 (2001)](https://doi.org/10.1103/PhysRevLett.87.093401)).
- **2016:** about 2 × 10⁹ atoms buffer-gas-cooled to 1.5–1.7 K and 13 single-photon transitions measured to 2.5–16 × 10⁻⁹. The result was M_p̄/m_e = 🍌 1836.1526734(15) ([Hori et al., Science 354, 610 (2016)](https://doi.org/10.1126/science.aaf6702)).

The "3 %" survival fraction and "microseconds" lifetime in the verdict are commonly quoted figures, not verified in these abstracts.

## Look away and look back

- **1 ns:** the metastable fraction is still intact. The rest has already annihilated (the antiproton fell into a short-lived state and was absorbed by the He nucleus).
- **~µs (not verified):** the metastable states are deexcited by laser or collisions into Auger-dominated states, and the antiproton annihilates with the nucleus. Products are pions and nuclear fragments (p, d, t, ³He).
- **1 s:** pions decayed into leptons, plus light nuclei.

## How to make one

Stop slow antiprotons from CERN's AD/ELENA in cold helium gas.

## Measured properties

| Property | Value | Who / when |
|---|---|---|
| M_p̄/m_e | 🍌 1836.1526734(15) | ASACUSA, Hori et al. 2016 |
| p̄/p charge and mass equality | 🍌 within 6 × 10⁻⁸ (90 % CL) | Hori et al. 2001 |
| transition frequencies | 🍌 13 lines to 2.5–16 × 10⁻⁹ (values in paper) | Hori et al. 2016 |

## Why conventional theory finds this hard / expensive

Tag `exotic_hyper`. The comparison depends on three-body QED calculations (helium nucleus, antiproton and electron), carried to high order in α. The 2016 paper reports that the experiment–theory deviation was reduced by a factor of 1.4 to 10 compared with earlier work ([exotic atoms](../notes/exotic-atoms.md)).

## Theory (Binyamin's asymmetric metric/continuum mechanics)

What the property machines in [`../../theory/`](../../theory/) give for this card today (upstream rev `d2bda8d`). 🍏 = derived without this card's measured value; 🍍 = fitted. The "±" on block-bond values is the machine's per-A-band q68 error, earned over *all* measured nuclides including this one (flag `unc_calibrated_on_card`), so a z-score here is not an independent test.

No machine covers this kind of card (exotic atoms, hypernuclei, antimatter and Rydberg atoms are not yet in the [property map](../../theory/property-map.md)'s built machines).

Not yet derived: everything else on this card (half-life, decay modes, spin, moments, levels). Gap-fill assumptions are listed in [assumptions.md](../../theory/assumptions.md).

## Sources

M. Hori et al., PRL 87, 093401 (2001); Nature 475, 484 (2011); Science 354, 610 (2016).
