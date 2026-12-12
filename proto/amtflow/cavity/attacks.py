#!/usr/bin/env python3
"""Attacks 1 to 3 of READINGS.md; pass marks in CAVITY-LEDGER.md, amendment CA-3.

    python cavity/attacks.py --regularized twist                 1: a frozen twist, no flow
    python cavity/attacks.py --regularized inside [PROCS]        2: a wave trapped inside a sphere of radius r_c, his medium as the wall
    python cavity/attacks.py --regularized norelax [PROCS]       3: no relaxation, rung 0b's cases and rung 0w's declared modes"""
from functools import partial
import json
import math
import multiprocessing as mp
import sys
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import jve

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import rung0b as B  # noqa: E402
import rung0w as W  # noqa: E402
from radial import *  # noqa: E402
from historical import REPLAY as REC, replay_args


def put(name, o):
    REC.mkdir(parents=True, exist_ok=True); (REC / name).write_text(json.dumps(o, indent=0, default=float) + "\n")


# ------------------------------------------------------------------------------------------------- 1
def twist():
    """an equilibrium twist r^2 s_rp = const around the wall, medium at rest"""
    out = []
    for n, a in (("rc", RC), ("rt", RT)):
        for wall, tr, label in (("driven", R_E, "a gripping wall, his relaxation"), ("free", R_E, "b free wall, his relaxation"), ("driven", 1e9, "d gripping wall, no relaxation inside r_e (H32)"), ("free", 1e9, "d free wall, no relaxation (H32)")):
            s = Line(a, lambda r: 0.0, hold="fixed", wall=wall, u_wall=0.0, tr=tr); rf, rc = s.radii(a); s.Crt = -0.1 * (a / rf) ** 2; s.Crr = 1 + s.Crt ** 2
            E0, s0, rows = s.elastic(), 0.1, []
            s.run(100 * TAU0, TAU0 / 2, lambda s: rows.append((s.t / TAU0, -s.Crt[0] / s0 if wall == "driven" else -s.Crt[1] / s0, s.elastic() / E0, abs(s.look()["J"]))))
            t, w, e, J = map(list, zip(*rows)); out.append(dict(reading=label, a=n, half_stress=B.half(t, w), half_energy=B.half(t, e), stress_100=w[-1], energy_100=e[-1], exact_stress_at_7_5=math.exp(-7.5 * TAU0 / tr) if wall == "driven" else None, stress_at_7_5=w[15]))
            print({k: (round(v, 5) if isinstance(v, float) else v) for k, v in out[-1].items()}, flush=True)
    put("attack1.json", out)


# ------------------------------------------------------------------------------------------------- 2
def jfields(n, w, r, lam, mu, rho):
    """as W.fields for the sphere, but the solutions regular at the centre (scaled by exp(-|Im z|))"""
    def b(z):
        f = lambda v: np.sqrt(np.pi / (2 * z)) * jve(v + 0.5, z)  # noqa: E731
        p, d = f(n), n / z * f(n) - f(n + 1)
        return p, d, -(2 / z) * d - (1 - n * (n + 1) / z ** 2) * p
    kT, kL, N = w * np.sqrt(rho / mu), w * np.sqrt(rho / (lam + 2 * mu)), n * (n + 1)
    s, ds, dds = b(kT * r); ds, dds = ds * kT, dds * kT ** 2; p, dp, ddp = b(kL * r); dp, ddp = dp * kL, ddp * kL ** 2
    U = np.array([[dp, N * s / r], [p / r, s / r + ds]])
    T = np.array([[-lam * kL ** 2 * p + 2 * mu * ddp, 2 * mu * N * (ds / r - s / r ** 2)], [2 * mu * (dp / r - p / r ** 2), mu * (dds + (N - 2) * s / r ** 2)]])
    return (U[:1, :1], T[:1, :1]) if n == 0 else (U, T)


def carry(n, w, Z, path, dpath, x0, x1, g, tr):
    """Z along a path r(x) in the complex plane, moduli times g(r)"""
    lam, mu, rho = W.moduli(w, tr); k = len(Z)
    def f(x, z):
        r = path(x); G = g(r); A, B_, C, D = (np.array(q, complex) for q in W.system("sph-sph", n, w, r, lam * G, mu * G, rho)); Y = z.reshape(k, k)
        return (dpath(x) * (C + D @ Y - Y @ A - Y @ B_ @ Y)).ravel()
    q = solve_ivp(f, (x0, x1), Z.ravel().astype(complex), method="DOP853" if tr > 1 else "RK45", rtol=1e-8, atol=1e-11)
    return q.y[:, -1].reshape(k, k) if q.success else np.full((k, k), np.nan + 0j)


