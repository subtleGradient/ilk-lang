#!/usr/bin/env python3
"""Compressible 1D radial medium with swirl, his Maxwell stress, a breaking test, and the void as a pressure cut-off. float64, numba.

Units: c = rho_0 = t_r = 1, so lengths are in c t_r = r_e (2.8179 fm). Per unit length along the axis and per radian.

Lagrangian shells. Faces j = 0..N at radius r_j moving at v_j; cells i between faces i, i+1 hold mass m_i (dm = rho r dr) and angular
momentum per mass l_i = r u_phi. Face 0 is the void's surface: no pressure, no traction. Face N holds the ambient pressure.

  cells     rho_i = m_i/A_i, A_i = (r_{i+1}^2 - r_i^2)/2; P_i = law(rho_i) cut at 0 (the void, ledger T3)
  faces     strain C (rr, r-phi, phi-phi, zz), lower-convected with H = [[a, 0], [g, b]], a = dv/dr, b = v/r, g = r d(u/r)/dr;
            stress s = -mu dev(C det(C)^(-1/3)): its work equals the change of the elastic energy mu/2 (tr C det^(-1/3) - 3)
  swirl     dl_i/dt = (T_{i+1} - T_i)/m_i, T_j = r_j^2 s_rphi_j, T_0 = 0 (the void's surface slips)
  radial    face mass * dv_j/dt = r_j (P_{j-1} - P_j) + normal stresses - dE_swirl/dr_j, with E_swirl = sum 1/2 m_i l_i^2 <r^-2>_i,
            so that swirl and radial energy trade exactly
  shocks    artificial viscosity in compression (numerics axis N3), its loss booked

Each step: the breaking test (L1 on what L2 loads) sets a flag per face, frozen for the step; healing (L4) delays clearing it. The law
for broken medium (L3) then sets each face's modulus, relaxation time and the swirl's inertia. SSP-RK3 for the motion; relaxation
exactly, split in two halves; law N's viscosity implicitly. Every loss is booked."""
from __future__ import annotations

import math

import numpy as np
from numba import njit
from scipy.linalg import solve_banded

ALPHA0 = 1 / 137.035999
PRESS = {"K": 0, "S": 1, "Q": 2}       # constant bulk modulus (his, CM l.153), constant sound speed (ours), K softening as alpha_s^2
LOAD = {"P": 0, "shear": 1, "dh": 2, "vort": 3}
TEST = {"state": 0, "cav": 1, "rate": 2, "tresca": 3, "never": 4}
LAWS3 = ("Y", "T", "Q", "N", "I", "H14", "K")


class Unresolved(Exception):
    """strict mode: continuation undefined or unresolved. .info says what, the quantity and value, where, t, step and resolution. The
    run keeps its last valid state. Never read as a physical disappearance, survival or rejection (proto/amtflow/AGENTS.md)"""

    def __init__(self, what, **info):
        super().__init__(what); self.info = dict(what=what, **info)


class Law:
    """one variant, a value per axis; defaults are his (SHATTER-LEDGER.md section 2)"""
    AXES = ("press", "pc", "load", "test", "de", "tresca_k", "broken", "heal", "tr", "place", "mu", "alpha", "cq", "cl")

    def __init__(self, press="K", pc=0.5, load="P", test="state", de=1.0, tresca_k=1.0, broken="T", heal=0.0, tr=1.0, place=0.0,
                 mu=1.0, alpha=ALPHA0, cq=1.0, cl=0.1):
        self.press, self.pc, self.load, self.test, self.de, self.tresca_k, self.broken = press, pc, load, test, de, tresca_k, broken
        self.heal, self.tr, self.place, self.mu, self.alpha, self.cq, self.cl = heal, tr, place, mu, alpha, cq, cl

    def dict(self):
        return {k: getattr(self, k) for k in self.AXES}


# ---------------------------------------------------------------------------------------------- the medium
@njit(cache=True)
def pressure(rho, kind, pc):
    if kind == 0:
        return max(pc + math.log(max(rho, 1e-300)), 0.0)
    if kind == 1:
        return max(pc + rho - 1.0, 0.0)
    return pc * rho ** (1.0 / pc)


