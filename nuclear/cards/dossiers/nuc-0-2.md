# nuc-0-2 — dineutron (²n)

Draw 16 of [seed 20261255](../samples/draws-20261255.csv) · stratum **`expensive`** · subclass `dripline` · p(draw) ≈ 7.4e-4 (boosted)
Value kinds ([provenance](../notes/provenance.md)): 🍌 measured · 🥝 systematics · 🍋 semi-empirical · 🍊 theory-calc quoted by a data source · 🍎 conventional model (named) · 🍏 Binyamin-derived · 🍍 fitted.

**Verdict: does not exist as a bound system. Two neutrons are unbound, but their interaction is nearly strong enough to bind them. FRIB credits the first accurate measurement of the unbound two-neutron state to 1965 (π⁻ + d → 2n + γ), giving the neutron–neutron scattering length.**

## Observed?

From the [FRIB abstract](https://www.nndc.bnl.gov/discovery/abstracts/0/2.pdf), verbatim: "2n The first accurate measurement of the unbound two-neutron resonance state was reported in 1965 by Haddock et al. in “Measurement of the Neutron-Neutron s-Wave Scattering Length from the Reaction π − + d → 2n + γ” (1965Ha42). Negative pions produced by the Berkeley 184-inch cyclotron bombarded a liquid deuterium target and …"

Key quote (verbatim): “The experimental uncertainties in timing resolution, counter efficiency, and background are combined with the result of the χ 2 fit to yield a preliminary value of ann = −16.4±1.9 F.”

## Measured properties

| Property | Value | Who / when |
|---|---|---|
| a_nn (preliminary) | 🍌 −16.4 ± 1.9 fm | Haddock et al. 1965, via FRIB |
| bound state | none | NUBASE2020 has no ²n entry (its A = 1 row is the free neutron only) |

- **Sibling:** the tetraneutron candidate (FRIB lists a 2016 "candidate resonant tetraneutron"; no card).

## Why conventional theory finds this hard / expensive

Subclass `dripline`. The nn scattering length is a direct measure of charge-symmetry breaking against the pp system. Extracting it requires reactions in which no other hadron interacts with the pair, which is why FRIB credits this kinematically complete experiment ([drip lines](../notes/drip-lines.md)).

## Theory (Binyamin's asymmetric metric/continuum mechanics)

What the property machines in [`../../theory/`](../../theory/) give for this card today (upstream rev `d2bda8d`). 🍏 = derived without this card's measured value; 🍍 = fitted. The "±" on block-bond values is the machine's per-A-band q68 error, earned over *all* measured nuclides including this one (flag `unc_calibrated_on_card`), so a z-score here is not an independent test.

No machine output for `nuc-0-2` (block-bond covers AME2020 nuclides plus the WS4/FRDM 'beyond' set; this card is outside it).

Not yet derived: everything else on this card (half-life, decay modes, spin, moments, levels). Gap-fill assumptions are listed in [assumptions.md](../../theory/assumptions.md).

## Sources

R.P. Haddock et al. (1965) via FRIB; NUBASE2020.
