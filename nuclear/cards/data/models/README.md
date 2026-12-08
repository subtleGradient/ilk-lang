# Published model predictions ("apples") for every nuclide

Status: 2026-12-07. Precomputed tables from published global nuclear models, converted to
the long card format of the [card schema](../../schema.md) so each model sits beside the
measured values (AME2020/NUBASE2020) and beside the theory's derived values. Nothing here
re-runs a big code: every number comes from a table the authors (or their hosting site)
publish. The only arithmetic is unit conversion (MeV → keV), mass-excess ↔ binding-energy
bookkeeping and, for nuclear-DFT binding energies, the electron-binding term (§2).

All rows: `label = conventional`, `source_id = model:<NAME>` (citations in
[`sources.csv`](sources.csv)), ids `nuc-Z-N` (ground states only).

## 1. Files

| file | source_id | nuclides | properties |
|---|---|---|---|
| `frdm2012.csv` | `model:FRDM2012` | 9318 (¹⁶O … A=339) | mass_excess, binding_energy_per_nucleon, deformation_epsilon{2,3,4,6}, deformation_beta{2,3,4,6}, shell_plus_pairing_correction, microscopic_energy |
| `frldm2012.csv` | `model:FRLDM2012` | 9318 | mass_excess, binding_energy_per_nucleon |
| `frdm2012-decay.csv` | `model:FRDM2012-QRPA-HF` | 9318 | partial_half_life[B-] (6053), partial_half_life[B+/EC] (2924), partial_half_life[A] (2757), q_alpha (9023), beta_delayed_neutron_probability[P1n…P10n], beta_delayed_neutron_mean_energy, beta_delayed_neutron_multiplicity (6014), pairing_gap_p[LN], pairing_gap_n[LN], spin_parity (6996: even-even and odd-A) |
| `hfb24.csv` | `model:HFB-24` | 8392 (Z = 8–110, drip line to drip line) | mass_excess, binding_energy_per_nucleon, s_n, s_p, q_beta_minus, charge_radius, deformation_beta2, deformation_beta4, deformation_energy, spin_parity |
| `bskg3.csv` | `model:BSkG3` | 8485 (Z = 8–110, drip line to drip line) | mass_excess, binding_energy_per_nucleon, s_n, s_p, s_2n, s_2p, q_beta_minus, charge_radius, charge_radius_r4, deformation_beta2, deformation_beta4, deformation_gamma, deformation_beta30/32 (only where non-zero), spin_parity |
| `ws4.csv` | `model:WS4` | 10237 | mass_excess, binding_energy_per_nucleon, deformation_beta{2,4,6}, shell_correction, deformation_energy |
| `ws4-rbf.csv` | `model:WS4+RBF` | 10237 | mass_excess, binding_energy_per_nucleon |
| `dz28.csv` | `model:DZ28` | 9210 | mass_excess, binding_energy_per_nucleon |
| `dz28-rbf.csv` | `model:DZ28+RBF` | 9210 | mass_excess, binding_energy_per_nucleon |
| `ws-rch.csv` | `model:WS*-rch` | 10022 | charge_radius |
| `massexplorer-<fn>.csv` | `model:SkM*`, `SkP`, `SLy4`, `SV-min`, `UNEDF0`, `UNEDF1`, `UNEDF2`, `NL3*`, `DD-ME2`, `DD-MEdelta`, `DD-PC1`, `D1M-HFB-meanfield`, `BCPM-HFB-meanfield` | 1686–11305 | nuclear_binding_energy, mass_excess, binding_energy_per_nucleon; for the Skyrme and covariant sets also charge_radius, deformation_beta2, rms_point_proton_radius, rms_point_neutron_radius (Skyrme: neutron_skin), even-even only |
| `rms.csv` | — | — | output of `scripts/check.py` (§4) |
| `sources.csv` | — | — | one row per source_id (schema §6) |
| `raw/` | — | — | every downloaded file (text gzip -n'd), `raw/manifest.csv` with URL, UTC time, bytes and sha256 of the bytes as served |

Regenerate: `python3 -I scripts/fetch.py` (network; rewrites raw/ and the manifest), then
`python3 -I scripts/build.py` (checks every raw sha256 against the manifest, writes the CSVs and
sources.csv), then `python3 -I scripts/check.py` (writes rms.csv). Run them from this directory.

Size: about 64 MB of CSV, 3.5 MB of raw. If that is too much for the repo, the cheapest cut is
to keep `raw/` and the scripts and regenerate the CSVs in the build.

## 2. Conventions (read before comparing)

- **mass_excess** is the *atomic* mass excess Δ = (M_atom − A u)c², keV, as in AME. FRDM, HFB-24,
  BSkG3, WS4 tabulate exactly this (MeV); we only multiply by 1000.
- **binding_energy_per_nucleon** is in the AME convention, computed here from the model's mass
  excess: B/A = (Z·Δ(¹H) + N·Δ(n) − Δ)/A with AME2020 Δ(¹H) = 7288.971064 keV, Δ(n) = 8071.31806 keV.
  It therefore contains the electron binding the same way AME's does, so it compares directly with
  the measured `binding_energy_per_nucleon`. (FRDM's own E_bind column uses AME2003-era constants;
  `build.py` asserts it agrees with ours to 20 keV.)
- **DZ28 tables** give B (MeV) in the AME convention; Δ = Z·Δ(¹H) + N·Δ(n) − B.
- **Nuclear DFT binding energies** (all `massexplorer-*`) are *nuclear* binding energies. We keep
  them verbatim as `nuclear_binding_energy` (keV) and convert to an atomic mass excess with
  Δ = Z·Δ(¹H) + N·Δ(n) − B_nuc − [B_el(Z) − Z·13.6057 eV], B_el(Z) = 14.4381 Z^2.39 + 1.55468×10⁻⁶ Z^5.35 eV
  (Lunney, Pearson, Thibault, RMP 75 (2003) 1021, eq. A4). The UNEDF papers fit to binding energies
  corrected this way (UNEDF2 paper, arXiv:1312.1746, §II), so this is their convention. The covariant
  table authors (Agbemava et al. 2014) compared B_nuc with AME's atomic B directly; their published rms
  values are reproduced only without the electron term (see §4). The difference is ≤ 0.57 MeV (Pb) and
  shifts the rms by ≈ 0.1–0.2 MeV; take `nuclear_binding_energy` if you want their convention.
- **Deformations** are dimensionless model parameters and are *not* interchangeable across models:
  FRDM ε are Nilsson perturbed-spheroid parameters and its β are its own spherical-harmonics
  conversion (FRDM paper eq. betaconv); HFB-24/WS4 β are axial; BSkG3 β2 is the total quadrupole
  deformation with triaxiality angle γ in degrees (`deformation_gamma`, unit `deg`); Mass Explorer β2
  is the total (proton+neutron) quadrupole deformation. Compare with measured B(E2)-derived β2 only
  with care.
- **charge_radius** is the rms charge radius in fm. `charge_radius_r4` (BSkG3) is ⟨r_c⁴⟩^¼.
  `rms_point_*_radius` are point-nucleon radii; `neutron_skin` = r_n − r_p (fm).
- **Separation energies and Q values** (`s_n`, `s_p`, `s_2n`, `s_2p`, `q_beta_minus`, `q_alpha`) are
  the tables' own columns, converted to keV; they come from calculated masses. FRDM's α table
  uses experimental (AME2012) masses where both are known, model masses otherwise.
- **spin_parity** (text): HFB-24 from its blocking calculation; BSkG3 "ad hoc" (rounding the unpaired
  nucleons' angular momentum; parity guessed + for reflection-asymmetric shapes, per the BRUSLIB
  page); FRDM2012 from the odd-particle Ω of the 2019 paper's file: even-even → `0+`; odd-A → the odd
  nucleon's Ω^π at the calculated deformation if |ε2| ≥ 0.15 (flag `deformed_assignment`, plus
  `parity_not_good_quantum_number` when ε3 > 0) and the spherical assignment otherwise
  (`spherical_assignment`). That is the paper's own rule for comparing with experiment. FRDM odd-odd
  nuclei have no row: the file gives only the two Ω, not J.