@njit(cache=True)
def sound2(rho, kind, pc):
    if kind == 0:
        return 1.0 / rho if pc + math.log(max(rho, 1e-300)) > 0 else 0.0
    if kind == 1:
        return 1.0 if pc + rho - 1.0 > 0 else 0.0
    return rho ** (1.0 / pc - 1.0)


@njit(cache=True)
def energy(rho, kind, pc):
    """internal energy per mass, e = int_1^rho P/rho^2, constant below the cut-off"""
    if kind == 0:
        x = max(rho, math.exp(-pc))
        return pc * (1 - 1 / x) + 1 - (math.log(x) + 1) / x
    if kind == 1:
        x = max(rho, 1 - pc)
        return (pc - 1) * (1 - 1 / x) + math.log(x)
    n = 1.0 / pc
    return pc * (rho ** (n - 1) - 1) / (n - 1)


def equilibrium(kind, pc, u):
    """density of steady swirl at speed u: Bernoulli h(rho) + u^2/2 = h(1). Zero where the medium has let go"""
    u = np.asarray(u, float)
    if kind == "K":
        rho = 1 / (1 + u * u / 2)
        return np.where(rho > math.exp(-pc), rho, 0.0)
    if kind == "S":
        rho = np.exp(-u * u / 2)
        return np.where(rho > 1 - pc, rho, 0.0)
    n = 1 / pc
    return np.clip(1 - (n - 1) / (pc * n) * u * u / 2, 0, None) ** (1 / (n - 1))


def wall_speed(kind, pc):
    return {"K": math.sqrt(2 * (math.exp(pc) - 1)), "S": math.sqrt(-2 * math.log(1 - pc)), "Q": math.sqrt(2 * pc / (1 - pc))}[kind]


# ---------------------------------------------------------------------------------------------- the step
@njit(cache=True)
def geometry(r, m, l):
    N = m.shape[0]
    A = np.empty(N); X = np.empty(N)
    for i in range(N):
        A[i] = 0.5 * (r[i + 1] ** 2 - r[i] ** 2)
        X[i] = math.log(r[i + 1] / r[i]) / A[i]
    g = np.zeros(N + 1)
    for j in range(1, N):
        g[j] = -2.0 / r[j] ** 2 * (l[j] * X[j] - l[j - 1] * X[j - 1]) / (X[j] - X[j - 1])
    g[N] = -2.0 * l[N - 1] / r[N] ** 2
    return A, X, g


@njit(cache=True)
def rhs(r, v, l, C, m, mu, inert, Pout, kind, pc, cq, cl, dr, dv, dl, dC):
    """returns (power into the outer medium by pressure, by torque; power lost to artificial viscosity)"""
    N = m.shape[0]
    A, X, g = geometry(r, m, l)
    P = np.empty(N); q = np.empty(N)
    for i in range(N):
        rho = m[i] / A[i]
        P[i] = pressure(rho, kind, pc)
        dvv = v[i + 1] - v[i]
        q[i] = (cq * rho * dvv * dvv + cl * rho * math.sqrt(sound2(rho, kind, pc)) * abs(dvv)) if dvv < 0 else 0.0
    srr = np.empty(N + 1); srp = np.empty(N + 1); spp = np.empty(N + 1)
    for j in range(N + 1):
        if j == 0:
            a = (v[1] - v[0]) / (r[1] - r[0])
        elif j == N:
            a = (v[N] - v[N - 1]) / (r[N] - r[N - 1])
        else:
            a = (v[j + 1] - v[j - 1]) / (r[j + 1] - r[j - 1])
        b = v[j] / r[j]
        crr, crt, ctt, czz = C[0, j], C[1, j], C[2, j], C[3, j]
        det = (crr * ctt - crt * crt) * czz
        f = det ** (-1.0 / 3.0)
        tr3 = f * (crr + ctt + czz) / 3.0
        srr[j] = -mu[j] * (f * crr - tr3); srp[j] = -mu[j] * f * crt; spp[j] = -mu[j] * (f * ctt - tr3)
        gj = g[j] if j > 0 else 0.0
        dC[0, j] = -2 * (a * crr + gj * crt)
        dC[1, j] = -(crt * b + a * crt + gj * ctt)
        dC[2, j] = -2 * b * ctt
        dC[3, j] = 0.0
    for i in range(N):
        Tin = 0.0 if i == 0 else r[i] ** 2 * srp[i]
        dl[i] = (r[i + 1] ** 2 * srp[i + 1] - Tin) / m[i] * inert[i]
    pq = 0.0
    for i in range(N):
        pq += q[i] * (r[i + 1] * v[i + 1] - r[i] * v[i])
    for j in range(N + 1):
        Pl = 0.0 if j == 0 else P[j - 1] + q[j - 1]
        Pr = Pout if j == N else P[j] + q[j]
        F = r[j] * (Pl - Pr)
        sl = 0.0 if j == 0 else 0.5 * (srr[j - 1] + srr[j])
        sr = srr[N] if j == N else 0.5 * (srr[j] + srr[j + 1])
        F += r[j] * (sr - sl)
        M = 0.0
        if j > 0:
            F -= 0.5 * (0.5 * (spp[j - 1] + spp[j]) - sl) * (r[j] - r[j - 1])
            F -= 0.5 * m[j - 1] * l[j - 1] ** 2 * (1.0 / r[j] - X[j - 1] * r[j]) / A[j - 1]
            M += 0.5 * m[j - 1]
        if j < N:
            F -= 0.5 * (0.5 * (spp[j] + spp[j + 1]) - sr) * (r[j + 1] - r[j])
            F -= 0.5 * m[j] * l[j] ** 2 * (-1.0 / r[j] + X[j] * r[j]) / A[j]
            M += 0.5 * m[j]
        dv[j] = F / M
        dr[j] = v[j]
    return Pout * r[N] * v[N], -r[N] ** 2 * srp[N] * l[N - 1] / r[N] ** 2, -pq


