#!/usr/bin/env python3
"""Rung 0w: waves around an empty cavity in his compressible medium. Complex eigenfrequencies by root finding (CAVITY-PREREG.md section 6, CA-1).

    python cavity/rung0w.py check | --regularized run [PROCS] | --regularized table
    units: r_c = c = rho_tau = 1, time dependence exp(-i w t)

Medium: K + 4 mu_s/3 = 1, mu_s = alpha, mu(w) = mu_s (-i w t_r)/(1 - i w t_r), t_r = r_e/c. Wall at r = 1 without traction, outgoing waves.
Constant moduli: determinants of Hankel functions. Moduli times alpha_s^2(r): the traction matrix Z(r), traction = Z displacement, is carried
inward from outgoing waves along a ray turned into the complex plane (where outgoing waves die out), down to the wall: det Z = 0."""
import json
import math
import multiprocessing as mp
import sys
import warnings
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import hankel1e

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from radial import ALPHA, R_E, RC  # noqa: E402
from historical import REPLAY, replay_args
warnings.filterwarnings("ignore")

TR = R_E / RC
WIN = {"c/r_c": 1.0, "pi c/r_c": math.pi, "4.493 c/r_c": 4.493409}
PROF = {"const": lambda r: 1.0 + 0 * r, "1-1/r": lambda r: 1 - 1 / r, "1-1/r^2": lambda r: 1 - 1 / r ** 2}
DECL = [("cyl-plane", m) for m in range(4)] + [("cyl-axis", m) for m in range(4)] + [("sph-tor", l) for l in (1, 2)] + [("sph-sph", l) for l in range(3)]
MORE = [("cyl-plane", m) for m in range(4, 13)] + [("cyl-axis", m) for m in range(4, 13)] + [("sph-tor", l) for l in range(3, 13)] + [("sph-sph", l) for l in range(3, 13)]


def moduli(w, tr, em=False):
    mu = ALPHA * (1 if tr is None else (-1j * w * tr) / (1 - 1j * w * tr))
    K = 1 - 4 * ALPHA / 3
    return K - 2 * mu / 3, mu, (ALPHA if em else 1.0)                              # lambda, mu, inertia


def bess(n, z, sph):
    """(f, f', f'') of H_n(z), or of h_n(z), without the factor exp(iz)"""
    v = n + 0.5 if sph else n
    q = np.sqrt(np.pi / (2 * z)) if sph else 1.0
    f, g = q * hankel1e(v, z), q * hankel1e(v + 1, z)
    d = n / z * f - g
    return f, d, (-(2 / z) * d - (1 - n * (n + 1) / z ** 2) * f) if sph else (-d / z - (1 - n * n / z ** 2) * f)


def fields(kind, n, w, r, lam, mu, rho):
    """displacement U and traction T matrices at r for the two (or one) outgoing solutions, uniform moduli"""
    kT = w * np.sqrt(rho / mu); sph = kind[:3] == "sph"
    s, ds, dds = bess(n, kT * r, sph); ds, dds = ds * kT, dds * kT ** 2
    if kind == "cyl-axis":
        return np.array([[s]]), np.array([[mu * ds]])
    if kind == "sph-tor":
        return np.array([[s]]), np.array([[mu * (ds - s / r)]])
    kL = w * np.sqrt(rho / (lam + 2 * mu)); p, dp, ddp = bess(n, kL * r, sph); dp, ddp = dp * kL, ddp * kL ** 2
    if not sph:                                                                    # u = grad p + curl(s z); u_theta = i v, s_rtheta = i S
        m = n                                                                      # take s -> i s, so that everything is real for real w
        U = np.array([[dp, -m / r * s], [m / r * p, -ds]])
        T = np.array([[-lam * kL ** 2 * p + 2 * mu * ddp, -2 * mu * m * (ds / r - s / r ** 2)], [2 * mu * m * (dp / r - p / r ** 2), mu * (-dds + ds / r - m * m * s / r ** 2)]])
        return U, T
    N = n * (n + 1)
    U = np.array([[dp, N * s / r], [p / r, s / r + ds]])
    T = np.array([[-lam * kL ** 2 * p + 2 * mu * ddp, 2 * mu * N * (ds / r - s / r ** 2)], [2 * mu * (dp / r - p / r ** 2), mu * (dds + (N - 2) * s / r ** 2)]])
    return (U[:1, :1], T[:1, :1]) if n == 0 else (U, T)


