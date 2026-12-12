#!/usr/bin/env python3
"""Random cases like the spec's \\ev line, native against the law, with each case's modes and relative error: where does 1e-9 fail, and why."""
import sys
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent / "amtline.ilk"), str(HERE.parent / "amtstream")]
import hooks, lines  # noqa: E402
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 5)
n = int(sys.argv[2]) if len(sys.argv) > 2 else 60
lo, hi = (float(sys.argv[3]), float(sys.argv[4])) if len(sys.argv) > 4 else (0.1, 0.4)
tlo, thi = (float(sys.argv[5]), float(sys.argv[6])) if len(sys.argv) > 6 else (0.5, 2.0)
rows = []
for c in range(n):
    B, N = int(rng.choice([1, 3, 4, 5])), int(rng.choice([40, 64]))
    m = dict(law=int(rng.integers(7)), hold=int(rng.integers(3)), kind=int(rng.integers(2)), wall=int(rng.integers(2)), face=int(rng.integers(3)), prof=int(rng.integers(2)))
    phys = rng.uniform(lo, hi, B * 8).astype(np.float32); drv = rng.uniform(0.02, 0.4, B * 3).astype(np.float32); cfl = rng.uniform(0.2, 0.5, B).astype(np.float32)
    tm = rng.uniform(tlo, thi, B * 2).astype(np.float32); ro = rng.uniform(5, 15, B).astype(np.float32); R = 6
    got = lines.call((phys, drv, cfl, tm, ro), B, N, N // 4, R, tuple(m.values()), 100000, regularized=True)
    want = hooks.k_lrun(*(np.asarray(x, np.float64) for x in (phys, drv, cfl, tm, ro)), B, N, N // 4, R, *m.values(), 100000).reshape(B, R + 1, 16)
    ph2 = phys.copy(); ph2[0::8] = np.nextafter(ph2[0::8], np.float32(1))
    want2 = hooks.k_lrun(*(np.asarray(x, np.float64) for x in (ph2, drv, cfl, tm, ro)), B, N, N // 4, R, *m.values(), 100000).reshape(B, R + 1, 16)
    sens = (np.abs(want2 - want) / (np.abs(want).max(axis=1, keepdims=True) + 1e-300)).max()
    d = np.abs(got - want); err = (d / (np.abs(want).max(axis=1, keepdims=True) + 1e-300)).max()
    steps = (int(want[:, R, 0].sum()), int(got[:, R, 0].sum())); dead = (want[:, R, 1].tolist(), got[:, R, 1].tolist())
    rows.append((err, c, B, N, m, steps, dead, sens))
for r in sorted(rows, key=lambda r: -r[0])[:12]:
    print(f"err {r[0]:.1e} sens {r[7]:.1e} case {r[1]} B{r[2]} N{r[3]} {r[4]} steps {r[5]} dead {r[6]}")
good = [r for r in rows if r[7] < 1e-6]
print("well-conditioned (a0 +1 ulp moves the numpy series < 1e-6):", len(good), "of", len(rows), "; their worst native error", max(r[0] for r in good))
print("cases above 1e-9:", sum(r[0] > 1e-9 for r in rows), "of", len(rows), "; median", np.median([r[0] for r in rows]))
