"""E_LOCV4(sc) and projected r_E(sc) for the nine M05 printed winners, 0.6x-1.4x of his scale grid.

Ours (driver); the physics is Binyamin's M05 at 03af72a, evaluated with the m05core C kernel
(fidelity to his su4_proj_alphasq <= 5e-12 relative, see m05-fast-kernel.md).
Each sample is evaluated on his qualifier grid, his final grid, and a converged Euler grid (CONV_N).
His own pick rule (qualifier argmin over his three points for N_alpha >= 6, final-grid argmin for
N_alpha <= 5) is replayed exactly on his three points.

    python3 nuclear/anytime/scale_sweep.py --workers 4 --out OUT.json
"""
import argparse
import json
import os
import platform
import socket
import time
from multiprocessing import get_context

os.environ.setdefault("M05CORE_THREADS", "1")
for v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ.setdefault(v, "1")

import numpy as np  # noqa: E402

import scale_common as S  # noqa: E402

FACTORS = np.round(np.arange(0.60, 1.4001, 0.02), 4)


def samples(cores, conv_override=None):
    out = []
    for core in cores:
        lo, mid, hi = S.HIS_GRID[core]
        scs = {round(float(f * mid), 6): ("sweep", float(f)) for f in FACTORS}
        for s in (lo, mid, hi):
            scs[round(s, 6)] = ("his", round(s / mid, 6))
        for sc, (kind, f) in sorted(scs.items()):
            out.append((core, sc, kind, f, conv_override or S.CONV_N[core]))
    return out


_K = None


def work(item):
    global _K
    core, sc, kind, f, nconv = item
    m05, eng, ie = S.m05core.setup()
    if _K is None:
        _K = S.m05core.Kernel(nthreads=1)
    cfg = S.cfg_at(core, sc)
    row = dict(core=core, sc=sc, kind=kind, f_mid=f)
    gr = S.grids(core)
    gr[f"N{nconv}"] = S.euler(nconv)
    for name, (rm, w0) in gr.items():
        t = time.perf_counter()
        (n, hc3, hlocv, r), stats = _K.run(m05, eng, ie, cfg, cfg, rm, w0)
        dt = time.perf_counter() - t
        tag = "conv" if name.startswith("N") else name
        row[tag] = dict(grid=name, nrot=len(w0), E_C3=hc3 / n, E_LOCV4=hlocv / n, r2=r / n,
                        r_E=S.charge_radius(cfg, r / n), wall_s=dt)
    return row


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cores", default=",".join(S.ORDER))
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--conv", type=int, default=None, help="override converged grid size")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    cores = a.cores.split(",")
    items = samples(cores, a.conv)
    # biggest first for load balance
    items.sort(key=lambda x: -S.m05core.CORES[x[0]][0])
    t0 = time.time()
    with get_context("spawn").Pool(a.workers) as pool:
        rows = []
        for i, r in enumerate(pool.imap_unordered(work, items, chunksize=1)):
            rows.append(r)
            if i % 25 == 0:
                print(f"{i+1}/{len(items)} {r['core']} sc={r['sc']:.4f} "
                      f"E4conv={r['conv']['E_LOCV4']:+.3f} rE={r['conv']['r_E']:.4f} "
                      f"t={time.time()-t0:.0f}s", flush=True)
    import resource
    rss = resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss
    env = dict(host=socket.gethostname(), platform=platform.platform(), workers=a.workers,
               wall_s=time.time() - t0, peak_child_rss_raw=rss, numpy=np.__version__,
               pin="03af72a", time_utc=time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()))
    rows.sort(key=lambda r: (S.ORDER.index(r["core"]), r["sc"]))
    arch = {c: S.builder(c)[0] for c in cores}
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    json.dump(dict(env=env, his_grid={c: S.HIS_GRID[c] for c in cores}, arch=arch,
                   conv_n={c: a.conv or S.CONV_N[c] for c in cores}, rows=rows),
              open(a.out, "w"), indent=1)
    print("wrote", a.out, f"{env['wall_s']:.1f}s")


if __name__ == "__main__":
    main()
