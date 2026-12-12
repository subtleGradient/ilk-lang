#!/usr/bin/env python3
"""The model levels of GOVERNING.md section 2, as plug-ins of solver.Flow. model(level, Gamma, M) -> Model.

M0   constant nu = Gamma/Re                                                      OURS (Re)
M1   nu_visc = hbar/2M;  M1b nu = alpha c r_e                                    tex CM l.1042; CM l.829
M2a  nu_eff = alpha_s nu_visc, alpha_s^2 = 1 - |u|^2/v_s^2                       tex CM l.199, l.1031; OURS u_mat = |u|
M2b  the same, shear load only where there is vorticity (chi)                    tex PP l.155, CM l.1031; OURS chi
M3   M2b as solvent (beta = 0.1) + upper-convected Maxwell stress                tex CM l.829, NG l.406; numerics beta, kappa
"""
from __future__ import annotations

from strict import STRICT, Unresolved, require_valid
import re

import torch

import measure as M
import nucleon as NU
import solver as S

FLOOR = 1e-3                 # numerics: nu_eff >= FLOOR nu_visc
Z = 1.0
BETA, KAPPA = 0.1, 1e-3      # numerics: solvent share, stress diffusivity (fm c)
# The variable viscosity is integrated explicitly with dt <= Z/(3 K^2 nu_visc) at CFL 0.5 (RK4 is stable to 2.78), scaled with the
# CFL. GOVERNING suggests the mean in the integrating factor and the rest explicit; with nu from 0 to nu_visc inside one
# field, the two parts then cancel in the inviscid core, and the first 0.4 tau0 of n at M2b lost 4 % too much energy at
# Z = 2.5 (N 144). Explicit with Z = 1: within 1 %
MU_S = NU.VS ** 2            # tex NG l.406, density 1
T_R = NU.R_E                 # tex CM l.829


class Throttle(S.Term):
    """div(2 (nu_eff - nu_ref) S), nu_ref being what the integrating factor carries. prov: see the module docstring"""

    def __init__(self, nu, reading, share=1.0):
        self.nu0, self.reading, self.share = nu, reading, share
        self.lo, self.hi = (FLOOR if not STRICT else 0.0) * nu * share, nu * share      # strict: no floor (his law is nu_eff = alpha_s nu)
        self.ref = self.lo                                                       # the rest is explicit (see Z below)
        self.power = 0.0                                                         # what this term dissipates, per unit volume
        self.wc = None
        self.prov = ("tex CM l.199, l.1031; OURS: u_mat = |u|" if reading == 0 else "tex PP l.155, CM l.1031; OURS: chi = w^2/(w^2 + w_c^2)") + \
                    (f"; numerics: floor {FLOOR} nu_visc, explicit in time" if not STRICT else "; STRICT: nu_eff = alpha_s nu exactly, alpha_s^2 < 0 stops the run as unresolved")

    def nu(self, u2, w2):
        c = M.compliance(u2, w2, self.wc)[self.reading]
        if STRICT:
            # CM l.199 / PP l.155: nu_eff = alpha_s nu with alpha_s^2 = 1 - Ma^2 - M_s^2. alpha_s^2 = 0 is exact (nu_eff = 0). Where
            # alpha_s^2 < 0 the law has no real value: unresolved, not a floor.
            require_valid("alpha_s^2", c, torch.isfinite(c))
            cm = float(c.min())
            if cm < 0:
                i = int(c.argmin())                    # c is [B, N, N, N]: where the offending quantity is smallest
                ix = [int(q) for q in torch.unravel_index(torch.tensor(i), c.shape)]
                chi = float(w2.flatten()[i] / (w2.flatten()[i] + self.wc * self.wc)) if self.wc else None
                raise Unresolved("alpha_s^2 < 0: his compliance law has no real value (flow beyond the wall-speed bound)",
                                 quantity="alpha_s^2", value_min=cm, cell_index=ix, cell_fraction_negative=float((c < 0).float().mean()),
                                 u_over_vs_at_min=float(u2.flatten()[i].sqrt() / M.ALPHA ** 0.5), chi_at_min=chi, omega_c=self.wc,
                                 reading="M2a" if self.reading == 0 else "M2b", source="tex CM l.199, PP l.155; chi and omega_c are OURS")
            return c.sqrt() * self.hi
        return (c.sqrt() * self.hi).clamp_min(self.lo)

    def validate_candidate(self, u, w):
        # A weighted RK sum can cross the boundary even when its four stages did not.
        self.nu((u ** 2).sum(1), (w ** 2).sum(1))

    def spec(self, flow, uh, u, w):
        g, uh = flow.g, uh[:, :3]
        d = self.nu((u ** 2).sum(1), (w ** 2).sum(1)) - self.ref
        k = (g.kx, g.ky, g.kz)
        out = [0, 0, 0]
        for i in range(3):                                                        # the trace part is a gradient: 5 products
            for j in range(i, 3):
                if (i, j) == (2, 2):
                    continue
                h = 1j * (k[i] * uh[:, j] + k[j] * uh[:, i])                      # 2 S_ij
                if i == j:
                    h = h - 2j * k[2] * uh[:, 2]                                  # minus 2 S_zz on the diagonal
                s = g.compact(g.phys(h) * d)
                out[i] = out[i] + 1j * k[j] * s
                if i != j:
                    out[j] = out[j] + 1j * k[i] * s
        out = torch.stack(out, 1)
        self.power = -flow.inner(uh, out)
        return out                                                                # 2 d S_zz I was dropped: its divergence is a gradient


