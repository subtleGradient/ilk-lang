#!/usr/bin/env python3
"""Run 3 of ALT-PREREG.md section 4.3: his Lagrangian as a director medium (P4, M07).

    python alt/director.py check [--device D]        the first check: is clebsch.ilk's free dynamics the wave equation of his action
                                                     with one speed? (paper + measured wave speed of the package's own law)
    python alt/director.py fixchecks [--device D]     planted checks of the covariant fix (4.3.1): static energy = spec.py's; Hamiltonian
                                                     conserved; small waves at one speed; a relaxed Q = 1 knot at rest; the same knot
                                                     boosted to 0.3c and 0.6c
    run, evidence_batch and table held (STRICT-CROSS.md); planted checks do not authorize evidence.

The fix: L = -h^3 sum_cells [ f(zeta s4)/zeta + q4 ],  s4 = sum_i |D_i n|^2 - |u(x)|^2,
q4 = sum_{i<j} |D_i n x D_j n|^2 - sum_i 1/2 (|u(x) x D_i n|^2 + |u(x + e_i) x D_i n|^2),  c = 1, u = n_t.
Hamiltonian form in (n, pi), pi = dL/du / h^3 = [2 f'(zeta s4) I + sum over the 6 links at x of (|a|^2 I - a a^T)] u. RK4; u from pi by
a pointwise 3x3 fixed-point solve; n renormalised and pi kept tangent; boundary held at the vacuum (0, 0, 1) as in the package."""
import hashlib
import json
import math
import os
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path[:0] = [str(HERE), str(ROOT / "amtstream"), str(ROOT / "clebsch" / "ref")]
from quarantine import held  # noqa: E402
REC = HERE / "receipts"
FIXCHECKS = REC / "p4-fixchecks-strict.json"
PREREG = "f97b45ae8eeec8e8a16583ff7150d65eb0cfc9cfcbcb6cbd93d56cff6087b1dd"
BOX = 9.45
ZETAS, AMPS = [0.02, 0.05], [1.0, 2.0, 4.0]
T_PREP, T_EV, GAMMA_PREP = 10.0, 100.0, 1.0


def code_sha():
    return hashlib.sha256(Path(__file__).read_bytes()).hexdigest()


# ------------------------------------------------------------------------------------------------------------- the medium (torch)

def solve3(K, b):
    """K x = b for batches of 3 x 3 (Cramer; K is symmetric positive definite here)"""
    a, bb, c = K[..., 0, 0], K[..., 0, 1], K[..., 0, 2]
    d, e, f = K[..., 1, 0], K[..., 1, 1], K[..., 1, 2]
    g, h, i = K[..., 2, 0], K[..., 2, 1], K[..., 2, 2]
    A_, B_, C_ = e * i - f * h, -(d * i - f * g), d * h - e * g
    det = a * A_ + bb * B_ + c * C_
    require_domain("det K", det, det > 0)
    inv = [[A_, -(bb * i - c * h), bb * f - c * e], [B_, a * i - c * g, -(a * f - c * d)], [C_, -(a * h - bb * g), a * e - bb * d]]
    x = [(inv[r][0] * b[..., 0] + inv[r][1] * b[..., 1] + inv[r][2] * b[..., 2]) / det for r in range(3)]
    import torch
    return torch.stack(x, -1)


class Unresolved(Exception):
    """Tom's rule: continuation undefined or numerically unresolved. Carries the diagnostics; the caller keeps the last valid state."""

    def __init__(self, what, **diag):
        super().__init__(what)
        self.what, self.diag = what, diag


def require_domain(name, field, valid):
    bad = ~field.isfinite() | ~valid
    if bool(bad.any()):
        ix = tuple(bad.cpu().nonzero()[0].tolist())
        raise Unresolved(f"undefined {name}", quantity=name, lane_cell=ix, value=float(field[ix]))


_SLOT = [None, 0]                        # the GPU slot held by this process (checked every 50 steps: yield to an exclusive job)