def Zin(n, w, tr, delta=None):
    """traction over displacement at r = 1 from the inside"""
    lam, mu, rho = W.moduli(w, tr)
    if delta is None:
        U, T = jfields(n, w, 1.0, lam, mu, rho); return T @ np.linalg.inv(U)
    g = lambda r: 1 - r * r + delta  # noqa: E731
    path, d = (lambda x: x - 0.15j * np.sin(np.pi * x)), (lambda x: 1 - 0.15j * np.pi * np.cos(np.pi * x))        # bent off the real axis: no poles on the way
    r = path(0.05); G = g(r); U, T = jfields(n, w, r, lam * G, mu * G, rho)
    return carry(n, w, T @ np.linalg.inv(U), path, d, 0.05, 1.0, g, tr)


def Zout(n, w, tr, delta=None):
    lam, mu, rho = W.moduli(w, tr)
    if delta is None:
        U, T = W.fields("sph-sph", n, w, 1.0, lam, mu, rho); return T @ np.linalg.inv(U)
    g = lambda r: 1 - r ** -2.0 + delta  # noqa: E731
    th, far = min(1.2, 0.35 + max(0.0, -np.angle(w)) * 1.15), max(6.0, 25 / abs(w)); e = np.exp(1j * th)
    r = 1 + 0.5 + (far - 0.5) * e; G = g(r); U, T = W.fields("sph-sph", n, w, r, lam * G, mu * G, rho)
    Z = carry(n, w, T @ np.linalg.inv(U), lambda x: 1.5 + (x - 0.5) * e, lambda x: e, far, 0.5, g, tr)
    return carry(n, w, Z, lambda x: 1 + x, lambda x: 1.0, 0.5, 0.0, g, tr)


def slip(Z):
    """normal traction over normal displacement when the face carries no shear"""
    return Z[0, 0] if len(Z) == 1 else Z[0, 0] - Z[0, 1] * Z[1, 0] / Z[1, 1]


def secular(read, n, w, tr, delta):
    if read == "b":                                                                # uniform through r = 1: the Wronskian of regular and outgoing waves
        lam, mu, rho = W.moduli(w, tr); (Ui, Ti), (Uo, To) = jfields(n, w, 1.0, lam, mu, rho), W.fields("sph-sph", n, w, 1.0, lam, mu, rho)
        return np.linalg.det(np.block([[Ui, Uo], [Ti, To]]))
    if read == "c":
        return slip(Zout(n, w, tr)) + w * w / n                                      # incompressible stream inside: p = rho w^2 Phi, u = grad Phi, Phi = r^n
    if read == "d":
        lam, mu, rho = W.moduli(w, tr); return np.linalg.det(jfields(n, w, 1.0, lam, mu, rho)[1]) / mu ** (n > 0)
    if read == "e":
        return slip(Zin(n, w, tr)) - slip(Zout(n, w, tr))
    return np.linalg.det(Zin(n, w, tr, delta) - Zout(n, w, tr, delta))


def inside_job(a):
    read, n, win, who, delta = a
    if read == "c" and n == 0:
        return dict(reading=read, l=n, window=win, who=who, delta=delta, roots=[], note="an incompressible inside cannot breathe")
    tr = dict(neutron=R_E / RC, electron=ALPHA)[who]; V = W.WIN[win]; F = lambda w: secular(read, n, w, tr, delta)  # noqa: E731
    R = W.search(F, (0.9 * V, 1.1 * V, -1.5 * V, 0.0), (5, 8) if read != "f" else (4, 6))
    return dict(reading=read, l=n, window=win, who=who, delta=delta, roots=[[w.real, w.imag, w.real / (-2 * w.imag) if w.imag < -1e-14 else 1e12] for w in R])


