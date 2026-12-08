#!/usr/bin/env python3
"""Gate 1: the two readings of NG's alpha-alpha Saito seam projector (NG L958-961).

NG L958 says the seam excludes oscillator states with 2n_r + L < 4 at harmonic width
B_aa = (1/2) sqrt(b_I^2 + b_J^2); the displayed operator (L961) removes only 0s and 0p.
For two identical spin-0 bosons only even L occurs, so the readings differ exactly on the
oscillator-number-2 states 1s and 0d:

  reading A ("displayed", L961):  Pi_A = 1 - |0s><0s| - sum_m |0p,m><0p,m|
  reading B ("text", L958/L961 rule): Pi_B = 1 - sum_{2n_r+L<4} |n_r L m><n_r L m|
                                     (even L: 0s, 1s, 0d)

This script (all ours; nothing measured enters any energy):
 1. Brink/RGM check of what exact 8-nucleon antisymmetrization does: the alpha+alpha norm-kernel
    eigenvalue mu_N of the N-quantum relative state, from the closed form of the Slater overlap
    [det B]^4 used by M04/M05 (orbitals exp(-(r-Z)^2/(2b^2)), b = b_core = 1.43 fm).
 2. Feeds normalized 1s and 0d HO states (oscillator length B_aa) through Pi_A and Pi_B.
 3. alpha-alpha pair energies (8Be L = 0, 2, 4) for the pairwise V_BO "text" curve
    (cards/data/derived/alpha-gas-vbo-curve.json, upstream d2bda8d) with: no projector,
    Pi_A, Pi_B as an orthogonality condition (OCM, lambda -> infinity, solved exactly energy by
    energy), and radial root indexing (issue #108 reply) under each reading's occupation count.

Usage: python3 alpha_projector.py [--out results.json]   (numpy + scipy; seconds)
"""
import argparse
import json
import math
import os
import platform
import resource
import sys
import time
from fractions import Fraction

import numpy as np
from scipy.linalg import eigh
from scipy.special import eval_genlaguerre, gammaln

HBAR_C = 197.3269804
ALPHA = 1.0 / 137.035999084
M_P, M_N = 938.272088, 939.565420          # Module 04 constants
VC = 4.0 * ALPHA * HBAR_C
B_CORE = 1.43                               # M04/M05 b_core, NG L934 b_alpha,0 = b_core
B_AA = 0.5 * math.sqrt(2 * B_CORE ** 2)     # NG L958
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
VBO_JSON = os.path.join(ROOT, "nuclear", "cards", "data", "derived", "alpha-gas-vbo-curve.json")

# forbidden (n_r, L) sets per reading, even L only (identical bosons)
READINGS = {
    "none": [],
    "A_displayed_0s0p": [(0, 0)],                 # 0p is odd-L: absent for identical bosons
    "B_text_2nrL_lt4": [(0, 0), (1, 0), (0, 2)],
}


# ------------------------------------------------------------------ 1. Brink norm kernel

def brink_mu(nmax=10):
    """Norm-kernel eigenvalues of alpha+alpha relative N-quantum states (exact fractions).

    Four spin-isospin species, two orbitals each at +-R/2 (bra) and +-R'/2 (ket):
      det B = exp(-|R-R'|^2/(8b^2)) - exp(-|R+R'|^2/(8b^2))
            = exp(-(R^2+R'^2)/(8b^2)) * 2 sinh(y),   y = R.R'/(4b^2)
      [det B]^4 = exp(-(R^2+R'^2)/(2b^2)) * (2 cosh 4y - 8 cosh 2y + 6).
    The unantisymmetrized product gives exp(-(R^2+R'^2)/(2b^2)) * exp(4y); the coefficient of
    y^N belongs to the N-quantum relative oscillator shell (all L = N, N-2, ...). Ratio, with the
    factor 2 of boson symmetrization divided out:
      mu_N = [(1+(-1)^N)/2] (1 - 4 * 2^-N) + 3 delta_N0."""
    out = []
    for N in range(nmax + 1):
        even = Fraction(1 + (-1) ** N, 2)
        mu = even * (1 - Fraction(4, 2 ** N)) + (3 if N == 0 else 0)
        out.append(mu)
    return out


