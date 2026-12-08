# Post-AME2020 blind test set

Status: 2026-12-07. This is a set of nuclear measurements published **after** the AME2020/NUBASE2020
evaluations (data cut-off around the end of 2020; tables published in March 2021). Any model tuned to
AME2020 or an earlier mass table can be scored on it without having seen it. Every row is a 🍌 measured
value (`label = measured`, flag `post_ame2020`). Every number was re-found by script in the source text
and is stored with the quote it came from.

## 1. Files

| file | what |
|---|---|
| `post2020_masses.csv` | 354 atomic mass-excess values (keV) for 308 ground states from 77 papers, plus the 37Sc resonance from one FRIB discovery abstract. Each row has the AME2020 value, its uncertainty, whether AME2020 had only an estimate (`ame2020_estimated=1`, the `#` values), new − AME, z, arXiv/DOI/journal, facility, technique, publication date, flags, the line in `raw/txt/` and the quote. `scoring_pick=1` marks the one value per nuclide used for scores. |
| `post2020_other.csv` | 73 rows: 44 charge radii (fm, 43 nuclides; 37 have no value in the Angeli–Marinova 2013 table we use); 21 half-lives (s): 112Rh plus 20 new discoveries; 8 separation energies of unbound resonances (`s_n`, `s_p`, `s_3n`, `s_3p`, `s_4n`, `s_4p`, keV). Includes the prior value (radii table or NUBASE2020, `(estimate #)` marked) where one exists. |
| `properties_long.csv` | All 427 rows in the schema §3 long format: `label=measured`, `source_id=post2020:arXiv:<id>` or `post2020:frib-discovery:<Z>-<A>`, flags `post_ame2020;facility=…`, plus `ame2020_estimated`, `blind_scoring_pick` and the curation flags below. Extra columns `ref,ref_url,ref_year`. |
| `sources.csv` | One row per source, 118 in all (schema §6): 89 arXiv papers and 29 FRIB Discovery-of-Nuclides abstracts. `sha256` is the hash of the PDF as served. |
| `scores_masses.csv` | rms, mean, median\|Δ\| and max\|Δ\| of (model − new measurement) per source and subset (§4). For AME2020 itself it also gives rms z and the fraction within 1σ. `n_in_fit_base` counts picks that the model table flags `exp_in_fit_base`. |
| `residuals_masses.csv` | The individual residuals behind those scores (model, AME2020). |
| `scores_radii.csv` | The same for charge radii (models that publish radii, plus the theory's radius machines). |
| `scores_dripline.csv` | Existence test on the 142 post-2020 discoveries in `../../samples/post-2020-discoveries.csv` (§4, drip line), per source, with the miss lists. `scores_dripline_skipped.csv` lists rows left out and why. |
| `scores_halflives.csv` | New half-lives vs NUBASE2020 (mostly `#` estimates): log10(prior/new). |
| `curated.txt`, `curated_other.txt` | Our hand picks: paper, nuclide, line, value as printed, uncertainty override, flags, note. **This is where the judgement lives.** |
| `scripts/` | `fetch.py` (cached downloads with a manifest), `papers.py` (parses the arXiv feeds), `candidates.py` / `autopick.py` / `show.py` / `lines.py` (review aids only), `build.py` (curated → CSVs, re-finds each value in the text), `score.py`. |
| `raw/` | `manifest.csv` (URL, UTC time, bytes and sha256 of every download: arXiv API feeds, INSPIRE queries, PDFs). `txt/` holds the `pdftotext -layout` output (`txt/frib/`: the 142 FRIB discovery abstracts) (poppler 26.11.0) and `txt-manifest.csv` its hashes. `papers.csv` is the parsed feed. `candidates.csv` and `autopick.csv` are the machine pre-screen. **`raw/pdf/` (164 MB) is in `.gitignore`.** The build only needs `txt/` and the manifest. |

Regenerate from `data/post2020/`: `python3 -I scripts/build.py && python3 -I scripts/score.py`.
To re-fetch, run `python3 -I scripts/fetch.py search` and then `python3 -I scripts/fetch.py pdf <ids>`. Files already on disk are not fetched again.

These rows are **not** wired into `build/build.py` (`LONG_DIRS`). They would add a second `mass_excess`
row to cards that already have the AME2020 one, so the coordinator should decide how "best observed" treats them.

## 2. How it was built

1. **Search.** Web search was down. We searched the arXiv API (submitted 2021-01-01 to 2026-12-31; 37 queries on
   facility names and mass/radius phrases) and INSPIRE (which added no new arXiv ids). That gave 624 records. By title and abstract
   we kept 86 mass-measurement papers and 15 more radius papers (100 PDFs) and downloaded their PDFs (polite rate, generic
   User-Agent).
2. **Pre-screen.** `candidates.py` finds numbers of the form `−79 736.1(18)` near an element symbol and within
   1.5 MeV of an AME2020 mass. This only points at table rows. Card assignment from split table rows is
   unreliable, so nothing goes from it into the data unreviewed.
3. **Curation.** For each paper we read its results table or abstract and wrote one line per value into `curated.txt`.
   We took the paper's *this-work* ground-state value, skipped isomers, skipped literature columns, and used a weighted mean when
   the paper prints one. `build.py` then re-finds that exact string within ±6 lines of the stated line. The
   uncertainty comes from the printed parentheses, using last-digit notation, or absolute when the parenthesis has a decimal point. The quote is stored.
4. **Conversions.** None from frequency ratios. Every mass excess is the value the authors state. The only
   arithmetic:
   - quadrature sums where only separate stat and syst parts are printed (99,100,101In TITAN 2306.02033; 93Pd 2611.34355; some radii, flagged `unc_combined=…`);
   - 16Be given in MeV (×1000);
   - 61Zn, whose minus sign falls at a line break (`negative_sign_split_across_lines`).
5. **Discoveries (follow-up, 2026-12-07).** We fetched the FRIB Discovery-of-Nuclides abstract for each of the 142 sampler rows
   (`raw/pdf/frib/`, `raw/txt/frib/`) and transcribed every half-life, mass excess or resonance decay energy they quote. Units are
   converted to s or keV (flag `raw_unit=`). Decay energies become separation energies with the sign flipped (flag `negated_decay_energy`).
6. **Sanity pass.** We listed every value more than 4σ or 250 keV from AME2020 and re-read its source. That found
   111Pd (the paper says its value is a ground-state/isomer mixture, so it is excluded) and the 149La reassignment (below).

## 3. Flags (in `flags` columns)

| flag | meaning |
|---|---|
| `likely_in_ame2020` | heuristic: the value equals AME2020 within ¼σ and AME's uncertainty is not much larger, so AME2020 probably already used it (e.g. 100In ToF-ICR, 63–65Fe, 54Ti, 54V, 82Zn). Excluded from the "blind" subsets. |
| `gs_reassigned` | the paper says NUBASE2020's ground state is wrong. Examples: 75Zn (AME's ground state is the isomer); 76Cu (the long-sought isomer is the ground state); 124In; 122Ag ((3+) deemed non-existent); 149La (a new ground state 221 keV lower). The value is the paper's new ground state. These rows stay in `all`/`blind` and are removed from the `*_clean` subsets. |
| `superseded;isomer_misassigned` | 149La from JYFLTRAP 2408.06221 (−59 988.3 keV): the 2025 RIKEN and 2026 CPT papers find the ground state at −60 210 keV. Never a scoring pick. |
| `gs_isomer_mixture` | 111Pd from 2402.03873; never a scoring pick |
| `derived_via_alpha_decay`, `derived_via_q2p` | 105Te and 109Xe (from the 101Sn mass plus α-decay Q values); 54Zn (from the new 52Ni mass and the 2005 GANIL Q_2p). These are measured but indirect. |
| `isomer_admixture_corrected` | TITAN Tm-region peaks corrected for an unresolved isomer by the authors (157Lu, 155Tm, 153Tm) |
| `unbound_resonance`, `raw_unit=MeV` | 16Be: a 2n-unbound resonance, invariant mass, SAMURAI |
| `new_charge_radius` | no radius for this nuclide in the radii table the cards use (Angeli & Marinova 2013) |

