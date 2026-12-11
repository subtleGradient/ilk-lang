import sys, time
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent.parent / "amtline.ilk")]
import hooks
rng = np.random.default_rng(3)
for press in range(3):
  for broken in range(7):
    B, N = 2, 40
    R = 6
    law = np.tile([0.5, 1.0, 1.0, 0.0, 1.0, 0.0, 1.0, 1 / 137.036, 1.0, 0.1], (B, 1)); law[:, 8] = 1.0
    geo = np.array([[0.3, 1.0, 1000.0, 0], [3.0, 1.0, 1000.0, 0]])
    T = 2 * np.pi * geo[:, 0] / 1.3
    tm = np.stack([np.arange(R) * 0.1 * t for t in T], 0)
    t0 = time.time()
    rec, st = hooks.k_crun(law, geo, tm, B, N, 2, R, press, 0, 0, broken, 0, 100000)
    rec = rec.reshape(B, R + 1, hooks.NC)
    print(press, broken, f"{time.time() - t0:.1f}s", "steps", rec[:, R, 0], "dead", rec[:, R, 1], "nrec", rec[:, R, 2], "G end", [rec[b, int(rec[b, R, 2]) - 1, 2] for b in range(B)])
