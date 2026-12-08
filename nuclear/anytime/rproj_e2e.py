#!/usr/bin/env python3
"""End-to-end radius time per ladder tier: centres -> preparation -> projection -> charge radius, 40Ca and 56Ni.

Three paths through amt_radius's own functions: compiled (rprep + rproj), prep_su4_cfg + rproj, and
prep_su4_cfg + NumPy (the fallback). Rotation grids are built once per process and are not in the totals.
Numerics only; no measured value is read.

    python3 nuclear/anytime/rproj_e2e.py --threads 1,3 --out OUT.json
"""
import argparse
import json
import os
import platform
import socket
import time

for _v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ.setdefault(_v, "1")

import numpy as np  # noqa: E402

import amt_radius as A  # noqa: E402
import m05prep  # noqa: E402  (on sys.path through amt_radius)
from rproj_bench import best  # noqa: E402
import scale_common as S  # noqa: E402

m05core = A.m05core


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--threads", default="1,3")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    m05, bank = A.module(), A.packet_bank()
    kernel, prep = A.compiled(), A.compiled_prep()
    assert kernel is not None and prep is not None
    tiers = ["c99"] + (["x86_64_v3"] if m05core._has_avx2() else [])
    rows, steps = [], []
    for core in ("40Ca", "56Ni"):
        na, arch, scale = m05core.CORES[core]
        t_centres, x = best(lambda: m05.candidate_architectures(na)[arch][1](scale), most=50)
        st = dict(core=core, centres_s=t_centres,
                  prep_su4_cfg_s=best(lambda: m05.prep_su4_cfg(bank, x), most=20)[0])
        for tier in tiers:
            one = m05prep.RadiusPrep(tier=tier)
            st[f"rprep_{tier}_s"] = best(lambda: one(bank, x), budget=0.5, most=500)[0]
        full = m05.prep_su4_cfg(bank, x)
        lean = prep(bank, x)
        st["charge_radius_s"] = best(lambda: A.charge_radius(lean, 10.0), budget=0.2, most=500)[0]
        steps.append(st)
        print(json.dumps(st), flush=True)
        t_grid = {}
        for label, make in (("T0 identity", lambda: (np.eye(3)[None], np.ones(1))),
                            ("T1 qualifier", lambda: S.grids(core)["qual"]), ("(6,6,6)", lambda: S.euler(6)),
                            ("(16,16,16)", lambda: S.euler(16)), ("(32,32,32)", lambda: S.euler(32))):
            t = time.perf_counter()
            rm, w0 = make()
            t_grid = time.perf_counter() - t
            row = dict(core=core, tier=label, rotations=len(w0), grid_build_once_s=t_grid)
            for th in (int(v) for v in a.threads.split(",")):
                kernel.nthreads = th
                row[f"compiled_t{th}_s"], r = best(
                    lambda: A.radius_only(A.configuration(core, 1.0), rm, w0), most=50)
                row[f"upstream_prep_rproj_t{th}_s"], r_u = best(
                    lambda: A.radius_only(m05.prep_su4_cfg(bank, x), rm, w0), most=20)
            row["numpy_s"], r_np = best(lambda: A.radius_only_numpy(m05.prep_su4_cfg(bank, x), rm, w0),
                                        most=3) if len(w0) <= 8192 else best(
                lambda: S.charge_radius(full, S.radius_point_ms(*m05.prep_su4_cfg(bank, x)[:3], rm, w0)[0]), most=3)
            row.update(r_E_fm=r, diff_upstream_prep_fm=abs(r - r_u), diff_numpy_fm=abs(r - r_np))
            rows.append(row)
            print(json.dumps(row), flush=True)
    env = dict(host=socket.gethostname(), platform=platform.platform(), cpus=os.cpu_count(), load=os.getloadavg(),
               prep=prep.symbol, kernel=kernel.symbol, pin="03af72a",
               time_utc=time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()))
    json.dump(dict(env=env, steps=steps, rows=rows), open(a.out, "w"), indent=1)
    print("wrote", a.out)


if __name__ == "__main__":
    main()
