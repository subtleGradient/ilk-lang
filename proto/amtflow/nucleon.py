#!/usr/bin/env python3
"""Initial conditions: GOVERNING.md sections 3-5 as code. NumPy only; lengths fm, c = 1, time fm/c, density 1.

    ic = build("n", reading="R1", amp="A1", seed=0, box=4.0)     # blobs for solver.blobs, plus every number and its prov
    python nucleon.py                                            # his printed numbers against ours (PREREG section 8)

Row ids: n p p_med ddd uuu uuu0 b_rope b_gk b_eb b_quad b_obl uud_lobe udd_lobe {n,p}_tilt{p,m} {n,p}_lag{p,m} (plus, minus) pi8 ring1
ring3 tref_x1 n_bar p_bar t25 ki_ref. One-factor swaps (PREREG 7.3) are suffixes: n:X_b, p:X_b_R, n:X_scale, ...
`b0300` is the trefoil of pitch b_u = 0.300 (L = L_n), for the b_u sweep."""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import topo  # noqa: E402

TAU = 2 * np.pi
HBARC, M_N, M_P, M_E = 197.3269804, 939.56542052, 938.27208816, 0.51099895       # tex NG l.150
ALPHA = 1 / 137.035999084                                                         # M01 l.39
VS = math.sqrt(ALPHA)                                                             # tex CM l.199, NG l.472
R_E = ALPHA * HBARC / M_E                                                         # tex NG l.316
TAU0 = 0.37758                                                                    # PREREG section 3
JAM_N = 0.014954337                                                               # tex NG l.296
R0_U, A_U = 3 / 5, 2 / 5                                                          # tex NG l.191
B_N, B_P = math.sqrt(2) / 3, math.sqrt(2) / 6                                     # tex NG l.191, l.222
U0 = np.array([2, -1, -1]) / math.sqrt(6)                                         # tex NG l.159-163
V0 = np.array([0, 1, -1]) / math.sqrt(2)
D111 = np.array([1, 1, 1]) / math.sqrt(3)
TW = dict(n=-0.0995, p=0.1447)                                                    # tex CM l.996
LK = dict(n=-4.0, p=-3.5)
ETA = dict(n=0.0787, p=-0.1000)                                                   # tex NG l.657
NPTS = 1440


def mass(k):
    return M_P if k == "p" else M_N


def r_t(M):
    return HBARC / (math.sqrt(3) * M)                                             # tex NG l.306


def gamma(M):
    return TAU * HBARC / M                                                        # tex NG l.469


L_N = r_t(M_N) / JAM_N                                                            # tex NG l.312
L_P = L_N * M_N / M_P


def nu_visc(M):
    return HBARC / (2 * M)                                                        # tex CM l.1042


# ------------------------------------------------------------------------------------------- centre lines

def trefoil(b=B_N, n=NPTS, q=3, w=None, R0=R0_U, a=A_U):
    """his centre line at R_max = 1 (tex NG l.181); w(phi) overrides the axial profile b sin(q phi)"""
    f = np.arange(n) * TAU / n
    rho = R0 + a * np.cos(q * f)
    z = b * np.sin(q * f) if w is None else w(f)
    return rho[:, None] * (np.sin(2 * f)[:, None] * U0 - np.cos(2 * f)[:, None] * V0) + z[:, None] * D111


