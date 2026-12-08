"""M05-final audit, items 2 and 3: Stage 2A tournament convergence and variational
checks. Ours, not Binyamin's.

Calls the author's own `candidate_architectures`, `prep_su4_cfg`, `build_ie4_ext`,
`euler_grid_o3` and `su4_proj_alphasq` (M05 at 03af72a, unmodified) on
configurations we choose:

  euler  every architecture x every scale of the author's per-nucleus grid
         (M05 L1134-1144) at the author's final grid and at (8,8,8), (10,10,10),
         (12,12,12) Euler grids; the qualifier grids (3,3,3)/O_h(48) too.
  scan   each architecture's energy against the overall scale s on a fine grid
         well beyond the author's three points, at a fixed Euler grid.
  shape  winners stretched along z by q (pts * diag(1, 1, q)) at a fixed grid:
         is the hand-set shape stationary under the simplest deformation?

The tournament picks by model energy E_LOCV4 (M05 L1168, L1177, L1185); we pick the
same way. No measured energy enters any choice here.

Usage: ilk-python m05final_tournament.py MODE OUT_JSON [--grid N] [--workers K] [--replay JSON]
"""

import argparse
import json
import os
import sys
import time
from multiprocessing import Pool

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from m05final_common import env_info, load_m05, peak_rss_mib  # noqa: E402

# Author's per-nucleus scale grids, copied from M05 L1134-1144 (03af72a).
SPECS = [("16O", 4, (1.45, 1.60, 1.75)), ("20Ne", 5, (1.70, 1.82, 1.95)),
         ("24Mg", 6, (1.85, 1.98, 2.15)), ("28Si", 7, (2.00, 2.18, 2.35)),
         ("32S", 8, (2.05, 2.18, 2.35)), ("36Ar", 9, (2.18, 2.32, 2.48)),
         ("40Ca", 10, (2.32, 2.45, 2.60)), ("52Fe", 13, (2.55, 2.68, 2.82)),
         ("56Ni", 14, (2.68, 2.75, 2.85))]

_W = {}


def _init():
    m05 = load_m05()
    eng = m05.SuperNucleonEngine(b_core=1.43)
    _W.update(m05=m05, eng=eng, ie4=m05.build_ie4_ext(eng), grids={})


def _grid(spec):
    m05 = _W["m05"]
    if spec not in _W["grids"]:
        if spec == "oh48":
            _W["grids"][spec] = m05.fast_qualifier_grid_oh()
        else:
            _W["grids"][spec] = m05.euler_grid_o3(*spec)
    return _W["grids"][spec]


def _eval(job):
    """job = dict(na, arch_i, sc, grid, q=1.0, pts=None)"""
    m05, eng, ie4 = _W["m05"], _W["eng"], _W["ie4"]
    t0 = time.time()
    if job.get("pts") is not None:
        pts = np.array(job["pts"], dtype=float) * job.get("ptscale", 1.0)
        lbl = job.get("label")
    else:
        lbl, fn = m05.candidate_architectures(job["na"])[job["arch_i"]]
        pts = fn(job["sc"])
    pts = np.asarray(pts, dtype=float) @ np.diag([1.0, 1.0, job.get("q", 1.0)])
    cfg = m05.prep_su4_cfg(eng, pts)
    rm, w0 = _grid(tuple(job["grid"]) if job["grid"] != "oh48" else "oh48")
    n, hc3, hl, rr, nrep = m05.su4_proj_alphasq(eng, ie4, cfg, cfg, rm, w0)
    out = dict(job)
    out.pop("pts", None)
    sig_m = 0.5 * (cfg[11] + cfg[12])                                   # M05 L1210-1212
    lam_m = (1.0 - m05.ETA_CAV_PKT * (sig_m / (1.0 + sig_m))) ** (-0.5)
    r_e = float(np.sqrt(rr / n + lam_m * (m05.R2_EP + m05.RE2_N)))
    out.update(arch=lbl, E_C3=hc3 / n, E_LOCV4=hl / n, r2=rr / n, rE=r_e, sig_m=float(sig_m),
               norm=n, reps=nrep, s=round(time.time() - t0, 3))
    return out


