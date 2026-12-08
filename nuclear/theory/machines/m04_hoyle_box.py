#!/usr/bin/env python3
"""Diagnostic (OURS): box-size stability of the M04 Hoyle Jacobi eigenvalues for the variants
in m04_two_revision.py, from the V_BO curves that run saved (no M04 Hamiltonian re-run).
Light: seconds. Upstream step drho = 12.5/180 fm is kept; only the hyperradial box grows."""
import argparse
import json
import os
import sys
import time

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from m04_two_revision import UPSTREAM, hoyle_solve, load  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", required=True, help="JSON from m04_two_revision.py")
    ap.add_argument("--out", required=True)
    ap.add_argument("--boxes", default="12.5,20,30,40")
    a = ap.parse_args()
    t0 = time.time()
    d = json.load(open(a.run))
    mod = load(UPSTREAM)
    r = np.array(d["r8_h"])
    e2_4 = 4.0 * mod.ALPHA * mod.HBAR_C
    e_4he = d["a7"]["e_4he"]
    raw = {"s": np.array(d["raw_vbo_soldner_minus_2Ealpha"]),
           "h": np.array(d["raw_vbo_helmholtz_minus_2Ealpha"])}
    out = {"run": os.path.basename(a.run), "boxes_fm": [], "variants": {}}
    boxes = [float(x) for x in a.boxes.split(",")]
    out["boxes_fm"] = boxes
    for name, v in d["variants"].items():
        g = "s" if v["gordon"] == "soldner" else "h"
        coul = v["coulomb_shift"]
        v2a = raw[g] - (raw[g][-1] - (e2_4 / r[-1] if coul else 0.0))
        rows = []
        for b in boxes:
            ev = hoyle_solve(mod, r, v2a, e_4he, tuple(v["k_modes"]), v["tail_beyond_12.42"], rho_max=b)
            rows.append([float(x) for x in ev[:4]])
        out["variants"][name] = rows
        print(f"{name:16s} " + " | ".join(f"{b:4.1f}: " + ",".join(f"{x:+.3f}" for x in rr[:3])
                                           for b, rr in zip(boxes, rows)))
    out["wall_s"] = time.time() - t0
    json.dump(out, open(a.out, "w"), indent=1)


if __name__ == "__main__":
    main()
