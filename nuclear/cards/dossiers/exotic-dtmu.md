# exotic-dtmu — muonic molecular ion dtμ (muon-catalysed fusion)

Draw 2 of [seed 20261226](../samples/draws-20261226.csv) · stratum `existence` · category `exotic_atom` · tags `exotic_hyper` · p(draw) ≈ 1.4e-1 (boosted)
Value kinds ([provenance](../notes/provenance.md)): 🍌 measured · 🥝 systematics · 🍋 semi-empirical · 🍊 theory-calc quoted by a data source · 🍎 conventional model (named) · 🍏 Binyamin-derived · 🍍 fitted.

**Verdict: exists. One muon binds a deuteron and a triton so tightly (about 1/200 of the usual spacing) that they fuse in about 10⁻¹² s. The muon is usually released, so a single muon catalyses about 150 fusions before it decays or sticks to an α particle.**

## Measured

Jones et al. (LAMPF) found unexpected density effects in dtμ formation (a "strong three-body contribution") and a reduced sticking probability at high density. "150 ± 4 (stat.) ± 20 (syst.) fusions per muon have been observed" ([PRL 56, 588 (1986)](https://doi.org/10.1103/PhysRevLett.56.588)).

## Look away and look back

- **~ps:** d + t → ⁴He + n + 17.6 MeV (general). The muon leaves free, or about 1 % of the time stays stuck to the α particle (sticking; value not fetched).
- **2.2 µs:** the muon decays (τ_μ = 🍌 2.1969811(22) µs, [PDG 2026](https://pdgapi.lbl.gov/summaries/S004T)), ending the chain.

## How to make one

Stop μ⁻ in a dense D/T mixture. tμ + D₂ forms dtμ resonantly in a loosely bound (J = 1, v = 1) state of about 0.66 eV binding (Vesman mechanism; the binding value is general knowledge, not fetched).

## Why theory finds this hard

It is a three-body Coulomb problem with comparable masses, plus resonant formation in a molecular complex, plus nuclear fusion in flight. The density dependence that Jones et al. found was "unexpected". About 150 fusions × 17.6 MeV falls short of paying the energy cost of making a muon, which is why μCF is not an energy source (general; [exotic atoms](../notes/exotic-atoms.md)).

## Measured properties

| Property | Value | Who / when |
|---|---|---|
| fusions per muon | 🍌 150 ± 4 ± 20 | Jones et al. 1986 |

## Theory (Binyamin's asymmetric metric/continuum mechanics)

What the property machines in [`../../theory/`](../../theory/) give for this card today (upstream rev `d2bda8d`). 🍏 = derived without this card's measured value; 🍍 = fitted. The "±" on block-bond values is the machine's per-A-band q68 error, earned over *all* measured nuclides including this one (flag `unc_calibrated_on_card`), so a z-score here is not an independent test.

No machine covers this kind of card (exotic atoms, hypernuclei, antimatter and Rydberg atoms are not yet in the [property map](../../theory/property-map.md)'s built machines).

Not yet derived: everything else on this card (half-life, decay modes, spin, moments, levels). Gap-fill assumptions are listed in [assumptions.md](../../theory/assumptions.md).

## Sources

S.E. Jones et al., PRL 56, 588 (1986); PDG 2026.