def brink_numeric_check(rng, b=B_CORE, trials=200):
    """Check the closed form of det B against an explicit 2x2 Gaussian overlap matrix, and the
    series of 2cosh4y - 8cosh2y + 6 against the mu_N expansion."""
    worst_det = 0.0
    for _ in range(trials):
        R, Rp = rng.normal(size=3) * 3, rng.normal(size=3) * 3
        cb, ck = [R / 2, -R / 2], [Rp / 2, -Rp / 2]
        B = np.array([[math.exp(-np.sum((x - y) ** 2) / (4 * b * b)) for y in ck] for x in cb])
        y = float(R @ Rp) / (4 * b * b)
        closed = math.exp(-(R @ R + Rp @ Rp) / (8 * b * b)) * 2 * math.sinh(y)
        worst_det = max(worst_det, abs(np.linalg.det(B) - closed) / max(abs(closed), 1e-300))
    mu = brink_mu(30)
    worst_ser = 0.0
    for y in np.linspace(-1.5, 1.5, 31):
        f = 2 * math.cosh(4 * y) - 8 * math.cosh(2 * y) + 6
        s = sum(2 * float(mu[N]) * (4 * y) ** N / math.factorial(N) for N in range(31))
        worst_ser = max(worst_ser, abs(f - s) / max(abs(f), 1e-12))
    return worst_det, worst_ser


# ------------------------------------------------------------------ 2. HO states, projectors

def ho_u(n, L, r, B=B_AA):
    """Normalized radial u(r) = r R_nL(r) of the 3D oscillator with length B."""
    x = (r / B) ** 2
    lognorm = 0.5 * (math.log(2.0) + gammaln(n + 1) - gammaln(n + L + 1.5)) - 1.5 * math.log(B)
    return np.exp(lognorm) * r * (r / B) ** L * np.exp(-x / 2) * eval_genlaguerre(n, L + 0.5, x)


def projector_table(h=0.002, rmax=20.0):
    r = np.arange(h, rmax, h)
    ip = lambda a, b: float(np.sum(a * b) * h)
    rows = []
    for (n, L, name) in [(1, 0, "1s"), (0, 2, "0d"), (0, 0, "0s"), (2, 0, "2s"), (1, 2, "1d"),
                         (0, 4, "0g")]:
        chi = ho_u(n, L, r)
        norm = ip(chi, chi)
        rec = {"state": name, "N": 2 * n + L, "norm": norm}
        for key, forb in READINGS.items():
            if key == "none":
                continue
            # Pi chi = chi - sum_f |f><f|chi> over forbidden states of the same L
            pc = chi.copy()
            for (nf, Lf) in forb:
                if Lf != L:
                    continue
                f = ho_u(nf, Lf, r)
                pc = pc - f * ip(f, chi)
            rec[key] = {"<chi|Pi|chi>": ip(chi, pc), "|Pi chi|^2": ip(pc, pc)}
        rows.append(rec)
    # orthonormality of the forbidden set
    worst = 0.0
    for L in (0, 2):
        fs = [ho_u(n, L, r) for n in range(3)]
        for i in range(3):
            for j in range(3):
                worst = max(worst, abs(ip(fs[i], fs[j]) - (1.0 if i == j else 0.0)))
    return rows, worst


# ------------------------------------------------------------------ 3. pair energies

class VText:
    def __init__(self, path=VBO_JSON):
        d = json.load(open(path))
        rows = np.array(d["rows"])
        self.r, self.v = rows[:, 0], rows[:, 1]
        self.rm = d["join_R_fm"]
        self.e_alpha = d["e_alpha_MeV"]
        self.meta = {k: d[k] for k in ("upstream_rev", "m04_sha256", "c_MeV", "join_R_fm")}

    def __call__(self, r):
        r = np.asarray(r, float)
        v = np.interp(r, self.r, self.v, left=self.v[0])
        return np.where(r > self.rm, VC / np.maximum(r, 1e-9), v)


def numerov(g, s, h, u0, u1):
    u = np.zeros_like(g)
    u[0], u[1] = u0, u1
    c = h * h / 12.0
    for i in range(1, len(g) - 1):
        u[i + 1] = (2 * u[i] * (1 + 5 * c * g[i]) - u[i - 1] * (1 - c * g[i - 1])
                    + c * (s[i + 1] + 10 * s[i] + s[i - 1])) / (1 - c * g[i + 1])
    return u


