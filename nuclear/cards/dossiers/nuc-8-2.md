# nuc-8-2 — oxygen-10 (¹⁰O)

Draw 24 of [seed 20261253](../samples/draws-20261253.csv) · stratum `existence` · category `nuclide_beyond` · tags `dripline` · p(draw) ≈ 7.1e-4 (boosted)
Value kinds ([provenance](../notes/provenance.md)): 🍌 measured · 🥝 systematics · 🍋 semi-empirical · 🍊 theory-calc quoted by a data source · 🍎 conventional model (named) · 🍏 Binyamin-derived · 🍍 fitted.

**Verdict: not observed. The lightest oxygen seen is ¹¹O, a two-proton resonance discovered in 2019 (see [¹¹O](nuc-8-3.md)). ¹⁰O is absent from NUBASE2020, with no FRIB abstract.**

## Facts ([NUBASE2020](https://www-nds.iaea.org/amdc/ame2020/nubase_4.mas20.txt))

| Nuclide | T½ | Decay | Discovery |
|---|---|---|---|
| ¹²O | 🍌 8.9(3.3) zs | 2p = 100 % | 1978 |
| ¹¹O | 🍌 198(12) ys | 2p = 100 % | 2019 ([FRIB](https://www.nndc.bnl.gov/discovery/abstracts/8/11.pdf)) |
| ¹⁰O | — | — | absent |

## Measured properties

All blank.

## Why conventional theory finds this hard / expensive

Subclass `nuclide_beyond`. ¹⁰O would be unbound by several protons. Whether it appears even as a resonance depends on few-body continuum dynamics ([drip lines](../notes/drip-lines.md)).

## Theory (Binyamin's asymmetric metric/continuum mechanics)

What the property machines in [`../../theory/`](../../theory/) give for this card today (upstream rev `d2bda8d`). 🍏 = derived without this card's measured value; 🍍 = fitted. The "±" on block-bond values is the machine's per-A-band q68 error, earned over *all* measured nuclides including this one (flag `unc_calibrated_on_card`), so a z-score here is not an independent test.

No machine output for `nuc-8-2` (block-bond covers AME2020 nuclides plus the WS4/FRDM 'beyond' set; this card is outside it).

Not yet derived: everything else on this card (half-life, decay modes, spin, moments, levels). Gap-fill assumptions are listed in [assumptions.md](../../theory/assumptions.md).

## Sources

NUBASE2020; T.B. Webb et al. (2019) via FRIB; FRIB Discovery-of-Nuclides (no abstract for ¹⁰O).