class Director:
    def __init__(self, N, h, zeta, device, dtype, iters=4, periodic=False):
        """periodic=True (planted checks only): no pinned boundary and every cell has forward neighbours; the masks are scalars, so the
        box may be any shape (Nx, Ny, Nz)"""
        import torch
        self.t, self.N, self.h, self.zeta, self.iters = torch, N, h, zeta, iters
        self.dev, self.dt_ = torch.device(device), dtype
        if periodic:
            self.inner = torch.tensor(True, device=self.dev)
            self.cellmask = torch.tensor(1.0, dtype=dtype, device=self.dev)
            return
        m = torch.zeros(N, N, N, dtype=torch.bool, device=self.dev)
        m[1:-1, 1:-1, 1:-1] = True
        self.inner = m
        c = torch.zeros(N, N, N, dtype=dtype, device=self.dev)
        c[:-1, :-1, :-1] = 1
        self.cellmask = c                                       # cells with forward neighbours

    # lattice pieces --------------------------------------------------------------------------------------------------------
    def links(self, n):
        """a_i(x) = (n(x + e_i) - n(x))/h on cells [0, N-2]^3, zero elsewhere: list of 3 tensors [B, 3, N, N, N]"""
        t = self.t
        out = []
        for ax in (2, 3, 4):
            a = (t.roll(n, -1, ax) - n) / self.h
            out.append(a * self.cellmask)
        return out

    def f(self, eps):
        a = 1 - eps
        return self.t.where(eps < 1, 0.25 * eps * (2 - eps) * (3 / (a * a) - 1), self.t.full_like(eps, float("inf")))

    def df(self, eps):
        require_domain("director load", eps, eps < 1)
        a = 1 - eps
        return 0.5 * (3 / (a * a * a) - a)

    def d2f(self, eps):
        require_domain("director load", eps, eps < 1)
        a = 1 - eps
        return 0.5 * (9 / (a ** 4) + 1)

    @staticmethod
    def dot(u, v):
        return (u * v).sum(1)

    def cr2(self, u, v):
        return self.dot(u, u) * self.dot(v, v) - self.dot(u, v) ** 2

    def kin_matrix(self, a, u):
        """pi = K u: K = 2 f'(zeta s4) I + sum over the links at x of (|a|^2 I - a a^T). Returns K [B, N, N, N, 3, 3] and s4."""
        t = self.t
        s = sum(self.dot(x, x) for x in a)
        s4 = (s - self.dot(u, u)) * self.cellmask
        fp = self.df(self.zeta * s4)
        I = t.eye(3, dtype=self.dt_, device=self.dev)
        K = 2 * fp[..., None, None] * I
        for ax, x in zip((2, 3, 4), a):
            for y in (x, t.roll(x, 1, ax)):                        # the link forward of x, and the one behind it
                yy = y.movedim(1, -1)
                K = K + (yy * yy).sum(-1)[..., None, None] * I - yy[..., :, None] * yy[..., None, :]
        return K, s4

    def residual(self, n, pi, u):
        """max |K(u) u - pi| / max |pi|: how far the fixed-point solve is from the momentum it inverts"""
        K, _ = self.kin_matrix(self.links(n), u)
        r = (K @ u.movedim(1, -1)[..., None])[..., 0].movedim(-1, 1) - pi
        r = r - self.dot(r, n)[:, None] * n
        p = float(pi.abs().max())
        return None if p == 0 else float(r.abs().max() / p)

    def velocity(self, n, a, pi, u0, tol=None, max_it=60):
        """u from pi = K(u) u by fixed-point iteration, to convergence: max |u_k - u_{k-1}| <= tol max |u_k| per lane (u = 0 exactly
        when pi = 0). Lanes that do not converge in max_it are reported in self.unconverged (a bool per lane); nothing is forced."""
        t = self.t
        tol = tol if tol is not None else (1e-12 if self.dt_ == t.float64 else 1e-6)
        u = u0
        B = pi.shape[0]
        done = t.zeros(B, dtype=t.bool, device=pi.device)
        for _ in range(max_it):
            K, s4 = self.kin_matrix(a, u)
            un = solve3(K, pi.movedim(1, -1)).movedim(-1, 1)
            un = un - self.dot(un, n)[:, None] * n
            un = un * self.inner
            d = (un - u).abs().flatten(1).amax(1)
            m = un.abs().flatten(1).amax(1)
            done = d <= tol * m
            u = un
            if bool(done.all()):
                break
        self.unconverged = ~done
        if not bool(done.all()):
            raise Unresolved("momentum solve did not converge", lanes=(~done).nonzero().flatten().tolist(), iterations=max_it)
        return u

    def cell_terms(self, a, u):
        """per cell: (ell = F(s4) + Q_static - Kq, s4); the Kq links use u at both ends"""
        t = self.t
        s = sum(self.dot(x, x) for x in a)
        s4 = (s - self.dot(u, u)) * self.cellmask
        eps = self.zeta * s4
        F = self.f(eps) / self.zeta if self.zeta > 0 else s4
        Q = self.cr2(a[0], a[1]) + self.cr2(a[1], a[2]) + self.cr2(a[2], a[0])
        Kq = 0
        for ax, x in zip((2, 3, 4), a):
            Kq = Kq + 0.5 * (self.cr2(u, x) + self.cr2(t.roll(u, -1, ax), x))
        return (F + Q - Kq) * self.cellmask, s4

    def force(self, n, a, u):
        """G = dL/dn / h^3 at fixed u, tangent part, zero on the boundary"""
        t = self.t
        s = sum(self.dot(x, x) for x in a)
        s4 = (s - self.dot(u, u)) * self.cellmask
        fp = self.df(self.zeta * s4)[:, None]
        G = t.zeros_like(n)
        for i, (ax, ai) in enumerate(zip((2, 3, 4), a)):
            P = 2 * fp * ai
            for j, aj in enumerate(a):
                if j != i:
                    P = P + 2 * (self.dot(aj, aj)[:, None] * ai - self.dot(ai, aj)[:, None] * aj)
            ue = t.roll(u, -1, ax)
            P = P - (self.dot(u, u)[:, None] * ai - self.dot(u, ai)[:, None] * u) - (self.dot(ue, ue)[:, None] * ai - self.dot(ue, ai)[:, None] * ue)
            P = P * self.cellmask
            G = G - (t.roll(P, 1, ax) - P) / self.h
        G = G - self.dot(G, n)[:, None] * n
        return G * self.inner

    def rhs(self, n, pi, u0, damp):
        a = self.links(n)
        u = self.velocity(n, a, pi, u0)
        prev = getattr(self, "unconv_any", None)
        self.unconv_any = self.unconverged if prev is None else (prev | self.unconverged)
        G = self.force(n, a, u)
        dpi = G - self.dot(pi, u)[:, None] * n - damp * pi
        return u, dpi * self.inner

    def step(self, n, pi, u, dt, damp=0.0):
        self.unconv_any = None
        _SLOT[1] += 1
        if _SLOT[0] is not None and _SLOT[1] % 50 == 0:
            import gpuslot
            gpuslot.check(_SLOT[0])
        k1n, k1p = self.rhs(n, pi, u, damp)
        k2n, k2p = self.rhs(n + 0.5 * dt * k1n, pi + 0.5 * dt * k1p, k1n, damp)
        k3n, k3p = self.rhs(n + 0.5 * dt * k2n, pi + 0.5 * dt * k2p, k2n, damp)
        k4n, k4p = self.rhs(n + dt * k3n, pi + dt * k3p, k3n, damp)
        n = n + dt / 6 * (k1n + 2 * k2n + 2 * k3n + k4n)
        pi = pi + dt / 6 * (k1p + 2 * k2p + 2 * k3p + k4p)
        norm = n.norm(dim=1)
        require_domain("director norm", norm, norm > 0)
        n = n / norm[:, None]
        pi = (pi - self.dot(pi, n)[:, None] * n) * self.inner
        return n, pi, k4n

    def energy(self, n, pi, u):
        """H = h^3 [sum_x pi.u + sum_cells ell] (per configuration), and the cell energy density (for textures)"""
        a = self.links(n)
        ell, s4 = self.cell_terms(a, u)
        h3 = self.h ** 3
        dens = ell + self.dot(pi, u)
        return dens.sum((1, 2, 3)) * h3, dens, (self.zeta * s4).amax((1, 2, 3))

    def hyperbolic_margin(self, n, u):
        """the smallest eigenvalue, over the lattice, of the velocity Hessian d^2 L/du^2 restricted to the tangent plane of n:
        H = 2 f' I - 4 zeta f'' u u^T + sum over the links at x of (|a|^2 I - a a^T), in a tangent basis (e1, e2). <= 0 means the
        time coefficient of the equation has lost positivity there: the continuation is undefined (Tom's rule: stop, unresolved)."""
        t = self.t
        a = self.links(n)
        s = sum(self.dot(x, x) for x in a)
        uu = self.dot(u, u)
        eps = self.zeta * (s - uu) * self.cellmask
        I = t.eye(3, dtype=self.dt_, device=self.dev)
        nn = n.movedim(1, -1)
        uv = u.movedim(1, -1)
        H = 2 * self.df(eps)[..., None, None] * I - 4 * self.zeta * self.d2f(eps)[..., None, None] * uv[..., :, None] * uv[..., None, :]
        for ax, x in zip((2, 3, 4), a):
            for y in (x, t.roll(x, 1, ax)):
                yy = y.movedim(1, -1)
                H = H + (yy * yy).sum(-1)[..., None, None] * I - yy[..., :, None] * yy[..., None, :]
        # tangent basis: e1 = n x r / |n x r| with r the coordinate axis least aligned with n (exact, no offset), e2 = n x e1
        idx = nn.abs().argmin(-1)
        r = t.nn.functional.one_hot(idx, 3).to(self.dt_)
        e1 = t.linalg.cross(nn, r)
        e1 = e1 / e1.norm(dim=-1, keepdim=True)
        e2 = t.linalg.cross(nn, e1)
        h11 = (e1[..., :, None] * H * e1[..., None, :]).sum((-1, -2))
        h22 = (e2[..., :, None] * H * e2[..., None, :]).sum((-1, -2))
        h12 = (e1[..., :, None] * H * e2[..., None, :]).sum((-1, -2))
        lam = 0.5 * (h11 + h22) - t.sqrt(0.25 * (h11 - h22) ** 2 + h12 ** 2)
        lam = t.where(self.inner.expand_as(lam) if self.inner.dim() else self.inner, lam, t.full_like(lam, float("inf")))
        return lam.amin((1, 2, 3))

    def momentum_from_u(self, n, u):
        a = self.links(n)
        K, _ = self.kin_matrix(a, u)
        return (K @ u.movedim(1, -1)[..., None])[..., 0].movedim(-1, 1) * self.inner