def ocm_solution(E, L, vbo, mu, forb, h=0.01, rmax=None):
    """Regular solution of (T + V - E) u = sum_f c_f chi_f with <chi_f|u> = 0 (exact OCM)."""
    k2 = 2.0 * mu / HBAR_C ** 2
    r_out = VC / E
    R = max(rmax or 0.0, 1.6 * r_out + 30.0)
    r = np.arange(h, R, h)
    g = k2 * (vbo(r) - E) + L * (L + 1) / r ** 2
    zero = np.zeros_like(r)
    u = numerov(g, zero, h, h ** (L + 1), (2 * h) ** (L + 1))
    fl = [ho_u(n, Lf, r) for (n, Lf) in forb if Lf == L]
    if fl:
        gs = [numerov(g, -k2 * f, h, 0.0, 0.0) for f in fl]
        M = np.array([[np.sum(fj * gi) * h for gi in gs] for fj in fl])
        b = np.array([np.sum(fj * u) * h for fj in fl])
        c = np.linalg.solve(M, -b)
        u = u + sum(ci * gi for ci, gi in zip(c, gs))
    return r, u, g


R_IN = 7.0   # fm, fixed interior radius (inside the L=0 crest at 10.5 fm). An E-dependent
             # radius min(10, r_out/2) made a spurious kink-peak at E = VC/20 = 0.288 MeV.


def interior_ratio(E, L, vbo, mu, forb, r_in=R_IN, h=0.01):
    r, u, g = ocm_solution(E, L, vbo, mu, forb, h=h)
    sel = r <= r_in
    p_in = np.sum(u[sel] ** 2) * h
    R = r[-1]
    kk = np.sqrt(np.maximum(-g, 1e-12))
    du = np.gradient(u, h)
    tail = r > R - 5.0
    amp2 = np.mean(u[tail] ** 2 + du[tail] ** 2 / kk[tail] ** 2) * np.mean(kk[tail])
    return p_in / amp2


def scan_resonances(L, vbo, mu, forb, e_lo=0.03, e_hi=6.0, n=240, h=0.01, r_in=None):
    """Peaks of interior probability per unit incoming flux vs E (log grid), refined by golden
    section; FWHM as width when both half-maxima are found inside the scan."""
    Es = np.geomspace(e_lo, e_hi, n)
    r_in = r_in or R_IN
    lr = np.array([math.log(interior_ratio(E, L, vbo, mu, forb, r_in=r_in, h=h)) for E in Es])
    peaks = [i for i in range(1, n - 1) if lr[i] > lr[i - 1] and lr[i] >= lr[i + 1]]
    out = []
    f = lambda E: interior_ratio(E, L, vbo, mu, forb, r_in=r_in, h=h)
    for i in peaks:
        a, b = Es[i - 1], Es[i + 1]
        gr = (math.sqrt(5) - 1) / 2
        for _ in range(50):
            c1, c2 = b - gr * (b - a), a + gr * (b - a)
            if f(c1) > f(c2):
                b = c2
            else:
                a = c1
        Er = 0.5 * (a + b)
        pk = f(Er)
        # contrast vs scan background (median) to drop shallow wiggles
        contrast = pk / math.exp(float(np.median(lr)))

        def half(sign):
            step = 1e-7
            while f(Er + sign * step) > 0.5 * pk:
                step *= 2.0
                if step > 3.0 or Er + sign * step <= 1e-4:
                    return None
            lo, hi = (Er + sign * step / 2, Er + sign * step)
            for _ in range(50):
                m = 0.5 * (lo + hi)
                if (f(m) > 0.5 * pk):
                    lo = m
                else:
                    hi = m
            return 0.5 * (lo + hi)

        hp, hm = half(+1), half(-1)
        out.append({"E_R": Er, "Gamma": (hp - hm) if (hp and hm) else None,
                    "half_max_lo": hm, "half_max_hi": hp, "peak_contrast": contrast})
    return out


def sine_dvr(Lbox, N):
    hh = Lbox / (N + 1)
    x = hh * np.arange(1, N + 1)
    i = np.arange(1, N + 1)
    I, J = np.meshgrid(i, i, indexing="ij")
    with np.errstate(divide="ignore", invalid="ignore"):
        t = (np.pi ** 2 / (2 * Lbox ** 2)) * (-1.0) ** (I - J) * (
            1.0 / np.sin(np.pi * (I - J) / (2 * (N + 1))) ** 2
            - 1.0 / np.sin(np.pi * (I + J) / (2 * (N + 1))) ** 2)
        diag = (np.pi ** 2 / (2 * Lbox ** 2)) * ((2 * (N + 1) ** 2 + 1) / 3.0
                                                 - 1.0 / np.sin(np.pi * i / (N + 1)) ** 2)
    t[np.diag_indices(N)] = diag
    return x, t, hh


