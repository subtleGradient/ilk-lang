#!/usr/bin/env python3
"""Re-track stored runs with tracker v2 (and v1, to show the replay is the stored tracker) from `u_trk` (velocity, 80^3, every
0.25 tau0). Writes nothing into the streams: a JSON receipt of Gc and dmin per time, v1 and v2, beside the stored values.
u_trk is the low-resolution field the tracker is not run on in the campaign (it filters the 192^3 vorticity), so v1 on u_trk
reproduces the stored numbers only to the resolution difference: the comparison that matters is v1 against v2 on the same field.
    python3 retrack.py STREAMS OUT.json RUN [RUN ...]"""
import json
import os
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent), str(HERE.parent.parent / "amtstream")]
import amtstream as ams  # noqa: E402
import cores  # noqa: E402
import mirror_t0 as M0  # noqa: E402

TAU0 = 0.37758


def track(u, sig, Gam, version):
    cores.TRACKER = version
    w = M0.vort(u)
    f = np.concatenate([u, w, M0.filt(w, sig)]).astype(np.float32)
    v = cores.core_job(f, M0.L, sig, Gam, 1e9, sig)["values"]
    return {k: (None if v[k] != v[k] else float(v[k])) for k in ("Gc", "dmin", "adet", "ncomp", "Wr")}


if __name__ == "__main__":
    root, out, runs = Path(sys.argv[1]).expanduser(), Path(sys.argv[2]), sys.argv[3:]
    res = {}
    for rid in runs:
        r = ams.open_run(root / rid)
        ic = r.meta["params"]["ic_params"]
        sig, Gam = float(ic["sigma_core_fm"]), float(ic["Gamma"])
        recs = r.records("field", "u_trk")
        sc = r.scalars()
        rows = []
        for rec in recs:
            t = rec.t / TAU0
            u = rec.array().astype(np.float64)
            i = int(np.argmin(abs(sc["t"] / TAU0 - t)))
            rows.append({"t_tau0": round(t, 3), "stored": {k: float(sc[k][i]) for k in ("Gc", "dmin")},
                         "v1": track(u, sig, Gam, "v1"), "v2": track(u, sig, Gam, "v2")})
        res[rid] = rows
        print(rid, len(rows), "frames", flush=True)
    out.write_text(json.dumps(res, indent=1))