# ------------------------------------------------------------------------------------------------------------- instruments

def hopf(n, h, mask=None):
    """the package's Hopf charge (spec.hopf_charge) in torch, batched; mask [B, N, N, N] restricts B to a region"""
    import torch
    d = [torch.gradient(n, spacing=h, dim=k)[0] for k in (2, 3, 4)]
    cr = lambda u, v: torch.stack([u[:, 1] * v[:, 2] - u[:, 2] * v[:, 1], u[:, 2] * v[:, 0] - u[:, 0] * v[:, 2], u[:, 0] * v[:, 1] - u[:, 1] * v[:, 0]], 1)
    Bx = (n * cr(d[1], d[2])).sum(1); By = (n * cr(d[2], d[0])).sum(1); Bz = (n * cr(d[0], d[1])).sum(1)
    N = n.shape[2]
    k = 2 * math.pi * torch.fft.fftfreq(N, d=h, device=n.device, dtype=n.dtype)
    KX, KY, KZ = torch.meshgrid(k, k, k, indexing="ij")
    K2 = KX ** 2 + KY ** 2 + KZ ** 2
    K2[0, 0, 0] = 1          # the k = 0 mode: every numerator below is exactly zero there (k x b, k . b), so this is the exact limit
    if mask is not None:
        Bx, By, Bz = Bx * mask, By * mask, Bz * mask
    bx, by, bz = (torch.fft.fftn(b, dim=(1, 2, 3)) for b in (Bx, By, Bz))
    if mask is not None:     # masking breaks div B = 0: keep the divergence-free part (REVIEW-ASTRA, P4 traps)
        dv = (KX * bx + KY * by + KZ * bz) / K2
        bx, by, bz = bx - KX * dv, by - KY * dv, bz - KZ * dv
    ax = 1j * (KY * bz - KZ * by) / K2; ay = 1j * (KZ * bx - KX * bz) / K2; az = 1j * (KX * by - KY * bx) / K2
    Ax, Ay, Az = (torch.fft.ifftn(q, dim=(1, 2, 3)).real for q in (ax, ay, az))
    if mask is not None:
        Bx, By, Bz = (torch.fft.ifftn(q, dim=(1, 2, 3)).real for q in (bx, by, bz))
    return -(Ax * Bx + Ay * By + Az * Bz).sum((1, 2, 3)) * h ** 3 / (16 * math.pi ** 2)


