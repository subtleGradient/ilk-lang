#!/usr/bin/env python3
"""Score the committed, converged reduced strength under the frozen conventions."""
import json
import math
from pathlib import Path
import socket
import time

from gt_matrix_score import BETA_SPECS, ROOT, load_m05, m05_beta, peak_rss_mib


def main():
    start = time.monotonic()
    results = Path(ROOT) / "nuclear/theory/results"
    raw = json.loads((results / "c14-gt-raw.json").read_text())
    if not raw["converged"]:
        raise SystemExit("Inconclusive projection: no strength or lifetime score")
    strength = raw["runs"][-1]["B_GT"]
    logft, logft_unc = 9.040, 0.003
    ft_factor = 6144.5 / 1.2723**2
    b_exp = ft_factor / 10**logft
    m05 = load_m05()
    nearest = next(row for row in BETA_SPECS if row[0] == "15O")
    rates = {}
    for label, sigma in (("zero", 0.0), ("transferred_15O", nearest[7])):
        # Pure GT rate is linear in strength; retain the zero-rate limit.
        unit_lifetime_s, phase_space = m05_beta(m05, 7, False, 156.475, 0, 1, sigma)
        if strength == 0:
            rates[label] = {"sigma": sigma, "half_life_s": "infinite", "half_life_y": "infinite",
                            "ratio_to_NUBASE2020": "infinite"}
        else:
            lifetime_s = unit_lifetime_s/strength
            years = lifetime_s / (365.25*86400)
            rates[label] = {"sigma": sigma, "half_life_s": lifetime_s, "half_life_y": years,
                            "ratio_to_NUBASE2020": years/5700}
    ratio = strength/b_exp
    result = {"B_GT": strength, "implied_log_ft": math.log10(ft_factor/strength) if strength else "infinite",
              "ENSDF_log_ft": logft, "ENSDF_log_ft_uncertainty": logft_unc,
              "ft_implied_B_GT": b_exp, "ft_implied_B_GT_interval":
              [b_exp * 10**-logft_unc, b_exp * 10**logft_unc],
              "ratio_to_ft_implied_B_GT": ratio, "quantitative_pass": 1/3 <= ratio <= 3,
              "unit_strength_hindrance_pass": strength <= 0.01,
              "stage4b": {"typed_14C": None, "rates": rates, "phase_space": phase_space},
              "Maris_Nmax8_B_GT": {"NN": 0.275**2, "NN_3N_cD_m0p2": 0.063**2,
                                    "NN_3N_cD_m2": 0.013**2},
              "host": socket.gethostname(), "wall_s": time.monotonic()-start,
              "peak_rss_MiB": peak_rss_mib()}
    (results / "c14-gt-score.json").write_text(json.dumps(result, indent=2, allow_nan=False) + "\n")


if __name__ == "__main__":
    main()
