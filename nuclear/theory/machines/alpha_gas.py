#!/usr/bin/env python3
"""Property machine #2: alpha-gas-0plus.

n point alpha bosons (mass M_alpha = 2M_p + 2M_n + E_alpha) interacting pairwise through the
theory's own 2-alpha potential V_BO(R) (tabulated by alpha_gas_vbo.py from the pinned Module 04
kernel). We solve for 0+ states of the n-alpha system in hyperspherical coordinates and look for
the dilute "Hoyle-analogue" state. Nothing measured enters any computed energy.

Coordinates. Mass-weighted hyperradius rho^2 = sum_i |r_i - R_cm|^2 = (1/n) sum_{i<j} r_ij^2,
D = 3(n-1), kinetic -hbar^2/(2M) [d2/drho2 - L(L+1)/rho^2] on u = rho^{(D-1)/2} psi,
L = K + (D-3)/2.

Two solvers (see nuclear/theory/results/alpha-gas-prereg.md for which is primary):

 * PHEM (potential-harmonic expansion, Fabre de la Ripelle). Psi = sum_{pairs} F(rho, phi_ij),
   r_ij = sqrt(2) rho cos phi_ij, F expanded in the l = 0 potential harmonics
   P_k(phi) ~ P_k^{((D-5)/2, 1/2)}(cos 2 phi), K = 2k, measure cos^2 phi sin^{D-4} phi.
   Projecting the Faddeev-type equation (T - E) F_12 = -V_12 Psi on P_k(phi_12) gives
     [T_K - E] w_k + sum_k' f_k V_kk'(rho) f_k' w_k' = 0,
     f_k^2 = 1 + [2(n-2) P_k(-1/2) + (n-2)(n-3)/2 P_k(-1)] / P_k(1)
   (pairs sharing one alpha: kinematic angle 60 deg; disjoint pairs: 90 deg). For K = 0,
   f_0^2 = n(n-1)/2 (hypercentral). Channels with f_k^2 ~ 0 (e.g. K = 2 for n = 3, which has no
   symmetric L = 0 harmonic) drop out.
 * NG-replica (n = 3 only): Module 04's own recipe (L3174-3203): sin(2(k+1) theta) channels for
   K = 0,2,4,6, all multiplied by 3, 180-point 3-point FD grid in a 12.5 fm box, V from the
   15-point mesh shifted to zero at 12.42 fm. Used only to show we reproduce 7.466 MeV.

Radial solver: sine-DVR (Colbert-Miller) on (0, L_box), Dirichlet at both ends.
Resonances (states above threshold) are identified by box stabilization: an eigenvalue counts
as a quasi-bound state when it moves by less than STAB_TOL between the two largest boxes.
8Be (n = 2) is solved as an s-wave resonance with outward Numerov integration
(peak of interior probability vs energy; Breit-Wigner width from its FWHM).

Usage:
  python3 alpha_gas.py --vbo vbo_dense.json [--outdir DIR] [--report PATH] [--json-only]
Needs numpy + scipy.
"""
import argparse
import json
import math
import os
import sys
import time

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.linalg import eigh
from scipy.special import eval_jacobi

HBAR_C = 197.3269804
ALPHA = 1.0 / 137.035999084
M_P, M_N = 938.272088, 939.565420          # Module 04 constants (L46)
UPSTREAM_REV = "d2bda8d83b861568d0b79c8ab5d3c7d25769c766"
NG_HOYLE_REF = -92.288                      # M04 L3203 literal, printed alongside only
STAB_TOL = 0.010                            # MeV (prereg)
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
VC = 4.0 * ALPHA * HBAR_C                   # bare alpha-alpha Coulomb strength, MeV fm


# ---------------------------------------------------------------- potential

