# exotic-muonic-nuc-1-0 — muonic hydrogen (μ⁻p)

Draw 9 of [seed 20261211](../samples/draws-20261211.csv) · stratum **`expensive`** · subclass `exotic_hyper` · p(draw) ≈ 3.9e-3
Value kinds ([provenance](../notes/provenance.md)): 🍌 measured · 🥝 systematics · 🍋 semi-empirical · 🍊 theory-calc quoted by a data source · 🍎 conventional model (named) · 🍏 Binyamin-derived · 🍍 fitted.

**Verdict: exists. It is made routinely by stopping negative muons in hydrogen gas. It lives at most the muon lifetime (τ_μ ≈ 2.197 µs), less after transfer and capture. Its Lamb shift launched the "proton radius puzzle".**

## Observed and measured

- **Lamb shift.** Pohl et al. measured the 2S–2P Lamb shift in μp by pulsed laser spectroscopy at PSI. The value is 🍌 49 881.88(76) GHz, as quoted in [arXiv:1203.0581](https://arxiv.org/abs/1203.0581) ([Pohl et al., Nature 466, 213 (2010)](https://doi.org/10.1038/nature09250)). The proton charge radius deduced from it was smaller than the electronic-hydrogen and electron-scattering values of the time.
- **More transitions.** Antognini et al. measured several 2S–2P transition frequencies ([Science 339, 417 (2013)](https://doi.org/10.1126/science.1230016)). I could not fetch the abstract, so their values are not transcribed.
- **Later dispersive analyses** of electron-scattering data found r_E^p = 🍎 0.84 (+0.01 −0.01) fm, "consistent with the recent determination from muonic hydrogen" ([arXiv:1205.6628](https://arxiv.org/abs/1205.6628); dispersion-relation framework).
- **In progress:** CREMA aims to measure the ground-state hyperfine splitting to 1 ppm ([SciPost Phys. 13, 020 (2022)](https://arxiv.org/abs/2112.00138)).

## Look away and look back

- **1 ns:** μp, mostly in the 1s state after a cascade lasting well under a ns (inferred). In H₂ gas it is a small neutral object that can collide and form molecules, or transfer the muon to heavier atoms.
- **1 µs:** about 63 % remain (our arithmetic, e^(−1/2.197), with the free-muon mean life τ_μ = 🍌 2.1969811(22) × 10⁻⁶ s, [PDG 2026](https://pdgapi.lbl.gov/summaries/S004T); muon capture slightly shortens it). Most muons decay μ⁻ → e⁻ ν̄_e ν_μ, leaving a free proton. A small fraction undergo muon capture μ⁻p → n ν_μ (rate not fetched).
- **1 s:** a proton (or a neutron from capture, which decays later), plus an electron and neutrinos.

## How to make one

Stop a low-energy μ⁻ beam (PSI πE5 line, used by the CREMA experiments) in low-pressure H₂ gas. A small fraction forms long-lived 2S states, which is what the laser experiments exploit (general).

## Measured properties

| Property | Value | Who / when |
|---|---|---|
| Lamb shift (2S–2P, as quoted) | 🍌 49 881.88(76) GHz | Pohl et al. 2010 |
| other 2S–2P transitions | measured (values not transcribed) | Antognini et al. 2013 |
| 1s hyperfine splitting | blank (not yet measured to 1 ppm) | CREMA, in progress |

## Why conventional theory finds this hard / expensive

Subclass `exotic_hyper`.
- **Leading uncertainty.** QED for a two-body system is well understood. The limiting term is nuclear structure: the finite size and **two-photon exchange** (proton polarizability).
- **Disagreement.** A baryon chiral-perturbation-theory calculation of the polarizability correction to the hyperfine splitting is "in significant disagreement with the current data-driven evaluations" ([Hagelstein et al., EPJC 83, 762 (2023)](https://doi.org/10.1140/epjc/s10052-023-11866-4)). → [weird.md](../samples/weird.md)
- See [exotic atoms](../notes/exotic-atoms.md).

## Theory (Binyamin's asymmetric metric/continuum mechanics)

What the property machines in [`../../theory/`](../../theory/) give for this card today (upstream rev `d2bda8d`). 🍏 = derived without this card's measured value; 🍍 = fitted. The "±" on block-bond values is the machine's per-A-band q68 error, earned over *all* measured nuclides including this one (flag `unc_calibrated_on_card`), so a z-score here is not an independent test.

No machine covers this kind of card (exotic atoms, hypernuclei, antimatter and Rydberg atoms are not yet in the [property map](../../theory/property-map.md)'s built machines).

Not yet derived: everything else on this card (half-life, decay modes, spin, moments, levels). Gap-fill assumptions are listed in [assumptions.md](../../theory/assumptions.md).

## Sources

R. Pohl et al., Nature 466, 213 (2010); A. Antognini et al., Science 339, 417 (2013); arXiv:1203.0581; arXiv:1205.6628; P. Amaro et al., SciPost Phys. 13, 020 (2022); F. Hagelstein et al., EPJC 83, 762 (2023).
