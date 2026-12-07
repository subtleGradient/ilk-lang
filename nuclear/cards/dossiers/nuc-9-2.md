# nuc-9-2 — fluorine-11 (¹¹F)

Draw 16 of [seed 20261236](../samples/draws-20261236.csv) · stratum `existence` · category `nuclide_beyond` · tags `dripline` · p(draw) ≈ 1.3e-4 (boosted)
Value kinds ([provenance](../notes/provenance.md)): 🍌 measured · 🥝 systematics · 🍋 semi-empirical · 🍊 theory-calc quoted by a data source · 🍎 conventional model (named) · 🍏 Binyamin-derived · 🍍 fitted.

**Verdict: does not exist as a bound nucleus. ¹¹F would be six protons over five neutrons, far past the proton drip line. Even ¹³F (2021) and ¹⁴F (2010) are only unbound resonances.**

## Facts ([NUBASE2020](https://www-nds.iaea.org/amdc/ame2020/nubase_4.mas20.txt) and the [post-2020 list](../samples/post-2020-discoveries.csv))

| Nuclide | Status |
|---|---|
| ¹⁵F | 🍌 resonance, T½ 1.1(3) zs, p = 100 % (1978) |
| ¹⁴F | 🍌 resonance, T½ 500(60) ys (2010) |
| ¹³F | 🍌 resonance, observed 2021 (Charity et al., PRL 126, 132501; 2021Ch19) |
| ¹²F | not observed |
| ¹¹F | not in NUBASE2020 |

## Theoretically possible?

Only as a very broad resonance, if at all. ¹³F, two neutrons heavier, is already an unbound resonance (Charity et al. 2021; values not transcribed). ¹¹F lies two steps further from stability.

## Measured properties

All blank.

## Why conventional theory finds this hard

Tag `dripline`. Multi-proton-unbound light systems need few-body continuum methods, and the Thomas–Ehrman shift of s-wave states is large here ([drip lines](../notes/drip-lines.md)).

## Theory (Binyamin's asymmetric metric/continuum mechanics)

What the property machines in [`../../theory/`](../../theory/) give for this card today (upstream rev `d2bda8d`). 🍏 = derived without this card's measured value; 🍍 = fitted. The "±" on block-bond values is the machine's per-A-band q68 error, earned over *all* measured nuclides including this one (flag `unc_calibrated_on_card`), so a z-score here is not an independent test.

No machine output for `nuc-9-2` (block-bond covers AME2020 nuclides plus the WS4/FRDM 'beyond' set; this card is outside it).

Not yet derived: everything else on this card (half-life, decay modes, spin, moments, levels). Gap-fill assumptions are listed in [assumptions.md](../../theory/assumptions.md).

## Sources

NUBASE2020; R.J. Charity et al., PRL 126, 132501 (2021) via FRIB.
