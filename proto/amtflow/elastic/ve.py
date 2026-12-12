#!/usr/bin/env python3
"""A viscoelastic fluid in a periodic box, 2D or 3D: a bench for readings of Bair-Mosheh's elastic medium. Standalone: it shares
nothing with the campaign's solver (solver.py, terms.py), so the campaign's levels stay bit-identical.

    du/dt + u.grad u = -grad p + nu lap u + div s + f,    div u = 0          (density 1)

The stress s, with G_ij = d_j u_i, D = sym G, W = skew G, modulus mu, relaxation time tr:

  ucm    s = mu (C - 1),  C' = G C + C G^T - (C - 1)/tr         upper convected; C = left Cauchy-Green tensor B of an elastic solid
                                                                as tr -> inf. The reading the campaign's level M3 took
  alm    s = mu (1 - C),  C' = -C G - G^T C - (C - 1)/tr        lower convected; C -> B^-1, so s/(2 mu) = (1 - B^-1)/2 is the Almansi
                                                                strain he names (CM l.764-768, PP l.2288), whose convected rate is D
  jau    s' = W s - s W + 2 mu D - s/tr                         corotational: Hooke's deviatoric law (CM l.752), turned with the element
  mat    s' = 2 mu D - s/tr                                     his d/dt taken as his D/Dt = d_t + v.grad (CS l.763)
  lin    the same with d/dt taken as the partial derivative he prints (CM l.828, l.951)
(' is D/Dt except in `lin`.)  Optional terms, each zero by default, are described in Law.

Schemes. `tau`: s or C itself is the variable (what M3 did, for ucm). `sqrt` (ucm, alm): the symmetric root b of C = b^2 is
(Balci, Thomases, Renardy, Doering, J. Non-Newtonian Fluid Mech. 166 (2011) 546). C is then positive by construction, and the
elastic energy mu/2 tr(C - 1) is the L2 norm of the variable, so the truncated system exchanges energy exactly.

  `log` (ucm, alm): psi = log C is the variable (Fattal and Kupferman, J. Non-Newtonian Fluid Mech. 123 (2004) 281), so no noise can
  make C lose positivity; psi' follows from C' by the divided differences of the logarithm in the eigenbasis of C (Daleckii-Krein),
  which has no singular case. The price: the exchange of energy is exact only as the grid is refined.

Energy: K + E_el, E_el = mu/2 <tr(C - 1)> (ucm, alm) or <s:s>/(4 mu) (jau, mat, lin); lost to nu <2 D:D>, to relaxation, and to
the numerics (filter, stress diffusion), each booked separately.

Exact property used as the test of physical stress: det C >= 1 for ucm and alm started from rest (d ln det C/dt = (tr C^-1 - d)/tr,
which is >= 0 whenever det C <= 1). Losing it, like losing positivity, can only come from the numerics."""
from __future__ import annotations

import sys as _sys
from pathlib import Path as _P
_sys.path.insert(0, str(_P(__file__).resolve().parent.parent))
from strict import STRICT, Unresolved, compliance_divisor, require_valid
import math

import torch

TAU = 2 * math.pi


class Law:
    def __init__(self, kind="ucm", mu=1.0, tr=1.0, scheme="sqrt"):
        if STRICT and not (math.isfinite(mu) and mu > 0 and tr > 0):
            raise Unresolved("invalid elastic coefficients", quantity="mu,tr", value=(mu, tr))
        self.kind, self.mu, self.tr, self.scheme = kind, mu, tr, scheme
        self.conf = kind in ("ucm", "alm")
        if STRICT and self.conf and scheme not in ("sqrt", "tau", "log"):
            raise ValueError(f"unknown conformation scheme: {scheme}")
        if not self.conf:
            self.scheme = "tau"