def box_roots(L, vbo, mu, forb, boxes=(30.0, 45.0, 60.0), hh=0.05, lam=1e5, emax=3.0):
    """Box eigenvalues of T + V + lam * P_forb (DVR); roots listed with interior (r<8 fm)
    probability. Used for the root-index reading and as a finite-lambda cross-check."""
    res = {}
    for Lb in boxes:
        N = int(round(Lb / hh)) - 1
        x, t, hstep = sine_dvr(Lb, N)
        H = (HBAR_C ** 2 / (2 * mu)) * t + np.diag(vbo(x) + (HBAR_C ** 2 / (2 * mu)) * L * (L + 1) / x ** 2)
        for (n, Lf) in forb:
            if Lf != L:
                continue
            f = ho_u(n, Lf, x) * math.sqrt(hstep)
            H = H + lam * np.outer(f, f)
        ev, vec = eigh(H, subset_by_value=[-np.inf, emax])
        res[Lb] = [(float(e), float(np.sum(vec[x < 8.0, j] ** 2))) for j, e in enumerate(ev)]
    return res


def forbidden_content(L, vbo, mu, E, h=0.01):
    """Fraction of the unprojected interior wave function (r < 8 fm, normalized there) lying in
    each oscillator state of that L (0s,1s for L=0; 0d for L=2)."""
    r, u, _ = ocm_solution(E, L, vbo, mu, [], h=h)
    sel = r < 8.0
    u = u[sel] / math.sqrt(np.sum(u[sel] ** 2) * h)
    rr = r[sel]
    return {f"{n}{'sdg'[L // 2]}": float((np.sum(ho_u(n, L, rr) * u) * h) ** 2) for n in range(3)}


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=None)
    ap.add_argument("--h", type=float, default=0.01)
    a = ap.parse_args(argv)
    t0 = time.time()
    rng = np.random.default_rng(1)
    vbo = VText()
    m_alpha = 2 * M_P + 2 * M_N + vbo.e_alpha
    mu = m_alpha / 2.0

    mu_N = brink_mu(10)
    wd, ws = brink_numeric_check(rng)
    ptab, ortho = projector_table()

    pair = {}
    for L in (0, 2, 4):
        for key, forb in READINGS.items():
            rec = {"scan": scan_resonances(L, vbo, mu, forb, h=a.h),
                   "scan_h_half": scan_resonances(L, vbo, mu, forb, h=a.h / 2, n=120)}
            if L == 0:
                rec["scan_r_in"] = {str(ri): scan_resonances(L, vbo, mu, forb, h=a.h, n=120, r_in=ri)
                                    for ri in (6.0, 8.0)}
            rec["box"] = {str(k): v for k, v in box_roots(L, vbo, mu, forb).items()}
            pair[f"L{L}:{key}"] = rec
    content = {}
    for L in (0, 2):
        pk = pair[f"L{L}:none"]["scan"]
        if pk:
            E0 = min(pk, key=lambda p: -p["peak_contrast"])["E_R"]
            content[f"L{L}"] = {"E": E0, "overlap2": forbidden_content(L, vbo, mu, E0, h=a.h)}

    out = {
        "producer": "nuclear/theory/machines/alpha_projector.py",
        "host": platform.node(), "python": sys.version.split()[0], "numpy": np.__version__,
        "B_aa_fm": B_AA, "b_core_fm": B_CORE, "mu_MeV": mu,
        "vbo": vbo.meta,
        "brink_mu_N": {str(N): str(m) for N, m in enumerate(mu_N)},
        "brink_check": {"det_closed_form_max_rel_err": wd, "series_max_rel_err": ws},
        "projector_table": ptab, "forbidden_set_orthonormality_max_err": ortho,
        "pair": pair, "unprojected_forbidden_content": content,
        "wall_s": time.time() - t0,
        "peak_rss_MB": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
        / (1024.0 * 1024.0 if sys.platform == "darwin" else 1024.0),
    }
    s = json.dumps(out, indent=1)
    if a.out:
        open(a.out, "w").write(s)
    print(s)


if __name__ == "__main__":
    main()