- **FRDM decay properties**: `partial_half_life[B-]` is Gamow–Teller QRPA plus phenomenological
  first-forbidden decay. `partial_half_life[B+/EC]` is Gamow–Teller only. `partial_half_life[A]` is the
  α half-life, omitted when Q_α ≤ 0 or the file's 10³⁰ s sentinel applies. The 16 β⁻ values equal to
  999999995904 s (10¹² in single precision) are sentinels and are dropped. These are *partial* half-lives,
  not the total half-life NUBASE gives. `beta_delayed_neutron_probability[PJn]` is the percentage of β⁻
  decays followed by emission of exactly J neutrons (BeoH 3.5.0 Hauser–Feshbach). P0n = 100% − ΣPJn is
  omitted, and J ≥ 4 rows appear only when non-zero. Flag `q_from_ame2012` or `q_from_frdm2012` says
  which masses fed the Q values. The pairing gaps are Lipkin–Nogami Δ + λ₂ (keV).
- File-name drift: the 2019 paper's Appendix B names the files `tlifminusff-beta-2018.dat` etc.;
  Elsevier serves them as `tlif-ff-def-2012.dat`, `tlifec2012.dat`, `qalp+talp.dat`,
  `pn_frdm2012_sdn-gtff_beoh350.dat`, `pairingdeltas.dat`, `spindpz-2012-decimal.dat`. The
  formats match the appendix. The β⁻ file is keyed (Z, N); the EC file is keyed (Z, A). That was checked
  against the printed Table 1 (¹⁹O: 5.4722 s; ¹⁷F: 2300 s, printed "> 100").

