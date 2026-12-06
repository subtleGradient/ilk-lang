# Transition inputs: line energy, destination and competing multipoles

[Adopted ENSDF cards](https://github.com/ENSDF/ENSDF-Archive-Nuclides-by-A/blob/583c426f26a62ec91b3015c792199c5d2db04a9e/Nuclides/ensdf/007/7Li.ens#L37-L48) and [IAEA LiveChart gammas](https://www-nds.iaea.org/relnsd/v1/data?fields=gammas&nuclides=7li) give **one** outgoing transition from level 1 to level 0: `start_level_energy=477.612, unc_sle=0.003, end_level_energy=0, energy=477.595, multipolarity=M1(+E2)` (keV). Adopted relative intensity, photon uncertainty, mixing ratio and total conversion fields are blank. The decay scheme identifies the sole destination; the blank intensity is not a measured absolute 100% photon yield. CSV extraction 2026-12-06, SHA-256 `230417a566770294313bcec930c0c2332554aaa214c82dfc1958befae51ee0a8`; [archive identity](adopted-target.md).

**Direct photon-energy input with uncertainty:** the [ENSDF ⁷Be EC dataset, lines 150–155](https://github.com/ENSDF/ENSDF-Archive-Nuclides-by-A/blob/583c426f26a62ec91b3015c792199c5d2db04a9e/Nuclides/ensdf/007/7Li.ens#L150-L155) records the *same daughter transition* with additional measurements:

```text
  7LI  G  477.6035 20 10.44  4  M1(+E2)   0.20   20    7.3E-7 11
  7LI cG E         from evaluation of 2000He14.
  7LI cG MR        from measured |a value (1964Kr04)
  7LI cG CC        measured value (1964Kr04).
```

* `Eγ = 477.6035(20) keV` is the emitted photon energy. Helmer & Schönfeld's [DDEP tables](https://www.lnhb.fr/nuclides/Be-7_tables.pdf), §§2.2, 4.1, distinguish the **transition** energy 477.621(2) keV from that **photon** energy. The [evaluation comments](https://www.lnhb.fr/nuclides/Be-7_com.pdf), §§2.2, 4, say the former is computed from the latter. Nuclear recoil accounts for a photon/level difference *within* an edition. The two editions also disagree on central energies; do not swap uncertainties between them or recoil-correct a photon twice. For a measured-photon convention, use the EC photon row consistently.
* `10.44(4)` is per 100 **parent decays**. It is not a 10.44% de-excitation branch of the populated daughter. DDEP explains the parent feeding and calls the scheme complete.
* The measured total internal-conversion coefficient is `αT = (7.3 ± 1.1) × 10⁻⁷`. The tabulated amplitude mixing ratio is `δ(E2/M1) = 0.20(20)`. It comes **from that conversion measurement**, not an independent signed-amplitude determination. DDEP's `M1+4%E2` shorthand omits this uncertainty. Neither an exact E2 fraction nor a precise nonzero admixture is established by the conversion data. The reported coefficient pertains to the measured atomic environment.
* A separate provenance line: [2002TI10, introductory Table 3](https://nucldata.tunl.duke.edu/nucldata/HTML/IntroTables/Table3_2002.pdf), row `⁷Li 0.48 → 0`, gives **experimental** partial photon widths `(6.30 ± 0.31) × 10⁻³ eV` (M1) and `(3.3 ± 0.2) × 10⁻⁷ eV` (E2). These support a much smaller E2 component than the central conversion-based shorthand. They are comparison data, **not** GFMC inputs or independent lifetime targets. Do not fit the M1 operator to these widths or average them with a conversion-derived mixing ratio.

For the sole transition, the photon E2/M1 **width ratio** is δ². Conversion multiplies the summed photon width by `1 + αT`. If correction provenance is unresolved, quote the M1 partial width as such. No correction or lifetime has been numerically computed here.

DDEP table footer `03/12/97 − 12/2/2004`, SHA-256 `b39252897bd24ffb9d65cdd1799e4ca1b9e106cb1c3e39f7f36e273ca7149f4d`; comments Jan. 2001, `1c935992c32341b9a7055af4ef53f94411c8f77353933822a123138d1c3c5517`; TUNL Table 3 (2002TI10), `e7d1685c853a9c9a76e23bc28da6637b5ced2c83675ebbf0e1bc52a44b3c6b77`.