@njit(cache=True)
def faces_state(r, v, l, C, m, kind, pc, load, test, de, tk, alpha, tr):
    """alpha_s^2 and the breaking test at faces"""
    N = m.shape[0]
    A, X, g = geometry(r, m, l)
    a2 = np.empty(N + 1); brk = np.zeros(N + 1, np.bool_)
    vs2 = alpha
    for j in range(N + 1):
        il, ir = max(j - 1, 0), min(j, N - 1)
        P = 0.5 * (pressure(m[il] / A[il], kind, pc) + pressure(m[ir] / A[ir], kind, pc)) if 0 < j < N else pressure(m[ir] / A[ir], kind, pc)
        if j == 0:
            P = 0.0
        lj = 0.5 * (l[il] + l[ir]) if 0 < j < N else (l[0] if j == 0 else l[N - 1])
        u = lj / r[j]; vr = v[j]
        if load == 0:
            x = P / pc
        elif load == 1:
            x = 1 - u * u / vs2 - vr * vr
        elif load == 2:
            x = 1 - u * u - vr * vr
        else:
            om = (l[ir] - l[il]) / max(0.5 * (r[min(j + 1, N)] ** 2 - r[max(j - 1, 0)] ** 2), 1e-300) if 0 < j < N else 0.0   # vorticity = (1/r) dl/dr
            ur = 0.5 * r[j] * om
            x = 1 - ur * ur / vs2 - (u * u - ur * ur + vr * vr)
        a2[j] = x
        if test == 0:
            brk[j] = x <= (alpha / de) ** 2
        elif test == 1:
            brk[j] = x <= 0
        elif test == 2:
            brk[j] = tr * abs(g[j]) >= de
        elif test == 3:
            crr, crt, ctt, czz = C[0, j], C[1, j], C[2, j], C[3, j]
            f = ((crr * ctt - crt * crt) * czz) ** (-1.0 / 3.0)
            brk[j] = alpha * f * abs(crt) >= tk * alpha * pc                 # |s_rphi| = mu f |C_rphi| >= k Pi_shear, mu = alpha
    return a2, brk