**Scoring pick:** among each nuclide's rows (some nuclides were measured by 2–3 groups), the one with the smallest
uncertainty, never a superseded or mixture row.

## 4. Scores

Model sign convention is **model − measurement** (positive = model underbinds). The column "rms vs AME2020" is
the in-sample rms from `../models/rms.csv`, for comparison. Subsets:
- `blind_clean`: picks that are not `likely_in_ame2020`, minus the gs-reassigned and indirect ones; n = 273.
- `was_est`: AME2020 had only a `#` estimate. This is the strictest blind set; n = 60, including the unbound 37Sc resonance (`was_est_clean` drops it and 54Zn: n = 58).
- `was_meas_clean`: AME2020 had a measured value and the new value is not already in it; n = 215.

All numbers are in keV.

| source | rms vs AME2020 (models/rms.csv) | blind_clean n / rms / mean | was_est n / rms / mean | was_meas_clean n / rms | in fit base (blind_clean) |
|---|---|---|---|---|---|
| **AME2020** (its own values) | — | 273 / 159 / −19 | 60 / 319 / −110 | 215 / 82 | — |
| WS4+RBF | 189 | 273 / 247 / 2 | 60 / 331 / 67 | 215 / 220 | (RBF trained on measured masses) |
| DZ28+RBF | 212 | 273 / 288 / −36 | 60 / 387 / −56 | 215 / 258 | (RBF trained) |
| WS4 | 295 | 273 / 367 / −4 | 60 / 477 / 134 | 215 / 334 | 197 |
| DZ28 | 428 | 273 / 551 / −121 | 60 / 686 / −242 | 215 / 506 | 0 |
| FRDM2012 | 606 | 273 / 636 / −200 | 60 / 632 / −313 | 215 / 635 | 163 |
| HFB-24 | 563 | 273 / 672 / −26 | 60 / 866 / −59 | 215 / 610 | 197 |
| BSkG3 | 631 | 273 / 655 / −289 | 60 / 717 / −311 | 215 / 640 | 215 |
| FRLDM2012 | 712 | 273 / 758 / −314 | 60 / 809 / −551 | 215 / 750 | 163 |
| UNEDF0 | 1362 | 271 / 1785 / −703 | 58 / 2332 / −752 | 215 / 1664 | 0 |
| BCPM (HFB mean field) | 1912 | 273 / 1544 / 559 | 60 / 1618 / 396 | 215 / 1521 | 0 |
| UNEDF1 | 2074 | 271 / 2154 / 449 | 57 / 2233 / 919 | 215 / 2128 | 0 |
| UNEDF2 | 2095 | 273 / 2128 / 364 | 60 / 2185 / 746 | 215 / 2108 | 0 |
| SV-min | 2964 | 271 / 1987 / 1162 | 58 / 2281 / 1207 | 214 / 1908 | 0 |
| SkP | 3214 | 271 / 2448 / −312 | 59 / 3022 / −154 | 214 / 2303 | 0 |
| NL3* (even-even only) | 3108 | 62 / 2316 / 784 | 20 / 2027 / 1213 | 42 / 2442 | 0 |
| DD-ME2 (e-e) | 2330 | 61 / 2564 / 1953 | 19 / 2825 / 2476 | 42 / 2437 | 0 |
| DD-MEδ (e-e) | 2182 | 61 / 2049 / 1287 | 19 / 2082 / 1595 | 42 / 2034 | 0 |
| DD-PC1 (e-e) | 2191 | 61 / 2372 / −1445 | 19 / 2421 / −1617 | 42 / 2350 | 0 |
| SLy4 | 4782 | 270 / 3559 / 1308 | 57 / 4737 / 2424 | 214 / 3183 | 0 |
| D1M (HFB mean field) | 5058 | 273 / 4316 / 3975 | 60 / 4340 / 3960 | 215 / 4293 | 0 |
| SkM* | 6690 | 273 / 4484 / −1101 | 59 / 5037 / −2149 | 215 / 4331 | 0 |
| 🍏 derived:block-bond-binding | — | 273 / 25 243 / 6469 | 60 / 21 435 / −6183 | 215 / 26 099 | 0 |
| 🍍 derived:block-bond-fit-binding (fitted) | — | 273 / 23 116 / 13 013 | 60 / 20 226 / 5450 | 215 / 23 760 | 0 |
| 🍏 derived:alpha-bond-binding (N=Z only) | — | 6 / 26 606 / −26 409 | 4 / 26 884 / −26 677 | 2 / 26 043 | 0 |

