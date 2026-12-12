#!/usr/bin/env python3
"""Is the fading of a knot at A2 just shear waves? With every nonlinear term dropped, his Maxwell medium obeys the telegraph equation
u'' + u'/t_r = v_s^2 lap u, mode by mode: solved exactly from the same initial spectrum, no parameter. Compared with the full runs."""
import json, math, sys
import numpy as np, torch
from knot import *  # noqa
from strict import IDENTITY

def response(a, d, t):
    """Telegraph multiplier; sinh(d t)/d has the exact limit t at d = 0."""
    quotient = torch.sinh(d * t) / torch.where(d == 0, 1, d)
    return (math.exp(-a * t) * (torch.cosh(d * t) + a * torch.where(d == 0, t, quotient))).real

def curve(ic_name, ts, N=96, L=4.0):
    ic = NU.build(ic_name, amp="A2", box=L); g = Box(3, N, L); u = velocity(ic, N, L, "cpu", torch.float64); uh = g.proj(g.sp(u))
    e = 0.5 * (uh.real ** 2 + uh.imag ** 2).sum(0) * g.wt; w = [1j * g.k[j] * uh[i] - 1j * g.k[i] * uh[j] for i, j in ((0, 1), (0, 2), (1, 2))]
    a = 1 / (2 * RE); d = (a * a - ALPHA * g.k2).to(torch.complex128).sqrt(); out = []; w0 = None
    for t in ts:
        q = response(a, d, t)
        wm = float(sum(g.ph(x * q) ** 2 for x in w).max().sqrt())
        if w0 is None:
            w0 = wm
        out.append((float((e * q * q).sum()), wm / w0 if w0 else math.nan))
    return out
if __name__ == "__main__":
    rows = []
    for k in ("n", "p"):
        row = json.loads((HERE / "receipts" / f"knot-{k}-a2-b0-alm-{IDENTITY}.json").read_text())["rows"][0]
        if row.get("partial") or row.get("unresolved") or row.get("blowup"):
            raise SystemExit("incomplete knot diagnostic")
        r = row["series"]; c = curve(k, [v["t"] for v in r])
        for v, (K, w) in zip(r, c):
            rows.append(dict(ic=k, t_tau0=v["t"] / TAU0, K_over_K0_full=v["K"] / r[0]["K"], K_over_K0_waves=K / c[0][0], wmax_full=v["wmax"] / r[0]["wmax"], wmax_waves=w)); print({a: (round(b, 4) if not isinstance(b, str) else b) for a, b in rows[-1].items()}, flush=True)
    save("telegraph", rows)
