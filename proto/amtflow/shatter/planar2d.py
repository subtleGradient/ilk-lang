#!/usr/bin/env python3
"""The shatter model in 2D planar flow: a compressible medium with his Maxwell stress that breaks (COLLIDER-PLAN, stage 2D). float64, numba.

Units c = rho_0 = t_r = 1 (lengths in c t_r = r_e). A periodic square of side L on N x N cells.

  mass, momentum   d(rho)/dt + div(rho u) = 0;  d(rho u)/dt + div(rho u u + P I) = div s.   P = law(rho), cut at 0: where the medium
                   has let go it carries no pressure and its density can fall towards zero (the void; ledger T3). Where the cut applies is
                   the closure axis `cut` (SHATTER-CLOSURE.md section 4): "any" = every cell (the first closure), "broken" = only medium
                   that has broken; unbroken medium carries tension (P < 0 on the same law), and once let go a cell stays let go until it
                   is compressed back past the cut-off density. Tension energy released when such a cell breaks is booked. HLL fluxes with
                   minmod-limited reconstruction of rho, u, v, which keep the density positive next to a void; a density floor (axis N2)
  strain           C (xx, xy, yy, zz) at cells: dC/dt = -u.grad C - C G - G^T C - (C - 1)/t_r (lower convected, G_ij = d_j u_i);
                   stress s = -mu dev(C det(C)^(-1/3)), whose work is the change of the elastic energy mu/2 (tr C det^(-1/3) - 3)
  breaking         per cell, the test of axis L1 on what axis L2 loads (as core1d.py), frozen for a step; healing (L4); the law for broken
                   medium (L3: Y, T, Q, K); relaxation exactly, split in two halves; strain of broken medium forgotten, its energy booked
  time             SSP-RK2; dt from the fastest signal (flow, sound, shear wave) and at most dtmax t_r

Two modes, chosen by every caller (strict= has no default; proto/amtflow/AGENTS.md, Tom's rule of 2026-12-12):
  strict=True   no density floor, no clamps, no caps, no forced steps. The state must stay inside the law's domain: rho above the
                cut-off (P > 0; his DeltaP <= P_c, NG l.636), strain det > 0, finite, a clock that advances. The first stage or face
                that leaves it stops the run: the last valid state (the start of that step) is kept and Unresolved says what, where,
                when, at which step and grid. An opening void is therefore unresolved here: neither his texts nor this code give a law
                for evolving through a newly opening interface (task-amtflow-no-fudge). Exact limits only: tr -> 0 relaxes at once.
  strict=False  the regularized path of the historical receipts (floor 1e-6, pressure cut-off, clamps), kept bit for bit for
                replay. Diagnostic only: it never supports a physical conclusion.
Laws are core1d.Law, so a variant means the same thing in 1D and 2D. Load "shear" (base B) counts the whole speed against v_s: in a
plane there is no distinguished swirl, so this is CA-5's reading (i). Load "vort" and relaxation "by place" need a centre: not in 2D."""
from __future__ import annotations

import math

import numpy as np
from numba import njit

from core1d import ALPHA0, LOAD, PRESS, TEST, Law, energy, pressure, sound2  # noqa: F401

LAWS2 = {"Y": 0, "T": 1, "Q": 2, "K": 3}


from core1d import Unresolved  # noqa: E402,F401  (one exception type for the 1D and 2D strict paths)
CUTS = {"any": 0, "broken": 1}


def rho_cut(kind, pc):
    """density at which the law reaches P = 0 (0: never)"""
    return math.exp(-pc) if kind == 0 else (1 - pc if kind == 1 else 0.0)


@njit(cache=True)
def pt(rho, kind, pc, clip):
    """pressure; without the cut where the medium has not let go (clip False)"""
    if clip or kind == 2:
        return pressure(rho, kind, pc)
    if kind == 0:
        return pc + math.log(max(rho, 1e-300))
    return pc + rho - 1.0


@njit(cache=True)
def st(rho, kind, pc, clip):
    if clip or kind == 2:
        return sound2(rho, kind, pc)
    return 1.0 / rho if kind == 0 else 1.0


