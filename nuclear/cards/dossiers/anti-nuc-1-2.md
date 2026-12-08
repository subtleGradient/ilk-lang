# anti-nuc-1-2 — antitriton (t̄: one antiproton, two antineutrons)

Draw 4 of [seed 20261206](../samples/draws-20261206.csv) · stratum `existence` · category `antimatter` · p(draw) ≈ 7.1e-3
Value kinds ([provenance](../notes/provenance.md)): 🍌 measured · 🥝 systematics · 🍋 semi-empirical · 🍊 theory-calc quoted by a data source · 🍎 conventional model (named) · 🍏 Binyamin-derived · 🍍 fitted. Where "Who / when" names an evaluation (NUBASE2020, ENSDF, AME2020), the value is the evaluators' adopted one; the underlying measurements were not traced unless a paper is named.

**Verdict: exists; observed since 1974 in accelerator collisions. In matter it annihilates almost at once. In perfect vacuum, CPT symmetry says it would β⁺-decay with the triton's 12.32-year half-life, but that half-life has never been measured for the antitriton.**

## Observed?

- **First observation:** INSPIRE lists N.K. Vishnevsky, M.I. Grachev et al., "Observation of antitritium", *Yad. Fiz.* 20, 694 (1974). I did not read the paper, so the accelerator and the event count are **not transcribed**.
- **Modern:** ALICE measured the antitriton–nucleus inelastic cross section for 0.8 ≤ p < 2.4 GeV/c, using pp collisions at √s = 13 TeV and Pb–Pb collisions at 5.02 TeV, with the detector material as the absorber ([ALICE, PLB 848, 138337 (2024), arXiv:2307.03603](https://arxiv.org/abs/2307.03603)).

## Theoretically possible?

Yes. CPT invariance requires the antitriton to have the same mass, binding and lifetime as the triton. See [antimatter production](../notes/antimatter-production.md).

## Look away and look back

- **In matter (any detector or gas):** it annihilates with a nucleus. The ALICE paper measures exactly this inelastic probability. Products are mostly pions and nuclear fragments. On the timescale of nanoseconds or shorter it is gone. That timescale is our inference from flight paths of order 1 m; the paper gives no time constant.
- **In ideal vacuum, assuming CPT:** t̄ → ³He̅ + e⁺ + ν_e with the triton half-life of 🍌 12.32(2) y ([NUBASE2020](https://www-nds.iaea.org/amdc/ame2020/nubase_4.mas20.txt)). After 1 ns or 1 s it would still be an antitriton; after 1 year, about 5 % would have become antihelium-3. These numbers are derived from the triton half-life, so they are **not measured for t̄**.

## How to make one

- **Accelerators:** high-energy pp, pA and AA collisions (Serpukhov in the 1970s per the INSPIRE record; RHIC and LHC today), where antinucleons coalesce into antinuclei.
- **Cosmic rays:** spallation produces antinuclei at very low rates. A dark-matter origin is a motivation for measuring these cross sections. That motivation is stated in the ALICE antinuclei programme generally; I did not verify it for the antitriton specifically.

## Measured properties

| Property | Value | Who / when |
|---|---|---|
| inelastic cross section on detector material | measured over 0.8–2.4 GeV/c (values in paper, not transcribed) | ALICE 2024 |
| mass | blank: no direct t̄ mass measurement found (triton atomic mass 3.01604928132(8) u, [AME2020](https://www-nds.iaea.org/amdc/ame2020/mass_1.mas20.txt)) | — |
| half-life | blank: not measured; triton 12.32(2) y | NUBASE2020 |
| magnetic moment | blank: not found | — |

## Open questions / why it's interesting

- It tests CPT symmetry and coalescence models. The production yield ratio t̄/³He̅ constrains how nuclei form in the fireball.
- The cross sections are inputs for interpreting any cosmic-ray antinucleus signal.

## Theory (Binyamin's asymmetric metric/continuum mechanics)

What the property machines in [`../../theory/`](../../theory/) give for this card today (upstream rev `d2bda8d`). 🍏 = derived without this card's measured value; 🍍 = fitted. The "±" on block-bond values is the machine's per-A-band q68 error, earned over *all* measured nuclides including this one (flag `unc_calibrated_on_card`), so a z-score here is not an independent test.

No machine covers this kind of card (exotic atoms, hypernuclei, antimatter and Rydberg atoms are not yet in the [property map](../../theory/property-map.md)'s built machines).

Not yet derived: everything else on this card (half-life, decay modes, spin, moments, levels). Gap-fill assumptions are listed in [assumptions.md](../../theory/assumptions.md).

## Sources

- INSPIRE record: Vishnevsky et al., Yad. Fiz. 20, 694 (1974)
- ALICE, PLB 848, 138337 (2024)
- NUBASE2020; AME2020
