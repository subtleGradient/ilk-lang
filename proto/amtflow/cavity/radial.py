#!/usr/bin/env python3
"""A hollow line vortex with a free wall in his Maxwell medium: 1D radial, float64, numpy. Units: fm, c = 1, rho_tau = 1.

Incompressible and axisymmetric, so a shell keeps the area between it and the wall: m = (r^2 - a^2)/2 is constant along the motion. On
shells there is no advection left:

  swirl      dL/dt = d(r^2 s_rp)/dm                     L = r u_phi; s the stress of the medium
  strain     C' = -C H - H^T C - (C - 1)/t_r            H = [[-e, 0], [g, e]],  g = r d(u_phi/r)/dr,  e = q/r^2,  q = a da/dt
  stress     s = mu (1 - C)                             lower convected, as M3e (`ucm`: the other one; same s_rp in pure swirl)
  wall       dq/dt ln(R/a) = q^2/2 (1/a^2 - 1/R^2) + int u_phi^2/r dr + int (s_rr - s_pp)/r dr + P_in(a) - P_out
             s_rp = 0 at the wall (free), or u_phi(a) given (driven)

Swirl lives in cells, strain on faces. The face gradient is taken in 1/r^2, so that u_phi = G/r has exactly zero net torque.

Laws for how his alpha_s^2 = 1 - u_phi^2/v_s^2 - u_r^2/c^2 (0 where negative) acts. K: not at all. T: eta = alpha_s eta (CM l.1030).
S: mu_s and eta times alpha_s (plan). Q: mu_s times alpha_s^2 (CM l.273). I: acceleration times alpha_s (CS l.2703). Y: no shear
stress where alpha_s = 0, strain forgotten (PP l.1082). N: no Maxwell element, Navier-Stokes with nu = alpha_s hbar/2M (CM l.1030)."""
import math

import numpy as np

HBARC, M_N, M_P, M_E, ALPHA = 197.3269804, 939.56542052, 938.27208816, 0.51099895, 1 / 137.035999
VS, R_E, RHO = math.sqrt(ALPHA), ALPHA * HBARC / M_E, 2 * 14805.4                    # RHO in MeV/fm^3 (NG l.632): P_c = 1/2
RC, TAU0 = HBARC / M_N, 0.37758
RT, MU, NU_VISC, P_C = RC / math.sqrt(3), ALPHA, RC / 2, 0.5
P_HOLD = 2 * math.pi * M_N ** 4 / (8 * math.pi ** 2 * HBARC ** 3) / RHO                 # 2 pi P_p = P_curv(r_c) (CM l.265)
LAWS = "KTSQIYN"


