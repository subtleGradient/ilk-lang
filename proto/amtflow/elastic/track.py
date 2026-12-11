#!/usr/bin/env python3
"""track.py TAG N: core lines of the snapshots knot.py left, with the campaign's tracker (cores.core_job, settings unchanged)."""
import math, sys
from pathlib import Path
import numpy as np, torch
HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent / "amt")]
import cores, solver as CS
from cases import TAU0, save
tag, N = sys.argv[1], int(sys.argv[2]); rows = []
for p in sorted((HERE.parent / "out").glob(f"snap-{tag}-{N}-*.npz")):
    z = np.load(p); g = CS.Grid(N, float(z["L"]), "cpu"); uh = torch.as_tensor(z["uh"])[None]; sig, Gam = float(z["sig"]), float(z["Gam"])
    wh = g.curl(uh); wm = float((g.phys(wh) ** 2).sum(1).max().sqrt())
    a = np.concatenate([g.phys(q)[0].numpy() for q in (uh, wh, wh * torch.exp(-g.k2 * (cores.FILTER * sig) ** 2 / 4))])
    # the width a core has spread to, from the peak vorticity itself (no constant viscosity here to predict it)
    v = cores.core_job(a, g.L, sig, Gam, 0.05 * float(z["w0"]), max(sig, sig * math.sqrt(float(z["w0"]) / wm)))["values"]
    rows.append(dict(t_tau0=float(z["t"]) / TAU0, wmax_over_w0=wm / float(z["w0"]), **v)); print(tag, {k: (round(float(x), 3)) for k, x in rows[-1].items()}, flush=True)
save(f"track-{tag}-{N}", rows)
