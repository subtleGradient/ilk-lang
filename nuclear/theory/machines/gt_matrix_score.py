#!/usr/bin/env python3
"""Score committed tritium strengths in the frozen ft and impulse conventions."""
import json
from pathlib import Path
import socket
import time

from m05final_checks import BETA_SPECS, m05_beta
from m05final_common import ROOT, load_m05, peak_rss_mib


def main():
    start = time.monotonic()
    results = Path(ROOT) / "nuclear/theory/results"
    m05 = load_m05()
    _, _, zd, plus, q, bf, typed, sigma, texp = next(row for row in BETA_SPECS if row[0] == "3H")
    strengths = {"typed": typed}
    for name in ("m03", "locv"):
        strengths[name] = json.loads((results / f"gt-matrix-{name}.json").read_text())["B_GT"]
    rows = {}
    for name, bgt in strengths.items():
        g = (bgt / 3)**0.5
        ft = 6144.5 / (0.9998**2 + (2.8505/2.8355) * 1.2723**2 * bgt)
        ft_error = ft / 1134.6 - 1
        ia_error = g / 0.9224 - 1
        rates = []
        for s in (sigma, 0.0):
            t, phase_space = m05_beta(m05, zd, plus, q, bf, bgt, s)
            rates.append({"sigma": s, "t_s": t, "t_y": t / (365.25 * 86400), "ratio": t/texp})
        rows[name] = {"g": g, "B_GT": bgt, "g_fractional_error_vs_extracted": g/0.9511 - 1,
                      "ft_corrected_s": ft, "ft_fractional_error": ft_error, "ft_pass": abs(ft_error) <= 0.03,
                      "ia_fractional_error": ia_error, "ia_pass": abs(ia_error) <= 0.02, "stage4b": rates}
    output = {"rows": rows, "stage4b_phase_space": phase_space, "host": socket.gethostname(),
              "wall_s": time.monotonic() - start, "peak_rss_MiB": peak_rss_mib()}
    (results / "gt-matrix-score.json").write_text(json.dumps(output, indent=2, allow_nan=False) + "\n")


if __name__ == "__main__":
    main()
