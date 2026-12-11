#!/usr/bin/env python3
"""Taylor-Green vortex, Re 1600, against the 512^3 spectral DNS of the High-Order CFD Workshop (case C3.5 / WS1).

Reference series: data/tgv_re1600_spectral512.dat (time, energy, -dE/dt, enstrophy; volume means), taken from the
arXiv source of 2505.22480. Peak there: 0.0128575 at t = 8.97. The workshop accepts 256^3 as its finest grid and sets
no numeric tolerance; ours, fixed before the run: peak dissipation within 2 %, peak time within 0.1, and the L2 error of
eps(t) over 0..t_end within 2 % (the spread between well-resolved codes in the workshop's plots is of this order)."""
import argparse, platform, sys, time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
import solver as S, prov  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("--n", type=int, default=256); ap.add_argument("--t", type=float, default=20)
ap.add_argument("--cfl", type=float, default=0.8)
a = ap.parse_args()
dev = S.pick_device()
g = S.Grid(a.n, device=dev)
nu = 1 / 1600
f = S.Flow(g, S.taylor_green(g), nu)
rows, t0 = [], time.time()


def rec(f):
    d = f.diag()[0].tolist()
    rows.append([float(f.t.max())] + d)
    if len(rows) % 20 == 1:
        print(f"t {rows[-1][0]:6.2f}  E {d[0]:.6f}  eps {2*nu*d[1]:.6f}  wmax {d[3]:.1f}  steps {f.steps}  {time.time()-t0:.0f} s", flush=True)


rec(f)
f.run(a.t, cfl=a.cfl, every=0.1, on=rec)
R = np.array(rows)
ref = np.loadtxt(HERE / "data" / "tgv_re1600_spectral512.dat")
t, eps = R[:, 0], 2 * nu * R[:, 2]
m = t <= ref[-1, 0]
re, rE = np.interp(t[m], ref[:, 0], ref[:, 2]), np.interp(t[m], ref[:, 0], ref[:, 1])
i = int(eps.argmax())
p = np.polyfit(t[i - 2:i + 3], eps[i - 2:i + 3], 2)                       # peak between samples
tp = -p[1] / 2 / p[0]
ep = np.polyval(p, tp)
dEdt = -np.gradient(R[:, 1], t)
res = dict(N=a.n, kmax_eta_min=float(g.K * (nu ** 3 / eps.max()) ** 0.25), steps=f.steps, seconds=time.time() - t0,
           peak=ep, peak_t=tp, ref_peak=float(ref[:, 2].max()), ref_peak_t=float(ref[ref[:, 2].argmax(), 0]),
           peak_rel_err=ep / ref[:, 2].max() - 1, peak_t_err=tp - ref[ref[:, 2].argmax(), 0],
           eps_L2_rel=float(np.sqrt(((eps[m] - re) ** 2).sum() / (re ** 2).sum())),
           E_max_rel=float(abs(R[m, 1] / rE - 1).max()),
           budget_L2_rel=float(np.sqrt(((dEdt - eps)[2:-2] ** 2).sum() / (eps[2:-2] ** 2).sum())),
           helicity_abs_max=float(abs(R[:, 3]).max()))
tol = dict(peak_rel_err=0.02, peak_t_err=0.1, eps_L2_rel=0.02)
ok = all(abs(res[k]) <= v for k, v in tol.items())
print(res, "PASS" if ok else "FAIL")
prov.write(HERE / "receipts" / f"tgv-{a.n}-{platform.node().split('.')[0]}.json",
           dict(result=res, tolerance=tol, tolerance_source="OURS, fixed before the run; see bench/tgv.py", passed=ok,
                columns=["t"] + S.DIAGS, series=[[round(x, 9) for x in r] for r in rows]), dev)
