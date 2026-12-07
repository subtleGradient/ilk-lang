# ion-4-5-q3 — Be³⁺ (beryllium-9 with one electron left: hydrogen-like Be IV)

Draw 3 of [seed 20261216](../samples/draws-20261216.csv) · stratum `existence` · category `ion` · p(draw) ≈ 2.2e-4 (hole-boosted: first H-like ion card)
Value kinds ([provenance](../notes/provenance.md)): 🍌 measured · 🥝 systematics · 🍋 semi-empirical · 🍊 theory-calc quoted by a data source · 🍎 conventional model (named) · 🍏 Binyamin-derived · 🍍 fitted.

**Verdict: makeable. A one-electron ion, i.e. hydrogen with Z = 4. Its ionization energy is a high-precision QED calculation (NIST: 217.71858459 eV). This is the first card where a theory machine (hydrogenic-1s) makes a direct prediction to compare with.**

## Facts

From [NIST ASD](https://physics.nist.gov/PhysRefData/ASD/ionEnergy.html) (queried 2026-12-07):
- **Be IV (this ion):** H-like, ground 1s ²S₁/₂, ionization energy 🍊 (217.71858459 ± 0.00000010) eV, ASD ref L19200. The parentheses mean calculated (bound-state QED); see [nist-asd-ionization-energy](../notes/nist-asd-ionization-energy.md).
- **Lower charge states:** Be III (He-like) 🍊 (153.896205 ± 0.000004) eV; Be II 🍌 18.21115(4) eV; Be I 🍌 9.322699(7) eV.
- **Nucleus:** ⁹Be is stable, 100 % of natural Be ([NUBASE2020](https://www-nds.iaea.org/amdc/ame2020/nubase_4.mas20.txt)).

## Look away and look back

In vacuum it persists; in gas it captures electrons. The nucleus is stable.

## How to make one

Use an EBIT or ECR source above about 154 eV (the Be III ionization energy), or a hot plasma. Bare Be⁴⁺ needs more than 218 eV.

## Measured properties

| Property | Value | Who / when |
|---|---|---|
| ionization energy | 🍊 217.71858459(10) eV (theory, bound-state QED) | NIST ASD L19200 |
| Lyman-α and other lines | not looked up | — |

## Theory (Binyamin's asymmetric metric/continuum mechanics)

What the property machines in [`../../theory/`](../../theory/) give for this card today (upstream rev `d2bda8d`). 🍏 = derived without this card's measured value; 🍍 = fitted. The "±" on block-bond values is the machine's per-A-band q68 error, earned over *all* measured nuclides including this one (flag `unc_calibrated_on_card`), so a z-score here is not an independent test.

| Machine | Value | Measured (or systematics) | Δ |
|---|---|---|---|
| hydrogenic-1s (Dirac point-nucleus formula with reduced mass, 0 fitted parameters) | 🍏 217.724314 eV | 🍊 217.71858459 ± 0.00000010 eV (NIST ASD, a QED calculation, not a measurement; element value) | Δ = +0.005729 eV (+26.3 ppm) |


<!-- theory-notes:begin -->
How to read the +26 ppm (+5.7 meV) difference:
- Per [machines.md](../../theory/machines.md), the machine's formula has no QED (Lamb shift) and no finite-nuclear-size term, while the NIST value is a full bound-state-QED calculation. Missing terms of this kind are the expected source of the overshoot. We have not computed their size here.
- Both sides are calculations (🍏 vs 🍊). Nothing here is compared with experiment.
<!-- theory-notes:end -->

Not yet derived: everything else on this card (half-life, decay modes, spin, moments, levels). Gap-fill assumptions are listed in [assumptions.md](../../theory/assumptions.md).

## Sources

NIST ASD; NUBASE2020.
