#!/usr/bin/env python3
"""Why p_med differs from n (PREREG 7.3 negative control). p_med is n with every length and Gamma times lam = M_n/M_p = 1.00138,
so at M0 (nu = Gamma/Re) Navier-Stokes maps one onto the other exactly: x -> lam x, t -> lam t, u -> u. The campaign keeps the box
and the grid fixed, which breaks that. Three runs, same N, same CFL, sampled at the same scaled times:
  n in box 4 ; p_med in box 4 lam (must equal n to round-off in scaled units) ; p_med in box 4 (the campaign's).
Scaled scalars: E/lam^3, Z/lam, H/lam^2, w_max lam, d_min/lam, Wr. Nothing here feeds a verdict."""
import math, sys
from pathlib import Path
import numpy as np, torch
HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
import cores, measure as M, nucleon as NU, prov, solver as S
N, SEED = int(sys.argv[1]) if len(sys.argv) > 1 else 192, 1
dev, lam = S.pick_device(), NU.M_N / NU.M_P
def go(ic, box, sc):
    k = NU.build(ic, seed=SEED, box=box); g = S.Grid(N, box, dev); nu = k["Gamma"] / 2000
    f = S.Flow(g, S.blobs(g, *(q[None] for q in k["w"])), nu); w0 = float((g.phys(g.curl(f.uh)) ** 2).sum(1).max().sqrt())
    m = M.Meter(g, 30.0 / sc, w0, k["X0"].mean(0)); out = []
    for i in range(15):
        if i: f.run(0.5 * i * NU.TAU0 * sc, cfl=0.5)
        v, _ = m.sample(f); wh = g.curl(f.uh); sg = k["sigma"]
        a = np.concatenate([g.phys(q)[0].cpu().numpy() for q in (f.uh, wh, wh * torch.exp(-g.k2 * (cores.FILTER * sg) ** 2 / 4))])
        c = cores.core_job(a, box, sg, k["Gamma"], 0.05 * w0, math.sqrt(sg ** 2 + 4 * nu * float(f.t)))["values"]
        out.append(dict(t=0.5 * i, E=v["E"] / sc ** 3, Z=v["Z"] / sc, H=v["H"] / sc ** 2, wmax=v["wmax"] * sc, dmin=c["dmin"] / sc, Wr=c["Wr"], ncomp=c["ncomp"], adet=c["adet"]))
    return out
R = {"n, box 4": go("n", 4.0, 1.0), "p_med, box 4 lam": go("p_med", 4.0 * lam, lam), "p_med, box 4": go("p_med", 4.0, lam)}
K = ("E", "Z", "H", "wmax", "dmin", "Wr")
rel = lambda a, b: {k: abs(a[k] / b[k] - 1) for k in K}
res = []
for a, b, c in zip(*R.values()):
    r = dict(t=a["t"], scaled_box=rel(b, a), fixed_box=rel(c, a), ncomp=[a["ncomp"], b["ncomp"], c["ncomp"]], adet=[a["adet"], b["adet"], c["adet"]]); res.append(r)
    print(f"{r['t']:4.1f}  scaled box " + " ".join(f"{k} {r['scaled_box'][k]:.1e}" for k in K) + "  | fixed box " + " ".join(f"{k} {r['fixed_box'][k]:.1e}" for k in K), r["ncomp"], r["adet"], flush=True)
prov.write(HERE / "receipts" / f"similarity-pmed-n{N}.json", dict(N=N, seed=SEED, lam=lam, rows=res, runs=R), dev)