@njit(cache=True)
def et(rho, kind, pc, clip):
    """internal energy per mass; under tension the same integral without the cut"""
    if clip or kind == 2:
        return energy(rho, kind, pc)
    if kind == 0:
        return pc * (1 - 1 / rho) + 1 - (math.log(rho) + 1) / rho
    return (pc - 1) * (1 - 1 / rho) + math.log(rho)


# ---------------------------------------------------------------------------------------------------------- kernels
@njit(cache=True)
def minmod(a, b):
    if a * b <= 0.0:
        return 0.0
    return a if abs(a) < abs(b) else b


@njit(cache=True)
def mc(a, b):
    """monotonised central limiter: less diffusive than minmod (numerics axis N3)"""
    if a * b <= 0.0:
        return 0.0
    m = min(2 * abs(a), 2 * abs(b), 0.5 * abs(a + b))
    return m if a > 0 else -m


@njit(cache=True)
def slope(a, b, lim):
    return minmod(a, b) if lim == 0 else mc(a, b)


@njit(cache=True)
def hll(rl, ul, vl, rr, ur, vr, kind, pc, axis, kl=True, kr=True):
    """HLL flux of (rho, rho u, rho v) across a face normal to x (axis 0) or y (axis 1); kl, kr: is the pressure cut on that side"""
    pl, pr = pt(rl, kind, pc, kl), pt(rr, kind, pc, kr)
    cl, cr = math.sqrt(st(rl, kind, pc, kl)), math.sqrt(st(rr, kind, pc, kr))
    nl, nr = (ul, ur) if axis == 0 else (vl, vr)
    sl = min(nl - cl, nr - cr); sr = max(nl + cl, nr + cr)
    fl0 = rl * nl; fr0 = rr * nr
    fl1 = rl * ul * nl + (pl if axis == 0 else 0.0); fr1 = rr * ur * nr + (pr if axis == 0 else 0.0)
    fl2 = rl * vl * nl + (pl if axis == 1 else 0.0); fr2 = rr * vr * nr + (pr if axis == 1 else 0.0)
    if sl >= 0.0:
        return fl0, fl1, fl2, sl, sr
    if sr <= 0.0:
        return fr0, fr1, fr2, sl, sr
    d = sr - sl
    return ((sr * fl0 - sl * fr0 + sl * sr * (rr - rl)) / d, (sr * fl1 - sl * fr1 + sl * sr * (rr * ur - rl * ul)) / d,
            (sr * fl2 - sl * fr2 + sl * sr * (rr * vr - rl * vl)) / d, sl, sr)


