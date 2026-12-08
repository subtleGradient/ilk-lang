# nuc-1-7 — hydrogen-8 (⁸H)

Draw 14 of [seed 20261244](../samples/draws-20261244.csv) · stratum **`expensive`** · subclass `dripline` · p(draw) ≈ 6.3e-4 (boosted)
Value kinds ([provenance](../notes/provenance.md)): 🍌 measured · 🥝 systematics · 🍋 semi-empirical · 🍊 theory-calc quoted by a data source · 🍎 conventional model (named) · 🍏 Binyamin-derived · 🍍 fitted.

**Verdict: not observed. The heaviest hydrogen with a FRIB discovery record is ⁷H (2003); ⁸H is absent from NUBASE2020, with no FRIB abstract.**

## Facts ([NUBASE2020](https://www-nds.iaea.org/amdc/ame2020/nubase_4.mas20.txt))

| Nuclide | T½ | Decay | Discovery |
|---|---|---|---|
| ⁶H | 🍌 294(67) ys | n ?, 3n ? | 1984 |
| ⁷H | 🍌 652(558) ys | 2n ? | 2003 ([FRIB](https://www.nndc.bnl.gov/discovery/abstracts/1/7.pdf): "In 2003, Korsheninnikov et al. observed 7 H in “Experimental Evidence for the Existence of 7 H and for a Specific Structure of 8 He” (2003Ko11). A …") |
| ⁸H | — | — | absent |

## Measured properties

All blank.

## Why conventional theory finds this hard / expensive

Subclass `dripline`. An odd-N, 1-proton/7-neutron system would be unbound to neutron emission even as a resonance. Its existence as a measurable state depends on multi-neutron correlations that few-body theory does not pin down ([drip lines](../notes/drip-lines.md)). Sibling: [⁹H](nuc-1-8.md).

## Theory (Binyamin's asymmetric metric/continuum mechanics)

What the property machines in [`../../theory/`](../../theory/) give for this card today (upstream rev `d2bda8d`). 🍏 = derived without this card's measured value; 🍍 = fitted. The "±" on block-bond values is the machine's per-A-band q68 error, earned over *all* measured nuclides including this one (flag `unc_calibrated_on_card`), so a z-score here is not an independent test.

No machine output for `nuc-1-7` (block-bond covers AME2020 nuclides plus the WS4/FRDM 'beyond' set; this card is outside it).

Not yet derived: everything else on this card (half-life, decay modes, spin, moments, levels). Gap-fill assumptions are listed in [assumptions.md](../../theory/assumptions.md).

## Sources

NUBASE2020; A.A. Korsheninnikov et al. (2003) via FRIB; FRIB Discovery-of-Nuclides (no abstract for ⁸H).
