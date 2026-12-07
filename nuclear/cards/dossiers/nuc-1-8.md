# nuc-1-8 — hydrogen-9 (⁹H)

Draw 1 of [seed 20261240](../samples/draws-20261240.csv) · stratum **`expensive`** · subclass `dripline` · p(draw) ≈ 1.5e-4 (boosted)
Value kinds ([provenance](../notes/provenance.md)): 🍌 measured · 🥝 systematics · 🍋 semi-empirical · 🍊 theory-calc quoted by a data source · 🍎 conventional model (named) · 🍏 Binyamin-derived · 🍍 fitted.

**Verdict: not observed. The heaviest hydrogen with a FRIB discovery record is ⁷H (2003). ⁹H is absent from NUBASE2020, which lists ⁵H, ⁶H and ⁷H only as neutron-unbound resonances lasting about 10⁻²² s.**

## Facts

| Nuclide | T½ | Decay | Discovery |
|---|---|---|---|
| ⁵H | 🍌 86(6) ys | 2n = 100 % | 1987 |
| ⁶H | 🍌 294(67) ys | n ?, 3n ? | 1984 |
| ⁷H | 🍌 652(558) ys | 2n ? | 2003 ([FRIB abstract](https://www.nndc.bnl.gov/discovery/abstracts/1/7.pdf): "In 2003, Korsheninnikov et al. observed 7 H in “Experimental Evidence for the Existence of 7 H and for a Specific Structure of 8 He” (2003Ko11). A cryogenic hydrogen …") |
| ⁹H | — | — | absent |

## Measured properties

All blank.

## Why conventional theory finds this hard / expensive

Subclass `dripline`. Hydrogen with 8 neutrons would be a 1-proton, many-neutron resonance. Its existence even as a resonance depends on multi-neutron correlations that few-body theory cannot pin down ([drip lines](../notes/drip-lines.md)).

## Theory (Binyamin's asymmetric metric/continuum mechanics)

What the property machines in [`../../theory/`](../../theory/) give for this card today (upstream rev `d2bda8d`). 🍏 = derived without this card's measured value; 🍍 = fitted. The "±" on block-bond values is the machine's per-A-band q68 error, earned over *all* measured nuclides including this one (flag `unc_calibrated_on_card`), so a z-score here is not an independent test.

No machine output for `nuc-1-8` (block-bond covers AME2020 nuclides plus the WS4/FRDM 'beyond' set; this card is outside it).

Not yet derived: everything else on this card (half-life, decay modes, spin, moments, levels). Gap-fill assumptions are listed in [assumptions.md](../../theory/assumptions.md).

## Sources

NUBASE2020; FRIB Discovery-of-Nuclides (no abstract for this nuclide).