@njit(cache=True)
def rhs(U, C, mu, inert, dx, kind, pc, floor, dU, dC, lim, clip, fcheck=-1.0):
    """dU (rho, rho u, rho v) and dC; returns the fastest signal speed and the number of faces whose reconstructed density is at or
    below fcheck (strict: the cut-off, outside the law's domain; -1: not counted)"""
    N = U.shape[1]
    rho = np.empty((N, N)); u = np.empty((N, N)); v = np.empty((N, N))
    for i in range(N):
        for j in range(N):
            r = max(U[0, i, j], floor); rho[i, j] = r; u[i, j] = U[1, i, j] / r; v[i, j] = U[2, i, j] / r
    dU[:] = 0.0
    smax = 0.0; nbad = 0
    for axis in range(2):
        for i in range(N):
            for j in range(N):
                # face between cell (i, j) and its neighbour +1 along axis
                if axis == 0:
                    im, ip, ipp = (i - 1) % N, (i + 1) % N, (i + 2) % N
                    A = (rho[im, j], u[im, j], v[im, j]); B = (rho[i, j], u[i, j], v[i, j]); Cc = (rho[ip, j], u[ip, j], v[ip, j]); D = (rho[ipp, j], u[ipp, j], v[ipp, j])
                else:
                    jm, jp, jpp = (j - 1) % N, (j + 1) % N, (j + 2) % N
                    A = (rho[i, jm], u[i, jm], v[i, jm]); B = (rho[i, j], u[i, j], v[i, j]); Cc = (rho[i, jp], u[i, jp], v[i, jp]); D = (rho[i, jpp], u[i, jpp], v[i, jpp])
                L = [0.0, 0.0, 0.0]; R = [0.0, 0.0, 0.0]
                for q in range(3):
                    L[q] = B[q] + 0.5 * slope(B[q] - A[q], Cc[q] - B[q], lim)
                    R[q] = Cc[q] - 0.5 * slope(Cc[q] - B[q], D[q] - Cc[q], lim)
                if L[0] <= fcheck or R[0] <= fcheck:
                    nbad += 1
                L[0] = max(L[0], floor); R[0] = max(R[0], floor)
                kr = clip[(i + 1) % N, j] if axis == 0 else clip[i, (j + 1) % N]
                f0, f1, f2, sl, sr = hll(L[0], L[1], L[2], R[0], R[1], R[2], kind, pc, axis, clip[i, j], kr)
                smax = max(smax, abs(sl), abs(sr))
                if axis == 0:
                    dU[0, i, j] -= f0 / dx; dU[1, i, j] -= f1 / dx; dU[2, i, j] -= f2 / dx
                    dU[0, ip, j] += f0 / dx; dU[1, ip, j] += f1 / dx; dU[2, ip, j] += f2 / dx
                else:
                    dU[0, i, j] -= f0 / dx; dU[1, i, j] -= f1 / dx; dU[2, i, j] -= f2 / dx
                    dU[0, i, jp] += f0 / dx; dU[1, i, jp] += f1 / dx; dU[2, i, jp] += f2 / dx
    # stress
    sxx = np.empty((N, N)); sxy = np.empty((N, N)); syy = np.empty((N, N))
    for i in range(N):
        for j in range(N):
            cxx, cxy, cyy, czz = C[0, i, j], C[1, i, j], C[2, i, j], C[3, i, j]
            det = (cxx * cyy - cxy * cxy) * czz
            f = det ** (-1.0 / 3.0) if det > 0 else 1.0
            t3 = f * (cxx + cyy + czz) / 3.0
            m = mu[i, j]
            sxx[i, j] = -m * (f * cxx - t3); sxy[i, j] = -m * f * cxy; syy[i, j] = -m * (f * cyy - t3)
            if m > 0:
                smax = max(smax, abs(u[i, j]) + abs(v[i, j]) + math.sqrt(3.0 * m * max(f * max(cxx, cyy, czz), 1.0) / rho[i, j]))
    for i in range(N):
        im, ip = (i - 1) % N, (i + 1) % N
        for j in range(N):
            jm, jp = (j - 1) % N, (j + 1) % N
            dU[1, i, j] += ((sxx[ip, j] - sxx[im, j]) + (sxy[i, jp] - sxy[i, jm])) / (2 * dx) * inert[i, j]
            dU[2, i, j] += ((sxy[ip, j] - sxy[im, j]) + (syy[i, jp] - syy[i, jm])) / (2 * dx) * inert[i, j]
            # strain: G_ij = d_j u_i, central
            gxx = (u[ip, j] - u[im, j]) / (2 * dx); gxy = (u[i, jp] - u[i, jm]) / (2 * dx)
            gyx = (v[ip, j] - v[im, j]) / (2 * dx); gyy = (v[i, jp] - v[i, jm]) / (2 * dx)
            cxx, cxy, cyy = C[0, i, j], C[1, i, j], C[2, i, j]
            # - C G - G^T C, C symmetric 2x2 block
            dC[0, i, j] = -2.0 * (cxx * gxx + cxy * gyx)
            dC[1, i, j] = -(cxx * gxy + cxy * gyy + gxx * cxy + gyx * cyy)
            dC[2, i, j] = -2.0 * (cxy * gxy + cyy * gyy)
            dC[3, i, j] = 0.0
            # advection, first-order upwind
            for q in range(4):
                c0 = C[q, i, j]
                ddx = (c0 - C[q, im, j]) if u[i, j] > 0 else (C[q, ip, j] - c0)
                ddy = (c0 - C[q, i, jm]) if v[i, j] > 0 else (C[q, i, jp] - c0)
                dC[q, i, j] -= (u[i, j] * ddx + v[i, j] * ddy) / dx
    return smax, nbad