class MaxwellFlow(S.Flow):
    """state = u (3) + tau (xx, yy, zz, xy, xz, yz): d tau/dt = -u.grad tau + G tau + (G tau)^T + 2 mu S - tau/t_r + kappa lap tau"""
    relax = 0.0

    def extra_rate(self):
        return self.relax

    IJ = [(0, 0), (1, 1), (2, 2), (0, 1), (0, 2), (1, 2)]

    def nonlin(self, q, uw=None):
        g = self.g
        k = (g.kx, g.ky, g.kz)
        uh, th = q[:, :3], q[:, 3:]
        fu = super().nonlin(uh, uw)
        u = uw[0] if uw is not None else g.phys(uh)
        T = g.phys(th)
        ix = {p: n for n, p in enumerate(self.IJ)}
        t = lambda i, j: T[:, ix[(min(i, j), max(i, j))]]
        G = [[g.phys(1j * k[j] * uh[:, i]) for j in range(3)] for i in range(3)]
        out = []
        for n, (i, j) in enumerate(self.IJ):
            r = sum(G[i][m] * t(m, j) + G[j][m] * t(m, i) for m in range(3)) + MU_S * (G[i][j] + G[j][i])
            r = r - sum(u[:, m] * g.phys(1j * k[m] * th[:, n]) for m in range(3))
            out.append(g.compact(r))
        # what relaxation takes from the elastic energy tr(tau)/2, per unit volume; stress diffusion has zero mean
        self.relax = th[:, :3, 0, 0, 0].real.sum(1).reshape(-1, 1, 1, 1, 1) / (2 * T_R)
        f = torch.stack([sum(1j * k[j] * th[:, ix[(min(i, j), max(i, j))]] for j in range(3)) for i in range(3)], 1)
        return torch.cat([fu + g.project(f), torch.stack(out, 1)], 1)


