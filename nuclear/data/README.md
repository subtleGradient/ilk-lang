# Reference values: light atoms and light nuclei

Pinned, source-quoted reference values for ¹H, ²H, ³H, ³He, ⁴He (and a few heavier light nuclei).
Machine-readable copy: [`refs.toml`](refs.toml) (one `[ref.<id>]` table per row below, with the full
citation, fetched URL, the exact quoted snippet, `kind`, `depends_on` and notes). Ids contain dots, so
TOML nests them (`ref["codata22"]["c"]`); an entry is any table with a `value` key, and no entry is
nested inside another.
Raw AME2020/NUBASE2020 lines: [`ame2020-lines.txt`](ame2020-lines.txt).

**How this was built (2026-12-06).** Every number was copied by script from a page fetched that day;
none was typed from memory. Two checks were run over all 209 entries and passed for all of them:
the `quote` is a (whitespace-normalised) substring of the saved copy of the fetched page, and the
digits of `value` appear in the `quote`.

- `status = "verified"` (200 entries): the number was copied from a fetched primary paper or abstract,
  or from a fetched authoritative evaluation (CODATA, AME2020, NUBASE2020, ENSDF, PDG, NIST ASD).
  This includes measured frequencies read from CODATA 2022's input-data tables (Tables XI and XIV)
  and re-evaluations read from the paper that performed them; the edition column says which.
- `status = "unverified"` (9 entries): the number was copied from a fetched **secondary** quotation
  only (a later paper citing the original); the original was not fetched.

Values and uncertainties are strings as printed by the
source (digit grouping kept). Uncertainties are 1σ standard uncertainties as published.

Sources used: NIST CODATA value pages and ASCII tables; arXiv abstracts and full texts
(the CODATA 2022 paper arXiv:2409.03787v1 among them); Europe PMC and INSPIRE abstracts for journal
papers; IAEA-AMDC AME2020/NUBASE2020 files and the AME2020 paper PDFs; IAEA Live Chart API (ENSDF
levels); NIST ASD ionization-energy query; PDG API. The general web-search tool was unavailable
(HTTP 402), so literature searches were limited to the arXiv, Europe PMC, INSPIRE and Crossref APIs.

## Index

