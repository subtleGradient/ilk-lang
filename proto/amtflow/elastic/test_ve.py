"""ve.py against exact answers: homogeneous flows, frozen Kolmogorov shear, and the energy exchange of the coupled system."""
import math, sys
from pathlib import Path
import torch
sys.path.insert(0, str(Path(__file__).resolve().parent))
from ve import *

def homogeneous(kind, scheme, G, tr, T_, n=4000, d=3):
    g = Box(d, 4); law = Law(kind, 1.0, tr, scheme)
    S = rest(law, g, (1,) * d); GG = [[torch.full((1,) * d, float(G[i][j]), dtype=torch.float64) for j in range(d)] for i in range(d)]
    h = T_ / n
    for _ in range(n):
        a = local_rate(law, g, S, GG); b = local_rate(law, g, S + h / 2 * a, GG); c = local_rate(law, g, S + h / 2 * b, GG); e = local_rate(law, g, S + h * c, GG)
        S = S + h / 6 * (a + 2 * b + 2 * c + e)
    s = stress(law, g, S).reshape(-1); return {p: float(s[g.ix[p]]) for p in g.sy}

def main():
    Wi, tr, t = 5.0, 2.0, 3.0; gd = Wi / tr; z = math.exp(-t / tr)
    sh = [[0, gd, 0], [0, 0, 0], [0, 0, 0]]
    ex = dict(ucm={(0, 1): Wi * (1 - z), (0, 0): 2 * Wi ** 2 * (1 - z * (1 + t / tr)), (1, 1): 0.0},
              alm={(0, 1): Wi * (1 - z), (0, 0): 0.0, (1, 1): -2 * Wi ** 2 * (1 - z * (1 + t / tr))})
    c, s = math.cos(gd * t), math.sin(gd * t); q = 1 / (1 + Wi ** 2)                     # corotational start-up shear
    ex["jau"] = {(0, 1): Wi * q * (1 - z * (c - Wi * s)), (0, 0): Wi ** 2 * q * (1 - z * (c + s / Wi))}
    ex["mat"] = {(0, 1): Wi * (1 - z), (0, 0): 0.0}
    worst = 0
    for k, sc in (("ucm", "tau"), ("ucm", "sqrt"), ("ucm", "log"), ("alm", "tau"), ("alm", "sqrt"), ("alm", "log"), ("jau", "tau"), ("mat", "tau")):
        r = homogeneous(k, sc, sh, tr, t); e = max(abs(r[p] - v) / (1 + abs(v)) for p, v in ex[k].items()); worst = max(worst, e); print(f"start-up shear Wi 5  {k:4s} {sc:5s} error {e:.1e}")
        for W in (0.3, 2.0):
            ed = W / tr; r = homogeneous(k, sc, [[ed, 0, 0], [0, -ed / 2, 0], [0, 0, -ed / 2]], tr, t)
            f = lambda a: a / (a - 1 / tr) * (math.exp((a - 1 / tr) * t) - 1) if k in ("ucm", "alm") else a * tr * (1 - z)      # s/mu along an axis stretched at rate a/2
            v = {"ucm": (f(2 * ed), f(-ed)), "alm": (-f(-2 * ed), -f(ed))}.get(k, (f(2 * ed), f(-ed)))
            e = max(abs(r[0, 0] / v[0] - 1), abs(r[1, 1] / v[1] - 1)); worst = max(worst, e); print(f"uniaxial extension Wi {W}  {k:4s} {sc:5s} error {e:.1e}   stress {r[0,0]:.4g}, {r[1,1]:.4g} mu")
    # coupled, random smooth state: the exchange between K and E_el must cancel (no relaxation, no viscosity)
    for d, N in ((2, 24), (3, 16)):
        g = Box(d, N); gen = torch.Generator().manual_seed(1); rnd = lambda m: g.ph(g.sp(torch.randn(m, *(N,) * d, dtype=torch.float64, generator=gen)) * torch.exp(-g.k2 / 6))
        for k, sc in (("ucm", "tau"), ("ucm", "sqrt"), ("alm", "sqrt"), ("jau", "tau"), ("mat", "tau"), ("lin", "tau")):
            law = Law(k, 0.7, 1e30, sc); S = rest(law, g, (N,) * d) + rnd(len(g.sy)); f = Flow(g, rnd(d), law, S=S)
            a, b = f.rhs(f.uh, f.Sh); dK = float(g.ip(f.uh, a))
            dE = float(g.ip(f.Sh, f._dbl(b))) * (law.mu if sc == "sqrt" else 1 / (2 * law.mu)) if (sc == "sqrt" or not law.conf) else 0.5 * law.mu * sum(float(b[(g.ix[i, i],) + (0,) * d].real) for i in range(d))
            worst = max(worst, abs(dK + dE) / abs(dK)); print(f"{d}D exchange {k:4s} {sc:5s} dK {dK:+.3e}  residual {abs(dK + dE) / abs(dK):.1e}")
    # the same 3D flow by the three schemes, started from rest: they must agree as the grid allows
    for k in ("ucm", "alm"):
        pk = []
        for N in (24, 32):
            out = []
            for sc in ("tau", "sqrt", "log"):
                g = Box(3, N); x, y, z = g.x; o = 0 * (x + y + z)
                f = Flow(g, torch.stack([torch.sin(x) * torch.cos(y) * torch.cos(z) + o, -torch.cos(x) * torch.sin(y) * torch.cos(z) + o, 0.3 * torch.sin(x + y) + o]), Law(k, 0.2, 1.0, sc), nu=0.02)
                f.run(0.6); out.append(f.look())
            d = {a: max(abs(o[a] / out[0][a] - 1) for o in out) for a in ("K", "E_el", "smax")}; pk.append(d); print(f"3D {k} N {N}: the three schemes differ by", {a: f"{v:.1e}" for a, v in d.items()}, flush=True)
        assert pk[1]["K"] < 1e-5 and pk[1]["E_el"] < 1e-5 and pk[1]["smax"] < 0.6 * pk[0]["smax"]        # a peak is a grid-point value: it only converges
    print("worst", worst); assert worst < 1e-8

if __name__ == "__main__":
    main()