def textures(n, dens, h, cells=2):
    """connected regions of n_z < -0.5 (the antivacuum's preimage), dilated by 2 cells (ALT-PREREG 4.3); per region: Hopf charge of B masked
    to it, energy in it, centroid, volume"""
    import torch
    from scipy import ndimage
    out = []
    nz = n[:, 2].cpu().numpy()
    D = dens.cpu().numpy()
    r = cells                                    # ALT-PREREG 4.3: dilated by 2 cells
    st = ndimage.generate_binary_structure(3, 1)
    for b in range(n.shape[0]):
        lab, k = ndimage.label(nz[b] < -0.5)
        rows = []
        if k > 200:                                 # not textures: a field this broken is reported by its count alone
            out.append([dict(Q=float("nan"), E=float("nan"), c=[0, 0, 0], vol=float("nan"), many=int(k))])
            continue
        if k:
            masks = []
            for i in range(1, k + 1):
                m = ndimage.binary_dilation(lab == i, structure=st, iterations=r)
                masks.append(m)
            # merge overlapping dilated regions
            merged = []
            for m in masks:
                for j, mm in enumerate(merged):
                    if (m & mm).any():
                        merged[j] = mm | m
                        break
                else:
                    merged.append(m)
            M = torch.tensor(np.stack(merged), dtype=n.dtype, device=n.device)
            Q = hopf(n[b:b + 1].expand(len(merged), -1, -1, -1, -1), h, M).cpu().numpy()
            for m, q in zip(merged, Q):
                idx = np.argwhere(m)
                rows.append(dict(Q=float(q), E=float(D[b][m].sum() * h ** 3), c=(idx.mean(0) * h).tolist(), vol=float(m.sum() * h ** 3)))
        out.append(rows)
    return out


# ------------------------------------------------------------------------------------------------------------- starts

def window(N, h):
    x = np.arange(N) * h
    Lb = (N - 1) * h
    w1 = np.clip(np.minimum(x, Lb - x) / 1.0, 0, 1)
    w1 = np.sin(0.5 * np.pi * w1) ** 2
    return w1[:, None, None] * w1[None, :, None] * w1[None, None, :]


def start(N, A, seed, mirror=False):
    """m = e_z + A w g, n = m/|m|; g: three Gaussian random fields, spectrum k^4 exp(-2k^2/k0^2), k0 = 2, unit rms (on the 64 grid). The
    Fourier series is drawn once on the 64 grid's modes (period 64 h_64) and evaluated at the points of any grid over the same box, so
    N = 96 holds the same field."""
    n0 = 64
    rng = np.random.default_rng([20261211, 3, int(A * 10), seed])
    h0 = BOX / (n0 - 1)
    k = 2 * np.pi * np.fft.fftfreq(n0, d=h0)
    KX, KY, KZ = np.meshgrid(k, k, k, indexing="ij")
    K = np.sqrt(KX ** 2 + KY ** 2 + KZ ** 2)
    amp = np.sqrt(np.where(K > 0, K ** 2 * np.exp(-2 * K ** 2 / 4.0), 0))     # 3D: |c|^2 ~ E(k)/k^2
    x = np.arange(N) * BOX / (N - 1)
    Ex = np.exp(1j * np.outer(x, k))                                          # (N, 64)
    x0 = np.arange(n0) * h0
    g = []
    for c in range(3):
        C = amp * (rng.normal(size=K.shape) + 1j * rng.normal(size=K.shape))
        f = np.einsum("ia,jb,kc,abc->ijk", Ex, Ex, Ex, C, optimize=True).real
        f0 = np.einsum("ia,jb,kc,abc->ijk", *(np.exp(1j * np.outer(x0, k)),) * 3, C, optimize=True).real
        g.append(f / f0.std())
    g = np.stack(g)
    if mirror:
        g = g[:, ::-1].copy()
        g[0] = -g[0]                    # x -> -x reflects the vector field too: an improper map, Hopf charge -> -Q
    m = np.zeros((3, N, N, N))
    m[2] = 1
    m = m + A * window(N, BOX / (N - 1)) * g
    return m / np.linalg.norm(m, axis=0)


# ------------------------------------------------------------------------------------------------------------- checks