@njit(cache=True)
def state_fields(U, C, kind, pc, load, test, de, tk, alpha, tr, dx, floor, clip):
    """alpha_s^2 and the breaking test, per cell"""
    N = U.shape[1]
    a2 = np.empty((N, N)); brk = np.zeros((N, N), np.bool_)
    for i in range(N):
        im, ip = (i - 1) % N, (i + 1) % N
        for j in range(N):
            jm, jp = (j - 1) % N, (j + 1) % N
            r = max(U[0, i, j], floor); u = U[1, i, j] / r; v = U[2, i, j] / r
            s2 = u * u + v * v
            if load == 0:
                x = pt(r, kind, pc, clip[i, j]) / pc
            elif load == 1:
                x = 1.0 - s2 / alpha
            else:
                x = 1.0 - s2
            a2[i, j] = x
            if test == 0:
                brk[i, j] = x <= (alpha / de) ** 2
            elif test == 1:
                brk[i, j] = x <= 0.0
            elif test == 2:
                ru, rd = max(U[0, ip, j], floor), max(U[0, im, j], floor); qu, qd = max(U[0, i, jp], floor), max(U[0, i, jm], floor)
                gxx = (U[1, ip, j] / ru - U[1, im, j] / rd) / (2 * dx); gyy = (U[2, i, jp] / qu - U[2, i, jm] / qd) / (2 * dx)
                gxy = (U[1, i, jp] / qu - U[1, i, jm] / qd) / (2 * dx); gyx = (U[2, ip, j] / ru - U[2, im, j] / rd) / (2 * dx)
                sh = math.sqrt(2 * (gxx * gxx + gyy * gyy) + (gxy + gyx) ** 2)
                brk[i, j] = tr * sh >= de
            elif test == 3:
                cxx, cxy, cyy, czz = C[0, i, j], C[1, i, j], C[2, i, j], C[3, i, j]
                f = ((cxx * cyy - cxy * cxy) * czz) ** (-1.0 / 3.0)
                tau = 0.5 * math.sqrt((f * (cxx - cyy)) ** 2 + 4 * (f * cxy) ** 2)    # largest shear stress / mu
                brk[i, j] = alpha * tau >= tk * alpha * pc
            if clip[i, j] and pressure(r, kind, pc) <= 0.0:
                brk[i, j] = True                                                         # the void is broken medium
    return a2, brk


