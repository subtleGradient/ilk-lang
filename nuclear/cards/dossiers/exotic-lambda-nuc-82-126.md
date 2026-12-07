# exotic-lambda-nuc-82-126 — Λ hypernucleus with a ²⁰⁸Pb core (²⁰⁹ΛPb: 82 p, 126 n, 1 Λ)

Draw 9 of [seed 20261207](../samples/draws-20261207.csv) · stratum `existence` · category `hypernucleus` · tags `exotic_hyper` · p(draw) ≈ 3.1e-3
Value kinds ([provenance](../notes/provenance.md)): 🍌 measured · 🥝 systematics · 🍋 semi-empirical · 🍊 theory-calc quoted by a data source · 🍎 conventional model (named) · 🍏 Binyamin-derived · 🍍 fitted. Where "Who / when" names an evaluation (NUBASE2020, ENSDF, AME2020), the value is the evaluators' adopted one; the underlying measurements were not traced unless a paper is named.

**Verdict: this exact system (doubly-magic ²⁰⁸Pb core plus a Λ) has not been observed, as far as I found. Its neighbour ²⁰⁸ΛPb (²⁰⁷Pb core plus Λ) has been measured by (π⁺,K⁺) spectroscopy. The sampler's v1 hand list mislabelled this entry as "observed".**

## Observed?

- **²⁰⁸ΛPb** (82 p, 125 n, Λ) was measured via ²⁰⁸Pb(π⁺,K⁺) at KEK-PS with the SKS spectrometer, 2 MeV FWHM resolution. "For heavy hypernuclei, peak structure reflecting Λ shell structure was observed" ([Hasegawa et al., PRC 53, 1210 (1996)](https://doi.org/10.1103/PhysRevC.53.1210)). The (π⁺,K⁺) reaction converts a neutron into a Λ, so a ²⁰⁸Pb target gives a ²⁰⁷Pb core.
- **²⁰⁹ΛPb** (this card) would need a proton → Λ conversion on ²⁰⁹Bi, for example ²⁰⁹Bi(e,e′K⁺) or (K⁻,π⁰). I found no measurement. JLab-type (e,e′K⁺) programmes on heavy targets exist in proposals, but I did not verify a ²⁰⁹Bi proposal.

## Theoretically possible?

Yes; a Λ binds to essentially any nucleus. In the heaviest systems the Λ 1s binding approaches the Λ potential depth, about 30 MeV. That is a generic textbook value, not checked against Hasegawa's numbers, which were not transcribed. See [hypernuclei](../notes/hypernuclei.md).

## Look away and look back

- **1 ns:** decayed. Heavy hypernuclei decay mostly non-mesonically (ΛN → NN, releasing about 176 MeV), with lifetimes of order 10⁻¹⁰ s. That is generic; no heavy-hypernucleus lifetime value was gathered in this pass.
- **1 s:** the core, heated by the ~176 MeV release, has emitted neutrons, possibly fissioned, and left Pb/Tl isotopes.
- **1 year:** stable or long-lived Pb/Tl/Hg isotopes.

## How to make one

²⁰⁹Bi(e,e′K⁺)²⁰⁹ΛPb or ²⁰⁹Bi(K⁻,π⁰), both our inference. ²⁰⁸Pb(π⁺,K⁺) gives the neighbour ²⁰⁸ΛPb (done at KEK).

## Measured properties

| Property | Value | Who / when |
|---|---|---|
| ²⁰⁹ΛPb anything | blank | — |
| ²⁰⁸ΛPb Λ single-particle levels | observed shell structure (energies not transcribed) | Hasegawa 1996 |

## Why conventional theory finds this hard / expensive

Tag `exotic_hyper`.
- Λ single-particle energies from A = 12 to 208 are the main data constraining the **ΛNN three-body force**. That force is the same ingredient that decides whether hyperons soften the neutron-star equation of state (the "hyperon puzzle"). QMC calculations show the three-body hyperon–nucleon interaction "plays a fundamental role" ([Lonardoni et al., PRL 114, 092301 (2015)](https://doi.org/10.1103/PhysRevLett.114.092301)).
- At A ≈ 208, ab initio treatment of the core alone is at the frontier ([Hu et al., Nature Phys. 20, 169 (2024)](https://doi.org/10.1038/s41567-023-02324-9)). Adding a hyperon has not been done ab initio, as far as I found.

## Theory (Binyamin's asymmetric metric/continuum mechanics)

What the property machines in [`../../theory/`](../../theory/) give for this card today (upstream rev `d2bda8d`). 🍏 = derived without this card's measured value; 🍍 = fitted. The "±" on block-bond values is the machine's per-A-band q68 error, earned over *all* measured nuclides including this one (flag `unc_calibrated_on_card`), so a z-score here is not an independent test.

No machine covers this kind of card (exotic atoms, hypernuclei, antimatter and Rydberg atoms are not yet in the [property map](../../theory/property-map.md)'s built machines).

Not yet derived: everything else on this card (half-life, decay modes, spin, moments, levels). Gap-fill assumptions are listed in [assumptions.md](../../theory/assumptions.md).

## Sources

T. Hasegawa et al., PRC 53, 1210 (1996); D. Lonardoni et al., PRL 114, 092301 (2015); B. Hu et al., Nature Phys. 20, 169 (2024).