class Box:
    def __init__(self, d, N, L=TAU, dev="cpu", dtype=torch.float64):
        self.d, self.N, self.L, self.dev, self.dt = d, N, float(L), dev, dtype
        self.cdt = torch.complex128 if dtype == torch.float64 else torch.complex64
        self.dx, k0 = self.L / N, TAU / self.L
        self.K, self.k0 = (N - 1) // 3, k0
        k = torch.fft.fftfreq(N, 1 / N).to(dev, dtype)
        ax = [k] * (d - 1) + [torch.arange(N // 2 + 1, device=dev, dtype=dtype)]
        sh = lambda q, i: (q * k0).reshape([-1 if j == i else 1 for j in range(d)])
        self.k = [sh(q, i) for i, q in enumerate(ax)]
        self.keep = torch.ones([1] * d, device=dev, dtype=dtype)
        for q in self.k:
            self.keep = self.keep * (q.abs() <= self.K * k0 * 1.0001)
        self.k2 = sum(q ** 2 for q in self.k)
        k2 = self.k2 if STRICT else self.k2.clamp_min(1e-30)
        self.k2i = torch.where(self.k2 > 0, 1 / torch.where(self.k2 > 0, k2, 1), 0 * self.k2)
        # Hou & Li 2007: a smooth cut that leaves 2/3 of the kept modes untouched to 1e-5 and is spectrally small in the grid
        r = torch.stack([(q.abs() / (self.K * k0)).expand(self.k2.shape) for q in self.k]).amax(0).clamp_max(1.0)
        self.hl = torch.exp(-36 * r ** 36) * self.keep
        self.wt = torch.full((N // 2 + 1,), 2.0, device=dev, dtype=dtype); self.wt[0] = 1
        self.dims = tuple(range(-d, 0))
        self.x = [sh(torch.arange(N, device=dev, dtype=dtype) * self.dx / k0, i) for i in range(d)]
        self.sy = [(i, j) for i in range(d) for j in range(i, d)]                   # order of symmetric components
        self.ix = {(i, j): n for n, (i, j) in enumerate(self.sy)} | {(j, i): n for n, (i, j) in enumerate(self.sy)}

    def ph(self, f):
        return torch.fft.irfftn(f, s=(self.N,) * self.d, dim=self.dims, norm="forward")

    def sp(self, f):
        return torch.fft.rfftn(f, dim=self.dims, norm="forward") * self.keep

    def proj(self, f):
        q = sum(k * f[i] for i, k in enumerate(self.k)) * self.k2i
        out = torch.stack([f[i] - k * q for i, k in enumerate(self.k)])
        out[(slice(None),) + (0,) * self.d] = 0
        return out

    def ip(self, a, b):
        """volume mean of a.b (leading component axis summed), from spectra"""
        return ((a.real * b.real + a.imag * b.imag) * self.wt).sum()


def matv(g, s):
    """packed symmetric -> nested list"""
    return [[s[g.ix[i, j]] for j in range(g.d)] for i in range(g.d)]


def mul(A, B):
    d = len(A)
    return [[sum(A[i][k] * B[k][j] for k in range(d)) for j in range(d)] for i in range(d)]


def T(A):
    return [list(r) for r in zip(*A)]


def det(A):
    if len(A) == 2:
        return A[0][0] * A[1][1] - A[0][1] * A[1][0]
    return (A[0][0] * (A[1][1] * A[2][2] - A[1][2] * A[2][1]) - A[0][1] * (A[1][0] * A[2][2] - A[1][2] * A[2][0])
            + A[0][2] * (A[1][0] * A[2][1] - A[1][1] * A[2][0]))


def adj(A):
    """adjugate of a symmetric matrix"""
    if len(A) == 2:
        return [[A[1][1], -A[0][1]], [-A[0][1], A[0][0]]]
    c = lambda i, j, k, l: A[i][k] * A[j][l] - A[i][l] * A[j][k]
    a, b, e, f, h, m = c(1, 2, 1, 2), -c(1, 2, 0, 2), c(1, 2, 0, 1), c(0, 2, 0, 2), -c(0, 2, 0, 1), c(0, 1, 0, 1)
    return [[a, b, e], [b, f, h], [e, h, m]]


def eig(A, sweeps=None):
    """eigenvalues [d] and rotation R (columns are eigenvectors) of a symmetric matrix field, by cyclic Jacobi rotations"""
    d = len(A)
    A = [list(r) for r in A]
    o, z = torch.ones_like(A[0][0]), torch.zeros_like(A[0][0])
    R = [[o if i == j else z for j in range(d)] for i in range(d)]
    for _ in range(1 if d == 2 else sweeps or (4 if o.dtype == torch.float32 else 5)):
        for p in range(d):
            for q in range(p + 1, d):
                x = A[p][q]
                th = (A[q][q] - A[p][p]) / (2 * torch.where(x == 0, o, x))
                t = torch.where(x == 0, z, torch.where(th >= 0, o, -o) / (th.abs() + torch.sqrt(th * th + 1)))
                c = 1 / torch.sqrt(t * t + 1); s = t * c
                App, Aqq = A[p][p] - t * x, A[q][q] + t * x
                for k in range(d):
                    if k != p and k != q:
                        a, b = A[k][p], A[k][q]
                        A[k][p] = A[p][k] = c * a - s * b; A[k][q] = A[q][k] = s * a + c * b
                A[p][p], A[q][q] = App, Aqq; A[p][q] = A[q][p] = z
                for k in range(d):
                    a, b = R[k][p], R[k][q]
                    R[k][p], R[k][q] = c * a - s * b, s * a + c * b
    return [A[i][i] for i in range(d)], R


def eig_of(law, M, S):
    """eig(M), kept while the same state tensor S is in use (rate and stress both need it)"""
    if getattr(law, "_key", None) is not S:
        law._val, law._key = eig(M), S
    return law._val


def rot(R, D):
    """R D R^T for a matrix field D in the eigenbasis"""
    return mul(mul(R, D), T(R))


def check_root(g, S):
    """The branch from rest is SPD. Check the actual rotation divisor too:
    tr(b) I - b can lose rank in finite precision even for positive b."""
    M = matv(g, S)
    def positive(name, x):
        require_valid(name, x, torch.isfinite(x) & (x > 0))
    positive("b00", M[0][0])
    if g.d == 3:
        positive("minor2(b)", M[0][0] * M[1][1] - M[0][1] ** 2)
    positive("det(b)", det(M))
    t = sum(M[i][i] for i in range(g.d))
    if g.d == 2:
        positive("tr(b)", t)
    else:
        positive("det(tr(b)I-b)", det([[(t if i == j else 0) - M[i][j] for j in range(3)] for i in range(3)]))


def local_rate(law, g, S, G):
    # Kept outside the compiled kernel so neither a fallback nor fusion can bypass it.
    if STRICT and law.scheme == "sqrt":
        check_root(g, S)
    return _local_rate(law, g, S, G)


def _local_rate(law, g, S, G):
    """everything in d(state)/dt but advection, at points: S packed state, G[i][j] = d_j u_i. Returns packed."""
    d, mu, tr = len(G), law.mu, law.tr
    M = matv(g, S)
    if law.conf:
        H = G if law.kind == "ucm" else [[-G[j][i] for j in range(d)] for i in range(d)]      # C' = H C + C H^T + relaxation
        if law.scheme == "tau":
            P = mul(H, M)
            R = [[P[i][j] + P[j][i] - (M[i][j] - float(i == j)) / tr for j in range(d)] for i in range(d)]
        elif law.scheme == "log":
            l, Q = eig_of(law, M, S)
            m = mul(mul(T(Q), H), Q)
            D = [[None] * d for _ in range(d)]
            for i in range(d):
                D[i][i] = 2 * m[i][i] + (torch.exp(-l[i]) - 1) / tr
                for j in range(i + 1, d):
                    x = l[i] - l[j]                                                     # x/(e^x - 1) and x/(1 - e^-x), 1 at x = 0
                    y = (torch.where(x.abs() < 1e-4, 1 - x / 2, x / torch.expm1(torch.where(x.abs() < 1e-4, torch.ones_like(x), x))) if not STRICT else
                         torch.where(x == 0, torch.ones_like(x), x / torch.expm1(torch.where(x == 0, torch.ones_like(x), x))))   # strict: x / expm1(x) is exact at every x != 0; only x = 0 is a branch (value 1)
                    D[i][j] = D[j][i] = y * m[i][j] + (y + x) * m[j][i]
            R = rot(Q, D)
        else:
            P = mul(H, M)                                                               # b' = b H^T + a b + (b^-1 - b)/(2 tr), a antisymmetric
            if d == 2:                                                                  # with a b + b a = H b - (H b)^T, so that b' is symmetric
                a = (P[0][1] - P[1][0]) / (M[0][0] + M[1][1])
                A = [[0, a], [-a, 0]]
            else:                                                                       # axial vectors: (tr b - b) w = m
                m = [P[1][2] - P[2][1], P[2][0] - P[0][2], P[0][1] - P[1][0]]
                t = M[0][0] + M[1][1] + M[2][2]
                Q = [[(t if i == j else 0) - M[i][j] for j in range(3)] for i in range(3)]
                I, D = adj(Q), det(Q)
                w = [sum(I[i][j] * m[j] for j in range(3)) / D for i in range(3)]
                A = [[0, w[2], -w[1]], [-w[2], 0, w[0]], [w[1], -w[0], 0]]
            AB = mul(A, M)
            I, D = adj(M), det(M)
            R = [[P[j][i] + AB[i][j] + (I[i][j] / D - M[i][j]) / (2 * tr) for j in range(d)] for i in range(d)]
    else:
        R = [[mu * (G[i][j] + G[j][i]) - M[i][j] / tr for j in range(d)] for i in range(d)]
        if law.kind == "jau":
            W = [[(G[i][j] - G[j][i]) / 2 for j in range(d)] for i in range(d)]
            P = mul(W, M)
            R = [[R[i][j] + P[i][j] + P[j][i] for j in range(d)] for i in range(d)]      # (W s) + (W s)^T = W s - s W
    return torch.stack([R[i][j] + 0 * S[0] for i, j in g.sy])


def conf(law, g, S):
    """the conformation C as nested list (ucm, alm)"""
    M = matv(g, S)
    if law.scheme == "log":
        l, Q = eig_of(law, M, S)
        o = torch.zeros_like(l[0])
        return rot(Q, [[torch.exp(l[i]) if i == j else o for j in range(g.d)] for i in range(g.d)])
    return mul(M, M) if law.scheme == "sqrt" else M


def stress(law, g, S):
    """packed stress at points"""
    if not law.conf:
        return S
    C = conf(law, g, S)
    s = law.mu if law.kind == "ucm" else -law.mu
    return torch.stack([s * (C[i][j] - float(i == j)) for i, j in g.sy])


def rest(law, g, shape):
    S = torch.zeros(len(g.sy), *shape, device=g.dev, dtype=g.dt)
    if law.conf and law.scheme != "log":
        for i in range(g.d):
            S[g.ix[i, i]] = 1
    return S


class Flow:
    """state: uh [d, ...], Sh [n_sym, ...] spectra. frozen: u is prescribed and not advanced. kappa: stress diffusion."""

    def __init__(self, g, u, law, nu=0.0, force=None, frozen=False, kappa=0.0, filt=True, S=None, throttle=None):
        self.throttle = throttle                  # (nu0, legacy floor, alpha, w_c): nu_eff = alpha_s nu0, explicit
        self.g, self.law, self.nu, self.frozen, self.kappa, self.filt = g, law, nu, frozen, kappa, filt
        self.uh = g.proj(g.sp(u))
        self.Sh = g.sp(rest(law, g, (g.N,) * g.d) if S is None else S)
        self.fh = None if force is None else g.proj(g.sp(force))
        self.t, self.steps = 0.0, 0
        self.lost = dict(visc=0.0, relax=0.0, num=0.0, work=0.0)
        self.E0 = sum(self.energy())

    def energy(self):
        g, law = self.g, self.law
        K = 0.5 * float(g.ip(self.uh, self.uh))
        if law.conf and law.scheme == "sqrt":
            z = (0,) * g.d                                                               # the mean apart, in float64: tr b^2 - d is small
            m = self.Sh[(slice(None),) + z].real.double().clone()
            F = self.Sh.clone(); F[(slice(None),) + z] = 0
            w = [1.0 if i == j else 2.0 for i, j in g.sy]
            e = 0.5 * law.mu * (float(g.ip(F, self._dbl(F))) + sum(float(q * q) * a for q, a in zip(m, w)) - g.d)
        elif law.conf and law.scheme == "log":
            l, _ = eig(matv(g, g.ph(self.Sh)))
            e = 0.5 * law.mu * float(sum(torch.expm1(q) for q in l).double().mean())
        elif law.conf:
            z = (0,) * g.d
            e = 0.5 * law.mu * (sum(float(self.Sh[(g.ix[i, i],) + z].real) for i in range(g.d)) - g.d)
        else:
            e = float(g.ip(self.Sh, self._dbl(self.Sh))) / (4 * law.mu)
        return K, e

    def _dbl(self, S):
        """off-diagonal components count twice in a symmetric inner product"""
        w = torch.tensor([1.0 if i == j else 2.0 for i, j in self.g.sy], device=self.g.dev, dtype=self.g.dt)
        return S * w.reshape(-1, *[1] * self.g.d)

    def viscosity(self, u, G):
        nu0, fl, al, wc = self.throttle
        u2 = sum(q ** 2 for q in u)
        w2 = sum((G[i][j] - G[j][i]) ** 2 for i, j in self.g.sy if i < j)
        chi = w2 / (w2 + wc * wc)
        c = 1 - (1 - chi) * u2 - chi * u2 / compliance_divisor(u2, al)
        if STRICT:
            require_valid("alpha_s^2", c, torch.isfinite(c) & (c >= 0))
            return c.sqrt() * nu0
        return c.clamp_min(0).sqrt().clamp_min(fl) * nu0

    def rhs(self, uh, Sh, first=False):
        g, law, d = self.g, self.law, self.g.d
        u = g.ph(uh)
        G = [[g.ph(1j * g.k[j] * uh[i]) for j in range(d)] for i in range(d)]
        S = g.ph(Sh)
        R = local_rate(law, g, S, G)
        if law.kind != "lin":
            for j in range(d):
                R = R - u[j] * g.ph(1j * g.k[j] * Sh)
        dS = g.sp(R)
        s = stress(law, g, S)
        law._key = law._val = None
        ne = self.nu
        if self.throttle:
            ne = self.viscosity(u, G)
            v = torch.stack([ne * (G[i][j] + G[j][i]) for i, j in g.sy])
        if first:
            self.umax = float(sum(q.abs() for q in u).max())
            self.smax = float(s.abs().max())
            D2 = sum((G[i][j] + G[j][i]) ** 2 for i in range(d) for j in range(d)) / 2          # 2 D:D
            self.rate_visc = float((ne * D2).mean())
            if law.conf:
                C = conf(law, g, S)
                self.rate_relax = 0.5 * law.mu / law.tr * float(sum(C[i][i] for i in range(d)).mean() - d)
            else:
                self.rate_relax = float(self._dbl(S ** 2).sum(0).mean()) / (2 * law.mu * law.tr)
            self.rate_work = float(g.ip(uh, self.fh)) if self.fh is not None else 0.0
        if self.frozen:
            return torch.zeros_like(uh), dS
        sh = g.sp(s + v if self.throttle else s)
        f = torch.stack([-g.sp(sum(u[j] * G[i][j] for j in range(d))) + sum(1j * g.k[j] * sh[g.ix[i, j]] for j in range(d)) for i in range(d)])
        if self.fh is not None:
            f = f + self.fh
        return g.proj(f), dS

    def dt_max(self, cfl):
        """advection plus elastic waves, whose speed is sqrt(mu C_nn) <= sqrt(|s| d + mu); and the local rates"""
        if self.frozen:
            return 0.5 * cfl * self.g.dx / (self.umax + (1e-30 if not STRICT else 0.0)) if (self.umax > 0 or not STRICT) else math.inf
        lim = 1 / (self.g.d * (self.g.K * self.g.k0) ** 2 * self.throttle[0]) * cfl / 0.5 if self.throttle and self.throttle[0] else (math.inf if STRICT else 1e30)
        return min(lim, cfl * self.g.dx / (self.umax + 1.8 * math.sqrt(self.smax * self.g.d + self.law.mu) + (1e-30 if not STRICT else 0.0)))   # strict: the elastic wave speed is > 0 (mu > 0)

    def step(self, cfl=0.4, dt=None, t_end=None):
        g = self.g
        a = self.rhs(self.uh, self.Sh, first=True)
        if STRICT and (not math.isfinite(self.umax) or not math.isfinite(self.smax) or self.smax > 1e12):
            raise Unresolved("elastic resource guard", quantity="umax,smax", value=(self.umax, self.smax))
        h = dt if dt is not None else min(self.dt_max(cfl), 0.2 * self.law.tr)
        if t_end is not None:
            h = min(h, t_end - self.t)
        if STRICT and (not math.isfinite(self.t + h) or self.t + h <= self.t):
            raise Unresolved("elastic clock cannot advance", quantity="dt", value=h, t=self.t, step=self.steps)
        r0 = (self.rate_visc, self.rate_relax, self.rate_work)
        Eu, Es = torch.exp(-self.nu * g.k2 * h / 2), torch.exp(-self.kappa * g.k2 * h / 2)
        u, S = self.uh, self.Sh
        b = self.rhs(Eu * (u + h / 2 * a[0]), Es * (S + h / 2 * a[1]))
        c = self.rhs(Eu * u + h / 2 * b[0], Es * S + h / 2 * b[1])
        e = self.rhs(Eu * (Eu * u + h * c[0]), Es * (Es * S + h * c[1]))
        un = Eu * (Eu * (u + h / 6 * a[0]) + h / 3 * (b[0] + c[0])) + h / 6 * e[0] if not self.frozen else u
        S = Es * (Es * (S + h / 6 * a[1]) + h / 3 * (b[1] + c[1])) + h / 6 * e[1]
        Sn = S * g.hl if self.filt else S
        if STRICT:
            for name, x in (("velocity", un), ("elastic state", Sn)):
                require_valid(name, x, torch.isfinite(x), index="mode_index")
            if self.law.scheme == "sqrt":
                check_root(g, g.ph(Sn))
            if self.throttle:
                self.viscosity(g.ph(un), [[g.ph(1j * k * v) for k in g.k] for v in un])
        if getattr(self, "_r", None):                                                     # trapezoid over the last step
            for k, x, y in zip(("visc", "relax", "work"), self._r[1], r0):
                self.lost[k] += self._r[0] * (x + y) / 2
        self._r = (h, r0)
        self.uh, self.Sh = un, S
        if self.filt:
            e0 = self.energy()[1]
            self.Sh = Sn
            self.lost["num"] += e0 - self.energy()[1]
        self.t += h
        self.steps += 1

    def run(self, t_end, every=None, on=None, cfl=0.4):
        if STRICT and (not math.isfinite(t_end) or t_end <= self.t or (every is not None and not (0 < every < math.inf))):
            raise Unresolved("invalid sampling interval", quantity="t_end", value=t_end)
        n = max(1, round((t_end - self.t) / every)) if every else 1
        ts = [self.t + (t_end - self.t) * (i + 1) / n for i in range(n)]
        if STRICT:
            ts[-1] = t_end
        for s in ts:
            if STRICT and s <= self.t:
                raise Unresolved("sampling clock cannot advance", quantity="target", value=s)
            while self.t < (s if STRICT else s - 1e-12 * max(1, s)):
                self.step(cfl, t_end=s)
                if not math.isfinite(self.umax) or not math.isfinite(self.smax) or self.smax > 1e12:
                    raise FloatingPointError(f"blow-up at t = {self.t:.4g}")
            if on:
                on(self)

    def look(self):
        """numbers now. budget: (E0 + work - E - losses)/E0, with kappa's share left in it when kappa > 0"""
        g, law = self.g, self.law
        self.rhs(self.uh, self.Sh, first=True)
        K, E = self.energy()
        L = dict(self.lost)
        if getattr(self, "_r", None):
            for k, x, y in zip(("visc", "relax", "work"), self._r[1], (self.rate_visc, self.rate_relax, self.rate_work)):
                L[k] += self._r[0] * (x + y) / 2
        S = g.ph(self.Sh)
        e = (self.uh.real ** 2 + self.uh.imag ** 2).sum(0) * g.wt * g.k2
        es = (self._dbl(self.Sh.real ** 2 + self.Sh.imag ** 2)).sum(0) * g.wt * (g.k2 > 0)
        hi = g.k2 > (0.8 * g.K * g.k0) ** 2
        def tail(x):
            total = x.sum()
            if STRICT and not total:
                return math.nan
            return float(x[hi.expand(x.shape)].sum() / (total if STRICT else total.clamp_min(1e-37)))
        norm = self.E0 + abs(L["work"])
        residual = self.E0 + L["work"] - K - E - L["visc"] - L["relax"] - L["num"]
        out = dict(t=self.t, steps=self.steps, K=K, E_el=E, **{f"lost_{k}": v for k, v in L.items()}, umax=self.umax, smax=self.smax,
                   budget=residual / (norm if STRICT else max(norm, 1e-300)) if norm or not STRICT else math.nan,
                   tail_w=tail(e), tail_s=tail(es))
        if law.conf:
            C = conf(law, g, S)
            D = torch.exp(sum(S[g.ix[i, i]] for i in range(g.d))) if law.scheme == "log" else det(C)
            tr = sum(C[i][i] for i in range(g.d))
            bad = D <= 0
            for i in range(g.d):
                bad = bad | (C[i][i] <= 0)
            out.update(trC_max=float(tr.max()), detC_min=float(D.min()), V_not_spd=float(bad.double().mean()), V_det_below_1=float((D < 0.99).double().mean()))
            if law.scheme == "sqrt":
                out["detb_min"] = float(det(matv(g, S)).min())
        return out
