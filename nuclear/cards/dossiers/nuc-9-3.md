# nuc-9-3 — fluorine-12 (¹²F)

Draw 21 of [seed 20261249](../samples/draws-20261249.csv) · stratum `existence` · category `nuclide_beyond` · tags `dripline` · p(draw) ≈ 6.8e-4 (boosted)
Value kinds ([provenance](../notes/provenance.md)): 🍌 measured · 🥝 systematics · 🍋 semi-empirical · 🍊 theory-calc quoted by a data source · 🍎 conventional model (named) · 🍏 Binyamin-derived · 🍍 fitted.

**Verdict: not observed. The lightest fluorine seen is ¹³F, a proton-unbound resonance discovered in 2021 (on the [post-2020 list](../samples/post-2020-discoveries.csv)). ¹²F is absent from NUBASE2020, with no FRIB abstract.**

## Facts ([NUBASE2020](https://www-nds.iaea.org/amdc/ame2020/nubase_4.mas20.txt))

| Nuclide | T½ | Status | Discovery |
|---|---|---|---|
| ¹⁵F | 🍌 1.1(3) zs | p = 100 % | 1978 |
| ¹⁴F | 🍌 500(60) ys | p ? | 2010 ([FRIB](https://www.nndc.bnl.gov/discovery/abstracts/9/14.pdf)) |
| ¹³F | — (NUBASE estimate) | unbound resonance | 2021 ([FRIB](https://www.nndc.bnl.gov/discovery/abstracts/9/13.pdf)) |
| ¹²F | — | — | absent |

## Measured properties

All blank.

## Why conventional theory finds this hard / expensive

Subclass `dripline`. Three protons beyond the proton drip line, ¹²F would be a broad multi-proton resonance, if it shows as a resonance at all. The light-nucleus continuum is where few-body methods are needed ([drip lines](../notes/drip-lines.md)).

## Theory (Binyamin's asymmetric metric/continuum mechanics)

What the property machines in [`../../theory/`](../../theory/) give for this card today (upstream rev `d2bda8d`). 🍏 = derived without this card's measured value; 🍍 = fitted. The "±" on block-bond values is the machine's per-A-band q68 error, earned over *all* measured nuclides including this one (flag `unc_calibrated_on_card`), so a z-score here is not an independent test.

No machine output for `nuc-9-3` (block-bond covers AME2020 nuclides plus the WS4/FRDM 'beyond' set; this card is outside it).

Not yet derived: everything else on this card (half-life, decay modes, spin, moments, levels). Gap-fill assumptions are listed in [assumptions.md](../../theory/assumptions.md).

## Sources

NUBASE2020; V.Z. Goldberg et al. (2010) via FRIB; R.J. Charity et al. (2021) via FRIB; FRIB Discovery-of-Nuclides (no abstract for ¹²F).
