#!/usr/bin/env python3
"""Random cases like the spec's crun \\ev line: native against the oracle, per case, with the modes, the steps and the death codes, so that a mismatch can be read."""
import sys
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent / "amtline.ilk"), str(HERE.parent / "amtstream")]
import hooks, lines  # noqa: E402
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
n = int(sys.argv[2]) if len(sys.argv) > 2 else 40
lo, hi = (float(sys.argv[3]), float(sys.argv[4])) if len(sys.argv) > 4 else (0.4, 0.8)
rows = []
for c in range(n):
    B, N, R = int(rng.choice([1, 3, 4, 5])), int(rng.choice([24, 40])), 5
    m = dict(press=int(rng.integers(3)), load=int(rng.integers(4)), test=int(rng.integers(5)), broken=int(rng.integers(7)), mzero=int(rng.integers(2)))
    pcv = rng.uniform(0.4, 0.6, B).astype(np.float32); law = rng.uniform(0.4, 0.9, B * 7).astype(np.float32); alp = rng.uniform(0.005, 0.01, B).astype(np.float32); clv = rng.uniform(0.05, 0.15, B).astype(np.float32)
    geo = rng.uniform(0.5, 2.0, B * 2).astype(np.float32); ro = rng.uniform(5, 1000, B).astype(np.float32)
    tm = rng.uniform(0.0, 6.0, B * R).astype(np.float32)
    got_r, got_s = lines.call_crun((pcv, law, alp, clv, geo, ro, tm), B, N, N // 4, R, tuple(m.values()), 300, regularized=True)
    want_r, want_s = hooks.k_crun(*(np.asarray(x, np.float64) for x in (pcv, law, alp, clv, geo, ro, tm)), B, N, N // 4, R, *m.values(), 300)
    want_r, want_s = want_r.reshape(B, R + 1, hooks.NC), want_s.reshape(B, -1)
    d = np.abs(got_r - want_r) / (np.abs(want_r).max(axis=(1, 2), keepdims=True) + 1e-300); ds = np.abs(got_s - want_s) / (np.abs(want_s).max(axis=1, keepdims=True) + 1e-300)
    err = max(np.nanmax(d), np.nanmax(ds)) if np.isfinite(d).all() and np.isfinite(ds).all() else np.inf
    if err > 1e-9:
        core = hooks._core1d()
        for b in range(B):
            import math, traceback
            L = core.Law(press=hooks.PRESS[m['press']], pc=float(pcv[b]), load=hooks.LOAD[m['load']], test=hooks.TEST[m['test']], de=float(law[7*b]), tresca_k=float(law[7*b+1]), broken=hooks.BROKEN[m['broken']],
                         heal=float(law[7*b+2]), tr=float(law[7*b+3]), place=float(law[7*b+4]), mu=float(law[7*b+5]), alpha=float(alp[b]), cq=float(law[7*b+6]), cl=float(clv[b]))
            r = core.Run(L, float(geo[2*b]), gamma_factor=float(geo[2*b+1]), N=N, n0=N // 4, rout=float(ro[b]), mu_zero=bool(m['mzero']), strict=False)
            try:
                for i in range(1, R):
                    while r.t < float(tm[b*R+i]) - 1e-9:
                        r.step(t_end=float(tm[b*R+i]))
                        if r.steps > 300: break
            except Exception as e:  # noqa: BLE001
                print("  oracle run", b, "raised", repr(e)[:100], "at t", r.t, "steps", r.steps)
    rows.append((err, c, B, N, m, want_r[:, R, 1].tolist(), got_r[:, R, 1].tolist(), want_r[:, R, 0].tolist(), got_r[:, R, 0].tolist()))
for r in sorted(rows, key=lambda r: -r[0])[:10]:
    print(f"err {r[0]:.1e} case {r[1]} B{r[2]} N{r[3]} {r[4]} dead {r[5]}/{r[6]} steps {r[7]}/{r[8]}")
print("cases above 1e-9:", sum(r[0] > 1e-9 for r in rows), "of", len(rows), "; median", np.median([r[0] for r in rows]))