def author_final(na):
    return (6, 5, 6) if na in (5, 6, 7, 9) else (6, 6, 6)


def author_qual(na):
    return (3, 3, 3) if na in (5, 6, 7, 9) else "oh48"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("mode", choices=["euler", "scan", "shape", "custom"])
    ap.add_argument("out")
    ap.add_argument("--grid", type=int, default=10)
    ap.add_argument("--grids", default="8,10,12")
    ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--replay")
    ap.add_argument("--cores", default="")
    ap.add_argument("--jobs")
    a = ap.parse_args()
    t_all = time.time()
    m05 = load_m05()
    narch = {na: len(m05.candidate_architectures(na)) for _, na, _ in SPECS}
    labels = {na: [l for l, _ in m05.candidate_architectures(na)] for _, na, _ in SPECS}
    sel = [s for s in SPECS if not a.cores or s[0] in a.cores.split(",")]
    jobs = []
    if a.mode == "euler":
        extra = [int(x) for x in a.grids.split(",")]
        for nm, na, scs in sel:
            for ai in range(narch[na]):
                for sc in scs:
                    gl = [author_qual(na), author_final(na)] + [(g, g, g) for g in extra]
                    for g in gl:
                        jobs.append(dict(core=nm, na=na, arch_i=ai, sc=sc, grid=g))
    elif a.mode == "scan":
        g = (a.grid, a.grid, a.grid)
        for nm, na, scs in sel:
            fine = np.round(np.arange(min(scs) - 0.60, max(scs) + 0.401, 0.05), 3)
            coarse = [0.4, 0.6, 0.8, 1.0]
            for ai in range(narch[na]):
                for sc in sorted(set(list(fine) + coarse)):
                    jobs.append(dict(core=nm, na=na, arch_i=ai, sc=float(sc), grid=g))
    elif a.mode == "shape":
        with open(a.replay) as fh:
            rep = json.load(fh)
        g = (a.grid, a.grid, a.grid)
        for nm, na, _ in sel:
            pts = rep["winners"][str(na)]
            for q in (0.85, 0.90, 0.95, 1.0, 1.05, 1.10, 1.15):
                jobs.append(dict(core=nm, na=na, pts=pts, label="winner", q=q, grid=g))
    else:
        with open(a.jobs) as fh:
            jobs = json.load(fh)
    jobs.sort(key=lambda j: -j["na"])   # big first for load balance
    res = []
    with Pool(a.workers, initializer=_init) as pool:
        for i, r in enumerate(pool.imap_unordered(_eval, jobs)):
            res.append(r)
            if i % 25 == 0:
                print(f"[{i + 1}/{len(jobs)}] {time.time() - t_all:.0f}s {r['core']} {r.get('arch')} "
                      f"sc={r.get('sc')} q={r.get('q', 1.0)} grid={r['grid']} E4={r['E_LOCV4']:.3f}", flush=True)
    out = {"env": env_info(), "mode": a.mode, "workers": a.workers, "labels": labels,
           "wall_s": round(time.time() - t_all, 1), "peak_rss_MiB_parent": round(peak_rss_mib(), 1),
           "peak_rss_MiB_worker_max": round(peak_rss_mib(children=True), 1), "results": res}
    with open(a.out, "w") as fh:
        json.dump(out, fh, indent=1, default=lambda o: o.tolist() if hasattr(o, "tolist") else str(o))
    print(f"done {len(res)} evals in {out['wall_s']} s; peak RSS parent {out['peak_rss_MiB_parent']} MiB, "
          f"worker max {out['peak_rss_MiB_worker_max']} MiB")


if __name__ == "__main__":
    main()