class Model:
    def __init__(self, level, Gam, Mass):
        self.level = level
        nv = NU.nu_visc(Mass)
        self.terms, self.prov, self.dt_note, self.energy_closes = [], [], "", True
        self.throttle = None
        if level.startswith("M0r"):
            self.nu = Gam / int(level[3:])
            self.prov = [dict(term="constant viscosity Gamma/Re", prov="OURS: his Re of 4 pi leaves no dynamics to compare", value=self.nu)]
        elif level == "M1":
            self.nu = nv
            self.prov = [dict(term="nu_visc = hbar/2M", prov="tex CM l.1042", value=nv)]
        elif level == "M1b":
            self.nu = NU.ALPHA * NU.R_E
            self.prov = [dict(term="nu = alpha c r_e", prov="tex CM l.829", value=self.nu)]
        else:
            share = BETA if level == "M3" else 1.0
            self.nu = nv * share
            self.throttle = Throttle(nv, 0 if level == "M2a" else 1, share)
            self.terms = [self.throttle]
            self.prov = [dict(term="nu_eff = alpha_s nu_visc" + (" x beta" if share < 1 else ""), prov=self.throttle.prov, value=nv)]
            self.dt_note = f"; and the explicit viscous limit {Z}/(3 K^2 nu_visc) x cfl/0.5"
            if level == "M3":
                self.prov.append(dict(term="upper-convected Maxwell stress", prov="tex CM l.829, NG l.406; numerics: beta = 0.1, stress diffusivity 1e-3 fm c; OURS: starts unstressed",
                                      mu_s=MU_S, t_r=T_R, beta=BETA, kappa=KAPPA))
        self.nu_core = 0.0 if self.throttle else self.nu                           # spreading rate used to size the core filter

    def flow(self, g, uh, tracers=None):
        if not self.throttle:
            return S.Flow(g, uh, self.nu, tracers=tracers)
        dec = self.throttle.ref * g.k2[None, None]
        if self.level == "M3":
            if uh.shape[1] == 3:
                uh = torch.cat([uh, torch.zeros_like(uh), torch.zeros_like(uh)], 1)
            dec = torch.cat([dec.expand(1, 3, *g.k2.shape), (1 / T_R + KAPPA * g.k2)[None, None].expand(1, 6, *g.k2.shape)], 1)
        return (MaxwellFlow if self.level == "M3" else S.Flow)(g, uh, self.nu, terms=self.terms, decay=dec, tracers=tracers)

    def start(self, flow, w0):
        if self.throttle:
            self.throttle.wc = 0.05 * w0
            g = flow.g
            self._dt = Z / (3 * (g.K * g.k0) ** 2 * self.throttle.hi)

    def rate(self, flow, eps, V):
        """the total loss rate now, per unit volume: viscous, plus elastic relaxation at M3"""
        x = eps / V
        if self.level == "M3":
            x = x + float(flow.uh[:, 3:6, 0, 0, 0].real.sum()) / (2 * T_R)
        return x

    def nu_eff(self, flow):
        if not self.throttle:
            return None
        u, w = flow.fields()
        return self.throttle.nu((u ** 2).sum(1), (w ** 2).sum(1))[0]

    def dt_max(self, flow, cfl=0.5):
        if not self.throttle:
            return None
        d = self._dt * cfl / 0.5
        if self.level == "M3":                                                     # elastic waves: speed sqrt(tr tau + mu)
            g = flow.g
            tr = g.phys(flow.uh[:, 3:6].sum(1, keepdim=True)).amax()
            if STRICT:
                require_valid("max tr(tau)", tr, torch.isfinite(tr) & (tr >= 0), index="global_index")
            else:
                tr = tr.clamp_min(0)
            um = flow.g.phys(flow.uh[:, :3]).abs().sum(1).amax()
            d = min(d, float(cfl * g.dx / (um + 1.7 * (tr + MU_S).sqrt())))
        return d

    def scalars(self, flow, meter):
        out = {}
        if self.throttle:
            n = self.nu_eff(flow)
            V = flow.g.L ** 3
            out = dict(nu_eff_mean=float(n.mean()), V_floor=float((n <= self.throttle.lo * 1.0001).float().mean()) * V if not STRICT else float((n == 0).float().mean()) * V)
        if self.level == "M3":
            g = flow.g
            T = g.phys(flow.uh[:, 3:])
            out.update(E_elastic=0.5 * float(T[:, :3].sum(1).mean()) * g.L ** 3, tau_max=float(T[:, :3].sum(1).max()))
            # the conformation tensor 1 + tau/mu_s is positive definite in the exact equations (Hulsen 1990); losing that is
            # how a Maxwell simulation goes wrong before it blows up
            c = T[0] / MU_S
            a, b, d, e, f, h = 1 + c[0], 1 + c[1], 1 + c[2], c[3], c[4], c[5]
            m2, det = a * b - e * e, a * (b * d - h * h) - e * (e * d - h * f) + f * (e * h - b * f)
            out.update(V_not_spd=float(((a <= 0) | (m2 <= 0) | (det <= 0)).float().mean()) * g.L ** 3)
        return out


