#!/usr/bin/env python3
"""Paper check of the sheath survivor on closed loops (CAVITY-LEDGER.md, CA-5). Where does Gamma = h/M, read as a flow of material,
yield his medium around a ring and around his n and p trefoils?

    python cavity/sheath.py --regularized         -> receipts/diagnostic/sheath.json

Velocity: Biot-Savart of the centre line, u = Gamma/4pi sum T ds x (x - X)/|x - X|^3 (2000 points; the nearest medium is r_t away, far
more than ds). Medium only where the distance to the centre line exceeds r_t. alpha_s^2: (i) 1 - |u|^2/v_s^2; (ii) 1 - u_par^2/c^2 - u_perp^2/v_s^2
with u_par along the nearest strand; (iii) 1 - |u|^2/c^2, all of the irrotational exterior flow as dh (added after (i) and (ii) were seen,
because SHATTER-PLAN's axiom A4 implies it)."""
import json
import math
import sys
from pathlib import Path

import numpy as np
from scipy import ndimage
from scipy.signal import argrelmin

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent)]
import nucleon as NU  # noqa: E402
from historical import REPLAY, replay_args

C, VS = 1.0, NU.VS


def resample(X, n=2000):
    X = np.asarray(X, float); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(np.vstack([X, X[:1]]), axis=0), axis=1))]
    t = np.linspace(0, s[-1], n, endpoint=False); Y = np.stack([np.interp(t, s, np.r_[X[:, i], X[0, i]]) for i in range(3)], 1)
    return Y, s[-1]


def field(P, X, Gam, chunk=20000):
    """velocity, distance to the centre line and tangent of the nearest point, at points P [n, 3]"""
    T = (np.roll(X, -1, 0) - np.roll(X, 1, 0)) / 2
    U, D, Tn = np.empty_like(P), np.empty(len(P)), np.empty_like(P)
    for i in range(0, len(P), chunk):
        R = P[i:i + chunk, None] - X[None]; d2 = (R ** 2).sum(-1)
        U[i:i + chunk] = Gam / (4 * math.pi) * (np.cross(T[None], R) / d2[..., None] ** 1.5).sum(1)
        j = d2.argmin(1); D[i:i + chunk] = np.sqrt(d2[np.arange(len(j)), j]); Tn[i:i + chunk] = T[j] / np.linalg.norm(T[j], axis=1)[:, None]
    return U, D, Tn


def alpha2(U, Tn):
    up = (U * Tn).sum(1); u2 = (U ** 2).sum(1)
    return 1 - u2 / VS ** 2, 1 - up ** 2 / C ** 2 - (u2 - up ** 2) / VS ** 2, 1 - u2 / C ** 2      # (iii): the exterior is irrotational, so all of it is dh (SHATTER-PLAN A4, L2)


def check_line():
    X = np.stack([np.zeros(4001), np.zeros(4001), np.linspace(-200, 200, 4001)], 1)
    Gam = 2 * math.pi * NU.HBARC / NU.M_N; T = np.diff(X, axis=0); M = (X[1:] + X[:-1]) / 2
    r = np.linspace(1.0, 4.0, 3001); P = np.stack([r, 0 * r, 0 * r], 1); R = P[:, None] - M[None]
    u = np.linalg.norm(Gam / (4 * math.pi) * (np.cross(T[None], R) / ((R ** 2).sum(-1)[..., None]) ** 1.5).sum(1), axis=1)
    ry = r[np.nonzero(u > VS)[0][-1]]; ex = Gam / (2 * math.pi * VS); print(f"line check: yields to {ry:.4f} fm, exact {ex:.4f}"); assert abs(ry / ex - 1) < 0.02
    return ry


def gaps(X, rt, L):
    """local closest approaches between distant parts of the curve: (i, j, centre distance)"""
    n = len(X); D = np.linalg.norm(X[:, None] - X[None], axis=-1); s = np.arange(n) * L / n
    arc = np.abs(s[:, None] - s[None]); arc = np.minimum(arc, L - arc); D[(arc < 4 * rt + 0.6 * np.pi * rt) | (D > 0.7 * arc)] = np.inf     # parts of the curve far apart along it
    out = []
    for i in range(0, n, 4):
        j = int(np.argmin(D[i]))
        if np.isfinite(D[i, j]) and D[i, j] <= D[max(i - 4, 0) % n].min() and D[i, j] <= D[(i + 4) % n].min():
            if not any(abs(i - a) < 40 or abs(i - b) < 40 for a, b, _ in out):
                out.append((i, j, float(D[i, j])))
    return out