The theory machines' B/A (keV, AME convention) is turned into an atomic mass excess with
Δ = Z·Δ(¹H) + N·Δ(n) − A·(B/A). The DFT tables use their own electron-binding convention (see [`../models/README.md`](../models/README.md) §2).

**How good were the evaluators' guesses?** On the 60 nuclides that AME2020 could only estimate (`#`), the AME2020
extrapolations miss the new measurements by **319 keV rms**. The median miss is 122 keV. The mean is −110 keV: the
nuclei came out more bound than guessed. Without the indirect 54Zn and the unbound 37Sc (n = 58) it is 307 keV rms, mean −96. **The `#` uncertainties are honest.** rms z = 1.01,
and 77% of the guesses are within 1σ (0.68 expected). No published global model does better on this set.
WS4+RBF is level (331 keV). It is the only model in that range, and it is itself an AME-trained correction. The
best physics-only models are WS4 (469), FRDM2012 (634) and BSkG3 (722). HFB-24 does worse out of sample (857) than in sample
(563). The mass-tuned models get worse by 4–62% from in-sample to blind rms (FRDM2012 +5%/+4%, BSkG3 +4%/+14%, WS4 +24%/+62%, HFB-24 +19%/+54% for blind_clean/was_est). The untuned DFT functionals look *better* here than in `rms.csv`. That comes from this sample's mix of nuclides, not from skill.