def check(device):
    """The package's free dynamics (spec.py k_move with damp >= 0): n'' = -grad E_static, i.e. L = 1/2 |n_t|^2 - E. Measured: the
    speed of small waves under that law, from the lattice force on a standing wave; and on paper, which terms carry time."""
    import spec
    N, h = 24, 0.15
    out = {}
    for comp, ax in (("n_x", 1), ("n_y", 2)):
        x = np.arange(N) * h
        m = 3
        kk = m * np.pi / ((N - 1) * h)
        eps = 1e-4
        n = np.zeros((3, N, N, N)); n[2] = 1
        prof = np.sin(kk * x)
        n[comp == "n_y" and 1 or 0] += eps * prof[:, None, None] * np.ones((1, N, N))
        n /= np.linalg.norm(n, axis=0)
        spec._pin(n)
        G = spec.grad(n, h, 0.02, 0.0)
        i = 0 if comp == "n_x" else 1
        sl = (i, slice(2, -2), N // 2, N // 2)
        om2 = float(np.median(G[sl] / n[sl]))
        lat = (2 / h) ** 2 * math.sin(kk * h / 2) ** 2
        out[comp] = dict(k=kk, omega2_over_klat2=om2 / lat, speed=math.sqrt(om2 / lat))
    out["paper"] = ("spec.py k_move (damp >= 0): v <- v - dt grad E_static; n <- n + dt v. The time derivative enters only as the kinetic "
                    "1/2 |n_t|^2 beside the static energy f(zeta s)/zeta + q: s and q (his load and his vorticity invariant) have no time "
                    "components, so the cavitation wall and the quartic term do not see n_t. Small waves travel at sqrt(2) (lattice units: "
                    "E ~ |grad n|^2 against 1/2 |n_t|^2), and nothing ties a moving texture to that speed: the equation is not the "
                    "Euler-Lagrange equation of a Lorentz-invariant action, so a moving knot need not contract or keep its energy at gamma E0.")
    out["verdict"] = "fails: not the wave equation of his action with one speed; fix 4.3.1 applies"
    REC.mkdir(exist_ok=True)
    (REC / "p4-check-strict.json").write_text(json.dumps(dict(label="planted", **out), indent=1) + "\n")
    print(json.dumps(out, indent=1))


def relax_knot(N, h, zeta, device, dtype, steps=3000, Q=1):
    """planted: the package's charge-Q ansatz (spec.init), relaxed as the package relaxes it: arrested Newton flow on the static
    energy (velocity zeroed and dt halved when the energy would rise; an infinite energy is a rise). The ansatz must start below the
    wall: R is the first of 1, 1.25, 1.5, 2 whose start load zeta s is under 0.5 (at R = 1, h = 0.15 it is 25.8); if none, unresolved.
    The covariant dynamics cannot relax it: the ansatz releases energy fast enough to reach zeta s4 < -0.316 (A5)."""
    import torch
    import spec
    D = Director(N, h, zeta, device, dtype)
    z = None
    for R in (1.0, 1.25, 1.5, 2.0):
        n0 = spec.init(N, h, Q, 0, R=R)
        n = torch.tensor(n0[None], dtype=dtype, device=D.dev)
        z = torch.zeros_like(n)
        E, _, ld = D.energy(n, z, z)
        if float(ld[0]) < 0.5 and math.isfinite(float(E[0])):
            break
    else:
        raise Unresolved("planted ansatz starts past the wall at every R tried", load=float(ld[0]))
    v = torch.zeros_like(n)
    E = float(E[0])
    dt = 0.25 * h
    for _ in range(steps):
        g = D.force(n, D.links(n), z)
        v2 = v + dt * g
        m = n + dt * v2
        m = m / m.norm(dim=1, keepdim=True)
        m = torch.where(D.inner[None, None], m, n)
        E2 = float(D.energy(m, z, z)[0][0])
        if not (math.isfinite(E2) and E2 <= E):
            v, dt = torch.zeros_like(v), dt * 0.5
            if dt < 1e-9 * h:
                raise Unresolved("relaxation stalled", E=E, steps=_)
            continue
        n, E, dt = m, E2, min(dt * 1.01, h)
        v = (v2 - D.dot(v2, n)[:, None] * n) * D.inner
    relax_knot.R = R
    return D, n, torch.zeros_like(n), torch.zeros_like(n)


def mirror_field(n):
    """x -> -x on the domain and n_x -> -n_x on the target (an improper map: Hopf charge -> -Q)"""
    m = n.flip(2).clone()
    m[:, 0] = -m[:, 0]
    return m


def fixchecks(device):
    import torch
    import spec
    res = {}
    f64 = torch.float64
    # (1) static energy = spec.py's form-0 energy (u = 0), float64
    N, h = 12, 0.3
    n0 = spec.init(N, h, 1, 0)
    rng = np.random.default_rng(0)
    n0[:, 1:-1, 1:-1, 1:-1] += 0.05 * rng.normal(size=(3, N - 2, N - 2, N - 2))
    n0 /= np.linalg.norm(n0, axis=0)
    zeta = 0.6 / float(spec.density(n0, h, 0.0, 0.0)[1].max())      # below the wall everywhere, as spec.py's own smoke
    D = Director(N, h, zeta, "cpu", f64)
    n = torch.tensor(n0[None], dtype=f64)
    E, _, _ = D.energy(n, torch.zeros_like(n), torch.zeros_like(n))
    res["static_energy"] = dict(ours=float(E[0]), spec=spec.energy(n0, h, zeta, 0.0), rel=abs(float(E[0]) / spec.energy(n0, h, zeta, 0.0) - 1))
    # (1b) the force at u = 0 equals -spec.grad
    G = D.force(n, D.links(n), torch.zeros_like(n)).numpy()[0]
    Gs = spec.grad(n0, h, zeta, 0.0)
    res["static_force_rel"] = float(np.abs(G + Gs).max() / np.abs(Gs).max())
    # (2) small waves: standing wave sin(m pi x / L) in n_x, then in n_y; frequency from the mode amplitude's zero crossings
    dt_ = device_dtype(device)
    N, h = 48, 0.15
    D = Director(N, h, 0.05, device, dt_)
    waves = []
    for comp in (0, 1):
        for dirn in ("x", "y", "diag"):
            x = np.arange(N) * h
            Lb = (N - 1) * h
            kk = 4 * np.pi / Lb
            X, Y, Z = np.meshgrid(x, x, x, indexing="ij")
            if dirn == "x":
                prof = np.sin(kk * X) * np.sin(np.pi * Y / Lb) * np.sin(np.pi * Z / Lb); kv = (kk, np.pi / Lb, np.pi / Lb)
            elif dirn == "y":
                prof = np.sin(np.pi * X / Lb) * np.sin(kk * Y) * np.sin(np.pi * Z / Lb); kv = (np.pi / Lb, kk, np.pi / Lb)
            else:
                prof = np.sin(kk * X) * np.sin(kk * Y) * np.sin(np.pi * Z / Lb); kv = (kk, kk, np.pi / Lb)
            m = np.zeros((3, N, N, N)); m[2] = 1; m[comp] += 1e-3 * prof
            n = torch.tensor((m / np.linalg.norm(m, axis=0))[None], dtype=dt_, device=D.dev)
            pi = torch.zeros_like(n); u = torch.zeros_like(n)
            P = torch.tensor(prof, dtype=dt_, device=D.dev)
            dt = 0.2 * h
            amp = []
            for s in range(int(12 / dt)):
                amp.append(float((n[0, comp] * P).sum()))
                n, pi, u = D.step(n, pi, u, dt)
            amp = np.array(amp)
            sc = np.nonzero(np.sign(amp[1:]) != np.sign(amp[:-1]))[0]
            tc = (sc + amp[sc] / (amp[sc] - amp[sc + 1])) * dt
            om = math.pi / float(np.mean(np.diff(tc)))
            klat = math.sqrt(sum((2 / h * math.sin(q * h / 2)) ** 2 for q in kv))
            kcont = math.sqrt(sum(q * q for q in kv))
            waves.append(dict(component=comp, direction=dirn, omega=om, k=kcont, omega_over_klat=om / klat, omega_over_k=om / kcont))
    res["waves"] = waves
    # (3) relaxed Q = 1 knot at rest: Hamiltonian, position, charge over 20 units, undamped
    N, h, zeta = 64, 0.15, 0.05
    D, n, pi, u = relax_knot(N, h, zeta, device, dt_)
    res["relax"] = dict(zeta=zeta, h=h, N=N)
    E0, dens, ld = D.energy(n, pi, u)
    Q0 = float(hopf(n, h)[0])
    c0 = centroid(dens, h)
    w0 = widths(dens, h)
    dt = 0.2 * h
    Es = []
    for s in range(int(20 / dt)):
        n, pi, u = D.step(n, pi, u, dt)
        if s % 10 == 0:
            Es.append(float(D.energy(n, pi, u)[0][0]))
    E1, dens1, _ = D.energy(n, pi, u)
    res["knot_rest"] = dict(E0=float(E0[0]), E_norm=float(E0[0]) / spec.NORM, Q0=Q0, Q1=float(hopf(n, h)[0]), E_drift=float(max(abs(e - Es[0]) for e in Es) / Es[0]),
                            moved=float(np.linalg.norm(np.array(centroid(dens1, h)) - np.array(c0))), widths=w0, load_max=float(ld[0]))
    n_rest = n.clone()
    res["relax"]["R"] = relax_knot.R
    # texture calibration (planted): trivial field, Q = 1, Q = 2 and a separated +1/-1 pair, read by the instruments the evidence uses
    cal = {}
    tz = torch.zeros_like(n_rest)
    nt = torch.tensor(start(N, 0.3, 0)[None], dtype=dt_, device=D.dev)
    _, dt0, _ = D.energy(nt, tz, tz)
    cal["trivial"] = dict(Q=float(hopf(nt, h)[0]), tex=[x["Q"] for x in textures(nt, dt0, h)[0]])
    _, d1, _ = D.energy(n_rest, tz, tz)
    cal["Q1"] = dict(Q=float(hopf(n_rest, h)[0]), tex=[x["Q"] for x in textures(n_rest, d1, h)[0]])
    D2, n2q, _, _ = relax_knot(N, h, zeta, device, dt_, steps=1500, Q=2)
    _, d2, _ = D2.energy(n2q, tz, tz)
    cal["Q2"] = dict(Q=float(hopf(n2q, h)[0]), tex=[x["Q"] for x in textures(n2q, d2, h)[0]], R=relax_knot.R)
    Nb = 96
    a_ = torch.tensor(boost_field(n_rest[0].cpu().numpy(), h, Nb, 1.0, shift=-3.0)[None], dtype=dt_, device=D.dev)
    b_ = mirror_field(torch.tensor(boost_field(n_rest[0].cpu().numpy(), h, Nb, 1.0, shift=-3.0)[None], dtype=dt_, device=D.dev))
    xb = (torch.arange(Nb, device=D.dev, dtype=dt_) - (Nb - 1) / 2) * h
    pair = torch.where((xb < 0)[None, None, :, None, None], a_, b_)
    Dp = Director(Nb, h, zeta, device, dt_)
    zp = torch.zeros_like(pair)
    _, dp, _ = Dp.energy(pair, zp, zp)
    cal["pair"] = dict(Q=float(hopf(pair, h)[0]), tex=sorted(x["Q"] for x in textures(pair, dp, h)[0]))
    res["texture_calibration"] = cal
    # (4) boosted: n(x) = n0(gamma (x - xc)) + xc, u = -v d_x n; box 96 at h 0.15
    boost = []
    Nb = 96
    for v in (0.3, 0.6):
        g = 1 / math.sqrt(1 - v * v)
        nb = boost_field(n_rest[0].cpu().numpy(), h, Nb, g, shift=-0.25 * (Nb - 1) * h)
        Db = Director(Nb, h, zeta, device, dt_)
        n = torch.tensor(nb[None], dtype=dt_, device=Db.dev)
        dxn = (torch.roll(n, -1, 2) - torch.roll(n, 1, 2)) / (2 * h)
        u = -v * dxn
        u = (u - Db.dot(u, n)[:, None] * n) * Db.inner
        pi = Db.momentum_from_u(n, u)
        for _ in range(3):                                         # make u consistent with pi (u from pi is what the stepper uses)
            u = Db.velocity(n, Db.links(n), pi, u)
        E, dens, _ = Db.energy(n, pi, u)
        cA = centroid(dens, h)
        wA = widths(dens, h)
        Tb = 8.0
        for s in range(int(Tb / dt)):
            n, pi, u = Db.step(n, pi, u, dt)
        E2, dens2, _ = Db.energy(n, pi, u)
        cB = centroid(dens2, h)
        wB = widths(dens2, h)
        Erest = res["knot_rest"]["E0"]
        boost.append(dict(v=v, gamma=g, speed=(cB[0] - cA[0]) / Tb, E_over_gammaE0=float(E2[0]) / (g * Erest), E_drift=float(abs(E2[0] / E[0] - 1)),
                          widthx_gamma_over_rest=wB[0] * g / w0[0], widthy_over_rest=wB[1] / w0[1], widthz_over_rest=wB[2] / w0[2],
                          Q=float(hopf(n, h)[0])))
    res["boost"] = boost
    REC.mkdir(exist_ok=True)
    FIXCHECKS.write_text(json.dumps(dict(label="planted", device=device, code_sha256=code_sha(),
                                         prereg_sha256=PREREG, **res), indent=1, default=float) + "\n")
    print(json.dumps(res, indent=1, default=float))


def device_dtype(device):
    import torch
    return torch.float64 if device == "cpu" else torch.float32


def centroid(dens, h):
    d = dens[0].double().cpu().numpy()
    N = d.shape[0]
    x = np.arange(N) * h
    s = d.sum()
    return [float((d.sum((1, 2)) * x).sum() / s), float((d.sum((0, 2)) * x).sum() / s), float((d.sum((0, 1)) * x).sum() / s)]


def widths(dens, h):
    d = dens[0].double().cpu().numpy()
    c = centroid(dens, h)
    N = d.shape[0]
    x = np.arange(N) * h
    s = d.sum()
    return [float(math.sqrt((d.sum(tuple(j for j in range(3) if j != i)) * (x - c[i]) ** 2).sum() / s)) for i in range(3)]


def boost_field(n0, h, Nb, g, shift):
    """the rest knot n0 (N^3, centred) placed in an Nb^3 box, contracted along x by gamma, centre moved by `shift` along x (trilinear,
    renormalised; vacuum outside)"""
    from scipy.ndimage import map_coordinates
    N = n0.shape[1]
    xb = (np.arange(Nb) - (Nb - 1) / 2) * h
    X, Y, Z = np.meshgrid(xb, xb, xb, indexing="ij")
    Xs = g * (X - shift)
    coords = np.stack([Xs / h + (N - 1) / 2, Y / h + (N - 1) / 2, Z / h + (N - 1) / 2])
    out = np.stack([map_coordinates(n0[c], coords, order=1, mode="constant", cval=(1.0 if c == 2 else 0.0)) for c in range(3)])
    out /= np.linalg.norm(out, axis=0)
    for ax in (1, 2, 3):
        for end in (0, -1):
            idx = [slice(None)] * 4; idx[ax] = end
            out[tuple(idx)] = np.array([0.0, 0.0, 1.0])[:, None, None]
    return out


# ------------------------------------------------------------------------------------------------------------- evidence

def recipe(N, zeta, A, seeds, mirror, device, prec):
    r = dict(path="P4", medium="director, covariant fix (ALT-PREREG 4.3.1)", N=N, h=BOX / (N - 1), zeta=zeta, A=A, seeds=list(seeds), mirror=mirror,
             T_prep=T_PREP, damp_prep=GAMMA_PREP, T_ev=T_EV, dt=0.2 * BOX / (N - 1), device=device, precision=prec, label="evidence",
             code_sha256=code_sha(), commit=os.environ.get("AMTFLOW_COMMIT"), prereg_sha256=PREREG)
    r["sha256"] = hashlib.sha256(json.dumps(r, sort_keys=True).encode()).hexdigest()
    return r


@held("P4")
def evidence_batch(N, zeta, A, seeds, mirror, device, data, sl=None):
    """one batch of seeds. Per lane: admissible (start load < 0.9) or never stepped; stepped until T_PREP + T_EV, or stopped at the first
    undefined or unresolved continuation (wall crossed, time coefficient <= 0, momentum solve not converged, non-finite), keeping its
    last valid state, labelled unresolved with the offending quantity. A stopped lane never censors the others. Textures every frame."""
    import torch
    import amtstream as ams
    import gpuslot
    dt_ = device_dtype(device)
    h = BOX / (N - 1)
    per = int(round(1.0 / (0.2 * h)))
    dt = 1.0 / per                       # frames every 1 time unit land on steps, and so does the end of prep
    rc = recipe(N, zeta, A, seeds, mirror, device, str(dt_))
    rc["dt"] = dt
    D = Director(N, h, zeta, device, dt_)
    B = len(seeds)
    ck = Path(data or "/tmp") / "ckpt" / f"p4-{rc['sha256'][:16]}.pt"
    stages = [("prep", T_PREP, GAMMA_PREP), ("evidence", T_PREP + T_EV, 0.0)]
    if ck.exists():
        S = torch.load(ck, map_location="cpu", weights_only=False)
        n, pi, u = (S[k].to(D.dev) for k in ("n", "pi", "u"))
        nstep, log, alive, t0w = S["nstep"], S["log"], S["alive"], S["wall"]
    else:
        n0 = np.stack([start(N, A, s, mirror) for s in seeds])
        n = torch.tensor(n0, dtype=dt_, device=D.dev)
        pi = torch.zeros_like(n); u = torch.zeros_like(n)
        E, dens, ld = D.energy(n, pi, u)
        load0 = ld.cpu().numpy()
        tex0 = textures(n, dens, h)
        Q0 = hopf(n, h).cpu().numpy()
        log = [dict(seed=s, load0=float(load0[b]), admissible=bool(load0[b] < 0.9), Q_start=float(Q0[b]), tex_start=tex0[b],
                    charged_at_start=[x["Q"] for x in tex0[b] if abs(x["Q"]) >= 0.5], frames=[], events=[], unresolved=None)
               for b, s in enumerate(seeds)]
        alive = load0 < 0.9
        nstep, t0w = 0, 0.0
    t0 = time.time() - t0w
    total = int(round((T_PREP + T_EV) / dt))
    while nstep < total:
        if sl is not None and nstep % per == 0:
            try:
                gpuslot.check(sl, turn=True)
            except gpuslot.Yield:
                ck.parent.mkdir(parents=True, exist_ok=True)
                torch.save(dict(n=n.cpu(), pi=pi.cpu(), u=u.cpu(), nstep=nstep, log=log, alive=alive, wall=time.time() - t0), ck)
                return None
        t = nstep * dt
        stage, damp = ("prep", GAMMA_PREP) if t < T_PREP - 1e-12 else ("evidence", 0.0)
        n2, pi2, u2 = D.step(n, pi, u, dt, damp=damp)
        nstep += 1
        fin = torch.isfinite(n2).flatten(1).all(1) & torch.isfinite(pi2).flatten(1).all(1)
        unc = D.unconv_any
        bad = (~fin | unc).cpu().numpy() & alive
        for b in np.nonzero(bad)[0]:
            log[b]["unresolved"] = dict(t=nstep * dt, step=nstep, what="non-finite state" if not bool(fin[b]) else "momentum solve did not converge",
                                         N=N, h=h, dt=dt)
        alive = alive & ~bad
        am = torch.tensor(alive, device=D.dev)[:, None, None, None, None]
        n, pi, u = torch.where(am, n2, n), torch.where(am, pi2, pi), torch.where(am, u2, u)
        if nstep % per == 0 and alive.any():
            t = nstep * dt
            E, dens, ld = D.energy(n, pi, u)
            Q = hopf(n, h).cpu().numpy()
            hm = D.hyperbolic_margin(n, u).cpu().numpy()
            E_, ld_ = E.cpu().numpy(), ld.cpu().numpy()
            stop = alive & (~np.isfinite(E_) | (ld_ >= 1) | (hm <= 0))
            for b in np.nonzero(stop)[0]:
                what = "crossed the cavitation wall (no law past it)" if ld_[b] >= 1 else "time coefficient <= 0 (tangent Hessian)" if hm[b] <= 0 else "non-finite energy"
                log[b]["unresolved"] = dict(t=t, step=nstep, what=what, load_max=float(ld_[b]), hyp_min=float(hm[b]), N=N, h=h, dt=dt)
            alive = alive & ~stop
            idx = np.nonzero(alive)[0]
            tex = textures(n[idx], dens[idx], h) if len(idx) else []
            stage_now = "prep" if t <= T_PREP + 1e-9 else "evidence"
            for j, b in enumerate(idx):
                log[b]["frames"].append(dict(t=round(t, 9), stage=stage_now, E=float(E_[b]), Q=float(Q[b]), load_max=float(ld_[b]),
                                             hyp=float(hm[b]), tex=tex[j]))
        if not alive.any():
            break
    out = []
    for b, s in enumerate(seeds):
        L_ = log[b]
        L_.update(id=f"P4-N{N}-z{zeta}-A{A}-s{s}{'-mirror' if mirror else ''}", recipe=rc["sha256"], N=N, zeta=zeta, A=A, mirror=mirror,
                  completed=L_["admissible"] and L_["unresolved"] is None, wall_s=time.time() - t0, device=device, frame_dt=1.0,
                  T_prep=T_PREP, T_ev=T_EV)
        out.append(L_)
    ck.unlink(missing_ok=True)
    if data:
        w = ams.Writer(Path(data) / "streams", label=f"P4-N{N}-z{zeta}-A{A}{'-mirror' if mirror else ''}", run_id="alt-p4-" + rc["sha256"][:16], series="alt-P4",
                       synthetic=False, solver="proto/amtflow/alt/director.py", device=f"{device} {dt_}", seed=list(seeds), t_units="lattice length / c",
                       units=dict(length="package units (quartic coefficient 1)"), params=rc, extra=dict(label_kind="evidence (prep stage labelled prep)"))
        for b in range(B):
            for fr in log[b]["frames"]:
                w.scalars(dict(b=b, E=fr["E"], Q=fr["Q"], load_max=fr["load_max"], hyp=fr["hyp"]), t=fr["t"], step=0)
        if N <= 64:
            w.field("n_z_end", n[:, 2].float().cpu().numpy(), t=nstep * dt, step=nstep, grid=ams.grid([N] * 3, spacing=h, axes=("x", "y", "z"), units="len"),
                    units="1", enc="q16", comp_shape=[B], compress=True)
        w.event("summary", dict(rows=[{k: v for k, v in o.items() if k != "frames"} for o in out]), t=nstep * dt, step=nstep)
        w.close()
    return out


@held("P4")
def run(N, device, data, zetas=ZETAS, amps=AMPS):
    import gpuslot
    REC.mkdir(exist_ok=True)
    path = REC / f"p4-N{N}-{device}.jsonl"
    done = {json.loads(l)["id"] for l in path.open()} if path.exists() else set()
    for zeta in zetas:
        for A in amps:
            for mirror, seeds in ((False, list(range(8))), (True, [0, 1])):
                ids = [f"P4-N{N}-z{zeta}-A{A}-s{s}{'-mirror' if mirror else ''}" for s in seeds]
                if all(i in done for i in ids):
                    continue
                if device == "cpu":
                    outs = evidence_batch(N, zeta, A, seeds, mirror, device, data)
                else:
                    while True:
                        with gpuslot.Slot(turn_s=300) as sl:
                            print(f"slot after {sl.waited:.0f}s", flush=True)
                            outs = evidence_batch(N, zeta, A, seeds, mirror, device, data, sl)
                        if outs is not None:
                            break
                        print("turn over: checkpointed; the GPU is free for 60 s", flush=True)
                        time.sleep(60)
                with path.open("a") as fo:
                    for o in outs:
                        fo.write(json.dumps(o, default=float) + "\n")
                print(N, zeta, A, mirror, f"{outs[0]['wall_s']:.0f}s", "Q_end", [round(o["frames"][-1]["Q"], 2) if o["frames"] else None for o in outs],
                      "dead", [o["dead"] for o in outs], flush=True)


@held("P4")
def table():
    import p4classify as pc
    rows = []
    for p in sorted(REC.glob("p4-N*.jsonl")):
        rows += [json.loads(l) for l in p.open() if l.strip()]
    out = pc.summarise(rows)
    (REC / "p4.json").write_text(json.dumps(out, indent=1, default=float) + "\n")
    print({k: v for k, v in out.items() if k != "runs"})


class _Null:
    def __enter__(self):
        return self

    def __exit__(self, *a):
        pass


def slot(dev):
    import gpuslot
    return _Null() if dev == "cpu" else gpuslot.Slot(turn_s=600)


if __name__ == "__main__":
    sys.path.insert(0, str(HERE))
    import memguard
    memguard.start()
    a = sys.argv[1:]
    opt = lambda k, d: a[a.index(k) + 1] if k in a else d
    dev = opt("--device", "cuda")
    if a[0] == "check":
        check(dev)
    elif a[0] == "fixchecks":
        with slot(dev) as sl:
            _SLOT[0] = None if dev == "cpu" else sl
            fixchecks(dev)
    elif a[0] == "run":
        z = [float(x) for x in opt("--zetas", "0.02,0.05").split(",")]
        A = [float(x) for x in opt("--amps", "1,2,4").split(",")]
        run(int(opt("--N", "64")), dev, opt("--data", None), z, A)
    elif a[0] == "table":
        table()