class VBO:
    """V_BO(r) from the dense kernel table e(R) = E_2alpha(R) - 2 E_alpha. conv:
       'text'  (primary, A-AG-2): V = e(R) - c for R <= R_m, bare Coulomb VC/R beyond, with
                 c = e(R_m) - VC/R_m (continuous join), R_m = 12.42 fm (Module 04's anchor).
                 This reproduces all four points NG states at L1204 (to <= 0.06 MeV): the
                 kernel's Coulomb is a sum-of-Gaussians fit that is not 1/R beyond ~12 fm.
       'ng15'  : Module 04 as coded for the Hoyle solve (L3172-3179): linear interp on the
                 15-point mesh, minus e(12.42) (i.e. 0.464 MeV deeper than 'text' at every R),
                 constant inside 1.50 fm, zero beyond 12.42 fm.
       'ng15c' : 'ng15' shape on the 15-point mesh but with the 'text' anchor and Coulomb tail.
    """

    def __init__(self, doc, conv="text", r_m=12.42):
        rows = doc["rows"]
        self.r = np.array([x["R"] for x in rows])
        self.e = np.array([x["e"] for x in rows])
        self.e_alpha = doc["e_4he"]
        self.conv = conv
        um = np.array(doc["upstream_mesh"])
        self.e15 = np.array([self.e[np.argmin(abs(self.r - x))] for x in um])
        self.r15 = um
        self.r_m = r_m
        em = float(np.interp(r_m, self.r, self.e))
        self.c_inf = em - VC / r_m

    def __call__(self, r):
        r = np.asarray(r, float)
        if self.conv == "ng15":
            v = self.e15 - self.e15[-1]
            return np.interp(r, self.r15, v, left=v[0], right=0.0)
        if self.conv == "ng15c":
            v = np.interp(r, self.r15, self.e15 - self.c_inf, left=self.e15[0] - self.c_inf)
        else:
            v = np.interp(r, self.r, self.e - self.c_inf, left=self.e[0] - self.c_inf)
        far = r > self.r_m
        if np.any(far):
            v = np.where(far, VC / np.maximum(r, 1e-9), v)
        return v


# ---------------------------------------------------------------- PHEM pieces

def phem_basis(n, kmax_k, nphi=400):
    """Normalized l=0 potential harmonics on a Gauss-Legendre phi grid, and f_k^2."""
    D = 3 * (n - 1)
    a, b = (D - 5) / 2.0, 0.5
    xg, wg = leggauss(nphi)
    phi = 0.25 * np.pi * (xg + 1.0)
    w = 0.25 * np.pi * wg * np.cos(phi) ** 2 * np.sin(phi) ** (D - 4)
    z = np.cos(2 * phi)
    P, f2 = [], []
    for k in range(kmax_k + 1):
        p = eval_jacobi(k, a, b, z)
        p = p / math.sqrt(float(np.sum(w * p * p)))
        p1 = eval_jacobi(k, a, b, 1.0)
        f = 1.0 + (2 * (n - 2) * eval_jacobi(k, a, b, -0.5)
                   + 0.5 * (n - 2) * (n - 3) * eval_jacobi(k, a, b, -1.0)) / p1
        P.append(p)
        f2.append(f)
    return D, phi, w, np.array(P), np.array(f2)


def sine_dvr(L, N):
    """Colbert-Miller sine DVR on (0, L) with N interior points: grid and d2/dx2 matrix."""
    h = L / (N + 1)
    x = h * np.arange(1, N + 1)
    i = np.arange(1, N + 1)
    I, J = np.meshgrid(i, i, indexing="ij")
    with np.errstate(divide="ignore", invalid="ignore"):
        t = (np.pi ** 2 / (2 * L ** 2)) * (-1.0) ** (I - J) * (
            1.0 / np.sin(np.pi * (I - J) / (2 * (N + 1))) ** 2
            - 1.0 / np.sin(np.pi * (I + J) / (2 * (N + 1))) ** 2)
        diag = (np.pi ** 2 / (2 * L ** 2)) * ((2 * (N + 1) ** 2 + 1) / 3.0
                                              - 1.0 / np.sin(np.pi * i / (N + 1)) ** 2)
    t[np.diag_indices(N)] = diag
    return x, -t   # t is -d2/dx2 (Colbert-Miller with hbar^2/2m = 1)


