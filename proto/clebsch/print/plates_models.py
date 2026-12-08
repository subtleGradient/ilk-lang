"""Conventional model tables as reference plates: BSkG3, FRDM2012, HFB-24, WS4, UNEDF1.

    python3 -B proto/clebsch/print/plates_models.py      rewrites plates/{bskg3,frdm2012,hfb24,ws4,unedf1}.{csv,json}

Family `conventional-model`: other theories' plates, outside the continuum axiom. Nothing is fitted
here. Values are the published tables as converted by lane/nuclear's cards
(nuclear/cards/data/measured/properties-models.csv.gz, `binding_energy_per_nucleon` rows, AME
convention, keV; see nuclear/cards/data/models/README.md section 2). The +RBF variants are not used:
they are corrected locally on measured masses.

Fairness (judge-v0 [fairness]): in_fit = 1 on every cell whose measured mass was in the model's
published fit set, so the judge scores it as seen. Per model:

  FRDM2012, HFB-24, WS4, BSkG3   the cards' `exp_in_fit_base` flag, which comes from each table's
                                 own experimental column (BSkG3: AME2020 non-# masses). The flagged
                                 counts must equal the counts the papers state (checked below).
  UNEDF1                         no flag in the cards; the fit set is transcribed below from the
                                 UNEDF0 and UNEDF1 papers, widened conservatively (see UNEDF1_FIT).

Pure Python. Reads only the model table, never the measured reference.
"""
import csv
import gzip
import json
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / "nuclear/cards/build"))
import ensure  # noqa: E402  (regenerates the git-ignored cards tables on demand)

TABLE = ROOT / "nuclear/cards/data/measured/properties-models.csv.gz"
OUT = HERE / "plates"
JUDGE = "proto/clebsch/print/judge.py"

# UNEDF1 fit set: Kortelainen et al., PRC 85 (2012) 024304, arXiv:1111.4344, sec. II.C: the UNEDF0
# data set plus the ground-state masses of 238U, 240Pu, 242Cm (and four fission-isomer energies, which
# are not ground-state cells). UNEDF0 data set: Kortelainen et al., PRC 82 (2010) 024313,
# arXiv:1005.5145, Tables I (44 deformed even-even masses, AME2003), II (28 spherical masses; the
# caption cites AME1995 although the text and Table I use AME2003, so the edition is ambiguous; it
# does not change which cells were seen) and IV (8 averaged odd-even staggerings).
UNEDF1_DEFORMED = [
    (108, 156), (106, 154), (104, 152), (102, 154), (102, 152), (102, 150), (100, 156), (100, 154),
    (100, 152), (100, 150), (100, 148), (100, 146), (98, 156), (98, 154), (98, 152), (98, 150),
    (98, 148), (98, 146), (98, 144), (96, 150), (96, 148), (96, 144), (94, 144), (92, 144),
    (92, 142), (90, 142), (72, 104), (70, 108), (70, 100), (68, 104), (68, 102), (66, 102),
    (66, 100), (66, 98), (66, 96), (66, 94), (66, 92), (66, 90), (64, 98), (64, 96),
    (64, 94), (64, 92), (64, 90), (64, 88),
]
UNEDF1_SPHERICAL = [
    (82, 132), (82, 130), (82, 128), (82, 126), (82, 124), (82, 122), (82, 120), (82, 118),
    (82, 116), (50, 74), (50, 72), (50, 70), (50, 68), (50, 66), (50, 64), (50, 62),
    (50, 58), (28, 36), (28, 34), (28, 32), (28, 30), (28, 28), (20, 30), (20, 28),
    (20, 26), (20, 24), (20, 22), (20, 20),
]
UNEDF1_ADDED = [(92, 146), (94, 146), (96, 146)]
# Averaged three-point OES, Delta~(N) = [Delta3(N-1) + Delta3(N+1)]/2, uses the measured masses at
# N-2 .. N+2 (protons: Z-2 .. Z+2). All five masses of each window are flagged: the odd neighbours
# entered the fit through the staggering even though their masses were not fitted directly.
UNEDF1_OES_N = [(100, 152), (92, 144), (72, 104), (66, 98)]
UNEDF1_OES_P = [(96, 148), (92, 142), (68, 102), (66, 94)]