On masses AME2020 *had measured*, the new values differ by 82 keV rms. That is mostly a few large outliers (below). The
rms z is 3.2, so AME2020's quoted uncertainties are too small for this tail, often because of state misassignment.

**Radii** (fm; one value per nuclide; `new` = no Angeli–Marinova 2013 value):

| source | all n / rms / mean | new n / rms / mean |
|---|---|---|
| Angeli–Marinova 2013 (where it exists) | 6 / 0.0218 / +0.0165 | — |
| WS*-rch | 42 / 0.0217 / +0.0120 | 37 / 0.0228 / +0.0123 |
| HFB-24 | 42 / 0.0381 / +0.0209 | 37 / 0.0392 / +0.0199 |
| BSkG3 | 42 / 0.0392 / +0.0213 | 37 / 0.0413 / +0.0222 |
| DD-ME2 (e-e) | 18 / 0.0210 / −0.0020 | 15 / 0.0106 / −0.0064 |
| DD-PC1 (e-e) | 18 / 0.0290 / +0.0048 | 15 / 0.0161 / −0.0002 |
| UNEDF1 (e-e) | 18 / 0.0378 / +0.0133 | 15 / 0.0244 / +0.0062 |
| SV-min (e-e) | 18 / 0.0474 / +0.0154 | 15 / 0.0313 / +0.0064 |
| SkP (e-e) | 18 / 0.0652 / +0.0297 | 15 / 0.0554 / +0.0198 |
| 🍏 derived:block-bond-radius | 43 / 0.753 / +0.744 | 37 / 0.768 / +0.760 |

The other DFT sets are in `scores_radii.csv`. Absolute laser-spectroscopy radii inherit the paper's reference
radius (stated in `note`). Their 6 overlaps with the 2013 table differ by 0.02 fm rms, which sets the floor for
the "all" column.

**Drip line / existence** (`scores_dripline.csv`). The sampler lists 142 discoveries: 131 bound (identified in flight or through a decay
chain) and 11 unbound resonances. Two "bound" rows, 182Bi and 183Bi, are skipped: their FRIB abstracts say they have *not* been observed,
only a lifetime limit below 0.3 µs (see `scores_dripline_skipped.csv`; the sampler should relabel them). Rules:
- **Bound observations should be bound.** On the neutron-rich side of Green's valley this means S_n > 0 and S_2n > 0.
  On the proton-rich side, *strict* means S_p, S_2p > 0. *Tolerant* means both > −2 MeV, because Coulomb-barrier-held ground-state
  proton emitters are seen (149Lu: Q_p = 1.92 MeV; 116La, 188At). Tolerant is the fair score, and the only misses below
  are tolerant misses.
- **Unbound resonances should be unbound.** The model is right if any computable S_xn (neutron-rich) or S_xp (proton-rich), x = 1–4, is
  negative. A model that predicts the resonance bound is a **miss**. The measured separation energies of 8 resonances
  (30F s_n, 27O s_3n, 28O s_4n, 18Mg s_4p, 20Al s_3p, 21Al/34K/38Sc s_p) are also scored as rms(model − measured).

All separation energies come from the source's own mass table, in keV. "n/a" means the needed neighbours are missing from the table.