class Run:
    """state: r, v (faces), m, l (cells), C (faces)"""

    def __init__(self, law: Law, a0, gamma_factor=1.0, N=600, n0=40, rout=1000.0, start="vortex", mu_zero=False, strict=None):
        """strict (no default; Tom's rule, proto/amtflow/AGENTS.md):
          True   no artificial viscosity (law.cq = law.cl = 0 required), no floors, offsets or caps. The wall is his free surface (P = 0
                 inside, traction-free; CM l.217, NG l.651). Every RK stage must keep the shells in order and every cell of the medium
                 above the cut-off density (P > 0, his DeltaP <= P_c); a medium cell reaching P <= 0 would be a new interface opening,
                 for which no evolution law is given: the run stops (Unresolved), keeping the state at the start of that step.
          False  the historical path (artificial viscosity, floors), bit for bit for replay; diagnostic only"""
        if strict is None:
            raise TypeError("choose strict=True (no regularization; evidence) or strict=False (the historical regularized path; diagnostic only)")
        self.strict = bool(strict)
        if self.strict and (law.cq != 0 or law.cl != 0):
            raise ValueError("strict: artificial viscosity is an invented dissipation; use Law(cq=0, cl=0)")
        self.law, self.a0, self.mu_zero, self.dtmax = law, a0, mu_zero, 0.25
        self.kind = PRESS[law.press]
        uw = wall_speed(law.press, law.pc)
        self.uw, self.G0 = uw, a0 * uw                                  # l at the wall = Gamma/2pi
        h = a0 / n0; lo, hi = 1e-9, 1.0
        for _ in range(200):
            k = (lo + hi) / 2
            lo, hi = (k, hi) if h * math.expm1(min(k * N, 700)) / math.expm1(k) < (rout - 1) * a0 else (lo, k)
        self.r = a0 + h * np.expm1(k * np.arange(N + 1)) / math.expm1(k)
        rc = np.sqrt((self.r[1:] ** 2 + self.r[:-1] ** 2) / 2)
        if start == "vortex":
            rho = equilibrium(law.press, law.pc, self.G0 / rc) if self.strict else np.maximum(equilibrium(law.press, law.pc, self.G0 / rc), 1e-12)
        else:
            rho = np.ones(N)
        self.rc = {"K": math.exp(-law.pc), "S": 1 - law.pc}.get(law.press, 0.0)               # the cut-off density (Q: none)
        self.m = rho * 0.5 * np.diff(self.r ** 2)
        self.l = np.zeros(N) if start == "still" else np.full(N, self.G0 * gamma_factor)
        self.v = np.zeros(N + 1)
        self.C = np.zeros((4, N + 1)); self.C[0] = self.C[2] = self.C[3] = 1.0
        rho_out = float(rho[-1])
        self.Pout = float(pressure(rho_out, self.kind, law.pc))
        self.last_broken = np.full(N + 1, -1e300); self.brk = np.zeros(N + 1, np.bool_); self.a2 = np.ones(N + 1)
        self.t, self.steps, self.lost, self.lostq, self.wout, self.tout = 0.0, 0, 0.0, 0.0, 0.0, 0.0
        if self.strict:
            self._check((self.r, self.v, self.l, self.C), "start")
            sw = self.swirl()                                                                   # books per swirl energy; a still start: per |E0|
            self.E0 = self.books()["total"]; self.Es0 = sw if sw > 0 else abs(self.E0)
        else:
            self.E0 = self.books()["total"]; self.Es0 = max(self.swirl(), 1e-300) if start != "still" else max(self.books()["outer"] * 1e-6, 1e-300)

    # ---- laws for broken medium
    def coefficients(self, update=False):
        """moduli, relaxation times and swirl inertia for the current state. Only the step itself (update=True) records when a face
        was last broken, so that looking at a run never changes it"""
        L = self.law
        a2, now = faces_state(self.r, self.v, self.l, self.C, self.m, self.kind, L.pc, LOAD[L.load], TEST[L.test], L.de, L.tresca_k, L.alpha, L.tr)
        last = self.last_broken.copy(); last[now] = self.t
        if update:
            self.last_broken = last
        brk = now | ((self.t - last <= L.heal) if L.heal >= 0 else (last > -1e299))
        if update:
            self.a2, self.brk = a2, brk
        mu = np.full(len(a2), 0.0 if (self.mu_zero or L.broken == "N") else L.alpha * L.mu)
        tr = np.full(len(a2), L.tr)
        if L.place > 0:
            tr[self.r < L.place] = np.inf
        inert = np.ones(len(self.m))
        if L.broken in "YT" or L.broken == "Q":
            mu[brk] = 0.0
        if self.strict:
            return self._strict_laws(a2, brk, mu, tr, inert)
        s = np.sqrt(np.clip(a2, 0, 1))
        if L.broken == "T":
            tr = tr * np.maximum(s, 1e-12)
        if L.broken == "Q":
            mu = mu * s * s
        if L.broken == "H14":
            tr = tr / np.maximum(s, 1e-12)
        if L.broken == "I":
            inert = 0.5 * (s[1:] + s[:-1])
        return mu, tr, inert

    def _strict_laws(self, a2, brk, mu, tr, inert):
        """alpha_s^2 = a2 exactly: no cap at 1, no floor at 0. Where a law needs alpha_s and a2 < 0 it is not defined: stop.
        T: t_r alpha_s (broken faces forget their strain, so t_r there is 0, whose exact limit is that reset). Q: mu alpha_s^2 on unbroken
        faces. H14: t_r / alpha_s (alpha_s = 0: no relaxation, the exact limit). I: inertia alpha_s. N: viscosity alpha_s (in viscous())"""
        L = self.law; b = L.broken
        need = {"T": ~brk, "Q": ~brk, "H14": np.ones_like(brk), "I": np.ones_like(brk), "N": np.ones_like(brk)}.get(b)
        if need is not None and (need & (a2 < 0)).any():
            j = int(np.argmax(need & (a2 < 0)))
            raise Unresolved(f"alpha_s^2 < 0 where law {b} needs alpha_s", quantity="alpha_s^2", value=float(a2[j]), face=j, r=float(self.r[j]), t=self.t, step=self.steps)
        s = np.sqrt(np.where(need if need is not None else False, a2, 0.0))
        if b == "T":
            tr = np.where(brk, 0.0, tr * s)
        if b == "Q":
            mu = np.where(brk, 0.0, mu * a2)
        if b == "H14":
            tr = np.divide(tr, s, out=np.full(tr.shape, np.inf), where=s > 0)
        if b == "I":
            inert = 0.5 * (s[1:] + s[:-1])
        return mu, tr, inert

    def _check(self, y, stage):
        """strict only: the state y = (r, v, l, C) must be inside the law's domain. Stops (Unresolved); changes nothing"""
        r, v, l, C = y
        info = dict(stage=stage, t=self.t, step=self.steps, N=len(self.m), a0=self.a0)
        for name, x in (("r", r), ("v", v), ("l", l), ("C", C)):
            if not np.isfinite(x).all():
                raise Unresolved("non-finite state", quantity=name, **info)
        if not (r[0] > 0 and (np.diff(r) > 0).all()):
            j = int(np.argmin(np.r_[r[0], np.diff(r)]))
            raise Unresolved("shells out of order or the wall at r <= 0 (a shock or a collapse to the axis; no law given here)", quantity="dr", index=j,
                             value=float(np.r_[r[0], np.diff(r)][j]), **info)
        rho = self.m / (0.5 * np.diff(r ** 2))
        bad = rho <= self.rc if self.rc > 0 else rho <= 0
        if bad.any():
            j = int(np.argmax(bad))
            raise Unresolved("medium at or below the cut-off density: P <= 0, outside the law's domain (DeltaP <= P_c, NG l.636); "
                             "a new interface would open, and no law is given for that", quantity="rho", value=float(rho[j]), rho_cut=self.rc, cell=j,
                             r=float(r[j]), cells=int(bad.sum()), **info)
        det = (C[0] * C[2] - C[1] ** 2) * C[3]
        if (det <= 0).any():
            raise Unresolved("strain det(C) <= 0", quantity="det C", value=float(det.min()), face=int(np.argmin(det)), **info)

    # ---- time
    def dt(self, cfl):
        A = 0.5 * np.diff(self.r ** 2); rho = self.m / A
        cs = np.sqrt(self._sound2(rho))
        dv = np.abs(np.diff(self.v))
        if self.strict:                                                                         # no signal anywhere: no CFL bound (exact)
            den = cs + 4 * self.law.cq * dv + math.sqrt(self.law.alpha * self.law.mu * 3)
            h = cfl * float(np.min(np.divide(np.diff(self.r), den, out=np.full(den.shape, np.inf), where=den > 0)))
        else:
            h = cfl * np.min(np.diff(self.r) / (cs + 4 * self.law.cq * dv + math.sqrt(self.law.alpha * self.law.mu * 3) + 1e-12))
        return min(h, self.dtmax * self.law.tr if math.isfinite(self.law.tr) else h)           # Strang-split relaxation: error ~ (h/t_r)^2/12

    def _sound2(self, rho):
        k, pc = self.law.press, self.law.pc
        if k == "K":
            return np.where(pc + np.log(np.maximum(rho, 1e-300)) > 0, 1 / rho, 0.0)
        if k == "S":
            return np.where(pc + rho - 1 > 0, 1.0, 0.0)
        return rho ** (1 / pc - 1)

    def relax(self, tr, h, mu):
        E = self.elastic(mu)
        f = np.exp(-np.divide(h, tr, out=np.full(tr.shape, np.inf), where=tr > 0)) if self.strict else np.exp(-h / tr)   # strict: t_r = 0 exactly
        self.C[0] = 1 + (self.C[0] - 1) * f; self.C[2] = 1 + (self.C[2] - 1) * f; self.C[3] = 1 + (self.C[3] - 1) * f; self.C[1] *= f
        if self.law.broken in "YTQ":
            self.C[:, self.brk] = np.array([1.0, 0.0, 1.0, 1.0])[:, None]               # self.brk: the flags of this step                 # broken medium forgets its strain
        self.lost += E - self.elastic(mu)

    def viscous(self, h):
        """law N: torque from nu = alpha_s v_s^2 t_r, SDIRK2 on a tridiagonal"""
        A, X, g = geometry(self.r, self.m, self.l)
        N = len(self.m); rho_f = np.empty(N + 1)
        rho = self.m / A; rho_f[1:-1] = 0.5 * (rho[1:] + rho[:-1]); rho_f[0], rho_f[-1] = rho[0], rho[-1]
        eta = rho_f * (np.sqrt(self.a2) if self.strict else np.sqrt(np.clip(self.a2, 0, 1))) * self.law.alpha * self.law.tr   # strict: a2 >= 0 checked
        k = -2 * eta[1:-1] / np.diff(X)
        lo, di, up = np.zeros(N), np.zeros(N), np.zeros(N)
        lo[1:] = -k * X[:-1] / self.m[1:]; up[:-1] = -k * X[1:] / self.m[:-1]
        di[1:] += k * X[1:] / self.m[1:]; di[:-1] += k * X[:-1] / self.m[:-1]
        Es = self.swirl()
        G = 1 - 1 / math.sqrt(2)
        Mx = np.stack([np.r_[0, -G * h * up[:-1]], 1 - G * h * di, np.r_[-G * h * lo[1:], 0]])
        F = lambda L_: di * L_ + np.r_[0, lo[1:] * L_[:-1]] + np.r_[up[:-1] * L_[1:], 0]  # noqa: E731
        k1 = solve_banded((1, 1), Mx, F(self.l)); k2 = solve_banded((1, 1), Mx, F(self.l + (1 - G) * h * k1))
        self.l = self.l + h * ((1 - G) * k1 + G * k2)
        self.lost += Es - self.swirl()

    def step(self, cfl=0.4, t_end=None):
        if not self.strict:
            return self._step(cfl, t_end)
        keep = self.state()
        try:
            return self._step(cfl, t_end)
        except Unresolved as e:
            self.load(keep)                                                                     # the last valid state, untouched
            e.info.setdefault("t", self.t); e.info.setdefault("step", self.steps); raise

    def _step(self, cfl=0.4, t_end=None):
        mu, tr, inert = self.coefficients(update=True)
        h = self.dt(cfl)
        if t_end is not None:
            h = min(h, t_end - self.t)
        if self.strict and not (math.isfinite(h) and self.t + h > self.t):
            raise Unresolved("the clock does not advance (no finite step, or t + dt == t in float64)", quantity="dt", value=h, t=self.t, step=self.steps)
        t_hit = t_end is not None and h == t_end - self.t
        self.relax(tr, h / 2, mu)
        if self.law.broken == "N":
            self.viscous(h / 2)
        y0 = (self.r.copy(), self.v.copy(), self.l.copy(), self.C.copy())
        L = self.law
        pw = np.zeros(3)

        def f(y):
            dr, dv, dl, dC = np.empty_like(y[0]), np.empty_like(y[1]), np.empty_like(y[2]), np.empty_like(y[3])
            p = rhs(y[0], y[1], y[2], y[3], self.m, mu, inert, self.Pout, self.kind, L.pc, L.cq, L.cl, dr, dv, dl, dC)
            return (dr, dv, dl, dC), np.array(p)
        S = self.strict
        if S:
            self._check(y0, "after relaxation")
        k1, p1 = f(y0); y1 = tuple(a + h * b for a, b in zip(y0, k1))
        if S:
            self._check(y1, "stage 1")
        k2, p2 = f(y1); y2 = tuple(0.75 * a + 0.25 * (b + h * c) for a, b, c in zip(y0, y1, k2))
        if S:
            self._check(y2, "stage 2")
        k3, p3 = f(y2); y3 = tuple(a / 3 + 2 / 3 * (b + h * c) for a, b, c in zip(y0, y2, k3))
        if S:
            self._check(y3, "end of step")
        pw = h * (p1 / 6 + p2 / 6 + 2 * p3 / 3)
        self.r, self.v, self.l, self.C = y3
        self.wout += pw[0]; self.tout += pw[1]; self.lostq += pw[2]
        if L.broken == "N":
            self.viscous(h / 2)
        self.t = t_end if (S and t_hit) else self.t + h; self.steps += 1
        mu2, tr2, _ = self.coefficients(update=True)
        self.relax(tr2, h / 2, mu2)
        if S:
            self._check((self.r, self.v, self.l, self.C), "after relaxation")
        if not (np.isfinite(self.v).all() and np.isfinite(self.l).all() and self.r[0] > 0):
            raise FloatingPointError("blow-up")

    # ---- numbers
    def swirl(self):
        A, X, g = geometry(self.r, self.m, self.l)
        return float(0.5 * (self.m * self.l ** 2 * X).sum())

    def elastic(self, mu=None):
        if mu is None:
            mu = self.coefficients()[0]
        C = self.C; det = (C[0] * C[2] - C[1] ** 2) * C[3]; f = det ** (-1 / 3)
        A = 0.5 * np.diff(self.r ** 2); w = np.zeros(len(self.r)); w[1:] += A / 2; w[:-1] += A / 2
        return float((0.5 * mu * (f * (C[0] + C[2] + C[3]) - 3) * w).sum())

    def books(self):
        A = 0.5 * np.diff(self.r ** 2); rho = self.m / A
        M = np.zeros(len(self.r)); M[1:] += self.m / 2; M[:-1] += self.m / 2
        o = dict(radial=float(0.5 * (M * self.v ** 2).sum()), swirl=self.swirl(), internal=float(sum(mi * energy(x, self.kind, self.law.pc) for mi, x in zip(self.m, rho))),
                 elastic=self.elastic())
        o["outer"] = self.Pout * 0.5 * self.r[-1] ** 2                         # work against the ambient pressure, as potential
        o["total"] = o["radial"] + o["swirl"] + o["internal"] + o["elastic"] + o["outer"]
        return o

    def look(self):
        b = self.books()
        A = 0.5 * np.diff(self.r ** 2); rho = self.m / A
        i = np.nonzero(self.brk)[0]
        voids = int((self._sound2(rho[1:]) == 0).sum())                                  # cells past the cut-off away from the wall
        return dict(t=self.t, a=float(self.r[0]), G=float(self.l[0] / self.G0), u_wall=float(self.l[0] / self.r[0]), rho_wall=float(rho[0]),
                    r_broken=float(self.r[i[-1]]) if len(i) else 0.0, n_broken=int(len(i)), voids_inside=voids,
                    J=float(np.sum(self.m * self.l)), books=(b["total"] + self.lost + self.lostq + self.tout - self.E0) / self.Es0, lost=self.lost, lostq=self.lostq, **{f"E_{k}": v for k, v in b.items()})

    def state(self):
        return dict(r=self.r.copy(), v=self.v.copy(), m=self.m.copy(), l=self.l.copy(), C=self.C.copy(), last_broken=self.last_broken.copy(),
                    t=self.t, steps=self.steps, lost=self.lost, lostq=self.lostq, wout=self.wout, tout=self.tout)

    def load(self, s):
        for k, v in s.items():
            setattr(self, k, v.copy() if isinstance(v, np.ndarray) else v)