## 3. What each model was fitted to (when is a "prediction" really a fit?)

Flag **`exp_in_fit_base`** on a `mass_excess` / `binding_energy_per_nucleon` row means the nuclide's
measured mass was in the experimental set the model was adjusted to. For FRDM, HFB-24 and WS4 the flag
comes from the table's own experimental column. For BSkG3 it comes from AME2020 itself (see the table). A row
**without** the flag in those four models is a true extrapolation relative to the fit.

| model | fitted to | per-row flag | count flagged |
|---|---|---|---|
| FRDM(2012), FRLDM(2012) | 2149 AME2003 masses, Z,N ≥ 8 (FRLDM also 31 fission barriers) | from the supplement's M_exp (AME2003) column | 2149 |
| FRDM2012-QRPA-HF (2019) | uses FRDM(2012) masses/shapes; β-strength parameters set on NUBASE2012 half-lives | none | — |
| HFB-24 (BSk24) | 2353 AME2012 masses, N,Z ≥ 8 (rms 0.549 MeV); J = 30 MeV, M*/M = 0.8 imposed | from M_exp − M_cal ≠ 999.99 | 2353 |
| BSkG3 | 2457 AME2020 masses (Z ≥ 8), 884 charge radii, 45 actinide barriers, NM constraints | AME2020 non-# masses in the table (all have Z,N ≥ 8). The table's own M_exp column lists 3456 values; the extra 999 are AME2020 `#` systematics, which were not fitted. | 2457 |
| WS4 | 2353 AME2012 masses (rms 0.298 MeV) | from E_exp ≠ 0 | 2353 |
| WS4+RBF, DZ28+RBF | the RBF / Garvey–Kelson local correction is trained on measured masses (AME2012 era), so near data these are near-interpolations. Treat as "fitted" wherever a measured neighbour exists | none | — |
| DZ28 | Duflo–Zuker 1995: 28 parameters fitted to the 1990s mass tables (AME1993/95 era); the hosting table (2026-6-22) does not say which data were used for these parameters | none | — |
| WS* radius formula | 4 parameters fitted to measured charge radii (Angeli 2004 era) | none | — |
| SkM*, SkP, SLy4 | old fits to a handful of doubly-magic nuclei + nuclear matter (1982–1998) | none | — |
| SV-min | Klüpfel et al. 2009 χ² fit to selected spherical nuclei (energies, radii, form factors) | none | — |
| UNEDF0/1/2 | small sets of even-even AME2003 masses (electron-corrected), charge radii and odd-even staggerings; UNEDF1 adds fission-isomer energies, UNEDF2 adds single-particle splittings | none | — |
| NL3*, DD-ME2, DD-MEδ, DD-PC1 | small sets of spherical (NL3*, DD-ME2) or 64 deformed (DD-PC1) nuclei; DD-MEδ partly ab initio | none | — |
| D1M, BCPM (BMEX) | D1M: 2149 AME2003 masses *with* a 5D-collective correlation energy; BCPM: microscopic nuclear-matter EOS plus 3 parameters fitted to 579 even-even AME2003 masses (arXiv abstract of Baldo et al.) | none | — |

