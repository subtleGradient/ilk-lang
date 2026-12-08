"""Anytime ladder for the M05 projected charge radius, with a label-free orientation error bar (ours).

Tiers (same configuration, his equations; only the rotation quadrature changes):
  T0 identity rotation (unprojected intrinsic)          -> UPSTREAM-CONVERGED numerics family, intrinsic
  T1 his qualifier grid (O_h 48 or euler(3,3,3))
  T2 his final grid (6,5,6)/(6,6,6)                      -> UPSTREAM-EXACT when sc is his pick
  T3 euler(16,16,16)
  T4 euler(32,32,32)
  REF euler(48,48,48)                                    -> reference for F4
Error bar: the exact 0+ projection does not depend on the configuration's global orientation, so we
re-evaluate each tier on K random global rotations of the alpha centres. sigma = std over the
K+1 values (identity orientation included); the reported value is the identity orientation (his).
T0's spread is identically zero (r^2 of one Slater determinant is rotation invariant), so T0 has no
orientation bar by construction.

Calibration set (numerics only, tagged OURS): the nine printed winners at sc = f * mid(his grid),
f = 0.600, 0.625, ..., 1.400 (33 x 9 = 297 configurations). No measured value is read.

    python3 nuclear/anytime/scale_ladder.py --workers 3 --out OUT.json [--cores 16O] [--step 0.025]
"""
import argparse
import json
import os
import platform
import socket
import time
from multiprocessing import get_context

for v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "M05CORE_THREADS"):
    os.environ.setdefault(v, "1")

import numpy as np  # noqa: E402

import scale_common as S  # noqa: E402

K = 4
TIERS = ["T0", "T1", "T2", "T3", "T4"]


def tier_grids(core):
    g = S.grids(core)
    return {"T0": (np.eye(3)[None], np.ones(1)), "T1": g["qual"], "T2": g["final"],
            "T3": S.euler(16), "T4": S.euler(32), "REF": S.euler(48)}


def work(item):
    core, f, seed = item
    mid = S.HIS_GRID[core][1]
    sc = float(f * mid)
    cfg = S.cfg_at(core, sc)
    pts, width, c = cfg[:3]
    rots = S.random_rotations(K, seed)
    row = dict(core=core, f_mid=float(f), sc=sc)
    for name, (rm, w0) in tier_grids(core).items():
        t = time.perf_counter()
        pm, nact = S.radius_point_ms(pts, width, c, rm, w0)
        t_base = time.perf_counter() - t
        vals = [S.charge_radius(cfg, pm)]
        orient = rots if name != "REF" else rots[:1]
        for q in orient:
            vals.append(S.charge_radius(cfg, S.radius_point_ms(pts @ q.T, width, c, rm, w0)[0]))
        t_all = time.perf_counter() - t
        row[name] = dict(r_E=vals[0], orient=vals[1:], sigma=float(np.std(vals, ddof=1)),
                         nrot=len(w0), n_active=nact, t_base_s=t_base, t_with_bar_s=t_all)
    return row


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cores", default=",".join(S.ORDER))
    ap.add_argument("--workers", type=int, default=3)
    ap.add_argument("--step", type=float, default=0.025)
    ap.add_argument("--fstart", type=float, default=0.6)
    ap.add_argument("--fstop", type=float, default=1.4)
    ap.add_argument("--seed0", type=int, default=0, help="offset for the orientation seeds (fresh sets)")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    fs = np.round(np.arange(a.fstart, a.fstop + 1e-9, a.step), 4)
    items = [(core, f, a.seed0 + 1000 * i + j) for i, core in enumerate(a.cores.split(","))
             for j, f in enumerate(fs)]
    items.sort(key=lambda x: -S.m05core.CORES[x[0]][0])
    t0 = time.time()
    rows = []
    with get_context("spawn").Pool(a.workers) as pool:
        for i, r in enumerate(pool.imap_unordered(work, items, chunksize=1)):
            rows.append(r)
            if i % 20 == 0:
                print(f"{i+1}/{len(items)} {r['core']} f={r['f_mid']} REF={r['REF']['r_E']:.6f} "
                      f"T2={r['T2']['r_E']:.6f}+-{r['T2']['sigma']:.1e} t={time.time()-t0:.0f}s", flush=True)
    import resource
    env = dict(host=socket.gethostname(), platform=platform.platform(), workers=a.workers, K=K,
               wall_s=time.time() - t0, peak_child_rss_raw=resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss,
               numpy=np.__version__, pin="03af72a", time_utc=time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()))
    rows.sort(key=lambda r: (S.ORDER.index(r["core"]), r["f_mid"]))
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    json.dump(dict(env=env, rows=rows), open(a.out, "w"), indent=1)
    print("wrote", a.out, f"{env['wall_s']:.1f}s")


if __name__ == "__main__":
    main()