def d1(X, per=TAU):
    """spectral derivative of a closed curve with respect to its parameter"""
    n = len(X)
    k = np.fft.fftfreq(n, 1 / n)
    k[n // 2] = 0
    return np.fft.ifft(1j * k[:, None] * TAU / per * np.fft.fft(X, axis=0), axis=0).real


def length(X):
    return float(np.linalg.norm(d1(X), axis=1).sum() * TAU / len(X))


def geometry(X):
    """his curve integrals (tex NG l.361-375), by the trapezoid rule on spectral derivatives"""
    n, h = len(X), TAU / len(X)
    x1, x2 = d1(X), d1(d1(X))
    x3 = d1(x2)
    s = np.linalg.norm(x1, axis=1)
    c = np.cross(x1, x2)
    cn = np.linalg.norm(c, axis=1)
    L = s.sum() * h
    T = x1 / s[:, None]
    kap = cn / s ** 3
    with np.errstate(invalid="ignore", divide="ignore"):
        tors = np.where(cn > 1e-12, (c * x3).sum(1) / cn ** 2, 0)
        B = c / cn[:, None]
    area = 0.5 * np.cross(X, x1).sum(0) * h
    m = min(n, 1440)                                                             # jam ratio: all pairs, then refined
    P, Q = X[:: n // m], T[:: n // m]
    D = P[None] - P[:, None]
    num = (D ** 2).sum(-1)
    den = 2 * np.linalg.norm(np.cross(D, Q[:, None]), axis=-1)
    with np.errstate(invalid="ignore", divide="ignore"):
        jam = np.where(den > 1e-9, num / den, np.inf)
    np.fill_diagonal(jam, np.inf)
    i, j = np.unravel_index(jam.argmin(), jam.shape)
    kk = np.fft.fftfreq(n, 1 / n); kk[n // 2] = 0
    Xh = np.fft.fft(X, axis=0) / n
    ev = lambda f, o=0: ((1j * kk) ** o * np.exp(1j * np.outer(f, kk)) @ Xh).real
    c1, c2, w = i * TAU / m, j * TAU / m, 2 * TAU / m
    for _ in range(6):
        a1, a2 = c1 + w * np.linspace(-1, 1, 21), c2 + w * np.linspace(-1, 1, 21)
        p1, t1, p2 = ev(a1), ev(a1, 1), ev(a2)
        t1 /= np.linalg.norm(t1, axis=1)[:, None]
        d = p2[None] - p1[:, None]
        q = (d ** 2).sum(-1) / (2 * np.linalg.norm(np.cross(d, t1[:, None]), axis=-1))
        u, v = np.unravel_index(q.argmin(), q.shape)
        c1, c2, w = a1[u], a2[v], w / 5
    jam = np.array([q.min()])
    return dict(length=L, Wr=topo.writhe(X[:: max(1, n // 720)]), Tw_frenet=float((tors * s).sum() * h / TAU),
                W_kappa=float((kap * s).sum() * h / TAU), W_B=float(np.nansum(kap * (B @ D111) * s) * h / TAU),
                A111_L2=float(area @ D111 / L ** 2), jam=float(jam.min() / L), R_max=float(np.linalg.norm(X - 0, axis=1).max()),
                kappa_max=float(kap.max()), det=topo.determinant(X[:: max(1, n // 360)]), area=area.tolist())


def per_lobe(bk):
    """OURS (GOVERNING section 5): b(phi) interpolates the three lobes' pitches"""
    return lambda f: sum(b * (1 + 2 * np.cos(f - TAU * k / 3)) / 3 for k, b in enumerate(bk)) * np.sin(3 * f)


def curve(name):
    """unit-scale centre line and its description: X, kind (whose M), scaling, knobs, prov"""
    ours_b = "OURS: b = (3 - N_u) sqrt2/6, linear in the number of u lobes"
    sq2 = math.sqrt(2)
    T = {
        "n": (trefoil(B_N), "n", dict(b_u=B_N), "tex NG l.181-191"),
        "p": (trefoil(B_P), "p", dict(b_u=B_P), "tex NG l.181, l.222"),
        "p_med": (trefoil(B_N), "p", dict(b_u=B_N), "tex NG l.738"),
        "ddd": (trefoil(sq2 / 2), "n", dict(b_u=sq2 / 2), ours_b),
        "uuu": (trefoil(0.05), "n", dict(b_u=0.05), ours_b + "; 0.05 stands in for 0"),
        "uuu0": (trefoil(0.0), "n", dict(b_u=0.0), ours_b),
        "uud_lobe": (trefoil(w=per_lobe((0, 0, sq2 / 2))), "n", dict(b_lobes=[0, 0, sq2 / 2]), "OURS: per-lobe rule"),
        "udd_lobe": (trefoil(w=per_lobe((0, sq2 / 2, sq2 / 2))), "n", dict(b_lobes=[0, sq2 / 2, sq2 / 2]), "OURS: per-lobe rule"),
        "tref_x1": (trefoil(w=lambda f: B_N * np.sin(3 * f) * (1 - 2 * ((1 + np.cos(2 * f - np.pi / 3)) / 2) ** 4)), "n", dict(b_u=B_N), "OURS: topology control"),
        "t25": (trefoil(B_N, q=5), "n", dict(b_u=B_N), "OURS: five lobes"),
    }
    for k, b in dict(b_rope=0.1856, b_gk=0.3581, b_eb=0.3631, b_quad=0.5099, b_obl=0.7424).items():
        T[k] = (trefoil(b), "n", dict(b_u=b), "tex NG l.298")
    for k, b in (("n", B_N), ("p", B_P)):
        for s, e in (("p", 1), ("m", -1)):
            T[f"{k}_tilt{s}"] = (trefoil(w=lambda f, b=b, e=e: b * np.sin(3 * f) + 0.1 * e * b * np.sin(f)), k, dict(b_u=b, tilt=0.1 * e), "tex NG l.457; size of the tilt OURS")
            T[f"{k}_lag{s}"] = (trefoil(w=lambda f, b=b, e=e: b * np.sin(3 * f + e * np.pi / 12)), k, dict(b_u=b, lag_deg=15 * e), "tex NG l.458; size of the lag OURS")
    f = np.arange(NPTS) * TAU / NPTS
    T["pi8"] = (np.stack([np.sin(f), np.sin(2 * f) / 2, np.cos(3 * f) / 4], 1) @ np.stack([U0, V0, D111]), "n", {}, "tex NG l.384")
    circ = np.cos(f)[:, None] * U0 + np.sin(f)[:, None] * V0
    T["ring1"] = T["ring3"] = (circ, "n", {}, "OURS: sizes")
    T["ki_ref"] = (topo.torus_knot(n=NPTS), "n", {}, "not his: the CFD core's Kleckner-Irvine benchmark")
    if name not in T and name[0] == "b" and name[1:].isdigit():
        b = int(name[1:]) / 1000
        return trefoil(b), "n", dict(b_u=b), "OURS: b_u sweep"
    return T[name]


ALL = ("n p p_med ddd uuu uuu0 b_rope b_gk b_eb b_quad b_obl uud_lobe udd_lobe n_tiltp n_tiltm p_tiltp p_tiltm n_lagp n_lagm p_lagp "
       "p_lagm pi8 ring1 ring3 tref_x1 n_bar p_bar t25 ki_ref").split()
SWAPS = "X_b X_b_R X_scale X_M X_tw X_sgn X_oval".split()


# ------------------------------------------------------------------------------------------- the core: single or bundle

def bishop(X):
    """a twist-free frame (M1, M2) carried along the closed curve by double reflection (Wang et al. 2008); X equally
    dense in its parameter. Returns T, M1, M2 and the holonomy angle that M1 misses closure by"""
    T = d1(X)
    T /= np.linalg.norm(T, axis=1)[:, None]
    n = len(X)
    e = np.eye(3)[np.argmin(abs(T[0]))]
    r = e - (e @ T[0]) * T[0]
    r /= np.linalg.norm(r)
    M = np.empty((n + 1, 3)); M[0] = r
    for i in range(n):
        j = (i + 1) % n
        v1 = X[j] - X[i]
        rL = M[i] - 2 / (v1 @ v1) * (v1 @ M[i]) * v1
        tL = T[i] - 2 / (v1 @ v1) * (v1 @ T[i]) * v1
        v2 = T[j] - tL
        M[i + 1] = rL - 2 / (v2 @ v2) * (v2 @ rL) * v2
    M2 = np.cross(T, M[:n])
    hol = math.atan2(M[n] @ M2[0], M[n] @ M[0])                                   # M[n] = cos(hol) M1 + sin(hol) M2
    return T, M[:n], M2, hol


S_FIL = 0.45                 # (strand width / sigma)^2: OURS. Smallest worst deviation, 5.6 % of the peak (asked: 5 %)


def bundle_profile(s=S_FIL):
    """max deviation of the bundle's azimuthal mean vorticity and of its enclosed circulation from the single Gaussian
    (units of the Gaussian's peak, and of Gamma): why S_FIL is what it is"""
    r = np.linspace(0, 3, 600)
    from numpy import i0
    w = np.exp(-r ** 2 / s) / (7 * s) + 6 / (7 * s) * np.exp(-(r ** 2 + 0.5) / s) * i0(2 * r * math.sqrt(0.5) / s)
    g = np.cumsum((w - np.exp(-r ** 2)) * 2 * r) * (r[1] - r[0])
    return float(abs(w - np.exp(-r ** 2)).max()), float(abs(g).max())


def bundle(X, gam, sig, tw, eta=0.0):
    """7 filaments of Gamma/7 (GOVERNING section 4, R2): one on the centre line, six at sigma/sqrt2 winding so that the
    bundle's twist is Tw = Lk - Wr, Lk the integer or half integer nearest to Wr + tw. eta stretches the ring of six
    along the principal normal (e^eta) and squeezes it along the binormal."""
    Wr = topo.writhe(X[:: max(1, len(X) // 720)])
    T, M1, M2, hol = bishop(X)
    n = len(X)
    Lk = round(2 * (Wr + tw)) / 2
    ds = np.linalg.norm(d1(X), axis=1) * TAU / n
    s = np.r_[0, np.cumsum(ds)]
    s = s / s[-1]
    # closing angle: the frame must return rotated by a multiple of pi (the ring of six is 2-fold symmetric)
    tot = TAU * (Lk - Wr)
    m = round((tot + hol) / np.pi)
    tot = m * np.pi - hol                                                        # same as 2 pi (Lk - Wr) up to the error of Wr
    th = tot * s[:n]
    x1, x2 = d1(X), d1(d1(X))
    B = np.cross(x1, x2); B /= np.maximum(np.linalg.norm(B, axis=1), 1e-12)[:, None]
    N = np.cross(B, T)
    tv = S_FIL + 3 / 7                                                            # variance in sigma^2; the ring of six carries 3/7
    e2 = lambda e: math.sqrt(max((tv * math.exp(2 * e) - S_FIL) * 7 / 3, 1e-6))   # so that the whole bundle has axes e^(+-eta)
    parts = [(X, gam / 7 * d1(X) * TAU / n)]
    # strands are 2-turn periodic: lay each over two turns at half weight, which covers integer and half-integer Lk alike
    X2, M12, M22, N2, B2 = (np.concatenate([q, q]) for q in (X, M1, M2, N, B))
    flip = np.concatenate([np.zeros(n), np.full(n, hol)])                         # M1 after one turn = rotated by hol
    th2 = np.concatenate([th, th + tot]) + flip
    r = sig / math.sqrt(2)                                                       # GOVERNING section 4
    for k in range(6):
        a = th2 + k * np.pi / 3
        off = r * (np.cos(a)[:, None] * M12 + np.sin(a)[:, None] * M22)
        if eta:
            off = e2(eta) * (off * N2).sum(1)[:, None] * N2 + e2(-eta) * (off * B2).sum(1)[:, None] * B2
        Y = X2 + off
        parts.append((Y, 0.5 * gam / 7 * d1(Y, 2 * TAU) * 2 * TAU / (2 * n)))
    P = np.concatenate([p[0] for p in parts]); A = np.concatenate([p[1] for p in parts])
    return P, A, np.full(len(P), math.sqrt(S_FIL) * sig), dict(Wr=Wr, Lk_rib=Lk, Tw=tot / TAU, ring_radius=r)


# ------------------------------------------------------------------------------------------- one run's initial condition

def placement(seed, box):
    """PREREG 7.5: seed 0 sits on the grid's [1,1,1] axis at the box centre; others get a random rotation and offset"""
    if not seed:
        return np.eye(3), np.zeros(3)
    rng = np.random.default_rng([2026, 1210, seed])
    Q, R = np.linalg.qr(rng.normal(size=(3, 3)))
    Q = Q * np.sign(np.diag(R))
    Q[:, 0] *= np.sign(np.linalg.det(Q))
    return Q, rng.uniform(0, box / 64, 3)                                        # OURS: a physical offset, the same on every grid


def build(ic, reading="R1", amp="A1", seed=0, box=4.0, sigma_ratio=1.0):
    """-> dict(w=(X, A, a) vorticity puffs, v=(X, A, a) or None velocity puffs (project them), params, centre line X0).
    Positions include the placement in the box [0, box)^3."""
    name, _, swap = ic.partition(":")
    base = name.replace("_bar", "")
    X, kind, knobs, prov = curve(base)
    other = "p" if kind == "n" else "n"
    M = mass(kind)
    Lfix = {"pi8": 2 * L_N / 3, "ring1": L_N / 3, "t25": 5 * L_N / 3}.get(base)
    L = Lfix or (L_P if base in ("p", "p_med") or base.startswith(("p_tilt", "p_lag")) else L_N)
    scale = L / length(X)
    tw, eta, sgn, core = TW[kind], 0.0, 1.0, "gauss"
    if reading == "R2":
        core = "bundle7"
    if swap:
        if base not in ("n", "p"):
            raise ValueError(f"swap {swap} is defined between n and p only")
        Xo = trefoil(B_P if base == "n" else B_N)
        if swap == "X_b":
            X, scale = Xo, L / length(Xo); knobs = dict(b_u=B_P if base == "n" else B_N)
        elif swap == "X_b_R":
            X = Xo; knobs = dict(b_u=B_P if base == "n" else B_N)
        elif swap == "X_scale":
            scale = (L_P if base == "n" else L_N) / length(Xo)
        elif swap == "X_M":
            M = mass(other)
        elif swap in ("X_tw", "X_tw0"):                                          # X_tw0, X_oval0: the bundle with its own value
            core, tw = "bundle7", TW[other if swap == "X_tw" else kind]
        elif swap in ("X_oval", "X_oval0"):
            core, eta = "bundle7", ETA[other if swap == "X_oval" else kind]
        elif swap == "X_sgn":
            if reading != "R2":
                raise ValueError("X_sgn needs reading R2")
            sgn = -1.0
        else:
            raise ValueError(swap)
    X = X * scale
    sig = r_t(M) * sigma_ratio
    Gam = gamma(M) if amp == "A1" else TAU * r_t(M) * VS
    mirror = name.endswith("_bar")
    if mirror:                                                                   # x -> -x; vorticity is a pseudovector
        X = X * np.array([-1.0, 1, 1])
    Q, off = placement(seed, box)
    XC = X @ Q.T + box / 2 + off
    T = d1(XC) * TAU / len(XC)                                                   # tangent times ds
    w = v = None
    extra = {}
    if reading in ("R1", "R2"):
        if core == "gauss":
            w = (XC, Gam * T, np.full(len(XC), sig))
        else:
            P, A, a, extra = bundle(XC, Gam, sig, -tw if mirror else tw, eta)
            w = (P, sgn * A, a)
        if mirror:
            w = (w[0], -w[1], w[2])
    Uax = 0.0
    if reading == "R2":
        Uax = VS
    if reading == "R3":
        Uax = Gam / L if amp == "A1" else VS
    if Uax:                                                                      # a straight tube gets U exp(-rho^2/sigma^2)
        v = (XC, Uax * np.pi * sig ** 2 * T, np.full(len(XC), sig))
    params = dict(ic=ic, ic_params=dict(knobs, R0_u=R0_U, a_u=A_U, scale_fm=scale, L_fm=L, Gamma=Gam, sigma_core_fm=sig, core_profile=core,
                                        M_MeV=M, kind=kind, twist_rib=(tw if core == "bundle7" else 0.0), axial_speed=Uax, oval_eta=eta, swirl_sign=sgn,
                                        mirror=mirror, sigma_ratio=sigma_ratio, **extra),
                  ic_prov=dict(centre_line=prov, Gamma="tex NG l.469" if amp == "A1" else "tex NG l.472", sigma="tex NG l.306",
                               core_profile="OURS: Gaussian core" if core == "gauss" else "OURS: 7-filament bundle",
                               twist_rib="tex CM l.996", axial_speed=("tex CM l.787" if reading == "R2" or amp == "A2" else "tex NG l.646") if Uax else "none",
                               swirl_sign="OURS: maps sigma_theta (M01 l.599-603) onto the swirl"),
                  reading=reading, amplitude=amp, seed=seed, rotation=Q.tolist(), offset_fm=off.tolist(), box_fm=box)
    return dict(w=w, v=v, params=params, X0=XC, axis=(Q @ (D111 * np.array([-1.0, 1, 1] if mirror else [1, 1, 1]))), M=M, Gamma=Gam, sigma=sig, L=L)


NUCLIDES = {}
_f = Path(__file__).resolve().parent / "data" / "nuclides.json"
if _f.exists():
    NUCLIDES = json.loads(_f.read_text())["nuclides"]


def nuclide(name, **kw):
    """d2 t3 he3 he4: his Module 02 placements (data/nuclides.json), every knot in the in-medium shape (tex NG l.738)"""
    ks = [("p_med" if k["kind"] == "p" else "n", k["centre"], np.array(k["frame"])) for k in NUCLIDES[name]["knots"]]
    return assemble(ks, **kw)


def assemble(knots, **kw):
    """many knots in one box (light nuclides): knots = [(ic, centre_fm [3] from the box centre, frame 3x3 proper or
    None), ...]. The frame maps the body axes (U0, V0, D111) onto its columns. The seed turns and shifts the whole
    assembly. Returns the same dict as build()."""
    parts, box, seed = [], kw.get("box", 4.0), kw.pop("seed", 0)
    G, off = placement(seed, box)
    for ic, c, F in knots:
        k = build(ic, seed=0, **kw)
        Q = G @ (np.eye(3) if F is None else np.asarray(F) @ np.stack([U0, V0, D111]))
        mv = lambda P: (P - box / 2) @ Q.T + box / 2 + off + G @ np.asarray(c, float)
        for key in ("w", "v"):
            if k[key] is not None:
                P, A, a = k[key]
                k[key] = (mv(P), A @ Q.T, a)
        k["X0"], k["axis"] = mv(k["X0"]), Q @ k["axis"]
        parts.append(k)
    cat = lambda key: None if parts[0][key] is None else tuple(np.concatenate([k[key][i] for k in parts]) for i in range(3))
    out = dict(parts[0], w=cat("w"), v=cat("v"), X0s=[k["X0"] for k in parts])
    out["params"] = dict(parts[0]["params"], ic="+".join(k[0] for k in knots), ic_params=[k["params"]["ic_params"] for k in parts],
                         centres_fm=[list(map(float, k[1])) for k in knots], seed=seed, rotation=G.tolist(), offset_fm=off.tolist())
    return out


# ------------------------------------------------------------------------------------------- his printed numbers

HIS = [  # quantity, (n, p) as printed, half a unit of the last digit, source
    ("length", (11.487086, 9.986754), 5e-7, "NG l.361"), ("Wr", (-3.90050, -3.64467), 5e-6, "NG l.363"),
    ("Tw_frenet", (-2.09949, -2.35532), 5e-6, "NG l.364"), ("W_kappa", (3.24956, 3.25547), 5e-6, "NG l.366"),
    ("W_B", (1.94979, 2.18482), 5e-6, "NG l.367"), ("A111_L2", (0.020951, 0.027719), 5e-7, "NG l.368"),
    ("jam", (0.0149543, 0.0169615), 5e-8, "NG l.369"), ("det", (3, 3), 0, "NG l.362")]


def ic_check():
    rows = []
    for j, (k, b) in enumerate((("n", B_N), ("p", B_P))):
        X = trefoil(b, n=2880)
        g, g2 = geometry(X), geometry(trefoil(b, n=1440))
        g["Wr"] = (4 * topo.writhe(X) - topo.writhe(X[::2])) / 3                  # polygon writhe converges as n^-2
        for q, his, tol, src in HIS:
            e = abs(g[q] - g2[q])                                                # stated discretisation error
            rows.append(dict(ic=k, quantity=q, his=his[j], ours=g[q], dev=g[q] - his[j], tol=tol + e, source=src))
        M = mass(k)
        s = (L_N if k == "n" else L_P) / g["length"]
        for q, v, h, tol, src in (("r_t_fm", r_t(M), (0.12125, 0.12142)[j], 5e-6, "NG l.306"), ("L_fm", s * g["length"], (8.1083, 8.1195)[j], 5e-5, "NG l.312"),
                                  ("R_max_fm", s, (0.7059, 0.8130)[j], 5e-5, "NG l.312"), ("W_kappa_gt_3", g["W_kappa"], 3, 1, "NG l.366")):
            rows.append(dict(ic=k, quantity=q, his=h, ours=v, dev=v - h, tol=tol, source=src))
    X, *_ = curve("pi8")
    f = np.arange(NPTS) * TAU / NPTS
    Y = np.stack([np.sin(f), np.sin(2 * f) / 2, np.cos(3 * f) / 4], 1)
    lz = np.cross(Y, d1(Y))[:, 2] * TAU / NPTS
    wr = (4 * topo.writhe(Y) - topo.writhe(Y[::2])) / 3
    rows += [dict(ic="pi8", quantity="Lz_right", his=-4 / 3, ours=float(lz[: NPTS // 2].sum()), tol=5e-5, source="NG l.386"),
             dict(ic="pi8", quantity="Wr_abs", his=0.722, ours=abs(wr), tol=5e-4, source="NG l.386"),
             dict(ic="pi8", quantity="det", his=1, ours=topo.determinant(Y[::4]), tol=0, source="NG l.386")]
    for r in rows:
        r["dev"] = r["ours"] - r["his"]
        r["ok"] = bool(abs(r["dev"]) <= r["tol"])
    return rows


if __name__ == "__main__":
    rows = ic_check()
    for r in rows:
        print(f"{'ok  ' if r['ok'] else 'DEV '} {r['ic']:4s} {r['quantity']:12s} his {r['his']:<12.8g} ours {r['ours']:<14.9g} dev {r['dev']:+.2e}  tol {r['tol']:.1e}  {r['source']}")
    print("bundle: max deviation of mean vorticity / enclosed circulation from the Gaussian:", [round(x, 4) for x in bundle_profile()])
    for s in (0.3, 0.35, 0.4, 0.45, 0.5, 4 / 7):
        print("  strand width^2 / sigma^2 =", round(s, 3), [round(x, 4) for x in bundle_profile(s)])
    for k in ALL:
        ic = build(k)
        X = ic["X0"]
        Y, _ = topo.resample(X, 480)
        print(f"{k:9s} L {ic['L']:.4f}  scale {ic['params']['ic_params']['scale_fm']:.5f}  Wr {topo.writhe(Y):+.4f}  det {topo.determinant(Y)}  strand gap/2sigma {topo.min_gap(Y, ic['L']/6)/2/ic['sigma']:.3f}  extent {np.ptp(X, axis=0).round(3).tolist()}")
    if "--write" in sys.argv:
        out = Path(__file__).resolve().parent / "receipts" / "ic-check.json"
        out.write_text(json.dumps(dict(rows=rows, passed=all(r["ok"] for r in rows)), indent=1) + "\n")