class Run:
    """state: U (3, N, N) = rho, rho u, rho v; C (4, N, N); last_broken (N, N)"""

    def __init__(self, law: Law, N, L, rho, u, v, floor=1e-6, cfl=0.4, dtmax=0.25, limiter="mc", cut="any", strict=None):
        if strict is None:
            raise TypeError("choose strict=True (no regularization; evidence) or strict=False (the historical regularized path; diagnostic only)")
        if law.load not in ("P", "shear", "dh") or law.broken not in LAWS2 or law.place:
            raise ValueError("not defined in 2D: load vort, relaxation by place, broken laws N, I, H14 (ledger)")
        self.strict = bool(strict)
        if self.strict:
            floor, cut = 0.0, "any"                  # no floor; nothing ever reaches the cut-off (it stops first), so the cut is never used
        self.law, self.N, self.L, self.dx, self.floor, self.cfl, self.dtmax = law, N, float(L), L / N, floor, cfl, dtmax
        self.lim = {"minmod": 0, "mc": 1}[limiter]
        self.kind = PRESS[law.press]
        self.cut, self.rc = CUTS[cut], rho_cut(PRESS[law.press], law.pc)
        self.clip = np.ones((N, N), np.bool_) if self.cut == 0 else (np.asarray(rho) <= self.rc)  # a void put in at t = 0 has let go
        self.U = np.stack([rho, rho * u, rho * v]).astype(np.float64)
        self.C = np.zeros((4, N, N)); self.C[0] = self.C[2] = self.C[3] = 1.0
        self.last = np.full((N, N), -1e300)
        self.t, self.steps, self.lost, self.floor_mass = 0.0, 0, 0.0, 0.0
        if self.strict:
            self._check(self.U, self.C, "start")                                                # a start outside the law's domain: refused
        self.coefficients(update=True)
        self.E0 = self.books()["total"]

    # ---- strict: the law's domain
    def _check(self, U, C, stage):
        """strict only: stop (Unresolved) at the first quantity outside the domain; nothing is changed"""
        def where(m):
            i, j = np.unravel_index(int(np.argmax(m)), m.shape); return dict(cell=[int(i), int(j)], cells=int(m.sum()), stage=stage, t=self.t, step=self.steps,
                                                                              N=self.N, L=self.L)
        bad = ~(np.isfinite(U).all(0) & np.isfinite(C).all(0))
        if bad.any():
            raise Unresolved("non-finite state", quantity="U, C", **where(bad))
        rho = U[0]
        bad = rho <= self.rc if self.rc > 0 else rho <= 0.0
        if bad.any():
            i, j = np.unravel_index(int(np.argmin(rho)), rho.shape)
            raise Unresolved("density at or below the cut-off: P <= 0, outside the law's domain (DeltaP <= P_c, NG l.636); no law is given for "
                             "evolving through an opening interface", quantity="rho", value=float(rho[i, j]), rho_cut=self.rc, **where(bad))
        if (rho < 1e-300).any():                                                              # representability, not physics: stop, never clamp
            raise Unresolved("density below the float64 range the pressure law is evaluated in", quantity="rho", value=float(rho.min()), **where(rho < 1e-300))
        det = (C[0] * C[2] - C[1] ** 2) * C[3]
        if (det <= 0).any():
            raise Unresolved("strain det(C) <= 0", quantity="det C", value=float(det.min()), **where(det <= 0))

    # ---- broken medium
    def coefficients(self, update=False):
        L = self.law
        a2, now = state_fields(self.U, self.C, self.kind, L.pc, LOAD[L.load], TEST[L.test], L.de, L.tresca_k, L.alpha, L.tr, self.dx, self.floor, self.clip)
        last = self.last.copy(); last[now] = self.t
        brk = now | ((self.t - last <= L.heal) if L.heal >= 0 else (last > -1e299))
        if update:
            self.last, self.a2, self.brk = last, a2, brk
            if self.cut == 1:
                r = np.maximum(self.U[0], self.floor); clip = brk | (self.clip & (r < self.rc)); new = clip & ~self.clip
                if new.any():                                                            # tension let go: its energy is lost
                    self.lost += float((r[new] * (_energy_grid(r, self.kind, L.pc, self.clip)[new] - _energy_grid(r, self.kind, L.pc, clip)[new])).sum()) * self.dx ** 2
                self.clip = clip
        mu = np.full(a2.shape, L.alpha * L.mu)
        tr = np.full(a2.shape, L.tr)
        b = LAWS2[L.broken]
        if b in (0, 1, 2):
            mu[brk] = 0.0
        if self.strict:
            # alpha_s^2 = a2 exactly, no cap at 1 (compression) and no floor at 0. Law T (t_r alpha_s) and Q (mu alpha_s^2) need it in
            # unbroken medium; broken medium forgets its strain (C -> 1), so tr there is set to 0, whose exact limit is that same reset
            if b in (1, 2):
                neg = ~brk & (a2 < 0)
                if neg.any():
                    i, j = np.unravel_index(int(np.argmax(neg)), neg.shape)
                    raise Unresolved("alpha_s^2 < 0 in unbroken medium: law " + L.broken + " is not defined there", quantity="alpha_s^2",
                                     value=float(a2[i, j]), cell=[int(i), int(j)], cells=int(neg.sum()), t=self.t, step=self.steps, N=self.N, L=self.L)
                if b == 1:
                    tr = np.where(brk, 0.0, tr * np.sqrt(np.where(brk, 0.0, a2)))
                else:
                    mu = np.where(brk, 0.0, mu * a2)
            return mu, tr, np.ones(a2.shape), brk
        s = np.sqrt(np.clip(a2, 0, 1))
        if b == 1:
            tr = tr * np.maximum(s, 1e-12)
        if b == 2:
            mu = mu * s * s
        return mu, tr, np.ones(a2.shape), brk

    def relax(self, tr, h, mu, brk):
        E = self.elastic(mu)
        if self.strict:                                                                         # t_r = 0: the exact limit, exp(-inf) = 0
            f = np.exp(-np.divide(h, tr, out=np.full(tr.shape, np.inf), where=tr > 0))
        else:
            f = np.exp(-h / tr)
        for q in (0, 2, 3):
            self.C[q] = 1 + (self.C[q] - 1) * f
        self.C[1] *= f
        if LAWS2[self.law.broken] in (0, 1, 2):
            self.C[0][brk] = 1.0; self.C[1][brk] = 0.0; self.C[2][brk] = 1.0; self.C[3][brk] = 1.0
        self.lost += E - self.elastic(mu)

    def step(self, t_end=None):
        if not self.strict:
            return self._step(t_end)
        keep = self.state()
        try:
            return self._step(t_end)
        except Unresolved as e:
            self.load(keep)                                                                     # the last valid state, untouched
            e.info.setdefault("t", self.t); e.info.setdefault("step", self.steps); e.info.update(N=self.N, L=self.L, dx=self.dx)
            raise

    def _faces(self, nbad, stage):
        if self.strict and nbad:
            raise Unresolved("reconstructed face density at or below the cut-off", quantity="rho at faces", faces=int(nbad), stage=stage, t=self.t, step=self.steps)

    def _step(self, t_end=None):
        S = self.strict; fc = self.rc if S else -1.0
        mu, tr, inert, brk = self.coefficients(update=True)
        dU, dC = np.empty_like(self.U), np.empty_like(self.C)
        smax, nb = rhs(self.U, self.C, mu, inert, self.dx, self.kind, self.law.pc, self.floor, dU, dC, self.lim, self.clip, fc); self._faces(nb, "estimate")
        if S:                                                                                   # no signal at all: no CFL bound (exact), not 1/1e-300
            h = self.cfl * self.dx / smax if smax > 0 else math.inf
        else:
            h = self.cfl * self.dx / max(smax, 1e-300)
        if math.isfinite(self.law.tr):
            h = min(h, self.dtmax * self.law.tr)
        if t_end is not None:
            h = min(h, t_end - self.t)
        if S and not (math.isfinite(h) and self.t + h > self.t):
            raise Unresolved("the clock does not advance (no finite step, or t + dt == t in float64)", quantity="dt", value=h, t=self.t, step=self.steps)
        self.relax(tr, h / 2, mu, brk)
        U0, C0 = self.U.copy(), self.C.copy()
        _, nb = rhs(self.U, self.C, mu, inert, self.dx, self.kind, self.law.pc, self.floor, dU, dC, self.lim, self.clip, fc); self._faces(nb, "stage 0")
        U1 = U0 + h * dU; C1 = C0 + h * dC
        if S:
            self._check(U1, C1, "stage 1")
        else:
            self._floor(U1)
        _, nb = rhs(U1, C1, mu, inert, self.dx, self.kind, self.law.pc, self.floor, dU, dC, self.lim, self.clip, fc); self._faces(nb, "stage 1")
        self.U = 0.5 * U0 + 0.5 * (U1 + h * dU); self.C = 0.5 * C0 + 0.5 * (C1 + h * dC)
        if S:
            self._check(self.U, self.C, "end of step")
        else:
            self._floor(self.U)
        if S and t_end is not None and h == t_end - self.t:
            self.t = t_end                                                                      # the step was cut to end there: exactly there
        else:
            self.t += h
        self.steps += 1
        mu2, tr2, _, brk2 = self.coefficients(update=True)
        self.relax(tr2, h / 2, mu2, brk2)
        if S:
            self._check(self.U, self.C, "after relaxation")
        if not (np.isfinite(self.U).all() and np.isfinite(self.C).all()):
            raise FloatingPointError("blow-up")
        return h

    def _floor(self, U):
        low = U[0] < self.floor
        if low.any():
            self.floor_mass += float((self.floor - U[0][low]).sum()) * self.dx ** 2
            U[0][low] = self.floor

    def run(self, t_end, every, on=None, max_steps=10 ** 9, each=None):
        n = int(round(self.t / every)); tol = 0.0 if self.strict else 1e-12            # strict: exact times, nothing skipped
        while self.t < t_end - tol * t_end and self.steps < max_steps:
            s = min(t_end, (n + 1) * every)
            while self.t < s - tol * max(s, 1):
                self.step(t_end=s)
                if each:
                    each(self)
            n += 1
            if on and on(self) is False:
                break
        return self

    # ---- numbers
    def prim(self):
        r = np.maximum(self.U[0], self.floor)
        return r, self.U[1] / r, self.U[2] / r

    def elastic(self, mu=None):
        if mu is None:
            mu = self.coefficients()[0]
        C = self.C; det = (C[0] * C[2] - C[1] ** 2) * C[3]
        f = np.where(det > 0, det, 1.0) ** (-1 / 3)
        return float((0.5 * mu * (f * (C[0] + C[2] + C[3]) - 3)).sum() * self.dx ** 2)

    def books(self):
        r, u, v = self.prim()
        e = _energy_grid(r, self.kind, self.law.pc, self.clip)
        o = dict(kinetic=float((0.5 * r * (u * u + v * v)).sum() * self.dx ** 2), internal=float((r * e).sum() * self.dx ** 2), elastic=self.elastic())
        o["total"] = o["kinetic"] + o["internal"] + o["elastic"]
        return o

    def vorticity(self):
        r, u, v = self.prim()
        return ((np.roll(v, -1, 0) - np.roll(v, 1, 0)) - (np.roll(u, -1, 1) - np.roll(u, 1, 1))) / (2 * self.dx)

    def look(self):
        b = self.books(); r, u, v = self.prim()
        cs = np.sqrt(_sound_grid(r, self.kind, self.law.pc, self.clip))
        return dict(t=self.t, steps=self.steps, mass=float(self.U[0].sum() * self.dx ** 2), px=float(self.U[1].sum() * self.dx ** 2), py=float(self.U[2].sum() * self.dx ** 2),
                    broken=float(self.brk.mean()), void=float(self.void_mask().mean()), mach_max=float((np.sqrt(u * u + v * v)).max()),
                    books=((b["total"] + self.lost - self.E0) / abs(self.E0) if self.E0 != 0 else None) if self.strict else
                    (b["total"] + self.lost - self.E0) / max(abs(self.E0), 1e-300), lost=self.lost, floor_mass=self.floor_mass, **{f"E_{k}": x for k, x in b.items()},
                    cs_min=float(cs.min()), tension=float((~self.clip & (r < self.rc)).mean()))

    def vacuum_mask(self, frac=0.01):
        """the void read as empty: let go and below 1 % of the cut-off density (the Rayleigh check's measure)"""
        return self.clip & (self.prim()[0] < frac * self.rc)

    def void_mask(self):
        r, _, _ = self.prim()
        return self.clip & (_pressure_grid(r, self.kind, self.law.pc, self.clip) <= 0.0)

    def state(self):
        return dict(U=self.U.copy(), C=self.C.copy(), last=self.last.copy(), clip=self.clip.copy(), t=self.t, steps=self.steps, lost=self.lost, floor_mass=self.floor_mass)

    def load(self, s):
        for k, x in s.items():
            setattr(self, k, x.copy() if isinstance(x, np.ndarray) else x)
        self.coefficients(update=True)