| id | quantity | value ± 1σ, unit | source / edition | status |
|---|---|---|---|---|
| `codata22.c` | speed of light in vacuum | 299 792 458 (exact) m s^-1 | CODATA 2022 | verified |
| `codata22.h` | Planck constant | 6.626 070 15 x 10^-34 (exact) J Hz^-1 | CODATA 2022 | verified |
| `codata22.e` | elementary charge | 1.602 176 634 x 10^-19 (exact) C | CODATA 2022 | verified |
| `codata22.hbarc` | reduced Planck constant times c in MeV fm | 197.326 980 4... (exact) MeV fm | CODATA 2022 | verified |
| `codata22.alpha` | fine-structure constant | 7.297 352 5643 x 10^-3 ± 0.000 000 0011 x 10^-3 | CODATA 2022 | verified |
| `codata22.alphainv` | inverse fine-structure constant | 137.035 999 177 ± 0.000 000 021 | CODATA 2022 | verified |
| `codata22.Rinf` | Rydberg constant | 10 973 731.568 157 ± 0.000 012 m^-1 | CODATA 2022 | verified |
| `codata22.cRinf` | Rydberg constant times c in Hz | 3.289 841 960 2500 x 10^15 ± 0.000 000 000 0036 x 10^15 Hz | CODATA 2022 | verified |
| `codata22.Rinf_hc_eV` | Rydberg constant times hc in eV | 13.605 693 122 990 ± 0.000 000 000 015 eV | CODATA 2022 | verified |
| `codata22.Eh_eV` | Hartree energy in eV | 27.211 386 245 981 ± 0.000 000 000 030 eV | CODATA 2022 | verified |
| `codata22.Eh_Hz` | Hartree energy in Hz (hartree-hertz relationship) | 6.579 683 920 4999 x 10^15 ± 0.000 000 000 0072 x 10^15 Hz | CODATA 2022 | verified |
| `codata22.a0` | Bohr radius | 5.291 772 105 44 x 10^-11 ± 0.000 000 000 82 x 10^-11 m | CODATA 2022 | verified |
| `codata22.lambdaC` | electron Compton wavelength | 2.426 310 235 38 x 10^-12 ± 0.000 000 000 76 x 10^-12 m | CODATA 2022 | verified |
| `codata22.me_kg` | electron mass | 9.109 383 7139 x 10^-31 ± 0.000 000 0028 x 10^-31 kg | CODATA 2022 | verified |
| `codata22.me_u` | electron mass in u (electron relative atomic mass) | 5.485 799 090 441 x 10^-4 ± 0.000 000 000 097 x 10^-4 u | CODATA 2022 | verified |
| `codata22.me_MeV` | electron mass energy equivalent in MeV | 0.510 998 950 69 ± 0.000 000 000 16 MeV | CODATA 2022 | verified |
| `codata22.ae` | electron magnetic moment anomaly | 1.159 652 180 46 x 10^-3 ± 0.000 000 000 18 x 10^-3 | CODATA 2022 | verified |
| `codata22.mmu_me` | muon-electron mass ratio | 206.768 2827 ± 0.000 0046 | CODATA 2022 | verified |
| `codata22.mp_u` | proton mass in u | 1.007 276 466 5789 ± 0.000 000 000 0083 u | CODATA 2022 | verified |
| `codata22.md_u` | deuteron mass in u | 2.013 553 212 544 ± 0.000 000 000 015 u | CODATA 2022 | verified |
| `codata22.mt_u` | triton mass in u | 3.015 500 715 97 ± 0.000 000 000 10 u | CODATA 2022 | verified |
| `codata22.mh_u` | helion mass in u | 3.014 932 246 932 ± 0.000 000 000 074 u | CODATA 2022 | verified |
| `codata22.malpha_u` | alpha particle mass in u | 4.001 506 179 129 ± 0.000 000 000 062 u | CODATA 2022 | verified |
| `codata22.mn_u` | neutron mass in u | 1.008 664 916 06 ± 0.000 000 000 40 u | CODATA 2022 | verified |
| `codata22.mp_me` | proton-electron mass ratio | 1836.152 673 426 ± 0.000 000 032 | CODATA 2022 | verified |
| `codata22.md_me` | deuteron-electron mass ratio | 3670.482 967 655 ± 0.000 000 063 | CODATA 2022 | verified |
| `codata22.mt_me` | triton-electron mass ratio | 5496.921 535 51 ± 0.000 000 21 | CODATA 2022 | verified |
| `codata22.mh_me` | helion-electron mass ratio | 5495.885 279 84 ± 0.000 000 16 | CODATA 2022 | verified |
| `codata22.malpha_me` | alpha particle-electron mass ratio | 7294.299 541 71 ± 0.000 000 17 | CODATA 2022 | verified |
| `codata22.mn_me` | neutron-electron mass ratio | 1838.683 662 00 ± 0.000 000 74 | CODATA 2022 | verified |
| `codata22.rp` | proton rms charge radius | 8.4075 x 10^-16 ± 0.0064 x 10^-16 m | CODATA 2022 | verified |
| `codata22.rd` | deuteron rms charge radius | 2.127 78 x 10^-15 ± 0.000 27 x 10^-15 m | CODATA 2022 | verified |
| `codata22.u_kg` | unified atomic mass unit (atomic mass constant) | 1.660 539 068 92 x 10^-27 ± 0.000 000 000 52 x 10^-27 kg | CODATA 2022 | verified |
| `codata22.u_MeV` | atomic mass constant energy equivalent in MeV | 931.494 103 72 ± 0.000 000 29 MeV | CODATA 2022 | verified |
| `codata22.u_eV` | atomic mass unit-electron volt relationship | 9.314 941 0372 x 10^8 ± 0.000 000 0029 x 10^8 eV | CODATA 2022 | verified |
| `codata22.mp_MeV` | proton mass energy equivalent in MeV | 938.272 089 43 ± 0.000 000 29 MeV | CODATA 2022 | verified |
| `codata22.mn_MeV` | neutron mass energy equivalent in MeV | 939.565 421 94 ± 0.000 000 48 MeV | CODATA 2022 | verified |
| `codata22.md_MeV` | deuteron mass energy equivalent in MeV | 1875.612 945 00 ± 0.000 000 58 MeV | CODATA 2022 | verified |
| `codata22.mt_MeV` | triton mass energy equivalent in MeV | 2808.921 136 68 ± 0.000 000 88 MeV | CODATA 2022 | verified |
| `codata22.mh_MeV` | helion mass energy equivalent in MeV | 2808.391 611 12 ± 0.000 000 88 MeV | CODATA 2022 | verified |
| `codata22.malpha_MeV` | alpha particle mass energy equivalent in MeV | 3727.379 4118 ± 0.000 0012 MeV | CODATA 2022 | verified |
| `codata22.mn_minus_mp_MeV` | neutron-proton mass difference energy equivalent in MeV | 1.293 332 51 ± 0.000 000 38 MeV | CODATA 2022 | verified |
| `codata22.mud_muN` | deuteron magnetic moment to nuclear magneton ratio | 0.857 438 2335 ± 0.000 000 0022 | CODATA 2022 | verified |
| `codata22.mup_muN` | proton magnetic moment to nuclear magneton ratio | 2.792 847 344 63 ± 0.000 000 000 82 | CODATA 2022 | verified |
| `codata22.mun_muN` | neutron magnetic moment to nuclear magneton ratio | -1.913 042 76 ± 0.000 000 45 | CODATA 2022 | verified |
| `codata22.ralpha` | alpha particle rms charge radius | 1.6785 e-15 ± 0.0021 e-15 m | CODATA 2022 | verified |
| `codata18.Rinf` | Rydberg constant | 10 973 731.568 160 ± 0.000 021 m^-1 | CODATA 2018 | verified |
| `codata18.cRinf` | Rydberg constant times c in Hz | 3.289 841 960 2508 e15 ± 0.000 000 000 0064 e15 Hz | CODATA 2018 | verified |
| `codata18.rp` | proton rms charge radius | 8.414 e-16 ± 0.019 e-16 m | CODATA 2018 | verified |
| `codata18.rd` | deuteron rms charge radius | 2.127 99 e-15 ± 0.000 74 e-15 m | CODATA 2018 | verified |
| `codata22.rd2_rp2` | deuteron-proton squared charge radius difference | 3.820 36 ± 0.000 41 fm^2 | CODATA 2022 | verified |
| `codata22.EBd` | deuteron binding energy as evaluated in CODATA 2022 from the n-p capture gamma ray | 2224.566 40 ± 0.000 38 keV | CODATA 2022 | verified |
| `codata22.rp_electronic_only` | proton rms charge radius from H/D transition energies alone (no muonic data) | 0.8529 ± 0.0043 fm | CODATA 2022 | verified |
| `codata22.rp_muonic_only` | proton rms charge radius from muonic data alone (no electronic atom data) | 0.840 60 ± 0.000 66 fm | CODATA 2022 | verified |
| `codata22.rd_electronic_only` | deuteron rms charge radius from H/D transition energies alone | 2.1326 ± 0.0017 fm | CODATA 2022 | verified |
| `codata22.rd_muonic_only` | deuteron rms charge radius from muonic data alone | 2.12643 ± 0.00133 fm | CODATA 2022 | verified |
| `codata22.Rinf_no_muonic` | Rydberg constant from an adjustment without muonic-atom data | 10 973731.568 276 ± 0.000 044 m^-1 | CODATA 2022 | verified |
| `h.1s2s` | hydrogen 1S-2S transition frequency, hyperfine centroid (Parthey 2011) | 2 466 061 413 187 035 ± 10 Hz | primary paper (arXiv abstract) | verified |
| `h.1s2s_matveev2013` | hydrogen 1S-2S transition frequency, hyperfine centroid (Matveev 2013, fiber link) | 2466 061 413 187 018 ± 11 Hz | primary paper (abstract via Europe PMC, PMID 25167479) | verified |
| `hd.1s2s.shift` | hydrogen-deuterium 1S-2S isotope shift, f(D) - f(H) | 670,994,334,606 ± 15 Hz | primary paper (abstract via Europe PMC, PMID 20867231) | verified |
| `hd.rd2_rp2.parthey2010` | r_d^2 - r_p^2 from the electronic H-D 1S-2S isotope shift (original 2010 evaluation) | 3.82007 ± 0.00065 fm^2 | primary paper (abstract via Europe PMC) | verified |
| `rd2_rp2.electronic` | r_d^2 - r_p^2 from the electronic H-D 1S-2S isotope shift (updated theory, Pachucki et al. 2018) | 3.820 7 ± 0.000 3 fm^2 | review (arXiv full text) | verified |
| `rd2_rp2.muonic` | r_d^2 - r_p^2 from muonic H and D Lamb shifts | 3.820 0 ± 0.000 7 (exp), 0.003 0 (theo) fm^2 | review (arXiv full text) | verified |
| `h.2s4p.beyer2017` | hydrogen 2S-4P transition frequency (Beyer 2017) | 616 520 931 626.8 ± 2.3 kHz | CODATA 2022 Table XI item A8 | verified |
| `h.2s4p.beyer2017_rp` | proton radius from H 2S-4P combined with 1S-2S (Beyer 2017) | 0.8335 ± 0.0095 fm | primary paper (abstract via Europe PMC, PMID 28983046) | verified |
| `h.1s3s.grinin2020` | hydrogen 1S-3S transition frequency (Grinin 2020, MPQ) | 2,922,743,278,665.79 ± 0.72 kHz | primary paper (abstract via Europe PMC, PMID 33243883) | verified |
| `h.1s3s.grinin2020_rp` | proton radius from H 1S-3S (MPQ) combined with 1S-2S | 0.8482 ± 0.0038 fm | primary paper (abstract via Europe PMC) | verified |
| `h.1s3s.fleurbaey2018` | hydrogen 1S-3S transition frequency (Fleurbaey 2018, LKB) | 2 922 743 278 671.5 ± 2.6 kHz | CODATA 2022 Table XI item A22 | verified |
| `h.1s3s.fleurbaey2018_rp` | proton radius from H 1S-3S (LKB) combined with 1S-2S | 0.877 ± 0.013 fm | primary paper (arXiv abstract) | verified |
| `h.2s8d52.brandt2022` | hydrogen 2S1/2-8D5/2 transition frequency (Brandt 2022, CSU) | 770649561570.9 ± 2.0 kHz | primary paper (arXiv abstract) | verified |
| `h.2s8d52.brandt2022_rp` | proton radius from H 2S-8D5/2 combined with 1S-2S | 0.8584 ± 0.0051 fm | primary paper (arXiv abstract) | verified |
| `h.2s2p.lamb.bezginov2019` | hydrogen n=2 Lamb shift, 2P1/2-2S1/2 interval (Bezginov 2019, York) | 1 057 829.8 ± 3.2 kHz | CODATA 2022 Table XI item A29 | verified |
| `h.2s2p.lamb.bezginov2019_rp` | proton radius from the H n=2 Lamb shift | 0.833 ± 0.010 fm | primary paper (abstract via Europe PMC, PMID 31488684) | verified |
| `mup.rp` | proton rms charge radius from muonic hydrogen (original 2013 extraction) | 0.84087 ± 0.00039 fm | primary paper (abstract via Europe PMC, PMID 23349284) | verified |
| `mup.rp_pachucki2024` | proton rms charge radius from muonic hydrogen with 2024 theory | 0.840 60 ± 0.000 39 fm | review (arXiv full text) | verified |
| `mud.rd_pachucki2024` | deuteron rms charge radius from muonic deuterium with 2024 theory | 2.127 58 ± 0.000 78 fm | review (arXiv full text) | verified |
| `muhe4.ralpha_pachucki2024` | alpha particle rms charge radius from muonic helium-4 with 2024 theory | 1.678 6 ± 0.001 2 fm | review (arXiv full text) | verified |
| `mup.lamb` | muonic hydrogen Lamb shift 2P1/2-2S1/2 (experimental) | 202.3706 ± 0.0023 meV | CODATA 2022 Table XIV | verified |
| `mud.lamb` | muonic deuterium Lamb shift 2P1/2-2S1/2 (experimental) | 202.8785 ± 0.0034 meV | CODATA 2022 Table XIV | verified |
| `muhe4.lamb` | muonic helium-4 ion Lamb shift 2P1/2-2S1/2 (experimental) | 1378.521 ± 0.048 meV | CODATA 2022 Table XIV | verified |
| `mud.rd` | deuteron rms charge radius from muonic deuterium (original 2016 extraction) | 2.12562 ± 0.00078 fm | primary paper (abstract via Europe PMC, PMID 27516595) | verified |
| `muhe4.ralpha` | alpha particle rms charge radius from muonic helium-4 ions | 1.67824 ± 0.00083 fm | primary paper (abstract via Europe PMC, PMID 33505036) | verified |
| `muhe3.rh` | helion rms charge radius from muonic helium-3 ions | 1.97007 ± 0.00094 fm | primary paper (arXiv abstract; same number in the Science abstract) | verified |
| `muhe.rh2_ralpha2` | helion-alpha squared charge radius difference from muonic helium ions | 1.0636 ± 0.0006 (exp), 0.0030 (theo) fm^2 | primary paper (arXiv abstract) | verified |
| `he4plus.1s2s` | 4He+ 1S-2S transition frequency, theoretical prediction | 9 868 561.006 31 ± 0.000 07 (theory), 0.000 34 (radius/mass) GHz | theory (arXiv full text) | verified |
| `he3plus.1s2s` | 3He+ 1S-2S transition frequency (centroid, per source definition), theoretical prediction | 9 868 118.3826 ± 0.0001 (theory), 0.0016 (radius/mass) GHz | theory (arXiv full text) | verified |
| `he4.ie` | 4He ground-state (1 1S0) first ionization energy, experiment (XUV frequency comb) | 5945204212 ± 6 MHz | primary paper (arXiv abstract via arXiv API) | verified |
| `he4.ie_theory` | 4He ground-state (1 1S0) ionization energy, QED theory (complete through alpha^6 m; alpha^7 m estimated) | 5 945 204 173. ± 36 MHz | theory (arXiv full text) | verified |
| `he4.ie_2s1` | 4He 2 1S0 metastable-state ionization energy, experiment (Rydberg-series extrapolation) | 960 332 040.491 ± 0.032 MHz | primary paper (abstract via Europe PMC, PMID 34506206) | verified |
| `he4.ie_2s3` | 4He 2 3S1 metastable-state ionization energy, experiment | 1 152 842 742.7082 ± 0.0055 (stat), 0.0025 (sys) MHz | primary paper (arXiv abstract via arXiv API) | verified |
| `he4.ie_2s3_theory` | 4He 2 3S1 ionization energy, QED theory (complete alpha^7 m), as quoted by Clausen et al. | 1 152 842 742.231 ± 0.052 MHz | theory (quoted in arXiv:2501.02983 abstract) | unverified |
| `asd.h1.ie` | H I ionization energy (NIST ASD) | 13.598434599702 ± 0.000000000012 eV | NIST ASD (retrieved 2026-12-06) | verified |
| `asd.h1.ie_cm` | H I ionization energy (NIST ASD), wavenumber | 109678.77174307 ± 0.00000010 cm^-1 | NIST ASD (retrieved 2026-12-06) | verified |
| `asd.d1.ie` | D I ionization energy (NIST ASD) | 13.602134636569 ± 0.000000000012 eV | NIST ASD (retrieved 2026-12-06) | verified |
| `asd.d1.ie_cm` | D I ionization energy (NIST ASD), wavenumber | 109708.61455299 ± 0.00000010 cm^-1 | NIST ASD (retrieved 2026-12-06) | verified |
| `asd.he1.ie` | He I (4He) ionization energy (NIST ASD) | 24.587389011 ± 0.000000025 eV | NIST ASD (retrieved 2026-12-06) | verified |
| `asd.he1.ie_cm` | He I (4He) ionization energy (NIST ASD), wavenumber | 198310.66637 ± 0.00020 cm^-1 | NIST ASD (retrieved 2026-12-06) | verified |
| `asd.he2.ie` | He II (4He+) ionization energy (NIST ASD) | 54.4177655282 ± 0.0000000010 eV | NIST ASD (retrieved 2026-12-06) | verified |
| `asd.he2.ie_cm` | He II (4He+) ionization energy (NIST ASD), wavenumber | 438908.878840 ± 0.000008 cm^-1 | NIST ASD (retrieved 2026-12-06) | verified |
| `asd.3he1.ie` | 3He I ionization energy (NIST ASD) | 24.58609272 ± 0.00000014 eV | NIST ASD (retrieved 2026-12-06) | verified |
| `asd.3he2.ie` | 3He II (3He+) ionization energy (NIST ASD) | 54.415324912 ± 0.000000025 eV | NIST ASD (retrieved 2026-12-06) | verified |
| `he34.isotope.steinebach2026` | r_h^2 - r_alpha^2 from the 3He-4He isotope shift of 2 3S1 -> 2 1S0 (latest, improved 4He + improved theory) | 1.0676 ± 0.0010 fm^2 | preprint (arXiv abstract via arXiv API) | verified |
| `he4.2s3_2s1.steinebach2026` | 4He 2 3S1 -> 2 1S0 transition frequency (Steinebach 2026) | 192 510 702 148.649 ± 0.048 kHz | preprint (arXiv full text) | verified |
| `he4.2s3_2s1.rengelink2018` | 4He 2 3S1 -> 2 1S0 transition frequency (Rengelink 2018) | 192 510 702 148 720 ± 200 Hz | secondary (comparison table in arXiv:2601.19444) | unverified |
| `he34.isotope.vanderwerf2025` | r_h^2 - r_alpha^2 from the 3He-4He isotope shift of 2 3S -> 2 1S (van der Werf 2025) | 1.0757 ± 0.0012 (exp), 0.0009 (theo) fm^2 | primary paper (Science abstract via Europe PMC, PMID 40403049) | verified |
| `he3.2s3_2s1.vanderwerf2025` | 3He 2 3S1(F=3/2) -> 2 1S0(F=1/2) transition frequency | 192 504 914 418.96 ± 0.17 kHz | primary paper (arXiv full text) | verified |
| `he34.isotope.vanrooij2011` | r_h^2 - r_alpha^2 from van Rooij et al. 2011 2 3S -> 2 1S isotope shift (as evaluated by Pachucki et al. 2017) | 1.027 ± 0.011 fm^2 | secondary evaluation (arXiv full text) | verified |
| `he34.isotope.canciopastor2012` | r_h^2 - r_alpha^2 from the 2 3S - 2 3P isotope shift (Cancio Pastor 2012, original) | 1.074 ± 0.003 fm^2 | primary paper (abstract via Europe PMC, PMID 22540790) | verified |
| `he34.isotope.shiner1995` | r_h^2 - r_alpha^2 from the 2 3S - 2 3P isotope shift (Shiner 1995, as re-evaluated by Pachucki et al. 2017) | 1.061 ± 0.003 fm^2 | secondary evaluation (arXiv full text) | verified |
| `he4.2s3_2p3.zheng2017` | 4He 2 3S - 2 3P centroid transition frequency (Zheng 2017) | 276 736 495 600.0 ± 1.4 kHz | primary paper (abstract via Europe PMC, PMID 29328711) | verified |
| `he3.rh.sick2014` | helion rms charge radius from elastic electron scattering (Sick 2014) | 1.973 ± 0.014 fm | secondary (quoted in arXiv:2305.11679 full text) | unverified |
| `he4.ralpha.sick2008` | alpha particle rms charge radius from elastic electron scattering (Sick 2008) | 1.681 ± 0.004 fm | secondary (quoted in arXiv:1910.13192 full text) | unverified |
| `ame20.n.mass_excess` | n atomic mass excess | 8071.31806 ± 0.00044 keV | AME2020 | verified |
| `ame20.n.atomic_mass` | n atomic mass | 1 008664.91590 ± 0.00047 micro-u | AME2020 | verified |
| `ame20.h1.mass_excess` | 1H atomic mass excess | 7288.971064 ± 0.000013 keV | AME2020 | verified |
| `ame20.h1.atomic_mass` | 1H atomic mass | 1 007825.031898 ± 0.000014 micro-u | AME2020 | verified |
| `ame20.h2.mass_excess` | 2H atomic mass excess | 13135.722895 ± 0.000015 keV | AME2020 | verified |
| `ame20.h2.be_per_a` | 2H binding energy per nucleon | 1112.2831 ± 0.0002 keV | AME2020 | verified |
| `ame20.h2.atomic_mass` | 2H atomic mass | 2 014101.777844 ± 0.000015 micro-u | AME2020 | verified |
| `ame20.h3.mass_excess` | 3H atomic mass excess | 14949.81090 ± 0.00008 keV | AME2020 | verified |
| `ame20.h3.be_per_a` | 3H binding energy per nucleon | 2827.2654 ± 0.0003 keV | AME2020 | verified |
| `ame20.h3.atomic_mass` | 3H atomic mass | 3 016049.28132 ± 0.00008 micro-u | AME2020 | verified |
| `ame20.he3.mass_excess` | 3He atomic mass excess | 14931.21888 ± 0.00006 keV | AME2020 | verified |
| `ame20.he3.be_per_a` | 3He binding energy per nucleon | 2572.68044 ± 0.00015 keV | AME2020 | verified |
| `ame20.he3.atomic_mass` | 3He atomic mass | 3 016029.32197 ± 0.00006 micro-u | AME2020 | verified |
| `ame20.he4.mass_excess` | 4He atomic mass excess | 2424.91587 ± 0.00015 keV | AME2020 | verified |
| `ame20.he4.be_per_a` | 4He binding energy per nucleon | 7073.9156 ± 0.0002 keV | AME2020 | verified |
| `ame20.he4.atomic_mass` | 4He atomic mass | 4 002603.25413 ± 0.00016 micro-u | AME2020 | verified |
| `ame20.he6.mass_excess` | 6He atomic mass excess | 17592.095 ± 0.053 keV | AME2020 | verified |
| `ame20.he6.be_per_a` | 6He binding energy per nucleon | 4878.5199 ± 0.0089 keV | AME2020 | verified |
| `ame20.he6.atomic_mass` | 6He atomic mass | 6 018885.889 ± 0.057 micro-u | AME2020 | verified |
| `ame20.li6.mass_excess` | 6Li atomic mass excess | 14086.88044 ± 0.00144 keV | AME2020 | verified |
| `ame20.li6.be_per_a` | 6Li binding energy per nucleon | 5332.3312 ± 0.0003 keV | AME2020 | verified |
| `ame20.li6.atomic_mass` | 6Li atomic mass | 6 015122.88742 ± 0.00155 micro-u | AME2020 | verified |
| `ame20.li7.mass_excess` | 7Li atomic mass excess | 14907.10463 ± 0.00419 keV | AME2020 | verified |
| `ame20.li7.be_per_a` | 7Li binding energy per nucleon | 5606.4401 ± 0.0006 keV | AME2020 | verified |
| `ame20.li7.atomic_mass` | 7Li atomic mass | 7 016003.43426 ± 0.00450 micro-u | AME2020 | verified |
| `ame20.be7.mass_excess` | 7Be atomic mass excess | 15768.998 ± 0.071 keV | AME2020 | verified |
| `ame20.be7.be_per_a` | 7Be binding energy per nucleon | 5371.5487 ± 0.0101 keV | AME2020 | verified |
| `ame20.be7.atomic_mass` | 7Be atomic mass | 7 016928.714 ± 0.076 micro-u | AME2020 | verified |
| `ame20.be8.mass_excess` | 8Be atomic mass excess | 4941.672 ± 0.035 keV | AME2020 | verified |
| `ame20.be8.be_per_a` | 8Be binding energy per nucleon | 7062.4356 ± 0.0044 keV | AME2020 | verified |
| `ame20.be8.atomic_mass` | 8Be atomic mass | 8 005305.102 ± 0.037 micro-u | AME2020 | verified |
| `ame20.li8.mass_excess` | 8Li atomic mass excess | 20945.805 ± 0.047 keV | AME2020 | verified |
| `ame20.li8.be_per_a` | 8Li binding energy per nucleon | 5159.7124 ± 0.0059 keV | AME2020 | verified |
| `ame20.li8.atomic_mass` | 8Li atomic mass | 8 022486.244 ± 0.050 micro-u | AME2020 | verified |
| `ame20.be9.mass_excess` | 9Be atomic mass excess | 11348.451 ± 0.076 keV | AME2020 | verified |
| `ame20.be9.be_per_a` | 9Be binding energy per nucleon | 6462.6693 ± 0.0085 keV | AME2020 | verified |
| `ame20.be9.atomic_mass` | 9Be atomic mass | 9 012183.062 ± 0.082 micro-u | AME2020 | verified |
| `ame20.be10.mass_excess` | 10Be atomic mass excess | 12607.487 ± 0.081 keV | AME2020 | verified |
| `ame20.be10.be_per_a` | 10Be binding energy per nucleon | 6497.6306 ± 0.0081 keV | AME2020 | verified |
| `ame20.be10.atomic_mass` | 10Be atomic mass | 10 013534.692 ± 0.086 micro-u | AME2020 | verified |
| `ame20.c12.mass_excess` | 12C atomic mass excess | 0.0 ± 0.0 keV | AME2020 | verified |
| `ame20.c12.be_per_a` | 12C binding energy per nucleon | 7680.1446 ± 0.0002 keV | AME2020 | verified |
| `ame20.c12.atomic_mass` | 12C atomic mass | 12 000000.0 ± 0.0 micro-u | AME2020 | verified |
| `ame20.c14.mass_excess` | 14C atomic mass excess | 3019.89328 ± 0.00375 keV | AME2020 | verified |
| `ame20.c14.be_per_a` | 14C binding energy per nucleon | 7520.3198 ± 0.0004 keV | AME2020 | verified |
| `ame20.c14.atomic_mass` | 14C atomic mass | 14 003241.98862 ± 0.00403 micro-u | AME2020 | verified |
| `ame20.o16.mass_excess` | 16O atomic mass excess | -4737.00217 ± 0.00030 keV | AME2020 | verified |
| `ame20.o16.be_per_a` | 16O binding energy per nucleon | 7976.2072 ± 0.0002 keV | AME2020 | verified |
| `ame20.o16.atomic_mass` | 16O atomic mass | 15 994914.61926 ± 0.00032 micro-u | AME2020 | verified |
| `d.binding.ame2020` | deuteron binding energy = neutron separation energy S(n) of 2H (AME2020 adjusted) | 2224.5662 ± 0.0004 keV | AME2020 | verified |
| `triton.binding` | triton (3H) binding energy per nucleon (AME2020); total binding energy = 3 x this | 2827.2654 ± 0.0003 keV | AME2020 | verified |
| `helion.binding` | helion (3He) binding energy per nucleon (AME2020); total binding energy = 3 x this | 2572.68044 ± 0.00015 keV | AME2020 | verified |
| `alpha.binding` | alpha (4He) binding energy per nucleon (AME2020); total binding energy = 4 x this | 7073.9156 ± 0.0002 keV | AME2020 | verified |
| `d.binding.kessler1999` | deuteron binding energy from the n-p capture gamma-ray wavelength (Kessler 1999) | 2.38817007 ± 0.00000042 10^-3 u | primary paper (abstract via INSPIRE-HEP) | verified |
| `d.binding.dewey2006` | deuteron binding energy S_n(2H), Kessler 1999 measurement re-adjusted for the d220 lattice spacing (Dewey 2006) | 2224566.10 ± 0.44 eV | primary paper (arXiv full text) | verified |
| `d.binding.vdl1982` | deuteron binding energy, older value still used as input by NN-potential fits | 2.224575 ± 0.000009 MeV | secondary (arXiv full text) | unverified |
| `d.Q` | deuteron electric quadrupole moment (from HD/D2 hyperfine structure + four-body theory) | 0.285 699 ± 0.000 015, 0.000 018 fm^2 | primary paper (abstract via Europe PMC, PMID 33416388) | verified |
| `d.Q_bishop1979` | deuteron electric quadrupole moment, older spectroscopic value | 0.2859 ± 0.0003 fm^2 | secondary (arXiv full text) | unverified |
| `d.eta` | deuteron asymptotic D/S state ratio | 0.0256 ± 0.0004 | secondary (arXiv full text) | unverified |
| `d.AS` | deuteron asymptotic S-state normalization | 0.8846 ± 0.0008 fm^-1/2 | secondary (arXiv full text) | unverified |
| `d.rstr` | deuteron structure (matter) radius, sqrt(r_d^2 - r_p^2 - r_n^2), empirical | 1.97535 ± 0.00085 fm | secondary (arXiv full text) | unverified |
| `d.rstr_filin2021` | deuteron structure radius, chiral EFT prediction | 1.9729 ± +0.0015 / -0.0012 fm | theory (arXiv abstract via arXiv API) | verified |
| `n.lifetime.pdg` | free neutron mean life (PDG average) | 878.3 ± 0.4 s | PDG 2026 | verified |
| `nubase20.n.halflife` | free neutron half-life | 609.8 ± 0.6 s | NUBASE2020 | verified |
| `nubase20.h3.halflife` | 3H (tritium) half-life | 12.32 ± 0.02 y | NUBASE2020 | verified |
| `nubase20.he6.halflife` | 6He half-life | 806.92 ± 0.24 ms | NUBASE2020 | verified |
| `nubase20.be7.halflife` | 7Be half-life | 53.22 ± 0.06 d | NUBASE2020 | verified |
| `nubase20.li8.halflife` | 8Li half-life | 838.7 ± 0.3 ms | NUBASE2020 | verified |
| `nubase20.be8.halflife` | 8Be (ground state) half-life | 81.9 ± 3.7 as | NUBASE2020 | verified |
| `nubase20.be10.halflife` | 10Be half-life | 1.387 ± 0.012 My (10^6 y) | NUBASE2020 | verified |
| `nubase20.c14.halflife` | 14C half-life | 5.70 ± 0.03 ky (10^3 y) | NUBASE2020 | verified |
| `nubase20.h1.halflife` | 1H half-life | stbl | NUBASE2020 | verified |
| `nubase20.h2.halflife` | 2H half-life | stbl | NUBASE2020 | verified |
| `nubase20.he3.halflife` | 3He half-life | stbl | NUBASE2020 | verified |
| `nubase20.he4.halflife` | 4He half-life | stbl | NUBASE2020 | verified |
| `nubase20.li6.halflife` | 6Li half-life | stbl | NUBASE2020 | verified |
| `nubase20.li7.halflife` | 7Li half-life | stbl | NUBASE2020 | verified |
| `nubase20.be9.halflife` | 9Be half-life | stbl | NUBASE2020 | verified |
| `nubase20.c12.halflife` | 12C half-life | stbl | NUBASE2020 | verified |
| `nubase20.o16.halflife` | 16O half-life | stbl | NUBASE2020 | verified |
| `levels.6li.e1` | 6Li excited state #1 (3+) excitation energy | 2186 ± 2 keV | ENSDF (cut-off 23-Aug-2001) | verified |
| `levels.6li.e2` | 6Li excited state #2 (0+ (T=1)) excitation energy | 3562.88 ± 0.1 keV | ENSDF (cut-off 23-Aug-2001) | verified |
| `levels.6li.e3` | 6Li excited state #3 (2+) excitation energy | 4312 ± 22 keV | ENSDF (cut-off 23-Aug-2001) | verified |
| `levels.6li.e4` | 6Li excited state #4 (2+ (T=1)) excitation energy | 5366 ± 15 keV | ENSDF (cut-off 23-Aug-2001) | verified |
| `levels.6li.e5` | 6Li excited state #5 (1+) excitation energy | 5650 ± 50 keV | ENSDF (cut-off 23-Aug-2001) | verified |
| `levels.7li.e1` | 7Li excited state #1 (1/2-) excitation energy | 477.612 ± 0.003 keV | ENSDF (cut-off 23-Aug-2001) | verified |
| `levels.7li.e2` | 7Li excited state #2 (7/2-) excitation energy | 4630 ± 9 keV | ENSDF (cut-off 23-Aug-2001) | verified |
| `levels.7li.e3` | 7Li excited state #3 (5/2-) excitation energy | 6680 ± 50 keV | ENSDF (cut-off 23-Aug-2001) | verified |
| `levels.7li.e4` | 7Li excited state #4 (5/2-) excitation energy | 7459.5 ± 1 keV | ENSDF (cut-off 23-Aug-2001) | verified |
| `levels.12c.e1` | 12C excited state #1 (2+) excitation energy | 4439.82 ± 0.21 keV | ENSDF (cut-off 1-Jan-2017) | verified |
| `levels.12c.e2` | 12C excited state #2 (0+ (Hoyle state)) excitation energy | 7654.07 ± 0.19 keV | ENSDF (cut-off 1-Jan-2017) | verified |
| `levels.12c.e3` | 12C excited state #3 (3-) excitation energy | 9641 ± 5 keV | ENSDF (cut-off 1-Jan-2017) | verified |
| `levels.12c.e4` | 12C excited state #4 (2+) excitation energy | 9870 ± 60 keV | ENSDF (cut-off 1-Jan-2017) | verified |
| `levels.12c.e5` | 12C excited state #5 (0+) excitation energy | 9930 ± 30 keV | ENSDF (cut-off 1-Jan-2017) | verified |
| `levels.8be.e1` | 8Be excited state #1 (2+) excitation energy | 3030 ± 10 keV | ENSDF (cut-off 31-Mar-2004) | verified |
| `levels.be8.gs_width` | 8Be ground-state width (alpha-unbound) | 5.57 ± 0.25 eV | ENSDF (cut-off 31-Mar-2004) | verified |
| `levels.c12.hoyle_width` | 12C Hoyle state (0+_2) total width | 9.3 ± 0.9 eV | ENSDF (cut-off 1-Jan-2017) | verified |

