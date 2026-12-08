#!/usr/bin/env python3
"""Score an already-exported ⁴He charge form factor on the frozen shape screen."""

import argparse
import csv
import hashlib
import json
import math
import platform
import resource
import socket
import sys
import time
from pathlib import Path

from trinucleon_ff_score import fold, metrics


SHA_ROWS = "16ef51cbbea87eb13761f14d0e91cc44e6c6040ac32db4c61e0514082d8ce384"
SHA_ARGONNE = "41e82648b2d9a69af7ef4627486de91972796dcd5aec5446db1865fa6c14c237"
ZERO_MIN, ZERO_MAX = 9.5, 11.0
LOBEMAX_MIN, LOBEMAX_MAX = 11.0, 20.0


def read_pinned(path, sha):
    data = path.read_bytes()
    if hashlib.sha256(data).hexdigest() != sha:
        raise SystemExit(f"{path}: frozen input hash mismatch")
    return data.decode().splitlines()


def read_rows(path):
    rows = []
    for row in csv.DictReader(line for line in read_pinned(path, SHA_ROWS) if not line.startswith("#")):
        q2 = float(row["q2_fm2"])
        if 1.0 <= q2 <= 20.0:
            rows.append({
                "q2_fm2": q2, "fch_he4": float(row["abs_fch"]),
                "dfch_he4": float(row["sigma_abs_fch"]),
            })
    return rows


def read_argonne(path):
    lines = read_pinned(path, SHA_ARGONNE)
    header = next(line for line in lines if line.startswith("4*PI*TOTINT(RHO"))
    wanted = float(header.split("=")[1])
    first = lines.index(" *****  ********  ********") + 1
    pts = [tuple(map(float, line.split())) for line in lines[first:] if line.strip()]
    assert len(pts) == 201 and all(abs(p[0] - (0.05 + 0.1 * i)) < 1e-9 for i, p in enumerate(pts))
    norm = 4 * math.pi * 0.1 * sum(r*r * rho for r, rho, _ in pts)
    assert abs(norm - wanted) < 2e-3 * wanted
    return pts, {"midpoint_sum": norm, "file_header": wanted}


def diffraction(q2s, curve):
    """First sign change and first following peak of |F| on a uniform grid."""
    for i, (left, right) in enumerate(zip(curve, curve[1:])):
        if left >= 0 > right:
            dq2 = q2s[i + 1] - q2s[i]
            zero = q2s[i] + dq2 * left / (left - right)
            break
    else:
        return {"first_zero_q2_fm2": None, "second_max_q2_fm2": None, "second_max_abs_fch": None}

    result = {"first_zero_q2_fm2": zero, "second_max_q2_fm2": None, "second_max_abs_fch": None}
    abs_curve = list(map(abs, curve))
    for j in range(i + 1, len(curve) - 1):
        a, b, c = abs_curve[j - 1:j + 2]
        if a < b and b >= c:
            # Three-point parabola in units of one grid spacing around the peak grid node.
            offset = 0.5 * (a - c) / (a - 2 * b + c)
            result["second_max_q2_fm2"] = q2s[j] + dq2 * offset
            result["second_max_abs_fch"] = b - 0.25 * (a - c) * offset
            break
    return result


def score(model, rows, argonne):
    grid = model["grid"]
    step = grid["q2_step_fm2"]
    q2s = [grid["q2_start_fm2"] + i * step for i in range(grid["count"])]
    row_ids = [round(row["q2_fm2"] / step) for row in rows]
    assert all(abs(q2s[i] - row["q2_fm2"]) < 1e-12 for i, row in zip(row_ids, rows))
    r2 = model["checks"]["r2_ch_slope_fm2"]
    density = [fold(argonne, math.sqrt(q2), 1) for q2 in q2s]
    free_p, free_n, kelly_p, kelly_n = (grid[k] for k in ("GEp_free", "GEn_free", "GEp_kelly", "GEn_kelly"))
    curves = {
        "model": grid["F_primary"],
        "gaussian": [math.exp(-q2 * r2 / 6) for q2 in q2s],
        "dipole": [(1 + q2 * r2 / 12)**-2 for q2 in q2s],
        "argonne_kelly": [d * (gp + gn) for d, gp, gn in zip(density, kelly_p, kelly_n)],
        "diag_argonne_free": [d * (gp + gn) for d, gp, gn in zip(density, free_p, free_n)],
        "diag_model_kelly": [p * gp + n * gn for p, n, gp, gn in
                             zip(grid["point_p"], grid["point_n"], kelly_p, kelly_n)],
    }
    peak_row = max((r for r in rows if 12.0 <= r["q2_fm2"] <= 20.0), key=lambda r: r["fch_he4"])
    peak = peak_row["fch_he4"]
    results = {}
    for name, curve in curves.items():
        item = metrics([curve[i] for i in row_ids], rows, "he4")
        feature = diffraction(q2s, curve)
        zero, peak_q2, height = feature.values()
        rel = None if height is None else abs(height / peak - 1)
        feature.update(
            peak_height_rel_error=rel,
            C4=zero is not None and ZERO_MIN <= zero <= ZERO_MAX,
            C5=peak_q2 is not None and LOBEMAX_MIN < peak_q2 < LOBEMAX_MAX and rel <= 0.25,
        )
        results[name] = {**item, "diffraction": feature}
    primary = results["model"]
    med = primary["median_abs_rel"]
    decision = {
        "C1": med < 0.15 and all(med < results[name]["median_abs_rel"] for name in ("gaussian", "dipole")),
        "C2": primary["mean_abs"] < 0.05,
        "C3": primary["median_abs_rel_resolved"] <= 0.25,
        **{k: primary["diffraction"][k] for k in ("C4", "C5")},
    }
    decision["screen_pass"] = all(decision.values())
    decision["beats_argonne_median"] = med < results["argonne_kelly"]["median_abs_rel"]
    decision["practical_promotion"] = decision["screen_pass"] and decision["beats_argonne_median"]
    return {"experimental_rows": rows, "experimental_peak_row": peak_row,
            "predictors": results, "verdict": decision}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model", required=True, type=Path)
    parser.add_argument("--rows", required=True, type=Path)
    parser.add_argument("--argonne", required=True, type=Path)
    parser.add_argument("--out", required=True, type=Path)
    args = parser.parse_args()
    start = time.perf_counter()
    model_bytes = args.model.read_bytes()
    model = json.loads(model_bytes)
    rows = read_rows(args.rows)
    argonne, normalization = read_argonne(args.argonne)
    result = score(model, rows, argonne)
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    result.update(model_sha256=hashlib.sha256(model_bytes).hexdigest(),
                  score_code_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                  argonne_normalization=normalization, run={
                      "host": socket.gethostname(), "platform": platform.platform(),
                      "python": sys.version.split()[0], "wall_s": round(time.perf_counter() - start, 3),
                      "peak_rss_mib": round(rss / (2**20 if sys.platform == "darwin" else 2**10), 1),
                  })
    args.out.write_text(json.dumps(result, indent=1, allow_nan=False) + "\n")
    print(result["run"])
    print(result["verdict"])


if __name__ == "__main__":
    main()
