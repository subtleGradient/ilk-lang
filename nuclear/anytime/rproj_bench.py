#!/usr/bin/env python3
"""Time and cross-check the radius-only column rproj (proto/m05core.ilk) at M05's winners, 40Ca and 56Ni.

Compared, same configuration and rotations: rproj (each built tier; all rotations, and dedup=1), the NumPy
radius-only path (scale_common.radius_point_ms) and the full energy kernel (column proj). Numerics only
(UPSTREAM model, our arithmetic); no measured value is read.

    python3 nuclear/anytime/rproj_bench.py --threads 1,3 --out OUT.json
"""
import argparse
import json
import os
import platform
import socket
import sys
import time

for _v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ.setdefault(_v, "1")

import numpy as np  # noqa: E402

import scale_common as S  # noqa: E402
from scale_common import m05core  # noqa: E402


def best(fn, budget=1.0, most=7):
    """(minimum seconds over repeats, last value)"""
    times, spent = [], 0.0
    while len(times) < most and (not times or spent < budget):
        t = time.perf_counter()
        out = fn()
        times.append(time.perf_counter() - t)
        spent += times[-1]
    return min(times), out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--threads", default="1,3")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    threads = [int(x) for x in a.threads.split(",")]
    tiers = ["c99"] + (["x86_64_v3"] if m05core._has_avx2() else [])
    fast = tiers[-1]
    m05, eng, ie = m05core.setup()
    rows = []
    for core in ("40Ca", "56Ni"):
        cfg = m05core.config(core)
        prep_s, _ = best(lambda: m05.prep_su4_cfg(eng, S.builder(core)[1](m05core.CORES[core][2])))
        na = m05core.CORES[core][0]
        tiers_g = [("T0 identity", (np.eye(3)[None], np.ones(1))), ("T1 qualifier", S.grids(core)["qual"]),
                   ("(6,6,6)", S.euler(6)), ("(16,16,16)", S.euler(16)), ("(32,32,32)", S.euler(32))]
        for label, (rm, w0) in tiers_g:
            row = dict(core=core, na=na, grid=label, rotations=len(w0), prep_s=prep_s)
            t, (pm, nact) = best(lambda: S.radius_point_ms(cfg[0], cfg[1], cfg[2], rm, w0), most=3)
            row["numpy_s"], r_np = t, S.charge_radius(cfg, pm)
            row["numpy_active"] = nact
            for th in threads:
                full = m05core.Kernel(tier=fast, nthreads=th)
                t, (out, stats) = best(lambda: full.run(m05, eng, ie, cfg, cfg, rm, w0), most=3)
                row[f"proj_{fast}_t{th}_s"] = t
                row["proj_representatives"] = stats[2]
                r_full = S.charge_radius(cfg, out[3] / out[0])
                for tier in tiers:
                    k = m05core.RadiusKernel(tier=tier, nthreads=th)
                    for dedup in (0, 1):
                        t, (nacc, racc, sig, st) = best(lambda: k.run(cfg, cfg, rm, w0, dedup=dedup))
                        name = f"rproj_{tier}{'_dedup' if dedup else ''}_t{th}"
                        row[name + "_s"] = t
                        r = S.charge_radius(cfg, racc / nacc)
                        row[name + "_rel"] = dict(n_vs_proj=abs(nacc / out[0] - 1), r_vs_proj=abs(racc / out[3] - 1),
                                                  rE_vs_numpy=abs(r / r_np - 1))
                        row[name + "_stats"] = st[:5]
                        row["r_E_fm"], row["r_E_full_fm"] = r, r_full
            rows.append(row)
            print(json.dumps(row), flush=True)
    env = dict(host=socket.gethostname(), platform=platform.platform(), cpus=os.cpu_count(),
               load=os.getloadavg(), threads=threads, tiers=tiers, pin="03af72a",
               time_utc=time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()))
    json.dump(dict(env=env, rows=rows), open(a.out, "w"), indent=1)
    print("wrote", a.out)


if __name__ == "__main__":
    sys.exit(main())
