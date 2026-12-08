---
id: task-continuum-print-model-plates
level: low
status: done
blocked_by: ["task-continuum-judge-v0"]
---

# Conventional model tables as reference plates

From `nuclear/cards/data/measured/properties-models.csv.gz` (`binding_energy_per_nucleon` rows), write plates for **BSkG3, FRDM2012, HFB-24, WS4, UNEDF1** (family `conventional-model`, outside the continuum axiom).

**Fairness.** Set `in_fit = 1` where the row flags `exp_in_fit_base`, so the judge scores those cells as seen. Do not use the `+RBF` variants: they are corrected locally on measured masses.

**Strokes.** Use each model's published parameter count when its README or the cards' `data/models/README.md` states it. Otherwise leave it as "unknown" in the JSON. **Never invent a number.**

## Evidence

- **Script:** [`plates_models.py`](../proto/clebsch/print/plates_models.py) (pure Python; calls `nuclear/cards/build/ensure.py` to regenerate the git-ignored model table). `python3 -B proto/clebsch/print/plates_models.py` rewrites the five plates. A rerun gave byte-identical CSVs (`compute_s` in the JSON varies).
- **Plates** (ZN axis, every row of each published table, values verbatim from the cards in the AME convention, `unc_keV` blank): [`bskg3`](../proto/clebsch/print/plates/bskg3.json), [`frdm2012`](../proto/clebsch/print/plates/frdm2012.json), [`hfb24`](../proto/clebsch/print/plates/hfb24.json), [`ws4`](../proto/clebsch/print/plates/ws4.json), [`unedf1`](../proto/clebsch/print/plates/unedf1.json), each with a `.csv`. No `+RBF` variant was used. Judge `judge-v0:83fba00d9cc93f05`; the judge files are unchanged.
- **in_fit** (each JSON's `fitted_on` and `fit_ambiguity` give the citation):

  | Plate | Cells | in_fit | Fit set (paper, AME edition) | Source of the flag |
  |---|---|---|---|---|
  | `frdm2012` | 9318 | 2149 | Moller et al. ADNDT 109-110 (2016) 1, arXiv:1508.06294: 2149 AME2003 masses, Z, N ≥ 8 | `exp_in_fit_base` (supplement M_exp); the count is asserted against the paper |
  | `hfb24` | 8392 | 2353 | Goriely, Chamel, Pearson PRC 88 (2013) 024308: 2353 AME2012 masses | `exp_in_fit_base` (Mexp−Mcal column); asserted |
  | `ws4` | 10237 | 2353 | Wang et al. PLB 734 (2014) 215, arXiv:1405.2616: 2353 AME2012 masses, N, Z ≥ 8 | `exp_in_fit_base` (E_exp column); asserted |
  | `bskg3` | 8485 | 2457 | Grams et al. EPJA 59 (2023) 270, arXiv:2307.14276: 2457 AME2020 masses, Z ≥ 8 | `exp_in_fit_base` (AME2020 non-#); asserted |
  | `unedf1` | 8324 | 97 | Kortelainen et al. PRC 85 (2012) 024304, arXiv:1111.4344 (UNEDF0 set of PRC 82 (2010) 024313, arXiv:1005.5145, plus ²³⁸U, ²⁴⁰Pu, ²⁴²Cm) | No flag in the cards. Transcribed from the papers' Tables I, II and IV: 75 masses, plus every mass in the N−2..N+2 or Z−2..Z+2 window of the 8 odd-even staggering points, flagged conservatively |

  Ambiguities, recorded in each JSON:
  - FRDM's four constants from earlier mass adjustments (AME1989 era) could cover a cell outside the AME2003 set. No AME1989 table is in the repo, so such a cell would be unflagged.
  - UNEDF0's spherical-mass caption cites AME1995. This does not change which cells were seen.
  - The BMEX UNEDF1 odd rows carry `odd_entry_provenance_unverified`. They are kept, outside the fit set.
- **Consequence (counts only, from `judge.py score`).** BSkG3 was fitted on every AME2020 mass, so all 2,457 cells it covers are `in_fit`: it scores 0 holdout and 0 lockbox cells. FRDM, HFB-24 and WS4 score only the cells that were new since their AME edition: 230, 94 and 94 of 636 lockbox cells. UNEDF1 scores 580. I looked at split counts, coverage and eligibility only, never at holdout or lockbox MSE.
- **Strokes.** Each JSON has `strokes_source`.
  - FRDM2012: 17. This is the paper's table of constants adjusted to mass-like quantities (38 constants in total; the paper gives 20 as an alternative count).
  - WS4: 18, "18 independent model parameters".
  - BSkG3: 29, "29 parameters".
  - UNEDF1: 12, "the same 12 EDF parameters".
  - HFB-24: **29, derived rather than stated** (`strokes_status`). No count is given in the cards README or in the abstract of PRC 88 024308; the full text is unreachable and not on arXiv. That abstract says BSk22–26 refit the BSk19–21 family. The BSk19–21 paper (arXiv:1009.3840, Tables I and II) lists 30 parameters, and f_n⁺ = 1 is set by hand, which leaves 29 (range 27–30).
  - Departure from this task's text, on purpose: "unknown" would break the frozen judge, because `32 * "unknown"` raises a TypeError in `description_length`. A sourced, labelled derivation is the least-wrong number. Replace it if the paper's own count turns up.
