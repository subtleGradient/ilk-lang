"""Variational E(b_p, b_n) for the validation roster (4He, 16O, 40Ca, 56Ni) and the CHOICE variants.

Usage: python3 anchor_slater_run.py --json OUT [--procs N]
Only M05's own cores (plus 4He) are allowed (anchor_slater.ALLOWED); nothing else is computed.
Jobs (nucleus x variant) run in parallel processes, one BLAS thread each.
"""
import os

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")

import hashlib
import json
import multiprocessing as mp
import pathlib
import resource
import socket
import sys
import time

import numpy as np
from scipy.optimize import minimize, minimize_scalar

import anchor_slater as AS

VARIANTS = {
    "primary": {},
    "sigma_bar": {"sigma_mode": "bar"},
    "ls_off": {"ls_factor": 0.0},
    "ls_full": {"ls_factor": 1.0},
    "cm2_off": {"cm_two_body": False},
}


def code_hash():
    h = hashlib.sha256()
    for f in ("anchor_slater.py", "anchor_slater_run.py"):
        h.update((pathlib.Path(__file__).parent / f).read_bytes())
    return h.hexdigest()[:16]


def jsonable(d):
    out = {}
    for k, v in d.items():
        if isinstance(v, dict):
            out[k] = jsonable(v)
        elif isinstance(v, (float, np.floating)):
            out[k] = float(v)
        else:
            out[k] = v
    return out


def job(args):
    name, vname = args
    Z, N = AS.ALLOWED[name]
    t0 = time.perf_counter()
    if vname == "equal_b":
        c = AS.AnchorSlater(Z, N)
        r1 = minimize_scalar(lambda b: c.energy(b, b), bounds=(0.9, 3.5), method="bounded",
                             options={"xatol": 1e-4})
        return name, vname, {"b": float(r1.x), "E": float(r1.fun), "wall_s": time.perf_counter() - t0}
    calc = AS.AnchorSlater(Z, N, **VARIANTS[vname])
    nev = [0]

    def f(x):
        nev[0] += 1
        return calc.energy(x[0], x[1])
    res = minimize(f, np.array([1.7, 1.7]), method="L-BFGS-B", bounds=((0.9, 3.5), (0.9, 3.5)),
                   options={"ftol": 1e-10, "gtol": 1e-4, "eps": 1e-5})
    d = jsonable(calc.energy(res.x[0], res.x[1], detail=True))
    d.update({"wall_s": time.perf_counter() - t0, "n_eval": nev[0], "converged": bool(res.success),
              "per_eval_s": (time.perf_counter() - t0) / max(nev[0], 1)})
    if vname == "primary":   # quadrature / grid convergence at the minimum
        fine = AS.AnchorSlater(Z, N, nq=64, nx=6001, n_so=1400)
        d["E_fine_quadrature"] = float(fine.energy(res.x[0], res.x[1]))
        # curvature: E at +-0.05 fm in each width
        d["E_shift_bp+0.05"] = float(calc.energy(res.x[0] + 0.05, res.x[1]))
        d["E_shift_bn+0.05"] = float(calc.energy(res.x[0], res.x[1] + 0.05))
    return name, vname, d


def main(procs):
    t_all = time.perf_counter()
    jobs = [(n, v) for n in AS.ALLOWED for v in list(VARIANTS) + ["equal_b"]
            if not (n == "4He" and v in ("ls_off", "ls_full"))]
    out = {"host": socket.gethostname(), "code_sha256_16": code_hash(), "upstream": "01ada1f engine span",
           "m05_file_sha256": AS.load_m05(strict=False).FILE_SHA256,
           "procs": procs, "nuclei": {n: {} for n in AS.ALLOWED}}
    with mp.get_context("fork").Pool(procs) as pool:
        for name, vname, d in pool.imap_unordered(job, jobs):
            out["nuclei"][name][vname] = d
            if "bp" in d:
                print(f"{name:5s} {vname:10s} E={d['E']:+9.3f} bp={d['bp']:.4f} bn={d['bn']:.4f} rE={d['rE']:.3f} "
                      f"Sig={d['Sigma_bar']:.3f} Els={d['E_ls']:+.2f} t={d['wall_s']:.1f}s n={d['n_eval']}",
                      flush=True)
            else:
                print(f"{name:5s} {vname:10s} E={d['E']:+9.3f} b={d['b']:.4f} t={d['wall_s']:.1f}s", flush=True)
    he = AS.AnchorSlater(2, 2).energy(1.43, 1.43, detail=True)
    out["he4_at_b1.43"] = jsonable(he)
    out["total_s"] = time.perf_counter() - t_all
    self_rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    child_rss = resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss
    div = 1024.0 ** 2 if sys.platform == "darwin" else 1024.0
    out["peak_rss_MiB"] = {"parent": self_rss / div, "largest_child": child_rss / div}
    return out


if __name__ == "__main__":
    procs = int(sys.argv[sys.argv.index("--procs") + 1]) if "--procs" in sys.argv else 4
    res = main(procs)
    print(f"total {res['total_s']:.1f}s peak {res['peak_rss_MiB']} on {res['host']}")
    pathlib.Path(sys.argv[sys.argv.index("--json") + 1]).write_text(json.dumps(res, indent=1, default=float))