@njit(cache=True)
def _energy_grid(r, kind, pc, clip):
    out = np.empty_like(r)
    for i in range(r.shape[0]):
        for j in range(r.shape[1]):
            out[i, j] = et(r[i, j], kind, pc, clip[i, j])
    return out


@njit(cache=True)
def _sound_grid(r, kind, pc, clip):
    out = np.empty_like(r)
    for i in range(r.shape[0]):
        for j in range(r.shape[1]):
            out[i, j] = st(r[i, j], kind, pc, clip[i, j])
    return out


@njit(cache=True)
def _pressure_grid(r, kind, pc, clip):
    out = np.empty_like(r)
    for i in range(r.shape[0]):
        for j in range(r.shape[1]):
            out[i, j] = pt(r[i, j], kind, pc, clip[i, j])
    return out


# ---------------------------------------------------------------------------------------------------------- structures
@njit(cache=True)
def components(m):
    """labels of the connected sets of m (4-neighbour, periodic): 0 outside, 1.. inside; and their sizes (index = label)"""
    N = m.shape[0]; lab = np.zeros((N, N), np.int64); size = [0]; stack = np.empty((N * N, 2), np.int64); k = 0
    for i0 in range(N):
        for j0 in range(N):
            if m[i0, j0] and lab[i0, j0] == 0:
                k += 1; lab[i0, j0] = k; n = 0; top = 0; stack[0, 0] = i0; stack[0, 1] = j0; top = 1
                while top > 0:
                    top -= 1; i = stack[top, 0]; j = stack[top, 1]; n += 1
                    for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                        a = (i + di) % N; b = (j + dj) % N
                        if m[a, b] and lab[a, b] == 0:
                            lab[a, b] = k; stack[top, 0] = a; stack[top, 1] = b; top += 1
                size.append(n)
    return lab, np.array(size, np.int64)