def unedf1_fit():
    cells = set(UNEDF1_DEFORMED) | set(UNEDF1_SPHERICAL) | set(UNEDF1_ADDED)
    assert len(UNEDF1_DEFORMED) == 44 and len(UNEDF1_SPHERICAL) == 28 and len(cells) == 75
    for Z, N in UNEDF1_OES_N:
        cells |= {(Z, N + d) for d in range(-2, 3)}
    for Z, N in UNEDF1_OES_P:
        cells |= {(Z + d, N) for d in range(-2, 3)}
    return cells


MODELS = {
    "frdm2012": {
        "source_id": "model:FRDM2012",
        "label": "FRDM(2012) finite-range droplet model (Moller et al. 2016)",
        "fit_flag_count": 2149,
        "strokes": 17,
        "strokes_breakdown": {
            "macroscopic_constants_current_least_squares": 9,
            "macroscopic_constants_prior_mass_adjustments": 3,
            "microscopic_constants_from_mass_like_quantities": 3,
            "microscopic_constant_previous_least_squares": 1,
            "microscopic_constant_current_least_squares": 1,
        },
        "strokes_source": ("Moller, Sierk, Ichikawa, Sagawa, At. Data Nucl. Data Tables 109-110 (2016) 1, "
                           "arXiv:1508.06294, Table 'Constants in the FRDM': 17 constants adjusted to "
                           "mass-like quantities, 21 from other considerations, 38 in total. The paper "
                           "notes an alternative count of 20 if three droplet-model primary constants "
                           "are counted as mass-adjusted; 10 were varied in the 2012 fit itself."),
        "fitted_on": ("2149 AME2003 masses with Z, N >= 8 (16O to 264Hs), Moller et al. 2016 "
                      "(arXiv:1508.06294) sec. 1; in_fit from the supplement's M_exp column "
                      "(cards flag exp_in_fit_base), 2149 flagged."),
        "fit_ambiguity": ("Four constants (a3, W, h, r_mic) come from earlier adjustments to mass-like "
                          "data (FRDM(1992), AME1989 era). AME1989 measured masses with Z, N >= 8 are "
                          "expected to be (nearly) all inside the AME2003 2149; any that are not are "
                          "unflagged here because no AME1989 table is in the repo."),
    },
    "hfb24": {
        "source_id": "model:HFB-24",
        "label": "HFB-24 (Skyrme force BSk24) Skyrme-HFB mass table (Goriely, Chamel, Pearson 2013)",
        "fit_flag_count": 2353,
        "strokes": 29,
        "strokes_breakdown": {
            "skyrme": 16, "pairing_renormalisation_f_n_minus_f_p_plus_f_p_minus": 3,
            "pairing_cutoff_eps_lambda": 1, "wigner": 4, "collective_correction": 5,
        },
        "strokes_status": "derived, not stated by the model's own paper",
        "strokes_source": ("No parameter count is stated in the cards README or in the abstract of "
                           "Goriely, Chamel, Pearson, PRC 88 (2013) 024308 (full text not reachable, not "
                           "on arXiv). That abstract says BSk22-26 extend the BSk19-21 family by refitting "
                           "to AME2012 and varying J. The BSk19-21 paper (Goriely, Chamel, Pearson, PRC 82 "
                           "(2010) 035804, arXiv:1009.3840, Tables I and II) lists 30 parameter rows: 16 "
                           "Skyrme, 5 pairing, 4 Wigner, 5 collective; f_n^+ = 1 is set by hand (sec. II), "
                           "leaving 29. Range 27-30 depending on whether t2 (zero in BSk19-21) and the "
                           "cutoff eps_Lambda (16 MeV in all three) count as fitted. For comparison, "
                           "BSkG3's own paper states 29 for a closely similar structure."),
        "fitted_on": ("2353 AME2012 masses with N, Z >= 8 (Goriely, Chamel, Pearson, PRC 88 (2013) "
                      "024308, abstract), with J = 30 MeV, M*/M = 0.8 and a neutron-matter EoS imposed; "
                      "in_fit from the BRUSLIB table's Mexp-Mcal column (cards flag exp_in_fit_base), "
                      "2353 flagged."),
        "fit_ambiguity": "none known at the cell level",
    },
    "ws4": {
        "source_id": "model:WS4",
        "label": "WS4 Weizsaecker-Skyrme mass formula (Wang, Liu, Wu, Meng 2014)",
        "fit_flag_count": 2353,
        "strokes": 18,
        "strokes_breakdown": {"independent_model_parameters": 18},
        "strokes_source": ("Wang, Liu, Wu, Meng, Phys. Lett. B 734 (2014) 215, arXiv:1405.2616: "
                           "'by varying the values of the 18 independent model parameters' (Table I)."),
        "fitted_on": ("2353 AME2012 masses with N, Z >= 8, minimal rms (Wang et al. 2014, "
                      "arXiv:1405.2616); in_fit from the table's E_exp column (cards flag "
                      "exp_in_fit_base), 2353 flagged. WS4 without the RBF correction."),
        "fit_ambiguity": "none known at the cell level",
    },
    "bskg3": {
        "source_id": "model:BSkG3",
        "label": "BSkG3 Skyrme-HFB on a 3D mesh (Grams et al. 2023)",
        "fit_flag_count": 2457,
        "strokes": 29,
        "strokes_breakdown": {"skyrme": 17, "pairing": 3, "collective_correction": 5, "wigner": 4},
        "strokes_source": ("Grams, Ryssens, Scamps, Goriely, Chamel, Eur. Phys. J. A 59 (2023) 270, "
                           "arXiv:2307.14276, sec. 'Optimization procedure': 'formulated in terms of 29 "
                           "parameters' (mu = 0.5 MeV fixed, not counted)."),
        "fitted_on": ("2457 AME2020 masses with Z >= 8 (all have N >= 8), plus five-point pairing gaps, "
                      "884 charge radii, 45 actinide fission barriers and nuclear-matter constraints "
                      "(Grams et al. 2023, arXiv:2307.14276); in_fit = AME2020 non-# masses in the "
                      "table (cards flag exp_in_fit_base), 2457 flagged. The table's own M_exp column "
                      "also lists 999 AME2020 '#' values, which were not fitted and are not flagged."),
        "fit_ambiguity": ("none at the cell level. The fit set is every AME2020 measured mass, so "
                          "every reference cell this plate covers is in_fit: it has no unseen "
                          "holdout or lockbox cell (fair-fight rule 3: scored only on later data)."),
    },
    "unedf1": {
        "source_id": "model:UNEDF1",
        "label": "UNEDF1 Skyrme EDF, HFB mass table (Kortelainen et al. 2012; BMEX table)",
        "fit_flag_count": None,
        "strokes": 12,
        "strokes_breakdown": {"edf_parameters_optimized": 12},
        "strokes_source": ("Kortelainen et al., PRC 85 (2012) 024304, arXiv:1111.4344, sec. II.C: 'The "
                           "same 12 EDF parameters to be optimized' (rho_c, E/A, K, a_sym, L_sym, M_s*, "
                           "C0/C1 rho-Delta-rho, V0n, V0p, C0/C1 rho-nabla-J). 1/M_v* = 1.249 (from SLy4) "
                           "and zero tensor terms are fixed and not counted; E/A and K ended at their "
                           "bounds but are counted."),
        "fitted_on": ("Kortelainen et al. 2012 (arXiv:1111.4344) sec. II.C: the UNEDF0 data set "
                      "(Kortelainen et al. PRC 82 (2010) 024313, arXiv:1005.5145, Tables I, II, IV: "
                      "44 deformed even-even masses from AME2003, 28 spherical masses (caption cites "
                      "AME1995), 28 proton radii, 8 averaged odd-even staggerings) plus masses of "
                      "238U, 240Pu, 242Cm and 4 fission-isomer energies. Transcribed in "
                      "plates_models.py UNEDF1_FIT: 75 masses plus the N-2..N+2 / Z-2..Z+2 window of "
                      "each staggering point."),
        "fit_ambiguity": ("No per-row flag exists. Conservative choices: every mass in each odd-even "
                          "staggering window is flagged (the odd neighbours entered only through the "
                          "staggering); the AME edition of the spherical masses (1995 vs 2003) is "
                          "ambiguous but does not change which cells were seen. Radii and fission "
                          "isomers are not N2 cells. The BMEX table's odd-A and odd-odd rows carry "
                          "the cards flag odd_entry_provenance_unverified (not tied to a paper); they "
                          "are kept, outside the fit set."),
    },
}