class Line:
    def __init__(self, a0, swirl, law="K", hold="spin", p_out=P_C, p_in=0.0, rout=20.0, N=800, n0=200, mu=MU, tr=R_E, vs=VS, nu=NU_VISC,
                 kind="alm", wall="free", u_wall=0.0, face="mean", c=1.0):
        """swirl: L(r). hold: spin | curv | fixed (an incompressible stream inside: the wall cannot move). a0 = 0: no cavity, full medium"""
        self.law, self.hold, self.kind, self.wall, self.u_wall, self.face = law, hold, kind, wall, u_wall, face
        self.mu, self.tr, self.vs, self.nu, self.c = (0.0 if law == "N" else mu), tr, vs, nu, c
        self.a0, self.a, self.q, self.p_out, self.p_in = a0, a0, 0.0, p_out, p_in
        h = (a0 or 0.12) / n0
        lo, hi = 1e-9, 1.0
        for _ in range(200):                                                     # growth rate of the cell size that just reaches rout
            k = (lo + hi) / 2
            lo, hi = (k, hi) if h * math.expm1(min(k * N, 700)) / math.expm1(k) < rout - a0 else (lo, k)
        rf = a0 + h * np.expm1(k * np.arange(N + 1)) / math.expm1(k)
        self.mf = (rf ** 2 - a0 ** 2) / 2
        self.dm, self.mc = np.diff(self.mf), (self.mf[1:] + self.mf[:-1]) / 2
        self.L = swirl(np.sqrt(a0 ** 2 + 2 * self.mc)) * np.ones(N)
        self.L0 = self.L.copy()
        self.Crr, self.Crt, self.Ctt = np.ones(N + 1), np.zeros(N + 1), np.ones(N + 1)
        self.t, self.steps, self.lost, self.W, self.out = 0.0, 0, 0.0, 0.0, 0.0
        self.E0 = sum(self.energy().values())

    # ---- local quantities
    def radii(self, a):
        return np.sqrt(a * a + 2 * self.mf), np.sqrt(a * a + 2 * self.mc)

    def x(self, rf, rc):
        """mean of 1/r^2 over each cell (by area), so that swirl energy and centrifugal push match exactly"""
        x = rc ** -2.0
        i = 0 if rf[0] > 0 else 1
        x[i:] = np.log(rf[i + 1:] / rf[i:-1]) / self.dm[i:]
        return x

    def alpha(self, a, q, L, rf, rc):
        """alpha_s on faces and in cells; `face` says how a face between two states is judged"""
        ac = np.sqrt(np.clip(1 - (L / rc / self.vs) ** 2 - (q / rc / self.c) ** 2, 0, None))
        af = np.empty(len(rf))
        if self.face == "mean":
            u = (L[1:] + L[:-1]) / 2 / rf[1:-1]
            af[1:-1] = np.sqrt(np.clip(1 - (u / self.vs) ** 2 - (q / rf[1:-1] / self.c) ** 2, 0, None))
        else:
            af[1:-1] = np.minimum(ac[1:], ac[:-1]) if self.face == "min" else np.maximum(ac[1:], ac[:-1])
        af[0], af[-1] = ac[0], ac[-1]
        return af, ac

    def weight(self, rf, rc):
        """area of a face's share of the medium, chosen so that stress work = loss of kinetic energy exactly"""
        w = np.zeros(len(rf)); w[1:-1] = -rf[1:-1] ** 4 * np.diff(self.x(rf, rc)) / 2; w[0], w[-1] = self.dm[0] / 2, self.dm[-1] / 2
        return w

    def mu_f(self, af):
        if self.law in "KIN":
            return self.mu * np.ones_like(af)
        return self.mu * {"T": af > 0, "Y": af > 0, "S": af, "Q": af ** 2}[self.law]

    def normal(self, mu, Crr, Ctt):
        return mu * (Ctt - Crr if self.kind == "alm" else Crr - Ctt)             # s_rr - s_pp

    def shear_rate(self, L, rf, rc):
        """g = r d(L/r^2)/dr = -2 r^-2 d(L x)/dx, x = r^-2"""
        xc, g = self.x(rf, rc), np.zeros(len(rf))
        g[1:-1] = -2 * (np.diff(L * xc) / np.diff(xc)) / rf[1:-1] ** 2
        g[-1] = -2 * L[-1] / rf[-1] ** 2
        if self.wall == "driven":
            x0 = rf[0] ** -2.0
            g[0] = -2 * (L[0] * xc[0] - self.u_wall * rf[0] * x0) / (xc[0] - x0) * x0
        return g

    def rates(self, y):
        a, q, L, Crr, Crt, Ctt = y
        rf, rc = self.radii(a)
        af, ac = self.alpha(a, q, L, rf, rc)
        mu, g = self.mu_f(af), self.shear_rate(L, rf, rc)
        with np.errstate(divide="ignore", invalid="ignore"):
            e = np.where(rf > 0, q / np.maximum(rf, 1e-300) ** 2, 0.0)
        s = -mu * Crt if self.kind == "alm" else mu * Crt
        T = rf ** 2 * s
        if self.wall == "free":
            T[0] = 0.0
        dL = np.diff(T) / self.dm
        if self.law == "I":
            dL = dL * ac
        if self.kind == "alm":
            d = (2 * e * Crr - 2 * g * Crt, -g * Ctt, -2 * e * Ctt)
        else:
            d = (-2 * e * Crr, g * Crr, 2 * e * Ctt + 2 * g * Crt)
        dq = 0.0
        if self.hold != "fixed":
            n = self.normal(mu, Crr, Ctt) - (4 * self.nu * af * e if self.law == "N" else 0)
            lr = np.log(rf)
            I = float((L ** 2 * (rf[:-1] ** -2.0 - rf[1:] ** -2.0)).sum() / 2 + (n * self.weight(rf, rc) / rf ** 2).sum())
            pin = self.p_in * ((self.a0 / a) ** 4 if self.hold == "curv" else 1.0)
            dq = (q * q / 2 * (a ** -2.0 - rf[-1] ** -2.0) + I + pin - self.p_out) / (lr[-1] - lr[0])
        return (q / a if a else 0.0, dq, dL, *d)

    # ---- time
    def relax(self, h):
        if self.law == "N":
            return
        tr = self.tr
        rf, rc = self.radii(self.a)
        if self.law in "TY":
            af, _ = self.alpha(self.a, self.q, self.L, rf, rc)
            f = np.where(af > 0, np.exp(-h / (tr * np.maximum(af, 1e-12) if self.law == "T" else tr)), 0.0)
        else:
            f = math.exp(-h / tr)
        self.Crr = 1 + (self.Crr - 1) * f; self.Ctt = 1 + (self.Ctt - 1) * f; self.Crt = self.Crt * f

    def viscous(self, h):
        """law N: dL/dt = d(r^2 nu g)/dm, two-stage second-order L-stable (tridiagonal solves, alpha_s taken at the start)"""
        from scipy.linalg import solve_banded
        rf, rc = self.radii(self.a)
        af, _ = self.alpha(self.a, self.q, self.L, rf, rc)
        xc, N = self.x(rf, rc), len(rc)
        k = -2 * self.nu * af[1:-1] / np.diff(xc)                                # r^2 nu g = k [(L x)_(i+1) - (L x)_i]
        lo, di, up, b = np.zeros(N), np.zeros(N), np.zeros(N), np.zeros(N)
        lo[1:] = k * xc[:-1] / self.dm[1:]; up[:-1] = k * xc[1:] / self.dm[:-1]; di[1:] -= k * xc[1:] / self.dm[1:]; di[:-1] -= k * xc[:-1] / self.dm[:-1]
        di[-1] -= 2 * self.nu * af[-1] / self.dm[-1]                             # the 1/r tail beyond the grid
        if self.wall == "driven":
            x0 = rf[0] ** -2.0; kw = -2 * self.nu * af[0] / (xc[0] - x0)
            di[0] -= kw * xc[0] / self.dm[0]; b[0] = kw * self.u_wall * rf[0] * x0 / self.dm[0]
        G = 1 - 1 / math.sqrt(2)
        M = np.stack([np.r_[0, -G * h * up[:-1]], 1 - G * h * di, np.r_[-G * h * lo[1:], 0]])
        F = lambda L: di * L + np.r_[0, lo[1:] * L[:-1]] + np.r_[up[:-1] * L[1:], 0] + b  # noqa: E731
        k1 = solve_banded((1, 1), M, F(self.L)); k2 = solve_banded((1, 1), M, F(self.L + (1 - G) * h * k1))
        self.L = self.L + h * ((1 - G) * k1 + G * k2)

    def dt(self, cfl):
        rf, _ = self.radii(self.a)
        v = math.sqrt(self.mu * float((self.Ctt if self.kind == "alm" else self.Crr).max())) + 1e-12     # speed^2 of the shear wave: s_rp = mu g C_pp (alm)
        h = cfl * float(np.diff(rf).min()) / v if self.mu else 1e9
        if self.hold != "fixed":
            h = min(h, 0.01 * self.a / max(abs(self.q / self.a), abs(self.L[0] / self.a), math.sqrt(2 * max(self.p_out, self.p_in * (self.a0 / self.a) ** 4 if self.hold == "curv" else 0, 1e-12))))
        return min(h, 0.05 * self.tr, 0.05 if self.law == "N" else 1e9)

    def step(self, h):
        E = self.elastic(); self.relax(h / 2); self.lost += E - self.elastic()
        if self.law == "N":
            self.viscous(h / 2)
        y = (self.a, self.q, self.L, self.Crr, self.Crt, self.Ctt)
        add = lambda y, k, f: tuple(p + f * r for p, r in zip(y, k))  # noqa: E731
        k1 = self.rates(y); k2 = self.rates(add(y, k1, h / 2)); k3 = self.rates(add(y, k2, h / 2)); k4 = self.rates(add(y, k3, h))
        self.a, self.q, self.L, self.Crr, self.Crt, self.Ctt = (p + h / 6 * (a + 2 * b + 2 * c + d) for p, a, b, c, d in zip(y, k1, k2, k3, k4))
        if self.law == "N":
            self.viscous(h / 2)
        E = self.elastic(); self.relax(h / 2); self.lost += E - self.elastic()
        if self.wall == "driven":
            self.W += h * self.torque() * self.u_wall / self.a
        # work done on the medium beyond the grid: 2 pi r s_rp u = 2 pi s_rp L
        self.out -= h * 2 * math.pi * self.L[-1] * (self.mu * (-self.Crt[-1] if self.kind == "alm" else self.Crt[-1]) if self.mu else 0.0)
        self.t += h; self.steps += 1

    def run(self, t_end, every, on, cfl=0.4, max_steps=10 ** 8):
        on(self)
        n = int(round((t_end - self.t) / every)); t0 = self.t
        for i in range(1, n + 1):
            s = t0 + i * every
            while self.t < s - 1e-12 * s:
                self.step(min(self.dt(cfl), s - self.t))
                if not (self.a >= 0 and math.isfinite(self.q) and np.isfinite(self.L[0])) or (self.a0 and self.a < 1e-2 * self.a0):
                    self.dead = "the cavity closed" if self.a < 1e-2 * self.a0 else "blow-up"; on(self); return self
                if self.law in "SQ" and self.steps % 500 == 0 and self.E0 and sum(self.energy().values()) > 10 * abs(self.E0):
                    self.dead = "makes energy"; on(self); return self
                if self.steps > max_steps:
                    self.dead = "step limit"; on(self); return self
            on(self)
        return self

    # ---- numbers
    def elastic(self):
        """elastic energy per length of the line; the strain energy of C is mu/2 (tr C - 2 - 0)"""
        if not self.mu:
            return 0.0
        rf, rc = self.radii(self.a)
        e = self.mu_f(self.alpha(self.a, self.q, self.L, rf, rc)[0]) / 2 * (self.Crr + self.Ctt - 2)
        return float(2 * math.pi * (e * self.weight(rf, rc)).sum())

    def energy(self):
        rf, rc = self.radii(self.a)
        o = dict(swirl=float(math.pi * (self.L ** 2 * self.x(rf, rc) * self.dm).sum()), elastic=self.elastic())
        if self.hold != "fixed":
            o["radial"] = math.pi * self.q ** 2 * math.log(rf[-1] / rf[0])
            o["pressure"] = math.pi * self.a ** 2 * (self.p_out - (self.p_in if self.hold == "spin" else 0)) + (math.pi * self.p_in * self.a0 ** 4 / self.a ** 2 if self.hold == "curv" else 0)
        return o

    def torque(self):
        """torque per length that the wall gives the medium (driven wall)"""
        if self.law == "N":
            rf, rc = self.radii(self.a); af, _ = self.alpha(self.a, self.q, self.L, rf, rc)
            return -2 * math.pi * rf[0] ** 2 * self.nu * af[0] * self.shear_rate(self.L, rf, rc)[0]
        s = self.mu_f(self.alpha(self.a, self.q, self.L, *self.radii(self.a))[0])[0] * (-self.Crt[0] if self.kind == "alm" else self.Crt[0])
        return -2 * math.pi * self.a ** 2 * float(s)

    def look(self):
        rf, rc = self.radii(self.a)
        af, ac = self.alpha(self.a, self.q, self.L, rf, rc)
        E = self.energy()
        y = np.nonzero(ac <= 0)[0]
        return dict(t=self.t, a=self.a, adot=self.q / self.a if self.a else 0.0, L_wall=float(self.L[0]), u_wall=float(self.L[0] / rc[0]), r_yield=float(rf[y[-1] + 1]) if len(y) else 0.0,
                    out=self.out, J=float(2 * math.pi * (self.L * self.dm).sum()), torque=self.torque() if self.wall == "driven" else 0.0, work=self.W, lost=self.lost, **{f"E_{k}": v for k, v in E.items()})

    def profile(self, n=256):
        """[7, n] on shells: r, u_phi, s_rp, s_rr, s_pp, alpha_s, m"""
        rf, rc = self.radii(self.a)
        af, ac = self.alpha(self.a, self.q, self.L, rf, rc)
        mu, i, mid = self.mu_f(af), np.linspace(0, len(rc) - 1, n).round().astype(int), lambda q: (q[1:] + q[:-1]) / 2
        sg = -1 if self.kind == "alm" else 1
        s = [sg * mu * self.Crt, sg * mu * (self.Crr - 1), sg * mu * (self.Ctt - 1)] if self.law != "N" else [self.nu * af * self.shear_rate(self.L, rf, rc), 0 * af, 0 * af]
        return np.stack([rc, self.L / rc, *(mid(q) for q in s), ac, self.mc])[:, i]


def free_wall_exact(t, a, nu=None, mu=MU, tr=R_E):
    """circulation at a free wall over its start, for a 1/r swirl around a cavity of fixed radius, law K (or a Newtonian fluid, nu):
    the Laplace transform is [1 - 2 K1(x)/(x K2(x))]/p, x = a sqrt(p (p + 1/tr)/mu) (or a sqrt(p/nu)). Inverted on a Fourier contour"""
    from scipy.special import kve
    if t <= 0:
        return 1.0
    f = lambda p: (lambda x: (1 - 2 * kve(1, x) / (x * kve(2, x))) / p)(a * np.sqrt(p / nu) if nu else a * np.sqrt(p) * np.sqrt(p + 1 / tr) / math.sqrt(mu))  # noqa: E731
    T, A, n = 2 * t, 18.4, 4000                                                  # Dubner-Abate series with Euler summation
    s = np.cumsum([np.real(f(complex(A / (2 * t), math.pi * k / t))) * (-1) ** k * (1 if k else 0.5) for k in range(n)])
    b = np.array([math.comb(40, j) for j in range(41)]) / 2.0 ** 40
    return float(math.exp(A / 2) / t * (b * s[n - 41:]).sum())
