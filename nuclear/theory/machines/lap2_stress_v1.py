"""Lap-2 bounded stress and two controls. This driver never loads observable data."""

import os

for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS",
            "VECLIB_MAXIMUM_THREADS", "BLIS_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[key] = "1"

import argparse
from concurrent.futures import ProcessPoolExecutor
import hashlib
import json
from pathlib import Path
import resource
import socket
import sys
import time

import numpy as np
from scipy.optimize import minimize

import anchor_slater as AS
from anchor_forecast_controls import audit_splits, electron_correction, side
from anchor_slater_gates import BOUNDS, GATE_LBFGS, H_GRAD, STARTS, grid_kw

FROZEN = "01519bc97b9c4fa11283cddd8454bb1c8cbed96b3d7f57a59c3b947b5c5c51ba"
ROSTER = [(z, n) for z in (14, 16) for n in (14, 16, 20)] + [(38, 56), (40, 56)]
FORECAST = (14, 28)
READINGS = ("primary", "secant", "bounded")


class BoundedAnchor(AS.AnchorSlater):
    """Our continuation: dP/dx above the four-body load falls as (t/x)^2."""

    def _poly(self, ch, x):
        engine = self.eng
        t = engine.s_pp_4 + engine.s_pn_4 if "_pn_" in ch else 2 * engine.s_pn_4
        if x <= t:
            return engine.eval_poly(ch, x)
        _, p1, p2, p3, p4 = engine.poly[ch]
        slope = p1 + t * (2 * p2 + t * (3 * p3 + 4 * t * p4))
        return engine.eval_poly(ch, t) + slope * t * (1 - t / x)


def occupation(count):
    if count == 38:
        return AS.design_occupation(38, ((1, 1, 1),))
    if count == 56:
        return AS.design_occupation(50) + [(1, 2, 5)]
    if count in (14, 16):
        return AS.SHELL_ORDER[:4 if count == 14 else 5]
    return AS.design_occupation(count)


def shape_ratio(z, bp, values):
    """Exact K=0 proton HO moments, then the common frozen Gaussian readout."""
    m2 = m4 = 0.0
    for n, l, j2 in occupation(z):
        weight = (j2 + 1) / z
        diag = 2*n + l + 1.5
        m2 += weight * bp**2 * diag
        m4 += weight * bp**4 * (diag**2 + (n+1)*(n+l+1.5) + n*(n+l+0.5))
    if abs(values["r_p"]**2 - m2) > 1e-9:
        raise ValueError("Proton second moment differs from Cartesian trace")
    d = values["rE"]**2 - m2
    return (m4 + (10*d*m2 + 5*d*d)/3)**0.25 / values["rE"]


def optimize(calc, start):
    def value_gradient(x):
        axes = H_GRAD * np.eye(2)
        grad = [(calc.energy(*(x+e)) - calc.energy(*(x-e))) / (2*H_GRAD) for e in axes]
        return calc.energy(*x), np.array(grad)

    opt = minimize(value_gradient, start, method="L-BFGS-B", jac=True,
                   bounds=BOUNDS, options=GATE_LBFGS)
    d = calc.energy(*opt.x, detail=True)
    return {
        "start": list(start), "bp": d["bp"], "bn": d["bn"], "E": d["E"],
        "rE": d["rE"], "R4_R2": shape_ratio(calc.Z, d["bp"], d),
        "B": -d["E"] + electron_correction(calc.Z), "pair_load": d["Sigma_pair"],
        "success": bool(opt.success), "message": str(opt.message),
        "interior": all(lo+1e-3 < x < hi-1e-3 for x, (lo, hi) in zip(opt.x, BOUNDS)),
        "grad_inf": float(np.linalg.norm(opt.jac, ord=np.inf)), "nfev": int(opt.nfev),
    }


def solve(job):
    z, n, reading = job
    clock = time.monotonic()
    impl = BoundedAnchor if reading == "bounded" else AS.AnchorSlater
    options = dict(occupation=(occupation(z), occupation(n)),
                   sigma_trunc="secant" if reading == "secant" else "full")
    runs = []
    for grid in ("coarse", "fine"):
        calc = impl(z, n, **options, **grid_kw(grid))
        assert (calc.Z, calc.N, calc.K) == (z, n, 0)
        if grid == "fine":
            best = min(runs, key=lambda r: r["E"])
            starts = [(best["bp"], best["bn"])]
        else:
            starts = STARTS
        for start in starts:
            runs.append({"grid": grid, **optimize(calc, start)})
    spans = {k: max(r[k] for r in runs)-min(r[k] for r in runs)
             for k in ("B", "rE", "R4_R2")}
    ok = (all(r["success"] and r["interior"] for r in runs)
          and spans["B"] <= .05 and spans["rE"] <= .001)
    return {"card": f"nuc-{z}-{n}", "reading": reading, "runs": runs, "span": spans,
            "ok": ok, "wall_s": time.monotonic()-clock,
            "peak_worker_MiB": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss /
            (1024**2 if sys.platform == "darwin" else 1024)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("split", choices=("dev", "holdout"))
    parser.add_argument("lane", choices=("cake", "tosh"))
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    if hashlib.sha256(Path(AS.__file__).read_bytes()).hexdigest() != FROZEN:
        raise ValueError("Frozen anchor calculator changed")
    box, digest = audit_splits()
    jobs = []
    for z, n in [*ROSTER, FORECAST]:
        card = f"nuc-{z}-{n}"
        if card in box:
            raise ValueError(f"Forbidden endpoint: {card}")
        if side(card) != args.split:
            continue
        # Each lane solves independent endpoints; the heavy N=56 leaves alternate hosts.
        cake = (z, n) in {(38, 56), (40, 56), (14, 20), FORECAST}
        if cake == (args.lane == "cake"):
            jobs.extend((z, n, r) for r in READINGS)
    clock = time.monotonic()
    with args.output.open("x") as fp, ProcessPoolExecutor(max_workers=3) as pool:
        rows = []
        for row in pool.map(solve, jobs):
            print(row["card"], row["reading"], row["ok"], flush=True)
            rows.append(row)
        json.dump({"host": socket.gethostname(), "wall_s": time.monotonic()-clock,
                   "lockbox_digest": digest, "frozen_anchor": FROZEN,
                   "driver_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                   "rows": rows}, fp, indent=2, allow_nan=False)
        fp.write("\n")


if __name__ == "__main__":
    main()
