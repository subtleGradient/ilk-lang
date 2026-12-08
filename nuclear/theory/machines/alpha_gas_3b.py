#!/usr/bin/env python3
"""alpha-gas-3b: many-alpha terms added one at a time to the pairwise alpha-gas machine.

Base: alpha_gas.py (imported unchanged; sha256 ecba3459... cited by the alpha-gas prereg), PHEM
hyperspherical solver for n point alpha bosons on the pairwise V_BO "text" curve (d2bda8d).

Variants (labels used in results/alpha-gas-3b*.md):
  a    control: pairwise V_BO only (reproduces results/alpha-gas.md).
  b    + Pauli hyperradial floor (Binyamin, #106 reply 2026-12-07 07:33Z, Q21 B.1):
         K -> K + dK, dK = 4 max(0, n - 4) for n <= 10, in the centrifugal term of every channel.
  c    + spectator dressing (same reply, Q21 B.2), as a hypercentral average:
         S = sum_{i<j} [ s_ij/(1+s_ij) |V_nuc,att(r_ij)| + s_ij V_C(r_ij) ],
         s_ij = sum_{k != i,j} sigma(|(R_i+R_j)/2 - R_k|),
         sigma(d) = sum_m (w_pp+w_nn+2w_pn)_m (1+1.5 b^2 a_m)^-1.5 exp(-a_m d^2/(1+1.5 b^2 a_m)),
         V_C(r) = 4 alpha hbar c erf(r/(2 B_aa))/r (NG L960), V_nuc = V_BO - V_C,
         |V_nuc,att| = max(0, -V_nuc)  [our reading of "attractive part"],
       plus the internal immersion shift of each alpha (Q11), connected part only:
         I = sum_I [dE(Sigma_I) - sum_{J != I} dE(sigma(R_IJ))], Sigma_I = sum_{J != I} sigma(R_IJ),
         dE(S) = chi1 L + chi2 L^2/2 + S <V_C^pp>, L = S/(1 + Sigma_a0 + S),
         chi1 = -9.439, chi2 = -40.531, <V_C^pp> = 0.728 MeV, Sigma_a0 = 0.21271 (quoted).
       The pair part of dE is subtracted because V_BO already is the 2-alpha energy (ours;
       variant "c_lit" keeps it, i.e. the reply's form taken literally; variant "c_x" uses M05's
       exact alpha_immersion_eos instead of the quoted chi quadratic, which misfits it at small S).
  d    b + c.
  e    ours: Gaussian three-alpha force W3 sum_{i<j<k} exp(-(r_ij^2 + r_jk^2 + r_ki^2)/a3^2) on the
       control (a), W3 fixed so that the lowest 3-alpha 0+ equals the 12C ground energy relative to
       the 3-alpha threshold (-7.2747 MeV, AME2020), a3 fixed beforehand.

Many-body terms enter PHEM in the hypercentral (K = 0) approximation: W(rho) = the uniform
hyperangular average of the term at hyperradius rho (Monte Carlo over the CM-free hypersphere),
added to the diagonal of every channel. For n = 3 the Gaussian 3-alpha force is exactly
hypercentral (sum r_ij^2 = 3 rho^2), so (e) at n = 3 carries no averaging error.

Subcommands:
  checks   connected-term checks (permutation invariance, cluster separability, MC convergence),
           sigma(d) reproduction, chi-EOS vs quoted points. Writes JSON.
  fit      fit W3 on the 12C ground energy for each preregistered a3.
  run      solve one variant for n in [nmin, nmax] at the given K list (CAP + box), like alpha_gas.
Needs numpy + scipy.
"""
import argparse
import json
import math
import os
import platform
import re
import resource
import base64
import struct
import sys
import time
import zlib

import numpy as np
from scipy.linalg import eigh
from scipy.special import erf

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import alpha_gas as ag  # noqa: E402