def parse_level(level):
    if not re.match(r"^(M0r\d+|M1b|M1|M2a|M2b|M3)$", level):
        raise ValueError(f"unknown level {level}")


def model(level, Gam, Mass):
    parse_level(level)
    return Model(level, Gam, Mass)


def test_terms():
    """float64, CPU: the throttle's force against the plain six-product form; the Maxwell stress against its exact solution
    in a uniform-gradient-free flow (decay) and its energy law"""
    g = S.Grid(32, 4.0, "cpu", torch.float64)
    gen = torch.Generator().manual_seed(0)
    u = g.clean(torch.randn(1, 3, 32, 32, 32, dtype=torch.float64, generator=gen)) * torch.exp(-g.k2 / 40) * 0.1
    T = Throttle(0.1, 1); T.wc = 0.2
    f = S.Flow(g, u, 0.1)
    pu, pw = f.fields()
    d = T.nu((pu ** 2).sum(1), (pw ** 2).sum(1)) - T.ref
    k = (g.kx, g.ky, g.kz)
    ref = torch.stack([sum(1j * k[j] * g.compact(d * g.phys(1j * (k[i] * u[:, j] + k[j] * u[:, i]))) for j in range(3)) for i in range(3)], 1)
    got = T.spec(f, u, pu, pw)
    e1 = float((g.project(got) - g.project(ref)).abs().max() / ref.abs().max())
    # energy: d/dt u^2/2 = -2 <nu_eff S:S> for the throttle plus its reference part
    P = lambda a, b: float(((a.conj() * b).real * g.wt).sum())
    rate = P(u, got) - T.ref * P(u, g.k2 * u)
    e2 = abs(rate / -float(((d + T.ref) * 2 * S.strain2(g, u)).mean()) - 1)
    # Maxwell: kinetic + elastic energy, d/dt(K + tr tau/2) = -<tr tau>/(2 t_r) (no solvent, no diffusivity)
    m = model("M3", 1.3, NU.M_N)
    th = torch.cat([g.compact(0.01 * (1 + torch.randn(1, 3, 32, 32, 32, dtype=torch.float64, generator=gen))), torch.zeros(1, 3, 21, 21, 11, dtype=torch.complex128)], 1) * torch.exp(-g.k2 / 40)
    q = torch.cat([u, th], 1)
    F = MaxwellFlow(g, q, 0.0, decay=torch.zeros(1, 9, 1, 1, 1, dtype=torch.float64))
    n = F.nonlin(q)
    dK = P(u, n[:, :3])
    dE = 0.5 * float(n[:, 3:6, 0, 0, 0].real.sum())
    e3 = abs(dK + dE) / abs(dK)
    print(f"terms: throttle force {e1:.1e}, throttle energy {e2:.1e}, Maxwell energy exchange {e3:.1e}")
    assert e1 < 1e-12 and e2 < 1e-12 and e3 < 1e-10


if __name__ == "__main__":
    test_terms()