| source | bound: n / ok tolerant / ok strict | unbound: n / predicted unbound | resonance S: n / rms / mean | misses |
|---|---|---|---|---|
| AME2020 (incl. `#`) | 43 / 43 / 32 | 8 / 8 | 6 / 736 / −644 | — (89 n/a: AME2020 does not extend that far) |
| UNEDF2 | 126 / 126 / 109 | 11 / 11 | 8 / 730 / −499 | none |
| BSkG3 | 129 / 128 / 106 | 7 / 7 | 6 / 740 / −382 | 45Si bound miss |
| FRDM2012 | 129 / 128 / 106 | 7 / 7 | 6 / 928 / 173 | 45Si |
| FRLDM2012 | 129 / 128 / 105 | 7 / 7 | 6 / 1229 / 548 | 45Si |
| WS4 | 129 / 128 / 101 | 7 / 7 | 6 / 1304 / −1144 | 45Si |
| WS4+RBF | 129 / 128 / 103 | 7 / 7 | 6 / 884 / −813 | 45Si |
| DZ28 | 129 / 128 / 102 | 7 / 7 | 6 / 941 / −640 | 45Si |
| DZ28+RBF | 129 / 128 / 103 | 7 / 7 | 6 / 1060 / −698 | 45Si |
| HFB-24 | 126 / 123 / 98 | 7 / 6 | 6 / 1795 / −1134 | 45Si, 154Ta, 160Os; 28O predicted bound |
| BCPM | 129 / 129 / 107 | 11 / 10 | 8 / 2305 / 1116 | 34K predicted bound |
| D1M | 129 / 126 / 103 | 11 / 10 | 8 / 1681 / −916 | 45Si, 136Tb, 137Tb; 34K predicted bound |
| UNEDF0 | 110 / 110 / 105 | 3 / 2 | 2 / 2166 / 1147 | 28O predicted bound |
| UNEDF1 | 111 / 111 / 107 | 2 / 2 | 1 / 561 / −561 | none |
| SV-min | 109 / 109 / 104 | 3 / 2 | 2 / 2179 / 1314 | 28O predicted bound (by 46 keV) |
| SkM* | 107 / 107 / 103 | 3 / 2 | 2 / 2076 / 1626 | 28O predicted bound |
| SkP | 104 / 104 / 98 | 2 / 2 | 1 / 514 / −514 | none |
| SLy4 | 108 / 108 / 104 | 2 / 2 | 1 / 952 / −952 | none |
| NL3*, DD-ME2, DD-MEδ, DD-PC1 (even-even tables) | 0 / – / – | 1 / 0 | 1 / 4–8 MeV | 28O predicted bound by 1.1–2.7 MeV |
| 🍏 derived:block-bond-binding | 129 / 103 / 103 | 8 / 3 | 6 / 9080 / 6175 | 26 bound misses (every proton-rich heavy discovery, S ≈ −10 to −17 MeV); 27O, 28O, 13F, 30F, 37Sc predicted bound |
| 🍍 derived:block-bond-fit-binding (fitted) | 129 / 67 / 65 | 8 / 1 | 6 / 13 683 / 11 140 | 62 bound misses, 7 unbound misses |

What this shows:
1. **45Si** (BigRIPS 2024, Z = 14, N = 31) is the one blind existence miss shared by the mass-tuned models. FRDM2012, HFB-24, BSkG3, WS4, DZ28
   and their RBF versions, and D1M, all make it one-neutron unbound: S_n = −0.19 to −1.28 MeV, with S_2n > 0 in every case. The models
   that get it right are UNEDF0/1/2, SV-min, SkM* and BCPM (S_n = +0.11 to +0.79 MeV). SLy4 and SkP have no 45Si entry.
2. **28O** is unbound by only 0.46 MeV above 24O + 4n. Every covariant table, and UNEDF0, SV-min, SkM* and HFB-24, predicts it bound.
   This is the oxygen-drip-line problem again.
3. The other bound misses are few: 154Ta, 160Os and 136,137Tb are proton-rich, where the 2 MeV tolerance is the judgement call.
   Strict counts (S > 0) are lower for every model, by 4–28. Most of that is real proton emitters and α emitters with slightly negative S_p.
4. Binyamin's block-bond machine fails this test badly on both sides. It makes the proton-rich heavy discoveries unbound by 10–17 MeV
   and the light neutron-rich resonances bound. The fitted variant is worse.

**Half-lives vs NUBASE2020 estimates** (`scores_halflives.csv`): for the 8 new nuclides that NUBASE2020 had only estimated, log10(estimate/measured) runs
from −0.70 (116La) to +2.03 (276Ds). For the superheavies (268Sg, 272Hs, 275Ds, 276Ds) the estimates were 10–100× too long.