def build_phem(n, vbo, kmax_k, L, h, m_alpha, nphi=400):
    D, phi, w, P, f2 = phem_basis(n, kmax_k, nphi)
    keep = [k for k in range(kmax_k + 1) if f2[k] > 1e-8]
    P, f = P[keep], np.sqrt(f2[keep])
    Ks = np.array([2 * k for k in keep])
    N = int(round(L / h)) - 1
    rho, d2 = sine_dvr(L, N)
    hb = HBAR_C ** 2 / (2.0 * m_alpha)
    nc = len(keep)
    # V_kk'(rho) = f_k f_k' int w P_k V(sqrt2 rho cos phi) P_k'
    vr = vbo(np.sqrt(2.0) * rho[:, None] * np.cos(phi)[None, :])          # (N, nphi)
    vkk = np.einsum("ai,ri,bi,i->rab", P, vr, P, w) * (f[None, :, None] * f[None, None, :])
    Lk = Ks + (D - 3) / 2.0
    H = np.zeros((N * nc, N * nc))
    for c in range(nc):
        H[c::nc, c::nc] += -hb * d2
    idx = np.arange(N)
    for c in range(nc):
        for c2 in range(nc):
            H[idx * nc + c, idx * nc + c2] += vkk[:, c, c2]
        H[idx * nc + c, idx * nc + c] += hb * Lk[c] * (Lk[c] + 1) / rho ** 2
    adiab0 = vkk[:, 0, 0] + hb * Lk[0] * (Lk[0] + 1) / rho ** 2
    return H, rho, nc, {"D": D, "K": Ks.tolist(), "f2": f2[keep].tolist(), "rho": rho, "U00": adiab0}


def solve_phem(n, vbo, kmax_k, L, h, m_alpha, nphi=400, emax=None):
    H, rho, nc, info = build_phem(n, vbo, kmax_k, L, h, m_alpha, nphi)
    N = len(rho)
    adiab0 = info["U00"]
    if emax is None:
        emax = max(barrier({"rho": rho, "U00": adiab0})[0], 0.0) + 1.0
    ev, vec = eigh(H, subset_by_value=[-np.inf, emax])
    out = []
    for j in range(len(ev)):
        u = vec[:, j].reshape(N, nc)
        dens = np.sum(u ** 2, axis=1)
        out.append({"E": float(ev[j]), "rho": rho, "dens": dens,
                    "chan_w": (np.sum(u ** 2, axis=0)).tolist()})
    return out, info


def barrier(info):
    """Top and position of the effective K=0 hypercentral barrier (outermost local max)."""
    r, u = info["rho"], info["U00"]
    sel = r > 2.0
    r, u = r[sel], u[sel]
    imin = int(np.argmin(u))
    imax = imin + int(np.argmax(u[imin:]))
    return float(u[imax]), float(r[imax]), float(r[imin]), float(u[imin])


def inner_moments(st, rcut):
    rho, d = st["rho"], st["dens"]
    sel = rho <= rcut
    p_in = float(np.sum(d[sel]))
    r2 = float(np.sum(d[sel] * rho[sel] ** 2) / max(p_in, 1e-300))
    nodes = 0
    return p_in, r2, nodes


def states_with_stabilization(n, vbo, kmax_k, boxes, h, m_alpha):
    """Solve in each box; a state of the largest box is 'stable' if every smaller box has an
    eigenvalue within STAB_TOL of it."""
    runs = []
    emax = None
    for L in sorted(boxes, reverse=True):
        st, info = solve_phem(n, vbo, kmax_k, L, h, m_alpha, emax=emax)
        if emax is None:
            emax = max(barrier(info)[0], 0.0) + 1.0
        runs.append((L, st, info))
    runs = runs[::-1]
    btop, rtop, rmin, umin = barrier(runs[-1][2])
    sB, infoB = runs[-1][1], runs[-1][2]
    stable = []
    for s in sB:
        dE = max(min([abs(s["E"] - t["E"]) for t in r[1]] or [9.9]) for r in runs[:-1])
        p_in, r2, _ = inner_moments(s, rtop)
        stable.append({"E": s["E"], "dE_box": dE, "stable": bool(dE < STAB_TOL and p_in > 0.5),
                       "p_inside": p_in,
                       "rms_rho_inside": math.sqrt(r2), "below_barrier": s["E"] < btop,
                       "chan_w": s["chan_w"]})
    return stable, {"barrier_top": btop, "barrier_rho": rtop, "pocket_rho": rmin,
                    "pocket_U": umin, "K": infoB["K"], "f2": infoB["f2"], "D": infoB["D"],
                    "boxes": list(boxes), "h": h}