def system(kind, n, w, r, lam, mu, rho):
    """u' = A u + B t, t' = C u + D t for displacement u and traction t in any radial profile"""
    o, M = rho * w * w, lam + 2 * mu
    if kind == "cyl-axis":
        return [[0]], [[1 / mu]], [[-o + mu * n * n / r ** 2]], [[-1 / r]]
    if kind == "sph-tor":
        return [[1 / r]], [[1 / mu]], [[-o + mu * (n * (n + 1) - 2) / r ** 2]], [[-3 / r]]
    g = 4 * mu * (lam + mu) / M
    if kind == "cyl-plane":
        A = [[-lam / (M * r), lam * n / (M * r)], [-n / r, 1 / r]]; B = [[1 / M, 0], [0, 1 / mu]]
        C = [[-o + g / r ** 2, -n * g / r ** 2], [-n * g / r ** 2, -o + n * n * g / r ** 2]]; D = [[(lam / M - 1) / r, n / r], [-n * lam / (M * r), -2 / r]]
    else:
        N, h = n * (n + 1), 2 * mu * (3 * lam + 2 * mu) / M
        A = [[-2 * lam / (M * r), lam * N / (M * r)], [-1 / r, 1 / r]]; B = [[1 / M, 0], [0, 1 / mu]]
        C = [[-o + 2 * h / r ** 2, -N * h / r ** 2], [-h / r ** 2, -o + (N * g - 2 * mu) / r ** 2]]; D = [[-4 * mu / (M * r), N / r], [-lam / (M * r), -3 / r]]
        if n == 0:
            A, B, C, D = ([[q[0][0]]] for q in (A, B, C, D))
    return A, B, C, D


def wall_det(kind, n, w, prof="const", tr=TR, em=False, eps=1e-5, ode=False):
    lam, mu, rho = moduli(w, tr, em)
    if prof == "const" and not ode:
        U, T = fields(kind, n, w, 1.0, lam, mu, rho)
        kT, kL = w * np.sqrt(rho / mu), w
        return np.linalg.det(T) / (mu * kT ** 2 if len(T) == 1 else mu * kT ** 2 * kL ** 2) / (bess(n, kT, kind[:3] == "sph")[0] if abs(w.imag) < 0 else 1)
    g = PROF[prof]
    th = min(1.2, 0.35 + max(0.0, -np.angle(w)) * 1.15)                            # the ray must turn further than the wave's own growth
    Z0 = None
    far = 1 + max(6.0, 25 / abs(w))
    r_of = lambda x: 1 + eps + (x if x < 0.5 else 0.5 + (x - 0.5) * np.exp(1j * th))  # noqa: E731
    rf = r_of(far); G = g(rf); U, T = fields(kind, n, w, rf, lam * G, mu * G, rho); Z0 = T @ np.linalg.inv(U); k = len(Z0)
    def f(x, z):
        r = r_of(x); J = 1.0 if x < 0.5 else np.exp(1j * th); G = g(r)
        A, B, C, D = (np.array(q, complex) for q in system(kind, n, w, r, lam * G, mu * G, rho)); Z = z.reshape(k, k)
        return (J * (C + D @ Z - Z @ A - Z @ B @ Z)).ravel()
    for a, b in ((far, 0.5), (0.5, 0.0)):
        q = solve_ivp(f, (a, b), Z0.ravel().astype(complex), method="DOP853", rtol=1e-8, atol=1e-11)
        if not q.success:
            return complex(np.nan)
        Z0 = q.y[:, -1].reshape(k, k)
    return np.linalg.det(Z0 / g(1 + eps) if prof != "const" else Z0)


def newton(F, w):
    """secant (complex); None if it wanders or does not settle"""
    a, b = w, w * (1 + 1e-4j + 1e-4)
    fa, fb = F(a), F(b)
    for _ in range(40):
        if not (np.isfinite(fa) and np.isfinite(fb)) or fb == fa:
            return None
        c = b - fb * (b - a) / (fb - fa)
        if abs(c - b) > 0.3 * abs(b):
            c = b + 0.3 * abs(b) * (c - b) / abs(c - b)
        if abs(c - b) < 1e-9 * abs(b):
            return c
        if c.real <= 0.01 or c.imag > 0.5:
            return None
        a, fa, b, fb = b, fb, c, F(c)
    return None


