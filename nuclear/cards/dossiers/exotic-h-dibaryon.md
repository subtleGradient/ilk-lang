# exotic-h-dibaryon — H-dibaryon (uuddss, strangeness −2)

Draw 1 of [seed 20261230](../samples/draws-20261230.csv) · stratum `existence` · category `hypernucleus` · tags `exotic_hyper` · p(draw) ≈ 2.9e-1 (boosted)
Value kinds ([provenance](../notes/provenance.md)): 🍌 measured · 🥝 systematics · 🍋 semi-empirical · 🍊 theory-calc quoted by a data source · 🍎 conventional model (named) · 🍏 Binyamin-derived · 🍍 fitted.

**Verdict: not established. Jaffe predicted it in 1977 as a deeply bound six-quark state, but searches have not found it. The 2001 NAGARA double-hypernucleus event and a 2013 Belle search rule out a deeply bound or near-threshold H in the channels studied. Lattice QCD binds it only at unphysically heavy quark masses.**

## Prediction

Jaffe, "Perhaps a Stable Dihyperon": in the bag model, the colour-magnetic forces "bind six quarks to form a stable, flavor-singlet (with strangeness of −2) J^P = 0⁺ dihyperon (H) at 2150 MeV" ([PRL 38, 195 (1977)](https://doi.org/10.1103/PhysRevLett.38.195)).

## Searches

- **NAGARA event:** a double-hyperfragment emulsion event uniquely identified as ΛΛ⁶He, with ΔB_ΛΛ = 🍌 1.01 ± 0.20 (+0.18 −0.11) MeV: "the Λ−Λ interaction is weakly attractive" ([Takahashi et al., PRL 87, 212502 (2001)](https://doi.org/10.1103/PhysRevLett.87.212502)). Two Λs that stay bound in a nucleus as Λs, rather than fusing into an H, are commonly read as excluding an H bound by more than about 7 MeV below 2m_Λ (general inference; not computed here).
- **Belle:** in 102 M Υ(1S) and 158 M Υ(2S) decays, "No indication of an H dibaryon with a mass near the M_H = 2m_Λ threshold". The branching-fraction limits are "one and two orders of magnitude below" the antideuteron rates ([Belle, PRL 110, 222002 (2013)](https://doi.org/10.1103/PhysRevLett.110.222002)).

## Lattice QCD

| Collaboration | Pion mass | Binding | Source |
|---|---|---|---|
| NPLQCD | m_π ≈ 389 MeV | 🍊 B = 16.6 ± 2.1 ± 4.6 MeV | [Beane et al., PRL 106, 162001 (2011)](https://inspirehep.net/search?p=doi:10.1103/PhysRevLett.106.162001) |
| HAL QCD (flavour-SU(3) limit) | pseudoscalar 673–1015 MeV | 🍊 30–40 MeV | [Inoue et al., PRL 106, 162002 (2011)](https://inspirehep.net/search?p=doi:10.1103/PhysRevLett.106.162002) |

Whether binding survives at the physical pion mass (140 MeV) is the open question. It may become a ΛΛ–ΞN threshold resonance (general).

## Look away and look back

- **If it existed below the ΛΛ threshold:** it would decay weakly (~10⁻¹⁰ s), e.g. to Λ p π⁻, the channel Belle searched.

## Measured properties

All blank (not observed).

See [hypernuclei](../notes/hypernuclei.md).

## Theory (Binyamin's asymmetric metric/continuum mechanics)

What the property machines in [`../../theory/`](../../theory/) give for this card today (upstream rev `d2bda8d`). 🍏 = derived without this card's measured value; 🍍 = fitted. The "±" on block-bond values is the machine's per-A-band q68 error, earned over *all* measured nuclides including this one (flag `unc_calibrated_on_card`), so a z-score here is not an independent test.

No machine covers this kind of card (exotic atoms, hypernuclei, antimatter and Rydberg atoms are not yet in the [property map](../../theory/property-map.md)'s built machines).

Not yet derived: everything else on this card (half-life, decay modes, spin, moments, levels). Gap-fill assumptions are listed in [assumptions.md](../../theory/assumptions.md).

## Sources

R.L. Jaffe, PRL 38, 195 (1977); H. Takahashi et al., PRL 87, 212502 (2001); Belle Collaboration, PRL 110, 222002 (2013); S.R. Beane et al. (NPLQCD) and T. Inoue et al. (HAL QCD), PRL 106, 162001/162002 (2011).