## Dependency notes

The point of this section: before comparing a computed quantity with a "reference", check that the
reference (or a constant fed into the computation) was not itself extracted from the same measurement.

### 1. R∞, r_p, r_d (CODATA 2022) are fitted to the hydrogen and deuterium lines

Source: Mohr, Newell, Taylor, Tiesinga, *CODATA recommended values of the fundamental physical
constants: 2022*, Rev. Mod. Phys. 97, 025002 (2025), arXiv:2409.03787
(<https://arxiv.org/abs/2409.03787>; full text read from <https://arxiv.org/pdf/2409.03787>, v1).

- **Table XI** ("measured transition frequencies … considered as input data for the determination of
  the Rydberg constant R∞") has 29 H/D inputs, A1–A29. Among them:
  - **A6** Parthey et al. (2011), H 1S–2S, 2 466 061 413 187.035(10) kHz — **yes, an input**;
  - **A7** Matveev et al. (2013), H 1S–2S, 2 466 061 413 187.018(11) kHz — **yes, an input**;
  - **A5** Parthey et al. (2010), H–D 1S–2S isotope shift, 670 994 334.606(15) kHz — **yes, an input**;
  - A8 Beyer 2017 (2S–4P), A9 Grinin 2020 (1S–3S), A22 Fleurbaey 2018 (1S–3S), A23 Brandt 2022
    (2S–8D5/2), A29 Bezginov 2019 (2S–2P Lamb shift), plus older MPQ, LKB/SYRTE, Yale, Harvard, Sussex data.
- **Table XIV** ("Input data that determine the radii of the proton, deuteron, and α particle"):
  C1 μH Lamb shift 202.3706(23) meV (Antognini 2013), C3 μD 202.8785(34) meV (Pohl 2016),
  C5 μ⁴He⁺ 1378.521(48) meV (Krauth 2021), each with a theory datum from Pachucki et al. (2024).
- The uncertainties of all of these inputs were multiplied by an **expansion factor of 1.7** "to reduce
  the inconsistencies among the transition energy data to an acceptable level". Electron-scattering
  radii are **not** used in 2022.
- **Table XVI** shows what each data set does (complete | no muonic data | no electronic data):
  R∞ = 10 973 731.568 157(12) | 10 973 731.568 276(44) | n/a m⁻¹;
  r_p = 0.840 75(64) | 0.8529(43) | 0.840 60(66) fm;
  r_d = 2.127 78(27) | 2.1326(17) | 2.126 43(133) fm;
  r_α = 1.6785(21) | no data | 1.6785(21) fm.
  The paper's own words: "Including the muonic data lowers the value of R∞ by 2.7 times the uncertainty
  of the value that results when the muonic data are omitted", and for both r_p and r_d "the H-D alone
  value exceeds the muonic value by 2.8 σ".
- r_d is tied to r_p by the isotope shift: "the isotope shift in electronic atoms (item A5 in Table XI)
  provides a link between the deuteron and proton radii"; without A5 the adjustment gives
  r_d = 2.1266(13) fm. r_d² − r_p² = 3.820 36(41) fm² is "somewhat constrained by the μH and μD
  Lamb-shift measurements, but mainly by the measurement of the isotope shift of the 1S−2S transition
  in H and D by Parthey et al. (2010)".

**Consequences.**

- A hydrogen 1S–2S frequency computed with CODATA R∞ and r_p and then compared with `h.1s2s` is
  **circular**: the line is measured to 4.2×10⁻¹⁵, R∞ is known to 1.1×10⁻¹², and R∞ was fitted to
  that line. Agreement shows only that the calculation reproduces CODATA's theory. The same holds for
  the H–D isotope shift with CODATA r_d and r_p, and for r_d² − r_p².
- What is independent: with R∞ pinned by 1S–2S, the *second* piece of information — the muonic Lamb
  shift, or another H line (2S–4P, 1S–3S, 2S–8D, the 2S–2P Lamb shift) — is the real test. The
  "no muonic data" and "no electronic data" columns above (`codata22.rp_electronic_only`,
  `codata22.rd_electronic_only`, `codata22.rp_muonic_only`, `codata22.rd_muonic_only`,
  `codata22.Rinf_no_muonic`) are recorded for that purpose.
- The proton radii published with single H lines (`h.2s4p.beyer2017_rp`, `h.1s3s.grinin2020_rp`,
  `h.1s3s.fleurbaey2018_rp`, `h.2s8d52.brandt2022_rp`) each
  combine that line **with the 1S–2S frequency**; they are not independent of `h.1s2s`. Only
  `h.2s2p.lamb.bezginov2019` does not use it.
- Everything built on R∞ inherits the dependence: `codata22.cRinf`, `codata22.Rinf_hc_eV`,
  `codata22.Eh_eV`, `codata22.Eh_Hz`; and through m_e = 2hR∞/(cα²) also `codata22.me_kg`,
  `codata22.u_kg`, `codata22.u_MeV`, every mass in MeV, `codata22.a0`, `codata22.lambdaC`.
  (Numerically the R∞ contribution to these is 1.1×10⁻¹²; α at 1.6×10⁻¹⁰ dominates.)
- Masses **in u** and mass ratios (m_p, m_d, m_t, m_h, m_α, m_p/m_e …) come from Penning-trap
  cyclotron-frequency ratios (Table XXV D15–D21), the ¹²C⁵⁺/²⁸Si¹³⁺ g-factor data for A_r(e), and HD⁺
  rovibrational spectroscopy; they do not depend on the H/D optical lines in any way that matters.
- α comes from a_e (Northwestern) plus the Rb and Cs atom-recoil h/m values, through
  h/m(X) = [A_r(e)/A_r(X)]·cα²/(2R∞).
- r_α (`codata22.ralpha`) is purely the muonic-helium value; no electronic datum enters.

### 2. The neutron mass *is* the deuteron binding-energy measurement

- CODATA 2022, Sec. II.B: "The mass of the neutron is derived from measurements of the binding energy
  of the proton and neutron in a deuteron … most accurately determined from the measurement of the
  wavelength of the gamma-ray photon … emitted from the capture of a neutron by a proton"; the input is
  η_d = 2.904 302 45(49)×10⁻³ from Kessler et al. (1999) (Table XXV D14), giving
  E_B(d) = 2224.566 40(38) keV. "The AME value of A_r(n) is not used as an input datum as in the past
  but is based on the original capture gamma-ray measurement reported in 1999".
- AME2020 (Huang et al., Chin. Phys. C 45, 030002, Table I and the "main influences" table): the
  ¹H(n,γ)²H input is 2224.56624(44) keV from Dewey et al. 2006 (2006De21), "Original
  2224.56610(0.00044) recalibrated with 2018 Codata", adjusted value 2224.5662(4) keV; its influence
  on the neutron mass is listed as 99.9 % (100 % in Table I).
- Kessler et al. (1999) say it themselves: "A new more precise value for the neutron mass … is
  obtained by summing this binding energy and the ²H−¹H mass difference."

**Consequence.** Computing the deuteron binding energy as (m_n + m_p − m_d)c² from CODATA or AME masses
returns the n–p capture γ-ray measurement; it is not a second determination. `d.binding.kessler1999`,
`d.binding.dewey2006`, `d.binding.ame2020`, `codata22.EBd`, `ame20.h2.be_per_a`, `ame20.n.*`,
`codata22.mn_*` and `codata22.mn_minus_mp_MeV` are **one measurement** (one γ-ray Bragg angle, with
successive Si lattice-spacing and unit-conversion updates). Every AME "binding energy per nucleon"
uses M(n), so the ³H, ³He, ⁴He … binding energies also carry this measurement (N × 0.4 eV), but their
dominant information is independent Penning-trap mass data.

AME2020 and CODATA 2022 light-ion masses are not independent of each other either: they share most
Penning-trap inputs. CODATA takes only A_r(²⁸Si), A_r(⁸⁷Rb), A_r(¹³³Cs) from AME2020 directly.

### 3. NIST ASD ionization energies

- H I, D I, He II (and ³He II) are printed in parentheses, which ASD defines as "determined from an
  ab-initio calculation". They are theory evaluated with fundamental constants, so they depend on R∞
  (and so on the H 1S–2S line). They are not measurements.
- He I (24.587 389 011(25) eV = 198 310.666 37(20) cm⁻¹) is unflagged and cites Kandula et al.,
  PRL 105, 063001 (2010): it is the same XUV-comb experiment as `he4.ie` (5 945 204 212(6) MHz;
  198 310.666 37 cm⁻¹ × c = 5 945 204 211.87 MHz by my arithmetic). Not a second measurement.

### 4. Muonic versus electronic radii

- `mup.rp`, `mud.rd`, `muhe4.ralpha`, `muhe3.rh`, `rd2_rp2.muonic`, `muhe.rh2_ralpha2` come from muonic
  Lamb shifts plus nuclear-structure theory; they are independent of all electronic spectroscopy.
  Their values moved with theory alone: Pachucki et al. (RMP 96, 015001 (2024), Table I) give
  r_p 0.840 87(39) → 0.840 60(39), r_d 2.125 62(78) → 2.127 58(78), r_α 1.678 24(83) → 1.678 6(12) fm.
- `rd2_rp2.electronic` (3.820 7(3) fm²), `hd.rd2_rp2.parthey2010` and the empirical deuteron structure
  radius `d.rstr` are all derived from the H–D 1S–2S isotope shift. Electronic and muonic values of
  r_d² − r_p² agree: 3.820 7(3) vs 3.820 0(7)(30) fm².
- r_h² − r_α²: muonic 1.0636(6)(30) fm² (`muhe.rh2_ralpha2`). Electronic, 2³S→2¹S: 1.0757(15) fm²
  (van der Werf et al., Science 2025; "a deviation of 3.6σ" from the muonic value), then
  1.0676(10) fm² in a January 2026 preprint by the same group with improved isotope-shift theory
  (arXiv:2601.19444; "in agreement within 1.2σ" with the muonic value). The electronic values all rest on
  the same QED isotope-shift theory, and the two newest ones share the same ³He measurement.
  The 2³S–2³P determinations (Shiner 1995: 1.061(3); Cancio Pastor 2012: 1.074(3) original,
  1.069(3) re-evaluated) disagree with each other.

### 5. Helium

- `he4plus.1s2s` / `he3plus.1s2s` are theory. The source used cR∞ = 3 289 841 960 248.9(3.0) kHz, which it
  derived from the H 1S–2S measurements plus the muonic r_p, and electron-scattering radii (Sick).
  The quoted uncertainties exclude R∞. Not independent of the hydrogen line, and predates the muonic
  helium radii.
- Helium ionization-energy theory uses R∞, α, m_α/m_e and a nuclear radius. For the 2³S state the
  theory quoted here used r_α from muonic helium. Ground state: experiment 5 945 204 212(6) MHz vs
  theory 5 945 204 173(36) MHz, difference 39(36) MHz — consistent, theory-limited. Excited states:
  the 2³S₁ ionization energy 1 152 842 742.7082(55)(25) MHz "deviates by 9σ" from theory
  1 152 842 742.231(52) MHz (Clausen et al., arXiv:2501.02983). The 2026 preprint above states this
  discrepancy "is not apparent in the isotope shift".

### 6. Neutron lifetime and levels

- `n.lifetime.pdg` is a **mean life** (878.3 ± 0.4 s, PDG 2026 average, scale factor 1.8);
  `nubase20.n.halflife` is a **half-life** (609.8 ± 0.6 s, NUBASE2020), i.e. a mean life of about
  879.8 s — the 2021 evaluation is older and 1.5 s longer.
- Level energies and widths are ENSDF adopted values (literature cut-offs 2001–2017, see each entry).

## Discrepancies and surprises found while collecting

- **CODATA 2018 → 2022**: R∞ 10 973 731.568 160(21) → 10 973 731.568 157(12) m⁻¹;
  r_p 0.8414(19) → 0.840 75(64) fm; r_d 2.127 99(74) → 2.127 78(27) fm.
- Inside CODATA 2022 the electronic-only and muonic-only radii differ by 2.8σ for both p and d.
- Hydrogen 1S–3S: MPQ 2 922 743 278 665.79(72) kHz vs LKB 2 922 743 278 671.5(2.6) kHz (2.1σ by my
  arithmetic). Proton radii from single H lines range from 0.833(10) to 0.877(13) fm.
- Three apparent misprints in sources (not in our table values):
  the CODATA 2022 arXiv v1 summary prints the electronic-only r_p as "0.8529(13) [51 × 10⁻⁴]" while
  its Table XVI has 0.8529(43); its Table XV prints E_QED(d) = 228.744 0(3) meV where Pachucki et al.
  2024 Table I has 228.774 0(3) meV (only the latter reproduces the measured Lamb shift with the
  quoted radius, by my arithmetic); and the AME2020 part-I prose prints "2224.55610(44) keV" /
  "2224.55624(44) keV" where its own Table I has 2224.56610 / 2224.56624.
- CODATA 2022 says the Rau et al. (2020) deuteron ratios "were not available for the AME 2020
  adjustment", yet AME2020 Table I carries a footnote with the D⁺/¹²C⁶⁺ ratio from "20Ra.1".
- NUBASE2020 neutron half-life vs PDG 2026 mean life (above).

## Not found / open

- **He⁺ 1S–2S**: no measured transition frequency found for ⁴He⁺ or ³He⁺. Found: laser excitation
  demonstrated in an atomic beam (Gründeman et al., arXiv:2308.13271, no frequency); Pachucki et al.
  (RMP 2024): "optical spectroscopy of the one-electron He⁺ ion has not yet been accomplished"; an
  August 2026 Amsterdam preprint (arXiv:2608.23516) that is still a feasibility study. No MPQ result
  appeared in the arXiv search. Only the 2019 theory prediction is recorded.
- **Deuterium 1S–2S absolute frequency**: no fetched source states a separately measured value; it is
  the sum of `h.1s2s` and `hd.1s2s.shift` (given in the notes of `hd.1s2s.shift`, arithmetic only).
- **⁴He ground-state ionization energy**: nothing newer than Kandula et al. 2011 (experiment) and
  Pachucki, Patkóš, Yerokhin 2017 (theory) was found; whether a later ground-state theory value exists
  is not established. Clausen 2021 and 2025 are for the 2¹S₀ and 2³S₁ states.
- **r_h² − r_α² from Zheng et al. 2017** (⁴He 2³S–2³P) and from Huang et al. 2020 (2¹S–3¹D): no
  number fetched.
- **Marked `unverified` (secondary quotation only, primary not fetched)**: Rengelink 2018 ⁴He
  2³S–2¹S frequency (from the same group's 2026 preprint); Sick 2008 (⁴He) and Sick 2014 (³He)
  electron-scattering radii; deuteron η, A_S, Q_d (Bishop–Cheung), structure radius (Huber 1998) and
  B_d (van der Leun–Alderliesten), all from the "Empirical" column of Reinert et al. arXiv:1711.08821;
  the 2³S₁ theory value (from the Clausen abstract). Their `depends_on` is "unknown" where I could
  not establish it.
- **Verified, but not read from the primary paper**: the Beyer 2017, Fleurbaey 2018 and Bezginov 2019
  frequencies and the three muonic Lamb shifts come from CODATA 2022 Tables XI/XIV; the Shiner 1995
  and van Rooij 2011 radius differences are the Pachucki et al. 2017 re-evaluations, not the values
  the original papers printed (those were not fetched).
- **Journal references not verified** (arXiv only): Clausen et al. arXiv:2501.02983; Steinebach et al.
  arXiv:2601.19444 (preprint, may change); Gründeman et al. arXiv:2308.13271.
- **Dependencies not established from the fetched text**: CODATA m_μ/m_e and the magnetic-moment
  ratios (only summarised); the ASD theory references (HDEL, L19200, L8948); the PDG neutron-lifetime
  input list.
- **Not searched**: triton charge radius; a deuteron magnetic-moment source other than CODATA;
  NNDC/TUNL pages (levels came from the IAEA Live Chart API, which serves ENSDF); whether an atomic
  mass evaluation newer than AME2020 or a CODATA adjustment newer than 2022 has been published.
- The NIST ASD output does not state the database version.