@njit(cache=True)
def follow(m, prev, reach):
    """the cells of m connected (periodic) to a cell of m within `reach` cells (Chebyshev) of prev: the same cavities one step later.
    A wall moves at most the CFL number (0.4) of a cell per step, so reach 1 cannot lose a cavity that is still there"""
    N = m.shape[0]; out = np.zeros((N, N), np.bool_); stack = np.empty((N * N, 2), np.int64); top = 0
    for i in range(N):
        for j in range(N):
            if prev[i, j]:
                for di in range(-reach, reach + 1):
                    for dj in range(-reach, reach + 1):
                        a = (i + di) % N; b = (j + dj) % N
                        if m[a, b] and not out[a, b]:
                            out[a, b] = True; stack[top, 0] = a; stack[top, 1] = b; top += 1
    while top > 0:
        top -= 1; i = stack[top, 0]; j = stack[top, 1]
        for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            a = (i + di) % N; b = (j + dj) % N
            if m[a, b] and not out[a, b]:
                out[a, b] = True; stack[top, 0] = a; stack[top, 1] = b; top += 1
    return out


class Lineage:
    """the voids present at one moment (components of at least min_cells), followed through every step after it. Dies when no cell of
    it is left. Counts splits (most pieces at once), mergers (it swallows a void it did not descend from, of at least min_cells) and
    where it was last, so a void reopening there later can be flagged"""

    def __init__(self, run, min_cells, mask=None):
        self.mask = mask or (lambda r: r.void_mask())
        vm = self.mask(run); lab, size = components(vm); keep = np.nonzero(size >= min_cells)[0]; keep = keep[keep > 0]
        self.m = np.isin(lab, keep); self.min_cells = min_cells; self.t0 = run.t; self.dead = None if self.m.any() else run.t
        self.pieces_max = len(keep); self.mergers = 0; self.last = self.m.copy(); self.other = vm & ~self.m

    def step(self, run):
        if self.dead is not None:
            return
        vm = self.mask(run); new = follow(vm, self.m, 1)
        if not new.any():
            self.dead = run.t; return
        lab, size = components(self.other)                                              # untracked voids a step ago
        hit = np.unique(lab[new & (lab > 0)])
        self.mergers += int(sum(size[h] >= self.min_cells for h in hit))
        self.m = new; self.last = new; self.other = vm & ~new

    def alive(self):
        """at least one component of min_cells"""
        if self.dead is not None:
            return False
        lab, size = components(self.m)
        self.pieces_max = max(self.pieces_max, int((size[1:] >= 1).sum()))
        return bool((size[1:] >= self.min_cells).any())