HBAR_C, ALPHA, VC = ag.HBAR_C, ag.ALPHA, ag.VC
ROOT = ag.ROOT
M05 = os.path.join(ROOT, "repos", "asymmetric-tensor", "Nuclear Geometry",
                   "trefoil_05_supernucleon_periodic_ladder.py")
VBO_DENSE = os.path.join(ROOT, "nuclear", "theory", "results", "alpha-gas-work", "vbo_dense.json")
B_CORE = 1.43
B_AA = B_CORE / math.sqrt(2.0)
CHI1, CHI2, VCPP, SIG_A0 = -9.439, -40.531, 0.728, 0.21271        # #106 reply, Q11
SIGMA_QUOTED = {0.0: 0.3874, 1.5: 0.2330, 2.5: 0.0965, 3.0: 0.0536, 4.2: 0.0094}
EOS_QUOTED = {0.0: -28.243, 0.15: -29.592, 0.30: -30.758, 0.50: -32.228, 0.75: -34.071}
E_ALPHA0 = -28.243249
C12_GS = -7.2747                                                  # AME2020 S_3alpha
A3_LIST = (2.0, 3.0, 4.5)                                         # fm; primary 3.0 (prereg)


# ------------------------------------------------------------------ sigma(d) from the M05 bank

def m05_bank():
    src = open(M05).read()
    m = re.search(r'STEP12_BANK_B85 = \((.*?)\n\)', src, re.S)
    s = "".join(re.findall(r'"([^"]*)"', m.group(1)))
    raw = zlib.decompress(base64.b85decode(s))
    v = np.array(struct.unpack("<%dd" % (len(raw) // 8), raw))
    return {"al5": v[32:37], "s_pp": v[62:67], "s_nn": v[67:72], "s_pn": v[72:77]}


_BANK = m05_bank()
_AL = _BANK["al5"]
_WS = _BANK["s_pp"] + _BANK["s_nn"] + 2.0 * _BANK["s_pn"]
_DEN = 1.0 + 1.5 * B_CORE ** 2 * _AL
_PRE = _WS * _DEN ** -1.5
_EXP = _AL / _DEN


def sigma(d):
    d2 = np.asarray(d, float)[..., None] ** 2
    return np.sum(_PRE * np.exp(-_EXP * d2), axis=-1)


_EOS = {"table": None}      # (grid, dE) from M05's exact alpha_immersion_eos when set ("c_x")


def dE_int(S):
    S = np.asarray(S, float)
    if _EOS["table"] is not None:
        g, v = _EOS["table"]
        return np.interp(S, g, v)
    L = S / (1.0 + SIG_A0 + S)
    return CHI1 * L + 0.5 * CHI2 * L * L + S * VCPP


def load_m05():
    import importlib.util
    spec = importlib.util.spec_from_file_location("m05", M05)
    m05 = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m05)
    return m05


def use_exact_eos():
    """dE(S) = E_alpha^int(S) - E_alpha^int(0) from M05 SuperNucleonEngine (its own Sigma clip 3.6)."""
    eng = load_m05().SuperNucleonEngine(b_core=B_CORE)
    g = np.linspace(0.0, 3.6, 361)
    e0 = eng.alpha_immersion_eos(0.0)[0]
    _EOS["table"] = (g, np.array([eng.alpha_immersion_eos(x)[0] - e0 for x in g]))


# ------------------------------------------------------------------ configuration terms

class Terms:
    def __init__(self, vbo):
        self.vbo = vbo

    def vcoul(self, r):
        r = np.maximum(r, 1e-9)
        return VC * erf(r / (2.0 * B_AA)) / r

    def vatt(self, r):
        return np.maximum(0.0, -(self.vbo(r) - self.vcoul(r)))

    @staticmethod
    def geometry(X):
        """X: (..., n, 3). Returns pair distances (..., P), pair-spectator distances (..., P, n-2),
        index lists."""
        n = X.shape[-2]
        pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
        I = np.array([p[0] for p in pairs]); J = np.array([p[1] for p in pairs])
        rij = np.linalg.norm(X[..., I, :] - X[..., J, :], axis=-1)
        K = np.array([[k for k in range(n) if k != i and k != j] for (i, j) in pairs]).reshape(len(pairs), n - 2)
        mid = 0.5 * (X[..., I, :] + X[..., J, :])                       # (..., P, 3)
        dk = np.linalg.norm(mid[..., :, None, :] - X[..., K, :], axis=-1)  # (..., P, n-2)
        return rij, dk, I, J

    def spectator(self, rij, dk):
        s = np.sum(sigma(dk), axis=-1)
        return np.sum(s / (1.0 + s) * self.vatt(rij) + s * self.vcoul(rij), axis=-1)

    def internal(self, rij, I, J, n, connected=True):
        sp = sigma(rij)                                                # (..., P)
        tot = np.zeros(sp.shape[:-1] + (n,))
        for p in range(sp.shape[-1]):
            tot[..., I[p]] += sp[..., p]
            tot[..., J[p]] += sp[..., p]
        out = np.sum(dE_int(tot), axis=-1)
        if connected:
            out = out - 2.0 * np.sum(dE_int(sp), axis=-1)
        return out

    @staticmethod
    def three_body(X, a3):
        n = X.shape[-2]
        out = 0.0
        for i in range(n):
            for j in range(i + 1, n):
                for k in range(j + 1, n):
                    s = (np.sum((X[..., i, :] - X[..., j, :]) ** 2, -1)
                         + np.sum((X[..., j, :] - X[..., k, :]) ** 2, -1)
                         + np.sum((X[..., k, :] - X[..., i, :]) ** 2, -1))
                    out = out + np.exp(-s / a3 ** 2)
        return out

    def total(self, X, which, a3=None, w3=None):
        n = X.shape[-2]
        rij, dk, I, J = self.geometry(X)
        if which == "S":
            return self.spectator(rij, dk)
        if which == "I":
            return self.internal(rij, I, J, n, True)
        if which == "I_lit":
            return self.internal(rij, I, J, n, False)
        if which == "c":
            return self.spectator(rij, dk) + self.internal(rij, I, J, n, True)
        if which == "c_lit":
            return self.spectator(rij, dk) + self.internal(rij, I, J, n, False)
        if which == "V3":
            return w3 * self.three_body(X, a3)
        raise ValueError(which)


def hypersphere_unit(n, M, rng):
    """M configurations uniform on the CM-free hypersphere sum |r_i - R_cm|^2 = 1."""
    X = rng.normal(size=(M, n, 3))
    X -= X.mean(axis=1, keepdims=True)
    X /= np.sqrt(np.sum(X ** 2, axis=(1, 2)))[:, None, None]
    return X


def hypercentral(terms, n, which, rho, M=20000, seed=7, chunk=4000, **kw):
    rng = np.random.default_rng(seed)
    U = hypersphere_unit(n, M, rng)
    W = np.zeros(len(rho))
    for a in range(0, M, chunk):
        Uc = U[a:a + chunk]
        for t, r in enumerate(rho):
            W[t] += float(np.sum(terms.total(r * Uc, which, **kw)))
    return W / M


# ------------------------------------------------------------------ PHEM with extras

_EXTRA = {"dK": 0, "W": None}       # W: (rho_grid, values) interpolated onto the DVR grid


def build_phem_3b(n, vbo, kmax_k, L, h, m_alpha, nphi=400):
    H, rho, nc, info = _orig_build(n, vbo, kmax_k, L, h, m_alpha, nphi)
    hb = HBAR_C ** 2 / (2.0 * m_alpha)
    D = info["D"]
    Ks = np.array(info["K"])
    idx = np.arange(len(rho))
    dK = _EXTRA["dK"]
    if dK:
        L0 = Ks + (D - 3) / 2.0
        L1 = Ks + dK + (D - 3) / 2.0
        for c in range(nc):
            H[idx * nc + c, idx * nc + c] += hb * (L1[c] * (L1[c] + 1) - L0[c] * (L0[c] + 1)) / rho ** 2
        info["U00"] = info["U00"] + hb * (L1[0] * (L1[0] + 1) - L0[0] * (L0[0] + 1)) / rho ** 2
    if _EXTRA["W"] is not None:
        rg, wv = _EXTRA["W"]
        w = np.interp(rho, rg, wv, right=0.0)
        for c in range(nc):
            H[idx * nc + c, idx * nc + c] += w
        info["U00"] = info["U00"] + w
    info["dK"] = dK
    return H, rho, nc, info


_orig_build = ag.build_phem
ag.build_phem = build_phem_3b          # states_with_stabilization / cap_resonances use it


def setup_extras(variant, n, terms, a3=None, w3=None, M=20000, seed=7):
    _EXTRA["dK"] = 4 * max(0, n - 4) if variant in ("b", "d") else 0
    _EXTRA["W"] = None
    which = {"c": "c", "d": "c", "c_lit": "c_lit", "c_x": "c", "e": "V3"}.get(variant)
    if which is None:
        return None
    rg = np.concatenate([np.linspace(0.05, 12.0, 240), np.linspace(12.25, 60.0, 192)])
    if which == "V3" and n == 3:
        W = w3 * np.exp(-3.0 * rg ** 2 / a3 ** 2)                    # exact for n = 3
    else:
        W = hypercentral(terms, n, which, rg, M=M, seed=seed, a3=a3, w3=w3)
    _EXTRA["W"] = (rg, W)
    return rg, W


def lowest_real(n, vbo, kmax_k, m_alpha, L=40.0, h=0.15, k=2):
    H, rho, nc, info = ag.build_phem(n, vbo, kmax_k, L, h, m_alpha)
    return eigh(H, eigvals_only=True, subset_by_index=[0, k - 1])


# ------------------------------------------------------------------ subcommands

def load_vbo():
    doc = json.load(open(VBO_DENSE))
    vbo = ag.VBO(doc, conv="text")
    m_alpha = 2 * ag.M_P + 2 * ag.M_N + doc["e_4he"]
    return doc, vbo, m_alpha


def cmd_checks(a):
    doc, vbo, m_alpha = load_vbo()
    T = Terms(vbo)
    rng = np.random.default_rng(11)
    out = {"sigma_reproduction": {str(d): [float(sigma(d)), q] for d, q in SIGMA_QUOTED.items()},
           "eos_quadratic_vs_quoted": {str(s): [float(E_ALPHA0 + dE_int(s)), q]
                                       for s, q in EOS_QUOTED.items()}}
    # M05 exact EOS (import as a library; Stage 1 engine only)
    try:
        sys.path.insert(0, os.path.dirname(M05))
        eng = load_m05().SuperNucleonEngine(b_core=B_CORE)
        e0 = eng.alpha_immersion_eos(0.0)[0]
        grid = [0.0, 0.02, 0.05, 0.1, 0.15, 0.3, 0.5, 0.75, 1.0, 1.5, 2.0]
        out["eos_m05_exact"] = {str(s): [float(eng.alpha_immersion_eos(s)[0]), float(e0 + dE_int(s))]
                                for s in grid}
        out["m05_sig_a0"] = float(eng.sig_a0)
    except Exception as ex:                                     # report, don't hide
        out["eos_m05_exact_error"] = repr(ex)
    # permutation invariance and translation/rotation invariance
    perm = {}
    for n in (3, 4, 5, 7):
        X = rng.normal(size=(50, n, 3)) * 3.0
        worst = 0.0
        for which in ("S", "I", "I_lit", "V3"):
            kw = {"a3": 3.0, "w3": 1.0} if which == "V3" else {}
            base = T.total(X, which, **kw)
            for _ in range(5):
                p = rng.permutation(n)
                Q, _r = np.linalg.qr(rng.normal(size=(3, 3)))
                Y = X[:, p, :] @ Q.T + rng.normal(size=3) * 5
                worst = max(worst, float(np.max(np.abs(T.total(Y, which, **kw) - base)
                                                / np.maximum(1e-12, np.abs(base) + 1e-6))))
        perm[str(n)] = worst
    out["permutation_rotation_translation_max_rel"] = perm
    # cluster separability: equilateral triangle side 4 fm, third alpha receding along the bisector
    sep = {}
    for D in (4 * math.sqrt(3) / 2, 6.0, 8.0, 10.0, 12.0, 15.0, 20.0, 30.0):
        X = np.array([[[-2.0, 0, 0], [2.0, 0, 0], [0.0, D, 0]]])
        sep[f"{D:.2f}"] = {w: float(T.total(X, w, **({"a3": 3.0, "w3": 1.0} if w == "V3" else {}))[0])
                           for w in ("S", "I", "I_lit", "V3")}
        sep[f"{D:.2f}"]["I_lit_pair_part_12"] = float(2.0 * dE_int(sigma(4.0)))
    out["recede_third_alpha_n3"] = sep
    # n = 4 -> n = 3 when the fourth recedes
    X3 = np.array([[[-2.0, 0, 0], [2.0, 0, 0], [0.0, 3.5, 0]]])
    sep4 = {}
    for D in (6.0, 10.0, 20.0, 40.0):
        X4 = np.concatenate([X3, np.array([[[0.0, 0.0, D]]])], axis=1)
        sep4[str(D)] = {w: [float(T.total(X4, w, **({"a3": 3.0, "w3": 1.0} if w == "V3" else {}))[0]),
                            float(T.total(X3, w, **({"a3": 3.0, "w3": 1.0} if w == "V3" else {}))[0])]
                        for w in ("S", "I", "V3")}
    out["recede_fourth_alpha_n4_vs_n3"] = sep4
    # MC convergence of the hypercentral average
    rho = np.array([1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 8.0, 10.0])
    mc = {}
    for n in (3, 5, 7):
        for which in ("c", "V3"):
            kw = {"a3": 3.0, "w3": 1.0} if which == "V3" else {}
            Ws = [hypercentral(T, n, which, rho, M=M, seed=s, **kw)
                  for (M, s) in ((5000, 1), (20000, 2), (20000, 3), (80000, 4))]
            mc[f"n{n}:{which}"] = {"rho": rho.tolist(), "W": [w.tolist() for w in Ws],
                                   "max_abs_diff_20k_seeds": float(np.max(np.abs(Ws[1] - Ws[2]))),
                                   "max_abs_diff_20k_vs_80k": float(np.max(np.abs(Ws[1] - Ws[3])))}
    # n = 3 V3 hypercentral exactness check
    Wv = hypercentral(T, 3, "V3", rho, M=20000, seed=5, a3=3.0, w3=1.0)
    out["n3_V3_hypercentral_exact_max_err"] = float(np.max(np.abs(Wv - np.exp(-3 * rho ** 2 / 9.0))))
    out["mc"] = mc
    finish(out, a)


def cmd_fit(a):
    doc, vbo, m_alpha = load_vbo()
    T = Terms(vbo)
    res = {}
    from scipy.optimize import brentq
    for a3 in A3_LIST:
        def f(w3):
            setup_extras("e", 3, T, a3=a3, w3=w3)
            return float(lowest_real(3, vbo, a.kmax_fit, m_alpha, h=a.h)[0]) - C12_GS
        lo, hi = -1.0, -1.0
        while f(lo) > 0:
            lo *= 2.0
            if lo < -1e5:
                raise RuntimeError("no bracket")
        hi = lo / 2.0
        while f(hi) < 0 and hi > -1e-3:
            hi /= 2.0
        w3 = brentq(f, lo, hi, xtol=1e-6)
        setup_extras("e", 3, T, a3=a3, w3=w3)
        ev = lowest_real(3, vbo, a.kmax_fit, m_alpha, h=a.h, k=3).tolist()
        res[str(a3)] = {"W3": w3, "eig_K": ev}
        print(f"a3={a3} W3={w3:.6f} eig={np.round(ev, 4)}", file=sys.stderr, flush=True)
    finish({"fit": res, "target": C12_GS, "kmax_k": a.kmax_fit, "h": a.h}, a)


def cmd_run(a):
    doc, vbo, m_alpha = load_vbo()
    T = Terms(vbo)
    fit = json.load(open(a.fit))["fit"] if a.fit else {}
    out = {"variant": a.variant, "a3": a.a3, "n": {}}
    w3 = fit[str(a.a3)]["W3"] if a.variant == "e" else None
    if a.variant == "c_x":
        use_exact_eos()
    for n in range(a.nmin, a.nmax + 1):
        t0 = time.time()
        ex = setup_extras(a.variant, n, T, a3=a.a3, w3=w3, M=a.mc, seed=a.seed)
        per = {"W_rho": None if ex is None else [ex[0][::8].tolist(), ex[1][::8].tolist()],
               "dK": _EXTRA["dK"]}
        for km in [int(x) for x in a.kmax.split(",")]:
            t1 = time.time()
            st, meta = ag.states_with_stabilization(n, vbo, km, [float(x) for x in a.boxes.split(",")],
                                                    a.h, m_alpha)
            cap, cmeta = ag.cap_resonances(n, vbo, km, a.h, m_alpha)
            low = lowest_real(n, vbo, km, m_alpha, h=a.h, k=3).tolist()
            for d in (meta, cmeta):
                for k in list(d):
                    if isinstance(d[k], np.ndarray):
                        d[k] = d[k].tolist()
            per[str(km)] = {"meta": meta, "states": st, "cap": cap, "cap_meta": cmeta,
                            "lowest_real_box40": low, "seconds": round(time.time() - t1, 1)}
            print(f"[{a.variant}] n={n} kmax_k={km} lowest={np.round(low, 3)} CAP="
                  f"{[(round(c['E_R'], 3), round(c['Gamma'], 4), round(c['rms_rho_inside'], 2)) for c in cap]}"
                  f" ({per[str(km)]['seconds']} s)", file=sys.stderr, flush=True)
        per["seconds"] = round(time.time() - t0, 1)
        out["n"][str(n)] = per
    finish(out, a)


def finish(out, a):
    out["host"] = platform.node()
    out["python"] = sys.version.split()[0]
    out["numpy"] = np.__version__
    out["peak_rss_MB"] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / (
        1024.0 * 1024.0 if sys.platform == "darwin" else 1024.0)
    out["utc_end"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    with open(a.out, "w") as fh:
        json.dump(out, fh, indent=1, default=float)


def main(argv=None):
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("checks"); c.add_argument("--out", required=True)
    f = sub.add_parser("fit"); f.add_argument("--out", required=True)
    f.add_argument("--kmax-fit", type=int, default=10); f.add_argument("--h", type=float, default=0.15)
    r = sub.add_parser("run"); r.add_argument("--out", required=True)
    r.add_argument("--variant", required=True, choices=["a", "b", "c", "c_lit", "c_x", "d", "e"])
    r.add_argument("--fit"); r.add_argument("--a3", type=float, default=3.0)
    r.add_argument("--nmin", type=int, default=3); r.add_argument("--nmax", type=int, default=7)
    r.add_argument("--kmax", default="6,10"); r.add_argument("--boxes", default="40,50,60")
    r.add_argument("--h", type=float, default=0.15); r.add_argument("--mc", type=int, default=20000)
    r.add_argument("--seed", type=int, default=7)
    a = ap.parse_args(argv)
    t0 = time.time()
    {"checks": cmd_checks, "fit": cmd_fit, "run": cmd_run}[a.cmd](a)
    print(f"wall {time.time() - t0:.1f} s", file=sys.stderr)


if __name__ == "__main__":
    main()