## 4. Sanity check vs AME2020 (scripts/check.py → `rms.csv`)

Reference: every AME2020 non-extrapolated mass with Z,N ≥ 8 (2457 nuclides) from
`atlas/ground-states.csv`. rms of Δ_AME − Δ_model, MeV. "new" = measured in AME2020 but not flagged
`exp_in_fit_base`, i.e. the honest out-of-fit test.

| model | n | rms all | rms even-even | n new | rms new | published (data set) | parse check against the table's own residual column |
|---|---|---|---|---|---|---|---|
| WS4+RBF | 2457 | 0.189 | 0.192 | | | about 0.17 (AME2012) | |
| DZ28+RBF | 2457 | 0.212 | 0.228 | | | | |
| WS4 | 2457 | 0.295 | 0.290 | 121 | 0.366 | 0.298 (AME2012) | 0.298 on 2353 ✓ |
| DZ28 | 2457 | 0.428 | 0.445 | | | not checked (no authors' residual column) | |
| HFB-24 | 2457 | 0.563 | 0.520 | 121 | 0.859 | 0.549 (AME2012, 2353) | 0.546 on 2353 ✓ |
| FRDM(2012) | 2457 | 0.606 | 0.633 | 322 | 0.794 | σ_th 0.5595 (model error, not rms; AME2003) | rms 0.581 on 2149 ✓ |
| BSkG3 | 2457 | 0.631 | 0.637 | 0 | — | 0.627 (AME2020, 2457) | ✓ |
| FRLDM(2012) | 2457 | 0.712 | 0.745 | 322 | 0.934 | σ_th 0.6618 | rms 0.676 on 2149 ✓ |
| UNEDF0 | 2428 | 1.362 | 1.471 | | | 1.428 (555 e-e, AME2003, with e⁻ correction) | ✓ |
| BCPM-HFB-meanfield | 2457 | 1.912 | 2.228 | | | 1.58 for 579 e-e (AME2003) for the published BCPM fit | ✗ see below |
| UNEDF1 | 2438 | 2.074 | 1.995 | | | 1.912 (555 e-e) | ✓ |
| UNEDF2 | 2456 | 2.095 | 1.994 | | | 1.950 (555 e-e) | ✓ |
| DD-MEδ | 639 | 2.182 | 2.182 | | | 2.29 (AME2012 e-e, no e⁻ term); ours without e⁻ term 2.31 | ✓ |
| DD-PC1 | 638 | 2.191 | 2.191 | | | 2.01; ours without e⁻ term 2.02 | ✓ |
| DD-ME2 | 638 | 2.330 | 2.330 | | | 2.39; ours without e⁻ term 2.38 | ✓ |
| SV-min | 2427 | 2.964 | 3.051 | | | | |
| NL3* | 638 | 3.108 | 3.108 | | | 2.96; ours without e⁻ term 2.90 | ✓ |
| SkP | 2430 | 3.214 | 3.378 | | | | |
| SLy4 | 2428 | 4.782 | 4.949 | | | | |
| D1M-HFB-meanfield | 2457 | 5.058 | 4.972 | | | 0.798 for the D1M *mass model*: not this table | ✗ see below |
| SkM* | 2399 | 6.690 | 7.087 | | | | |

Spot residuals (keV, AME − model) for ¹⁶O, ⁴⁸Ca, ¹³²Sn, ²⁰⁸Pb, ²³⁸U are printed by `check.py`.

Charge radii vs Angeli–Marinova 2013 (884 radii with Z,N ≥ 8, `atlas/charge-radii/charge_radii.csv`):
WS* 0.0217 fm, BSkG3 0.0243 (published 0.0237 on 884), HFB-24 0.0255. Even-even DFT sets on 345
radii: UNEDF0 0.0242, SV-min 0.0245, SkM* 0.0250, SLy4 0.0267, DD-ME2 0.0271, UNEDF1 0.0283,
DD-PC1 0.0291, NL3* 0.0299, SkP 0.0324, DD-MEδ 0.0349.

FRDM β⁻ half-lives vs NUBASE2020 total half-lives (Z ≥ 20, T_exp < 1 s, 343 nuclides): mean
log₁₀(T_calc/T_exp) = 0.14, rms 1.31. The rms is inflated by α emitters, where the partial β⁻
half-life is compared with a total α half-life (e.g. ²¹²At). The bulk is within a factor of ~10.

**D1M and BCPM caveat.** In the BMEX `D1M.csv`, well-deformed nuclei are under-bound by about
6 MeV (¹⁶⁴Dy −6.2, ²³⁸U −5.9 MeV, model B minus AME B), while doubly magic ones are fine (²⁰⁸Pb +0.5).
`BCPM.csv` shows the same pattern at about 3 MeV. That is the signature of a *mean-field* HFB energy
without the rotational / collective correlation energy. The published D1M mass model includes that
energy (Goriely et al. PRL 102 (2009) 242501, rms 0.80 MeV), and the BCPM fit (rms 1.58 MeV) probably
does too. We keep both tables, renamed `*-HFB-meanfield`, because a mean-field number is a legitimate
apple. **They are not the published D1M/BCPM mass tables.** The published tables (AMEDEE/RIPL-3
"hfb-gogny") were not reachable: the IAEA RIPL-3 masses directory answers 403.

**BMEX odd-A and odd-odd entries.** The Erler et al. 2012 MassExplorer tables were even-even. The
BMEX csvs also carry odd nuclei for the Skyrme sets and for UNEDF2/D1M/BCPM, and we could not tie
them to a paper. Their rows carry `odd_entry_provenance_unverified`. Their rms residual is in line
with the even-even rows.

## 5. Not obtained / not done

- **BSkG1, BSkG2** tables: not on BRUSLIB (`/bruslib/nucdata/` lists only `bskg03-dat` and HFB-1…32).
  Not pursued further. HFB-25…32 *are* there (`hfbNN-dat`, same format as HFB-24). Adding HFB-31 is
  a one-line change in `fetch.py`/`build.py`.
- **Duflo–Zuker 10-parameter (DZ10)**: no authors' table reachable (AMDC/IAEA `dz` pages answer 403;
  amdc.in2p3.fr is down). We did not implement it from memory because nothing could check it against
  the authors' values. DZ28 (published table via Wang & Liu) is included instead.