def run(name, X, Gam, rt, Rmax):
    X, L = resample(X); c = X.mean(0)
    o = dict(knot=name, Gamma=Gam, r_t=rt, R_max=Rmax, length=L)
    for k, (i, j, d) in enumerate(gaps(X, rt, L)):
        a, b = X[i], X[j]; e = (b - a) / d; w = d - 2 * rt
        if w <= 0.01 * rt:                                                        # his self-contact (NG l.306), to rounding
            o.setdefault("gaps", []).append(dict(centre_distance=d, wall_gap=w, contact=True)); continue
        t = np.linspace(rt, d - rt, 201)[1:-1]; P = a + t[:, None] * e; U, D, Tn = field(P, X, Gam); A = alpha2(U, Tn)
        ok = D > rt * (1 - 1e-9)
        o.setdefault("gaps", []).append(dict(centre_distance=d, wall_gap=w, contact=False, unyielded_fraction=[float((a_[ok] > 0).mean()) for a_ in A],
                                             max_alpha2=[float(a_[ok].max()) for a_ in A], min_Ms=float(np.sqrt((U[ok] ** 2).sum(1)).min() / VS)))
    h = 0.05; g = np.arange(-(Rmax + 2.6), Rmax + 2.6 + h / 2, h); G = np.stack(np.meshgrid(g, g, g, indexing="ij"), -1).reshape(-1, 3) + c
    U, D, Tn = field(G, X, Gam); medium = D > rt
    for v, A in zip(("i", "ii", "iii"), alpha2(U, Tn)):
        y = (A <= 0) & medium; Y = (y | ~medium).reshape(len(g), len(g), len(g)); lab, nlab = ndimage.label(Y)
        sph = np.linalg.norm(G - c, axis=1) <= Rmax
        o[f"reading_{v}"] = dict(yielded_fraction_of_sphere_Rmax=float(y[sph & medium].sum() / (sph & medium).sum()), connected_yielded_regions=int(nlab),
                                 farthest_yielded_from_centre=float(np.linalg.norm(G[y] - c, axis=1).max()) if y.any() else 0.0,
                                 sheath_thickness_median=float(np.median(D[y & (D < rt + 3)] - rt)) if y.any() else 0.0, grid_reaches=float(g[-1]))
    nc = [q for q in o.get("gaps", []) if not q["contact"]]
    for v, k in (("i", 0), ("ii", 1), ("iii", 2)):
        s1 = bool(nc) and all(q["unyielded_fraction"][k] > 0 for q in nc)
        s2 = bool(nc) and all(q["unyielded_fraction"][k] > 0 for q in nc) and o[f"reading_{v}"]["farthest_yielded_from_centre"] < min(q["wall_gap"] for q in nc) / 2 + Rmax
        o[f"verdict_{v}"] = "contact only: decides nothing" if not nc else "lives" if (s1 and s2) else "dies" if not s1 else "S2 fails"
    for q in o.get("gaps", []):
        print(name, {k: (round(v, 4) if isinstance(v, float) else [round(x, 3) for x in v] if isinstance(v, list) else v) for k, v in q.items()}, flush=True)
    print(name, {v: o[f"reading_{v}"] for v in ("i", "ii", "iii")}, {v: o[f"verdict_{v}"] for v in ("i", "ii", "iii")}, flush=True)
    return o


if __name__ == "__main__":
    replay_args()
    out = dict(line_yield_radius=check_line(), knots=[])
    Ln = NU.L_N if hasattr(NU, "L_N") else 8.1083
    for k in ("n", "p"):
        ic = NU.build(k, amp="A1"); X = ic["X0"]; Rm = float(np.linalg.norm(X - X.mean(0), axis=1).max())
        out["knots"].append(run(k, X, ic["Gamma"], NU.r_t(ic["M"]), Rm))
    R = Ln / (2 * math.pi); th = np.linspace(0, 2 * math.pi, 2000, endpoint=False)
    out["knots"].append(run("ring", np.stack([R * np.cos(th), R * np.sin(th), 0 * th], 1), 2 * math.pi * NU.HBARC / NU.M_N, NU.r_t(NU.M_N), R))
    (REPLAY / "sheath.json").write_text(json.dumps(out, indent=1, default=float) + "\n")


def reverdict(path):
    """the verdicts again from a stored receipt, with the contact tolerance above"""
    d = json.loads(Path(path).read_text())
    for o in d["knots"]:
        for q in o.get("gaps", []):
            q["contact"] = q["wall_gap"] <= 0.01 * o["r_t"]
        nc = [q for q in o.get("gaps", []) if not q["contact"]]
        for v, k in (("i", 0), ("ii", 1), ("iii", 2)):
            if f"reading_{v}" in o:
                s1 = all(len(q["unyielded_fraction"]) > k and q["unyielded_fraction"][k] > 0 for q in nc)
                o[f"verdict_{v}"] = "contact only: decides nothing" if not nc else "dies" if not s1 else "lives"
    REPLAY.mkdir(parents=True, exist_ok=True)
    (REPLAY / Path(path).name).write_text(json.dumps(d, indent=1, default=float) + "\n")
    return d