def structures(run, min_cells=4, mask=None):
    """connected voids (periodic): area, equivalent radius, centroid, circulation around (vorticity summed over the void dilated by two
    cells), handedness"""
    from scipy import ndimage
    m = run.void_mask() if mask is None else mask; N = run.N
    if not m.any():
        return []
    big = np.tile(m, (3, 3)); lab, n = ndimage.label(big)
    core = lab[N:2 * N, N:2 * N]; w = run.vorticity(); out = []; seen = set()
    for k in np.unique(core[core > 0]):
        sel = lab == k
        ii, jj = np.nonzero(sel)
        cells = frozenset((a % N, b % N) for a, b in zip(ii, jj))
        if cells in seen or len(cells) < min_cells:
            continue
        seen.add(cells)
        mm = np.zeros((N, N), bool)
        for a, b in cells:
            mm[a, b] = True
        ring = ndimage.binary_dilation(np.tile(mm, (3, 3)), iterations=2)[N:2 * N, N:2 * N] | mm
        G = float(w[ring].sum() * run.dx ** 2)
        A = len(cells) * run.dx ** 2
        out.append(dict(area=A, R=math.sqrt(A / math.pi), x=float((ii.mean() % N) * run.dx), y=float((jj.mean() % N) * run.dx), Gamma=G, hand=int(np.sign(G)) if (getattr(run, "strict", False) or abs(G) > 1e-12) else 0, cells=len(cells)))
    return out