def inside(procs):
    e = []                                                                          # checks: the profile route with g = const against closed forms
    for n in (0, 1, 2):
        w, tr = 2.9 - 0.2j, R_E / RC; lam, mu, rho = W.moduli(w, tr); U, T = jfields(n, w, 0.05 - 0.15j * np.sin(np.pi * 0.05), lam, mu, rho)
        Z = carry(n, w, T @ np.linalg.inv(U), lambda x: x - 0.15j * np.sin(np.pi * x), lambda x: 1 - 0.15j * np.pi * np.cos(np.pi * x), 0.05, 1.0, lambda r: 1.0, tr); e.append(abs(np.linalg.det(Z) / np.linalg.det(Zin(n, w, tr)) - 1))
    print("inside, integration against closed form", [f"{x:.1e}" for x in e], flush=True); assert max(e) < 1e-5
    J = [(r, n, w, who, None) for r in "bcde" for n in (0, 1, 2) for w in W.WIN for who in ("neutron", "electron")]
    J += [("f", n, w, "neutron", d) for n in (0, 1, 2) for w in W.WIN for d in (1e-1, 1e-2, 1e-3, 1e-4, 1e-6)] + [("f", 0, w, "electron", d) for w in W.WIN for d in (1e-1, 1e-2, 1e-3, 1e-4, 1e-6)]
    with mp.get_context("spawn").Pool(procs) as p:
        R = []
        for r in p.imap(inside_job, J):
            R.append(r); print({k: v for k, v in r.items() if k != "roots"}, [(round(x[0], 4), float(f"{x[2]:.3g}")) for x in r["roots"]][:4], flush=True)
    put("attack2.json", R)


# ------------------------------------------------------------------------------------------------- 3
def norelax_mode(a):
    prof, em, (kind, n), win = a
    if em and kind not in ("cyl-axis", "sph-tor"):
        return None
    V = W.WIN[win]; F = lambda w: W.wall_det(kind, n, w, prof=prof, em=em, tr=None)  # noqa: E731
    box = (0.9 * V, 1.1 * V, -1.5 * V, 0.0); R = W.search(F, box, (7, 12) if prof == "const" else (6, 8)); o = dict(profile=prof, em=em, kind=kind, n=n, window=win, roots=[[w.real, w.imag, w.real / (-2 * w.imag) if w.imag < -1e-14 else 1e12] for w in R])
    hb = (box[0], box[1], -0.055 * V, 0.0); c, j = W.count(F, (hb[0], hb[1], hb[2], 0.01 * V), 120); o.update(strip_count=round(c, 3), strip_jump=round(j, 2), strip_zeros=len(W.search(F, hb, (6, 3))), strip_poles=len(W.search(lambda w: 1 / F(w), hb, (6, 3))))
    return o


def norelax(procs):
    J = []
    for j in B.jobs():
        if j["kind"] == "reading" and (j["law"] in "IY" and j["N"] == 800 or j["law"] == "K"):
            J.append((dict(j, id="norelax." + j["id"], tr=1e9), 100, 0.25, j["N"] == 800))
    with mp.get_context("spawn").Pool(procs) as p:
        M = [r for r in p.imap_unordered(norelax_mode, [(q, em, m, w) for q in W.PROF for em in (False, True) for m in W.DECL for w in W.WIN]) if r]; put("attack3-modes.json", M)
        for q in W.PROF:
            for em in (False, True):
                r = sorted(((x[2], m["kind"], m["n"], m["window"], round(x[0], 3)) for m in M if m["profile"] == q and m["em"] == em for x in m["roots"]), reverse=True); print(q, "em" if em else "", "roots", len(r), "best", r[:4], flush=True)
        print("strip count disagrees:", [m for m in M if abs(m["strip_count"] - m["strip_zeros"] + m["strip_poles"]) > 0.1], flush=True)
        out = []
        for i, r in enumerate(p.imap_unordered(partial(B.work, regularized=True), J)):
            out.append(r); print(f"{i + 1}/{len(J)} {r['id']}  G(end) {r['G'][-1]:.4f}  half {B.half(r['tau'], r['G'])}  a x{r['radius'][-1] / r['radius'][0]:.3f}  books {r['books']:.1e} {r['dead'] or ''}", flush=True)
    B.save(out, "attack3-runs.jsonl")


if __name__ == "__main__":
    args = replay_args()
    n = int(args[1]) if len(args) > 1 else 4
    dict(twist=twist, inside=lambda: inside(n), norelax=lambda: norelax(n))[args[0]]()
