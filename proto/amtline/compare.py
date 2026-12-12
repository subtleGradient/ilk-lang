#!/usr/bin/env python3
"""The native column against Line on the real sweep jobs of cavity/rung0b.py: worst relative differences of the recorded series.

    python amtline/compare.py [T] [PROCS] [REGEX] [--tier c99|x86_64_v3|aarch64]

Three numbers per job: `tier` = native vs numpy, both started from the float32-rounded parameters (what the column promises);
`recipe` = numpy on float32-rounded vs numpy on full float64 parameters (what the float32 contract costs the physics)."""
import json
import math
import multiprocessing as mp
import re
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent / "amtflow" / "cavity"), str(HERE.parent / "amtstream")]
import lines  # noqa: E402
import radial as R  # noqa: E402
import rung0b  # noqa: E402

SERIES = ["a", "L_wall", "J", "E_swirl", "E_elastic", "lost", "out", "r_yield"]


def numpy_run(j, T, every, f32):
    jj = dict(j)
    if f32:
        ph, dr, cfl, tm, ro = lines.recipe(j, T * R.TAU0, every * R.TAU0)
        jj.update(a=float(ph[0]), G=float(ph[1]), p_out=float(dr[0]), p_in=float(dr[1]), u_wall=float(dr[2]))
        jj["R"] = float(ph[2]) if j.get("R") else None
        jj["mu"], jj["tr"] = float(ph[3]), float(ph[4])
        vs, nu, c, rout = float(ph[5]), float(ph[6]), float(ph[7]), float(ro)
        t_end, ev, cfl = float(tm[0]), float(tm[1]), float(cfl)
    else:
        vs, nu, c, rout = R.VS, R.NU_VISC, 1.0, 20.0
        t_end, ev, cfl = T * R.TAU0, every * R.TAU0, 0.4
    s = R.Line(jj["a"], rung0b.swirl(jj["G"], jj["R"]), law=jj["law"], hold=jj["hold"], p_out=jj["p_out"], p_in=jj["p_in"], rout=rout, N=jj["N"], n0=jj["N"] // 4,
               face=jj["face"], kind=jj.get("convected", "alm"), wall=jj.get("wall", "free"), u_wall=jj.get("u_wall", 0.0), mu=jj.get("mu", R.MU), tr=jj.get("tr", R.R_E), vs=vs, nu=nu, c=c)
    rows = []
    s.dead = None
    t0 = time.time()
    s.run(t_end, ev, lambda s: rows.append(s.look()), cfl=cfl, max_steps=1_500_000)
    return rows, s, time.time() - t0


def rel(x, y):
    x, y = np.asarray(x, float), np.asarray(y, float)
    n = min(len(x), len(y))
    if not n:
        return math.inf
    x, y = x[:n], y[:n]
    return float(np.max(np.abs(x - y) / (np.maximum(np.abs(x), np.abs(y)).max() + 1e-300)))


def one(a):
    j, T, every, tier = a
    rows32, s32, w32 = numpy_run(j, T, every, True)
    rows64, s64, _ = numpy_run(j, T, every, False)
    t0 = time.time()
    nat = lines.run([j], T=T, every=every, tier=tier, maxsteps=1_500_000, regularized=True)[0]
    wn = time.time() - t0
    key = lambda rows, k: [r.get(k, 0.0) for r in rows]  # noqa: E731
    err = {k: rel(key(rows32, k), nat[k]) for k in SERIES}
    rec = {k: rel(key(rows32, k), key(rows64, k)) for k in SERIES}
    return dict(id=j["id"], steps_np=s32.steps, steps_nat=nat["steps"], dead_np=s32.dead, dead_nat=nat["dead"], tier_err=max(err.values()), worst_tier=max(err, key=err.get),
                recipe_err=max(rec.values()), np_s=w32, nat_s=wn, n_np=len(rows32), n_nat=len(nat["t"]))


if __name__ == "__main__":
    args = [x for x in sys.argv[1:] if not x.startswith("--")]
    T = float(args[0]) if args else 5.0
    procs = int(args[1]) if len(args) > 1 else 4
    rx = args[2] if len(args) > 2 else ""
    tier = sys.argv[sys.argv.index("--tier") + 1] if "--tier" in sys.argv else None
    J = [j for j in rung0b.jobs() if re.search(rx, j["id"])]
    import os; J = [j for j in J if j["N"] == int(os.environ.get("AMT_N", 800))][::max(1, len(J) // 40)]
    print(len(J), "jobs, T =", T, "tau0, tier", tier or lines.bound_tier(), flush=True)
    with mp.get_context("spawn").Pool(procs) as p:
        res = p.map(one, [(j, T, 0.25, tier) for j in J])
    for r in sorted(res, key=lambda r: -r["tier_err"]):
        print(f"{r['id']:34s} tier {r['tier_err']:.1e} ({r['worst_tier']:7s}) recipe {r['recipe_err']:.1e} steps {r['steps_np']}/{r['steps_nat']} rec {r['n_np']}/{r['n_nat']} "
              f"dead {r['dead_np']}/{r['dead_nat']}  numpy {r['np_s']:.2f}s native {r['nat_s']:.3f}s")
    print("worst tier", max(r["tier_err"] for r in res), "worst recipe", max(r["recipe_err"] for r in res))