- **KTUY05**: no reachable table (JAEA pages 404/403).
- **Light-nuclei ab initio (GFMC/NCSM/EFT)**: we found no reachable review table to transcribe exactly.
  Nothing was added.
- **Liquid drop**: not duplicated. The Geant4 v11.2.0 analytic control is already in
  [`atlas/binding/`](../../../atlas/binding/decision.md).
- **BSkG3 β4**: 119 rows with |β4| > 1 (near the drip lines, e.g. ²⁷O 15.10) are table artefacts and
  were dropped. β2 and the other columns of those nuclei are kept.
- **FRDM 2019 Table 1 extras** (S1n, S2n, Qβ, S1p, S2p printed in the paper) are not in the
  supplementary files; they can be recomputed from `frdm2012.csv` mass excesses if wanted.
- **Property keys not yet in the schema §4** (new here; the coordinator may want to adopt them):
  `deformation_beta{2,3,4,6}`, `deformation_epsilon{2,3,4,6}`, `deformation_gamma`,
  `deformation_beta30`, `deformation_beta32`, `shell_correction`, `shell_plus_pairing_correction`,
  `microscopic_energy`, `deformation_energy`, `nuclear_binding_energy`, `charge_radius_r4`,
  `rms_point_proton_radius`, `rms_point_neutron_radius`, `neutron_skin`, `partial_half_life[<mode>]`,
  `beta_delayed_neutron_probability[PJn]`, `beta_delayed_neutron_mean_energy`,
  `beta_delayed_neutron_multiplicity`, `pairing_gap_p[LN]`, `pairing_gap_n[LN]`. New flags:
  `exp_in_fit_base`, `q_from_ame2012`, `q_from_frdm2012`, `deformed_assignment`,
  `spherical_assignment`, `parity_not_good_quantum_number`, `odd_entry_provenance_unverified`.
- `data/models` is not in `build/build.py:LONG_DIRS` yet, so the site merge does not pick these up
  until the coordinator adds it.
