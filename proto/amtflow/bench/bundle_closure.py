#!/usr/bin/env python3
"""A-004: what X_tw changes at t = 0, as a function of how the ring of strands closes. No flow is computed here: only
curves, linking numbers and the initial fields (float64, CPU)."""
import sys
from pathlib import Path
import numpy as np, torch
HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
import nucleon as NU, prov, solver as S
g = S.Grid(int(sys.argv[1]) if len(sys.argv) > 1 else 144, 4.0, "cpu", torch.float64)
nrm = lambda q: float(((q.real ** 2 + q.imag ** 2) * g.wt).sum().sqrt())
def field(k, tw, eta, ring, close):
    M = NU.mass(k); L = NU.L_P if k == "p" else NU.L_N
    X = NU.trefoil(NU.B_P if k == "p" else NU.B_N); X = X * (L / NU.length(X)) + 2.0
    P, A, a, q = NU.bundle(X, NU.gamma(M), NU.r_t(M), tw, eta, ring, close)
    uh = S.blobs(g, P[None], A[None], a[None]); wh = g.curl(uh)
    return wh, q, float(S.diag(g, uh)[0, 2]) * g.L ** 3 / NU.gamma(M) ** 2
rows = []
for ring, close in ((6, 2), (6, 6), (12, 12)):
    for k, o in (("n", "p"), ("p", "n")):
        w0, q0, h0 = field(k, NU.TW[k], NU.ETA[k], ring, close)
        w1, q1, h1 = field(k, NU.TW[o], NU.ETA[k], ring, close)
        r = dict(knot=k, ring=ring, closes_at=f"1/{close}", asked_own=NU.TW[k], asked_swap=NU.TW[o], Tw_own=q0["Tw"], Tw_swap=q1["Tw"], Lk_own=q0["Lk_rib"], Lk_swap=q1["Lk_rib"],
                 rel_L2_vorticity_difference=nrm(w1 - w0) / nrm(w0), dH_over_G2=h1 - h0)
        if ring == 12:
            w6, _, _ = field(k, NU.TW[k], NU.ETA[k], 6, 2)
            r["own_value_12_vs_6_strands_rel_L2"] = nrm(w0 - w6) / nrm(w6)
        rows.append(r); print({a: (round(b, 5) if isinstance(b, float) else b) for a, b in r.items()}, flush=True)
ok = all(r["rel_L2_vorticity_difference"] < 1e-12 for r in rows if r["closes_at"] == "1/2") and all(
    r["rel_L2_vorticity_difference"] > 0.01 and abs(r["Tw_own"] - r["asked_own"]) < 0.01 and abs(r["Tw_swap"] - r["asked_swap"]) < 0.01 for r in rows if r["ring"] == 12)
print("PASS" if ok else "FAIL")
prov.write(HERE / "receipts" / "bundle-closure.json", dict(rows=rows, passed=bool(ok), grid=g.N, criterion="12 strands: both twists within 0.01 turn of the asked value, and the swapped field differs by > 1 % (L2 of vorticity); 6 strands at half-integer closure: identical"), torch.device("cpu"))