def read_table():
    """{source_id: {(Z, N): (value_keV, flags)}} for the five models' B/A rows."""
    want = {m["source_id"] for m in MODELS.values()}
    out = {s: {} for s in want}
    with gzip.open(TABLE, "rt", newline="") as f:
        for r in csv.DictReader(f):
            if r["property"] != "binding_energy_per_nucleon" or r["source_id"] not in want:
                continue
            _, Z, N = r["card_id"].split("-")
            key = (int(Z), int(N))
            assert key not in out[r["source_id"]], r["card_id"]
            out[r["source_id"]][key] = (r["value"], set(filter(None, r["flags"].split(";"))))
    return out


def judge_identity():
    sys.path.insert(0, str(HERE))
    import judge
    return judge.identity()


def write(pid, m, rows, fit, t0):
    OUT.mkdir(exist_ok=True)
    with open(OUT / f"{pid}.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["card_id", "Z", "N", "A", "value_keV", "unc_keV", "in_fit"])
        for (Z, N) in sorted(rows):
            w.writerow([f"nuc-{Z}-{N}", Z, N, Z + N, rows[(Z, N)][0], "", int((Z, N) in fit)])
    meta = {
        "id": pid, "label": m["label"], "family": "conventional-model",
        "strokes": m["strokes"], "strokes_breakdown": m["strokes_breakdown"],
        "strokes_source": m["strokes_source"],
        **({"strokes_status": m["strokes_status"]} if "strokes_status" in m else {}),
        "fitted_on": m["fitted_on"], "fit_ambiguity": m["fit_ambiguity"],
        "in_fit_cells": len(fit & set(rows)), "cells": len(rows),
        "axes": "ZN", "compute_s": round(time.perf_counter() - t0, 4),
        "provenance": {
            "script": "proto/clebsch/print/plates_models.py",
            "judge": judge_identity(),
            "table": "nuclear/cards/data/measured/properties-models.csv.gz (regenerable, git-ignored)",
            "source_id": m["source_id"],
            "sources": "nuclear/cards/data/models/sources.csv",
            "value": "binding_energy_per_nucleon, AME convention, keV, verbatim from the cards",
            "unc_keV": "blank: the tables give no per-cell model error",
        },
    }
    (OUT / f"{pid}.json").write_text(json.dumps(meta, indent=1) + "\n")


def main():
    ensure.tables()
    table = read_table()
    for pid, m in MODELS.items():
        t0 = time.perf_counter()
        rows = table[m["source_id"]]
        if m["fit_flag_count"] is not None:
            fit = {k for k, (_, fl) in rows.items() if "exp_in_fit_base" in fl}
            assert len(fit) == m["fit_flag_count"], (pid, len(fit))
        else:
            fit = unedf1_fit()
        write(pid, m, rows, fit, t0)
        print(f"{pid}: {len(rows)} cells, in_fit {len(fit & set(rows))} (fit set {len(fit)})")


if __name__ == "__main__":
    main()