def search(F, box, n=(5, 6)):
    """all roots in the box Re [x0, x1] x Im [y0, y1] reached from a lattice of starts"""
    x0, x1, y0, y1 = box; R = []
    for x in np.linspace(x0, x1, n[0]):
        for y in -np.geomspace(max(1e-3, -y1), -y0, n[1]):
            w = newton(F, complex(x, y))
            if w is not None and x0 <= w.real <= x1 and y0 <= w.imag <= 1e-6 and all(abs(w - q) > 1e-6 * abs(w) for q in R):
                R.append(w)
    return sorted(R, key=lambda w: -w.imag)


def count(F, box, n=600):
    """zeros minus poles inside the box (argument principle)"""
    x0, x1, y0, y1 = box; s = np.linspace(0, 1, n, endpoint=False)
    z = np.r_[x0 + (x1 - x0) * s + 1j * y0, x1 + 1j * (y0 + (y1 - y0) * s), x1 + (x0 - x1) * s + 1j * y1, x0 + 1j * (y1 + (y0 - y1) * s)]
    f = np.array([F(q) for q in z]); d = np.angle(np.roll(f, -1) / f)
    return float(d.sum() / (2 * np.pi)), float(np.abs(d).max())


VAR = {"relaxing": dict(), "solid": dict(tr=None), "profile 1-1/r": dict(prof="1-1/r"), "profile 1-1/r^2": dict(prof="1-1/r^2"),
       "em": dict(em=True), "em, profile 1-1/r": dict(em=True, prof="1-1/r"), "em, profile 1-1/r^2": dict(em=True, prof="1-1/r^2")}


def job(a):
    var, (kind, n), win = a
    if "em" in var and kind not in ("cyl-axis", "sph-tor"):
        return None
    W, k = WIN[win], VAR[var]; F = lambda w: wall_det(kind, n, w, **k)  # noqa: E731
    box = (0.9 * W, 1.1 * W, -1.5 * W, 0.0)                                         # down to Q = 0.3
    const = k.get("prof", "const") == "const"
    R = search(F, box, (7, 12) if const else (4, 6))
    o = dict(variant=var, kind=kind, n=n, window=win, roots=[[w.real, w.imag, w.real / (-2 * w.imag) if w.imag else 1e99] for w in R])
    if const:
        c, jump = count(F, (box[0], box[1], box[2], 0.02 * W)); o["count"] = round(c, 3); o["max_jump"] = round(jump, 2)
    elif R:
        w = R[0]; e = newton(lambda w: wall_det(kind, n, w, **k, eps=1e-4), w); o["eps_shift"] = None if e is None else abs(e - w) / abs(w)
    return o


def strip(a):
    """the part of a window where Q >= 10, for variants with a profile: zeros and poles of det Z found from a dense lattice, against
    the argument principle (zeros minus poles). Guards against a missed long-lived mode"""
    var, (kind, n), win = a
    if "em" in var and kind not in ("cyl-axis", "sph-tor"):
        return None
    W, k = WIN[win], VAR[var]; F = lambda w: wall_det(kind, n, w, **k)  # noqa: E731
    box = (0.9 * W, 1.1 * W, -0.055 * W, 0.0); c, j = count(F, (box[0], box[1], box[2], 0.01 * W), 90)
    z, p = search(F, box, (6, 3)), search(lambda w: 1 / F(w), box, (6, 3))
    return dict(variant=var, kind=kind, n=n, window=win, zeros=[[w.real, w.imag, w.real / (-2 * w.imag)] for w in z], poles=len(p), count=round(c, 3), max_jump=round(j, 2))


