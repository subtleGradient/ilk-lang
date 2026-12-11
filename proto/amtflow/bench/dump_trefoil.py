#!/usr/bin/env python3
"""Fields through a trefoil reconnection, for testing the core tracker offline (out/trefdump/*.npy, u and w in f16)."""
import sys
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
import solver as S, topo  # noqa: E402
X = topo.torus_knot(n=1440); X /= np.sqrt(((X - X.mean(0)) ** 2).sum(1).mean())
g = S.Grid(192, 2 * np.pi, S.pick_device())
f = S.Flow(g, S.blobs(g, *S.join(S.tube(X + np.pi, 1.0, 0.13))), 1 / 2000)
out = Path("out/trefdump"); out.mkdir(parents=True, exist_ok=True)
def on(f):
    t = float(f.t)
    if t < 0.1 or t > 2.9:
        np.save(out / f"uh{t:05.2f}.npy", f.uh[0].cpu().numpy()); print(t, flush=True)
f.run(9.0, cfl=0.7, every=0.2, on=on)
