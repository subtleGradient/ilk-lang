#!/usr/bin/env python3
"""A trefoil vortex knot in a viscous fluid: does it untie as in the laboratory and in simulations?

Compared with (times t' = t Gamma / rbar^2, rbar the initial rms radius):
  Scheeler, Kleckner, Proment, Kindlmann, Irvine 2014 (arXiv 1404.6513; the knots of Kleckner and Irvine 2013), water, Re 2e4:
    stretches (length x 1.2-1.4), then three reconnections, trefoil -> linked pair (t' = 2.98) -> unlinked (3.23); all by t' ~ 3.3.
    Their Gross-Pitaevskii knots do all three at once and end as two unlinked rings, between t' = 1.8 and 3.9.
  Kerr 2023 (arXiv 2304.07697), Navier-Stokes, Re 2000-24000, three-fold symmetric: reconnection starts t = 3.6-4, ends 5.5-6.
Criteria (OURS, qualitative, fixed before the run): starts as one line with determinant 3; conserved helicity Wr Gamma^2 within
10 % at t = 0; the length grows by > 5 % before the first topology change; that change falls in t' = 1.8-6; afterwards no line is
knotted, and the last well-resolved state is two unlinked loops."""
import argparse, json, platform, sys, time
from pathlib import Path

import numpy as np
import torch

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
import cores, solver as S, topo, prov  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("--n", type=int, default=256); ap.add_argument("--re", type=float, default=2000)
ap.add_argument("--a", type=float, default=0.12); ap.add_argument("--t", type=float, default=7)
ap.add_argument("--box", type=float, default=2 * np.pi); ap.add_argument("--every", type=float, default=0.1)
ap.add_argument("--frac", type=float, default=0.45)
a = ap.parse_args()
dev = S.pick_device()
X = topo.torus_knot(n=1440)
X /= np.sqrt(((X - X.mean(0)) ** 2).sum(1).mean())                  # rbar = 1
g = S.Grid(a.n, a.box, dev)
u = S.blobs(g, *S.join(S.tube(X + a.box / 2, 1.0, a.a)))
f = S.Flow(g, u, 1 / a.re)
out, t0 = [], time.time()


def on(f):
    t = float(f.t.max())
    d = dict(zip(S.DIAGS, f.diag()[0].tolist()))
    core = float(np.sqrt(a.a ** 2 + 4 * t / a.re))
    w = g.phys(g.curl(f.uh) * torch.exp(-g.k2 * (cores.FILTER * a.a) ** 2 / 4))[0].cpu().numpy()      # as cores.core_job does
    T = topo.topology(topo.trace_cores(w, a.box, frac=a.frac, core=a.a, ref=1 / np.pi / (core ** 2 + (cores.FILTER * a.a) ** 2)), a.box, lam=a.a / 2)
    out.append(dict(t=t, **d, topo=T))
    print(f"t {t:5.2f}  wmax {d['w_max']:6.1f}  Z {d['enstrophy']*a.box**3:7.2f}  H {d['helicity']*a.box**3:6.3f}  Hc {T['centreline_helicity']:6.3f}  "
          f"len {T['length']:6.2f}  lines {[(l.get('det'), round(l.get('length', 0), 1)) if l['closed'] else 'open' for l in T['lines']]}  "
          f"lk {[x[2] for x in T['linking']]}  {time.time()-t0:.0f} s", flush=True)


on(f)
f.run(a.t, cfl=0.8, every=a.every, on=on)
knot = lambda T: T["n"] == 1 and T["n_closed"] == 1 and T["lines"][0].get("det") == 3
first = next((i for i, r in enumerate(out) if i and not knot(r["topo"])), None)
L0, H0 = out[0]["topo"]["length"], out[0]["helicity"] * a.box ** 3
two = [r["t"] for r in out if r["topo"]["n_closed"] == 2 == r["topo"]["n"] and all(l.get("det") == 1 for l in r["topo"]["lines"])
       and all(abs(x[2]) < 0.2 for x in r["topo"]["linking"])]
res = dict(N=a.n, Re=a.re, core=a.a, core_cells=a.a / g.dx, starts_as_trefoil=knot(out[0]["topo"]), H0=H0, writhe0=out[0]["topo"]["centreline_helicity"],
           t_first_change=None if first is None else out[first]["t"], stretch_before=max(r["topo"]["length"] for r in out[:first]) / L0,
           t_two_unlinked_rings=two, w_max_peak=max(r["w_max"] for r in out), steps=f.steps, seconds=time.time() - t0)
ok = bool(res["starts_as_trefoil"] and abs(abs(H0) / abs(res["writhe0"]) - 1) < 0.1 and first is not None and 1.8 <= out[first]["t"] <= 6
          and res["stretch_before"] > 1.05 and len(two) >= 3)
print(res, "PASS" if ok else "FAIL")
prov.write(HERE / "receipts" / f"trefoil-re{a.re:.0f}-n{a.n}-{platform.node().split('.')[0]}.json",
           dict(args=vars(a), result=res, criteria=__doc__, passed=ok, series=out), dev)