## 5. Notable surprises

- **45Si exists** (bound, BigRIPS 2024), yet FRDM2012, HFB-24, BSkG3, WS4(+RBF) and DZ28(+RBF) all call it neutron-unbound (§4).

- **22Si** (CSRe 2025): −1813 keV vs the AME2020 estimate (−3.6σ), the largest `#` miss. 22Si is bound, which fixes the Si proton drip line.
  LEBIT/CSRe measured 23Si at 23 363 keV, 587 keV below the estimate.
- **54Zn** (indirect, LEBIT 52Ni + GANIL Q_2p): 761 keV more bound than AME2020's extrapolation, which had *replaced*
  the measured Q_2p.
- **Pt/Au at N = 126** (ESR 2026): 204Pt −403 keV and 205Au −464 keV vs `#`, i.e. a stronger N = 126 gap below 208Pb.
- **N = 40 region** (TITAN Fe, Mn, Cr; RIKEN Ti/V): 58Ti is −524 keV vs a *measured* AME2020 value (−2.9σ), 69Fe −305 keV vs `#`, 70Fe
  −163 keV. **67Fe** is −306 keV (32σ) from its AME2020 value. Either AME's 67Fe is an isomer/mixture or the TITAN
  assignment is. That needs checking before 67Fe is trusted.
- **Ground-state reassignments** move "measured" AME2020 masses by many σ: 75Zn (−122 keV, 43σ), 76Cu (−30 keV, 14σ),
  149La (a JYFLTRAP 2024 value superseded by RIKEN/CPT, 221 keV), 122Ag, 124In.
- **119Pd** is 202 keV more bound than AME2020 (22σ). **110Rh** is 123 keV less bound (7σ; CPT and JYFLTRAP agree).
- **80Zr** is 368 keV more bound than the `#` estimate (LEBIT 2021).
- **101Sn** (LEBIT 2025) is 416 keV *less* bound than AME2020. Through α chains this moves 105Te and 109Xe by the same amount.
- **Tensions between post-2020 measurements**: 169Ho (JYFLTRAP −58 820.7(4.7) vs CPT −58 789.1(4.0) keV, 5σ) and 96Cd
  (RIKEN −55 540(17) vs ISOLTRAP −55 682(30), 4σ). Both rows are kept; the scoring pick is the more precise one.

## 6. Limits

- **Coverage is arXiv-only.** Papers without an arXiv preprint are missing, and so are papers whose abstracts don't use our query words.
  Known gaps: SHIPTRAP/superheavy, FRS Ion Catcher, most CSRe papers, many of the 2021–22 TITAN/LEBIT papers, and the 2021–2026 storage-ring
  surveys. Scores are on this sample (307 nuclides from 77 papers), not on all post-2020 data.
- `likely_in_ame2020` is a heuristic. Some 2021 papers were private communications to AME2020 and are not flagged. Several
  AME2020 values were themselves updated by the same group's earlier data.
- **Half-lives and resonance energies come from FRIB abstracts.** The 20 new-isotope half-lives, the 8 resonance separation energies
  and 37Sc are transcribed from the FRIB Discovery-of-Nuclides abstracts. These quote the original papers verbatim; the citation is in `ref`.
  We did not fetch the original papers. Asymmetric uncertainties: the larger side is in `unc`, both are in `unc_plus`/`unc_minus`.
  For separation energies, which are minus a decay energy, the + and − sides are swapped. Many are 1–2 event values. Most discoveries
  have no transcribable number in their abstract. The 241U MRTOF mass is not in the abstract and has no arXiv version, so it is missing.
- **Several resonance ground states are presumed.** 21Al and 34K are flagged `presumed_ground_state`. 18Mg, 20Al, 27O and 28O are
  multi-particle decay energies relative to the stated threshold nucleus.
- **Sampler-file issues.** These are for the sampler to fix:
  - 182Bi and 183Bi are listed as bound observations, but their abstracts say they were not observed.
  - Row nuc-106-151 is labelled 258Sg, but its card id and abstract are 257Sg.
- Radii are absolute values as tabulated by each paper. When a better reference radius appears they shift together.
- The model in-fit flags (`exp_in_fit_base`) come from the model tables. The RBF variants carry none but were trained on
  measured masses (AME2012 for WS4+RBF), so their "blind" number is out of sample only for nuclides not in their training table.