if __name__ == "__main__":
    args = sys.argv[1:] if sys.argv[1:] == ["check"] else replay_args()
    cmd = args[0]
    if cmd == "strip":
        J = [(v, m, w) for v in VAR if "profile" in v for m in DECL for w in WIN]
        with mp.get_context("spawn").Pool(int(args[1]) if len(args) > 1 else 4) as p:
            R = [r for r in p.imap_unordered(strip, J) if r]
        (REPLAY / "rung0w-strip.json").write_text(json.dumps(R, indent=0) + "\n")
        print(len(R), "strips; modes with Q >= 10:", [r for r in R if any(q[2] >= 10 for q in r["zeros"])]); print("count disagrees:", [r for r in R if abs(r["count"] - len(r["zeros"]) + r["poles"]) > 0.1]); print("largest phase step", max(r["max_jump"] for r in R))
    if cmd == "check":                                                              # no window, no Q of his medium printed
        e = 0
        for kind, n in DECL + [("cyl-plane", 7), ("sph-sph", 6)]:
            for w in (2.0 - 0.1j, 0.7 - 0.3j):
                lam, mu, rho = 0.9, 0.35, 1.0; r, h = 1.7, 1e-4                      # the radial system against the Hankel fields, by central difference
                U, T = fields(kind, n, w, r, lam, mu, rho); Z = T @ np.linalg.inv(U); A, B, C, D = (np.array(q, complex) for q in system(kind, n, w, r, lam, mu, rho))
                Zp = [(lambda U, T: T @ np.linalg.inv(U))(*fields(kind, n, w, r + s * h, lam, mu, rho)) for s in (1, -1)]
                e = max(e, np.abs((Zp[0] - Zp[1]) / (2 * h) - (C + D @ Z - Z @ A - Z @ B @ Z)).max() / np.abs(Z).max())
        print("radial system against Hankel fields, worst relative error", f"{e:.1e}"); assert e < 1e-5
        g = []
        for kind, n in (("cyl-plane", 2), ("sph-sph", 1), ("cyl-axis", 3)):          # integration along the turned ray against the closed form
            w = 0.61 - 0.17j; lam, mu, rho = moduli(w, TR); U, T = fields(kind, n, w, 1 + 1e-5, lam, mu, rho)
            a, b = np.linalg.det(T @ np.linalg.inv(U)), wall_det(kind, n, w, ode=True); g.append(abs(a / b - 1))
        print("traction matrix by integration against closed form", [f"{x:.1e}" for x in g]); assert max(g) < 1e-5
        # known roots: H_1'(z) = 0 at z = 0.5012 - 0.6435i; h_1: z h' = 0 -> z^2 + 2iz - 2 = 0 -> z = 1 - i (rigid-free scalar sphere, l = 1)
        z = newton(lambda z: bess(1, z, False)[1], 0.5 - 0.6j); print("first root of H1'", z); assert abs(z - (0.50118 - 0.64355j)) < 1e-3
        z = newton(lambda z: bess(1, z, True)[1], 1.1 - 0.9j); print("first root of h1'", z); assert abs(z - (1 - 1j)) < 1e-8
        print("checks pass")
    if cmd == "run":
        J = [(v, m, w) for v in VAR for m in DECL + MORE for w in WIN]
        with mp.get_context("spawn").Pool(int(args[1]) if len(args) > 1 else 4) as p:
            R = []
            for i, r in enumerate(p.imap_unordered(job, J)):
                if r:
                    r["declared"] = (r["kind"], r["n"]) in DECL; R.append(r)
                if i % 60 == 0:
                    print(i, "/", len(J), flush=True)
        (REPLAY / "rung0w.json").write_text(json.dumps(R, indent=0) + "\n")
    if cmd in ("run", "table"):
        R = json.loads((REPLAY / "rung0w.json").read_text())
        bad = [r for r in R if "count" in r and abs(r["count"] - len(r["roots"])) > 0.1]
        print("windows where the count disagrees with the roots found:", len(bad), "of", sum("count" in r for r in R)); [print("  ", {k: v for k, v in r.items() if k != "roots"}, len(r["roots"])) for r in bad[:12]]
        for v in VAR:
            for w in WIN:
                for d in (True, False):
                    q = [(x[2], r["kind"], r["n"], round(x[0], 4), r.get("eps_shift")) for r in R if r["variant"] == v and r["window"] == w and r["declared"] == d for x in r["roots"]]
                    print(f"{v:22s} {w:12s} {'declared' if d else 'more    '} roots {len(q):3d}  best Q", [(round(a, 2), *b) for a, *b in sorted(q, key=lambda z: -z[0])[:3]])
