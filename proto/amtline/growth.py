#!/usr/bin/env python3
"""Is a native-vs-numpy difference rounding noise growing, or a different formula? Relative error of each series at every record, for one job,
and numpy against itself with the last bit of one parameter changed (noise of the same size)."""
import sys
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent / "amtflow" / "cavity"), str(HERE.parent / "amtstream")]
import compare, lines, rung0b, radial as R  # noqa: E402
jid, T = sys.argv[1], float(sys.argv[2])
j = next(j for j in rung0b.jobs() if j["id"] == jid)
rows, s, _ = compare.numpy_run(j, T, 0.25, True)
nat = lines.run([j], T=T, every=0.25, regularized=True)[0]
j2 = dict(j, a=float(np.nextafter(np.float32(j["a"]), np.float32(1))))          # one float32 ulp more (7e-8 relative)
rows2, _, _ = compare.numpy_run(j2, T, 0.25, True)
for k in ("a", "L_wall", "lost", "E_swirl"):
    x = np.array([r.get(k, 0.0) for r in rows]); y = nat[k]; z = np.array([r.get(k, 0.0) for r in rows2])
    sc = np.abs(x).max() + 1e-300
    print(k.ljust(8), "native vs numpy :", " ".join(f"{abs(a - b) / sc:.0e}" for a, b in zip(x[::2], y[::2])))
    print(" " * 8, "1 ulp of a0    :", " ".join(f"{abs(a - b) / sc:.0e}" for a, b in zip(x[::2], z[::2])))