def cap_resonances(n, vbo, kmax_k, h, m_alpha, extra=25.0, etas=None, nphi=400):
    """Complex absorbing potential -i eta (rho - rho_c)^2 beyond rho_c = barrier + 3 fm.
    For each eta keep eigenvalues with Re E below barrier top + 1 MeV; follow the localized
    ones (inner c-norm fraction > 0.5) and pick, per trajectory, the eta that minimizes
    |eta dE/deta| (Riss-Meyer). Returns list of {E_R, Gamma, rms_rho_inside, eta}."""
    from scipy.linalg import eig
    # barrier from a quick real build
    H0, rho0, nc0, info0 = build_phem(n, vbo, kmax_k, 40.0, h, m_alpha, nphi)
    btop, rtop, _, _ = barrier(info0)
    rc = rtop + 3.0
    L = rc + extra
    H, rho, nc, info = build_phem(n, vbo, kmax_k, L, h, m_alpha, nphi)
    W = np.repeat(np.where(rho > rc, (rho - rc) ** 2, 0.0), nc)
    inside = np.repeat(rho <= rtop, nc)
    etas = etas if etas is not None else np.geomspace(1e-4, 3e-1, 18)
    emax = max(btop, 0.0) + 1.0
    traj = []          # per eta: list of (E, rms, pin)
    for eta in etas:
        ev, vr = eig(H - 1j * eta * np.diag(W))
        sel = np.where((ev.real < emax) & (ev.real > -60.0))[0]
        found = []
        for j in sel:
            v = vr[:, j]
            cn = np.sum(v * v)
            pin = abs(np.sum(v[inside] ** 2) / cn)
            if pin < 0.5 or pin > 2.0:
                continue
            r2 = np.sum((v[inside] ** 2) * np.repeat(rho[rho <= rtop], nc) ** 2) / np.sum(v[inside] ** 2)
            found.append((ev[j], float(np.sqrt(abs(r2))), pin))
        traj.append(found)
    # link trajectories by nearest energy from eta to eta
    res = []
    seeds = traj[len(traj) // 2]
    for e0, _, _ in seeds:
        path = []
        for k, found in enumerate(traj):
            if not found:
                path.append(None)
                continue
            best = min(found, key=lambda t: abs(t[0] - e0))
            path.append(best if abs(best[0] - e0) < 0.3 else None)
        pts = [(etas[k], p) for k, p in enumerate(path) if p is not None]
        if len(pts) < 3:
            continue
        vel = []
        for i in range(1, len(pts) - 1):
            (ea, pa), (eb, pb), (ec, pc) = pts[i - 1], pts[i], pts[i + 1]
            d = abs(eb * (pc[0] - pa[0]) / (ec - ea))
            vel.append((d, eb, pb))
        d, eb, pb = min(vel, key=lambda t: t[0])
        res.append({"E_R": float(pb[0].real), "Gamma": float(-2 * pb[0].imag),
                    "rms_rho_inside": pb[1], "p_inside": pb[2], "eta": float(eb),
                    "eta_velocity": float(d)})
    # dedupe
    out = []
    for r in sorted(res, key=lambda r: r["E_R"]):
        if not out or abs(r["E_R"] - out[-1]["E_R"]) > 1e-3:
            out.append(r)
    return out, {"barrier_top": btop, "barrier_rho": rtop, "rho_c": rc, "L": L, "h": h,
                 "K": info["K"], "f2": info["f2"], "D": info["D"]}


# ---------------------------------------------------------------- NG replica (n = 3)

def ng_replica(vbo15, m_alpha, e_alpha, L=12.5, factors="ng3", ks=(0, 2, 4, 6), dr=12.5 / 180.0):
    """Module 04 L3174-3203 recipe. Variants (ours, for attribution only): box L, and
    factors='phem' replaces the uniform 3x (which keeps a non-symmetric K=2 channel) by the
    symmetric-state weights f_k f_k'."""
    xg, wg = leggauss(40)
    th, dw = 0.25 * np.pi * (xg + 1.0), 0.25 * np.pi * wg
    km = tuple(ks)
    phik = np.array([np.sin(2.0 * (k // 2 + 1) * th) /
                     np.sqrt(float(np.sum(dw * np.sin(2.0 * (k // 2 + 1) * th) ** 2))) for k in km])
    cas = np.array([(k + 1.5) * (k + 2.5) for k in km])
    nr = int(round(L / dr))
    rg = (np.arange(nr) + 0.5) * dr
    vp = vbo15(np.sqrt(2.0) * rg[:, None] * np.sin(th)[None, :])
    vkk = np.einsum("ai,ri,bi,i->rab", phik, vp, phik, dw)
    if factors == "ng3":
        vkk = 3.0 * vkk
    else:
        f2 = phem_basis(3, max(km) // 2)[4]
        f = np.sqrt(np.array([max(f2[k // 2], 0.0) for k in km]))
        vkk = vkk * f[None, :, None] * f[None, None, :]
    hb = HBAR_C ** 2 / (2.0 * m_alpha)
    nk = len(km)
    H = np.zeros((nr * nk, nr * nk))
    for ir in range(nr):
        b0 = ir * nk
        H[b0:b0 + nk, b0:b0 + nk] = vkk[ir] + np.diag(hb * (2.0 / dr ** 2 + cas / rg[ir] ** 2))
        if ir + 1 < nr:
            b1 = b0 + nk
            off = -hb / dr ** 2 * np.eye(nk)
            H[b0:b0 + nk, b1:b1 + nk] = off
            H[b1:b1 + nk, b0:b0 + nk] = off
    ev = eigh(H, eigvals_only=True, subset_by_index=[0, 5])
    e_h = 3.0 * e_alpha + ev[1]
    return {"L": L, "factors": factors, "K": list(km), "eig_rel_3a": ev[:4].tolist(),
            "E_0plus2": e_h, "Ex_vs_literal": e_h - NG_HOYLE_REF, "Ex_internal": ev[1] - ev[0]}


# ---------------------------------------------------------------- 8Be resonance (n = 2)

def be8_resonance(vbo, m_alpha, e_lo=0.02, e_hi=1.5, rmax=None, h=0.01):
    mu = m_alpha / 2.0
    k2fac = 2.0 * mu / HBAR_C ** 2

    def ratio(E):
        if E <= 1e-4:
            return 0.0
        # outward Numerov for u'' = k2fac (V - E) u, s-wave; interior prob / outer amplitude^2
        r_out = VC / E
        R = max(rmax or 0.0, 1.6 * r_out + 30.0)
        r = np.arange(h, R, h)
        g = k2fac * (vbo(r) - E)
        u = np.zeros_like(r)
        u[0], u[1] = h, 2 * h
        c = h * h / 12.0
        for i in range(1, len(r) - 1):
            u[i + 1] = (2 * u[i] * (1 + 5 * c * g[i]) - u[i - 1] * (1 - c * g[i - 1])) / (1 - c * g[i + 1])
        # interior: up to the (inner) turning point region past the pocket, use r <= 0.5 r_out
        sel = r <= min(12.0, 0.5 * r_out)
        p_in = np.sum(u[sel] ** 2) * h
        # outer amplitude^2 via WKB invariant u^2 + u'^2/k^2 averaged on last 5 fm
        kk = np.sqrt(np.maximum(-g, 1e-12))
        du = np.gradient(u, h)
        tail = r > R - 5.0
        amp2 = np.mean(u[tail] ** 2 + du[tail] ** 2 / kk[tail] ** 2) * np.mean(kk[tail])
        return p_in / amp2

    # bound? (real DVR in 60 fm box)
    r_, d2_ = sine_dvr(60.0, 599)
    hb2mu = HBAR_C ** 2 / (2 * mu)
    e0 = eigh(-hb2mu * d2_ + np.diag(vbo(r_)), eigvals_only=True, subset_by_index=[0, 0])[0]
    if e0 < 0.0:
        return {"E_R": float(e0), "Gamma": 0.0, "bound": True}
    Es = np.geomspace(e_lo, e_hi, 120)
    lr = np.array([math.log(ratio(E)) for E in Es])
    i = int(np.argmax(lr))
    a, b = Es[max(i - 1, 0)], Es[min(i + 1, len(Es) - 1)]
    gr = (math.sqrt(5) - 1) / 2
    for _ in range(60):
        c1, c2 = b - gr * (b - a), a + gr * (b - a)
        if ratio(c1) > ratio(c2):
            b = c2
        else:
            a = c1
    Er = 0.5 * (a + b)
    pk = ratio(Er)

    def half(sign):
        lo, hi = Er, Er
        step = 1e-9
        while ratio(Er + sign * step) > 0.5 * pk:
            step *= 2.0
            if step > 1.0:
                return None
        lo, hi = (Er, Er + step) if sign > 0 else (Er - step, Er)
        for _ in range(60):
            m = 0.5 * (lo + hi)
            inside = ratio(m) > 0.5 * pk
            if sign > 0:
                lo, hi = (m, hi) if inside else (lo, m)
            else:
                lo, hi = (lo, m) if inside else (m, hi)
        return 0.5 * (lo + hi)

    hp, hm = half(+1), half(-1)
    gam = (hp - hm) if (hp and hm) else None
    return {"E_R": Er, "Gamma": gam, "scan_peak_E": float(Es[i])}


# ---------------------------------------------------------------- driver

def run(vbo_doc, kmax_list, boxes, h, conv, nmax=7, nmin=3, r_m=12.42):
    vbo = VBO(vbo_doc, conv=conv, r_m=r_m)
    e_alpha = vbo_doc["e_4he"]
    m_alpha = 2 * M_P + 2 * M_N + e_alpha
    res = {"conv": conv, "c_inf": vbo.c_inf, "r_m": r_m, "e_alpha": e_alpha, "m_alpha": m_alpha, "n": {}}
    rr = np.linspace(1.0, 14.0, 2601)
    vv = vbo(rr)
    im = int(np.argmin(vv))
    res["vbo_min"] = (float(rr[im]), float(vv[im]))
    res["vbo_points"] = {str(x): float(vbo(np.array([x]))[0]) for x in (1.5, 4.2, 6.0, 10.5)}
    zc = rr[im:][np.argmax(vv[im:] > 0)]
    res["vbo_zero"] = float(zc)
    ic = im + int(np.argmax(vv[im:]))
    res["vbo_crest"] = (float(rr[ic]), float(vv[ic]))
    res["be8"] = be8_resonance(vbo, m_alpha)
    for n in range(nmin, nmax + 1):
        per = {}
        for km in kmax_list:
            t0 = time.time()
            st, meta = states_with_stabilization(n, vbo, km, boxes, h, m_alpha)
            cap, cmeta = cap_resonances(n, vbo, km, h, m_alpha)
            meta["seconds"] = round(time.time() - t0, 2)
            per[str(km)] = {"meta": meta, "states": st, "cap": cap, "cap_meta": cmeta}
            loc = [(round(s["E"], 3), round(s["p_inside"], 2)) for s in st if s["p_inside"] > 0.3]
            print(f"[{conv}] n={n} kmax_k={km} K<={meta['K'][-1]} barrier={meta['barrier_top']:.3f}"
                  f"@{meta['barrier_rho']:.1f} pocketU={meta['pocket_U']:.3f}@{meta['pocket_rho']:.1f}"
                  f"\n   box-localized(E,pin)={loc[:6]}"
                  f"\n   CAP={[(round(c['E_R'], 3), round(c['Gamma'], 4), round(c['rms_rho_inside'], 2)) for c in cap]}"
                  f" ({meta['seconds']} s)", file=sys.stderr, flush=True)
        res["n"][str(n)] = per
    return res


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--vbo", required=True)
    ap.add_argument("--out", required=True, help="raw results json (scratch)")
    ap.add_argument("--conv", default="text")
    ap.add_argument("--kmax", default="0,3,6,10,14")
    ap.add_argument("--boxes", default="40,50,60")
    ap.add_argument("--h", type=float, default=0.15)
    ap.add_argument("--nmax", type=int, default=7)
    ap.add_argument("--nmin", type=int, default=3)
    ap.add_argument("--rm", type=float, default=12.42)
    ap.add_argument("--replica", action="store_true")
    a = ap.parse_args(argv)
    doc = json.load(open(a.vbo))
    out = {"vbo_file_sha_m04": doc["m04_sha256"], "vbo_host": doc["host"]}
    if a.replica:
        v15 = VBO(doc, conv="ng15")
        m_alpha = 2 * M_P + 2 * M_N + doc["e_4he"]
        out["ng_replica"] = ng_replica(v15, m_alpha, doc["e_4he"])
        print("NG replica:", out["ng_replica"], file=sys.stderr)
        vt = VBO(doc, conv="text")
        var = []
        for conv, vv in (("ng15", v15), ("text", vt)):
            for L in (12.5, 20.0, 30.0, 40.0):
                for fac in ("ng3", "phem"):
                    r = ng_replica(vv, m_alpha, doc["e_4he"], L=L, factors=fac)
                    r["conv"] = conv
                    var.append(r)
                    print(f"  replica-variant conv={conv:5s} L={L:5.1f} {fac:5s} eig={np.round(r['eig_rel_3a'], 3)}"
                          f" Ex(lit)={r['Ex_vs_literal']:.3f} Ex(int)={r['Ex_internal']:.3f}", file=sys.stderr)
        out["ng_replica_variants"] = var
    out["run"] = run(doc, [int(x) for x in a.kmax.split(",")],
                     [float(x) for x in a.boxes.split(",")], a.h, a.conv, a.nmax, a.nmin, a.rm)
    json.dump(out, open(a.out, "w"), indent=1, default=float)


if __name__ == "__main__":
    main()
