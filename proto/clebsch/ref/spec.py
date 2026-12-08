#!/usr/bin/env python3
"""clebsch: the float64 executable spec for clebsch.ilk (the laws call it).

A static Clebsch fluid on a cubic lattice, scored by the asymmetric metric-tensor (AMT) invariant.

Physics (Bair-Mosheh, "The Asymmetric Metric-Tensor ...", preprint sections 1-4, as of repos/asymmetric-tensor
at fb39479). The tensor U = S + A has S = diag(-a_s^2, a_s^-2, a_s^-2, a_s^-2) and the spatial antisymmetric
block A_ij = -alpha t_p Omega_ij with Omega = d lambda ^ d beta. The paper's Lagrangian is L = 1/4 P_c (U:U - 4).
For a static field with no slip (v_perp = 0), no compression (dh = 0) and no cosmic load (v0 = 0):

    1/4 (U:U - 4) = f(eps) + 1/2 sum_{i<j} A_ij^2,     f(eps) = 1/4 [(1-eps)^2 + 3 (1-eps)^-2 - 4]

where eps = 1 - a_s^2 is the shear load. f(eps) = eps + 5/2 eps^2 + ... and diverges at eps -> 1 (cavitation).

Changes to the paper, ours, each counted by the scorer (see the package README for the reasons):
  T1  The Clebsch pair (lambda, beta) are coordinates on a sphere: n = (sqrt(1-l^2) cos b, sqrt(1-l^2) sin b, l)
      with l = lambda / Lambda. Then (d lambda ^ d beta) is n.(dn x dn) exactly, and the shear load uses the round
      metric |dn|^2 in place of the paper's |lambda d beta|^2, which is gauge dependent and log-divergent on the
      line where beta winds. (The paper's own r_Omega = lambda/|d lambda| is this same object, unregularized.)
  T2  For a static field, the energy is +L (the paper fixes no sign convention for the static energy).
With eps = zeta |dn|^2 and the length unit chosen so the quartic coefficient is 1, the energy density is

    e = f(zeta s) / zeta + q,       s = sum_i |D_i n|^2,    q = sum_{i<j} |D_i n x D_j n|^2

and the paper's hyperelastic term C1 (I2 - 4)^2 (eq. hyperelastic_tensor) adds gamma e^2. zeta -> 0 is the
Faddeev-Skyrme model (Sutcliffe's normalisation: E/(32 sqrt2 pi^2) >= Q^(3/4) roughly), a literature check.

Lattice. q is F_ij^2 written as |D_i n x D_j n|^2: equal in the continuum (dn is tangent, so the cross product is
parallel to n), but on the lattice n.(D_i n x D_j n) vanishes when a link flips to the antipode (D_i n parallel to n),
and knots unzip through such flips at a cost of the gradient term alone (seen 2026-12-08: Q=1 unwound at h=0.125).

Energy forms (prm[3], "form"; added 2026-12-08). Which scalar of U is the static energy:
  0  L    (form < 0.5)         e0 = f(zeta s)/zeta + q       the Lagrangian above (T1, T2)
  1  T00  (0.5 <= form < 1.5)  e0 = min(s, 1/zeta)           preprint section 4.1: T00 = P_c (1 - a_s^2) = P_c eps (T1)
  2  T00q (form >= 1.5)        e0 = min(s, 1/zeta) + q       ours (T3): T00 plus the vorticity energy q of form 0
In forms 1 and 2 a cavitated cell (a_s = 0, eps clipped at 1) costs a finite P_c per unit volume, 1/zeta in these
units: a bag constant. T00 holds no A_ij term; the vorticity enters it only through the load, which T1 writes as s.
So form 1 is quadratic in D n alone, and by Derrick scaling (E(x -> x/L) = L E) it has no static knot of finite size
in three dimensions. Form 2 is kept beside it for that reason. Both then take the same gamma e0^2 term as form 0.
The linear-E(A) invalidation test (.tasks/task-continuum-linear-ea-test.md, preregistered) adds three more U
invariants, each infinite past cavitation where it holds the load:
  3  SS   (2.5 <= form < 3.5)  e0 = f(zeta s)/zeta           1/4 (S:S - 4): the symmetric half of L
  4  AA   (3.5 <= form < 4.5)  e0 = q                        1/4 A:A: the antisymmetric half of L
  5  det  (form >= 4.5)        e0 = ((1-eps)^-2 - 1)/(2 zeta) + q,  eps = zeta s
                               (-det U - 1)/2, since det U = -(a_s^-4 + sum_{i<j} A_ij^2); = s + q + O(zeta)

Lattice. N points per axis, spacing h, x = (i - (N-1)/2) h. D_i n(x) = (n(x + e_i) - n(x)) / h on the cells
[0, N-2]^3; boundary points are held at the vacuum n = (0, 0, 1). The energy is E = h^3 sum_cells e_tot, and
grad is its exact gradient, so the flow descends the discrete energy itself.
"""
from __future__ import annotations

import math

import numpy as np

NORM = 32 * math.sqrt(2) * math.pi ** 2     # Sutcliffe's energy unit for the Faddeev-Skyrme model


def f_load(eps):
    """1/4 [(1-eps)^2 + 3 (1-eps)^-2 - 4] = 1/4 eps (2 - eps) (3 (1-eps)^-2 - 1): the symmetric part of U:U as a
    function of the load, in the factored form (no cancellation at small eps); inf at eps >= 1."""
    eps = np.asarray(eps, dtype=np.float64)
    with np.errstate(divide="ignore", invalid="ignore"):
        a = 1.0 - eps
        out = 0.25 * eps * (2.0 - eps) * (3.0 / (a * a) - 1.0)
    return np.where(eps < 1.0, out, np.inf)


def g_load(s, zeta):
    """f(zeta s) / zeta = 1/4 s (2 - eps) (3 (1-eps)^-2 - 1) with eps = zeta s, and its derivative by s,
    f'(eps) = 1/2 (3 (1-eps)^-3 - (1-eps)). zeta = 0 gives (s, 1): no special case. inf past cavitation."""
    eps = zeta * np.asarray(s, np.float64)
    with np.errstate(divide="ignore", invalid="ignore", over="ignore"):
        a = 1.0 - eps
        g = 0.25 * s * (2.0 - eps) * (3.0 / (a * a) - 1.0)
        dg = 0.5 * (3.0 / (a * a * a) - a)
    ok = eps < 1.0
    return np.where(ok, g, np.inf), np.where(ok, dg, np.inf)


def df_load(eps):
    """f'(eps) = 1/4 [-2 (1-eps) + 6 (1-eps)^-3]."""
    a = 1.0 - np.asarray(eps, dtype=np.float64)
    with np.errstate(divide="ignore", invalid="ignore"):
        return np.where(a > 0, 0.25 * (-2.0 * a + 6.0 / (a * a * a)), np.inf)


def _diffs(n, h):
    """forward differences on the cells [0, N-2]^3: (n0, a, b, c), each (3, N-1, N-1, N-1)."""
    n0 = n[:, :-1, :-1, :-1]
    a = (n[:, 1:, :-1, :-1] - n0) / h
    b = (n[:, :-1, 1:, :-1] - n0) / h
    c = (n[:, :-1, :-1, 1:] - n0) / h
    return n0, a, b, c


def _dot(u, v):
    return (u * v).sum(0)


def _cross(u, v):
    return np.stack([u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]])


def _cr2(u, v):
    """|u x v|^2 = |u|^2 |v|^2 - (u.v)^2"""
    return _dot(u, u) * _dot(v, v) - _dot(u, v) ** 2


def load_energy(s, q, zeta, form):
    """(e0, de0/ds, de0/dq) of the energy form (see the module docstring); de0/dq is 0 or 1."""
    if form < 0.5:
        g, dg = g_load(s, zeta)
        return g + q, dg, 1.0
    if form >= 2.5:                  # 3 SS, 4 AA, 5 det (the linear-E(A) test's invariant candidates)
        if form < 3.5:
            g, dg = g_load(s, zeta)
            return g, dg, 0.0
        if form < 4.5:
            z = np.zeros_like(np.asarray(s, np.float64))
            return z + q, z, 1.0
        eps = zeta * np.asarray(s, np.float64)
        with np.errstate(divide="ignore", invalid="ignore", over="ignore"):
            a = 1.0 - eps
            g = 0.5 * s * (2.0 - eps) / (a * a)          # ((1 - eps)^-2 - 1) / (2 zeta), no cancellation
            dg = 1.0 / (a * a * a)
        ok = eps < 1.0
        return np.where(ok, g, np.inf) + q, np.where(ok, dg, np.inf), 1.0
    k = 0.0 if form < 1.5 else 1.0
    below = zeta * s < 1.0
    with np.errstate(divide="ignore"):
        g = np.where(below, s, np.float64(1.0) / zeta)
    return g + k * q, np.where(below, 1.0, 0.0), k


def _pq(a, b, c, dg, w, k=1.0):
    """the partials of e_tot by D_x n, D_y n, D_z n: w (2 g' D_i n + 2 sum_j (D_i n |D_j n|^2 - (D_i n.D_j n) D_j n))."""
    aa, bb, cc, ab, bc, ca = _dot(a, a), _dot(b, b), _dot(c, c), _dot(a, b), _dot(b, c), _dot(c, a)
    px = 2 * w * (dg * a + k * (a * (bb + cc) - ab * b - ca * c))
    py = 2 * w * (dg * b + k * (b * (aa + cc) - ab * a - bc * c))
    pz = 2 * w * (dg * c + k * (c * (aa + bb) - ca * a - bc * b))
    return px, py, pz


def density(n, h, zeta, gamma, form=0.0):
    """the per-cell energy density e_tot on [0, N-2]^3, and its pieces s (gradient load) and q (vorticity^2)."""
    n0, a, b, c = _diffs(n, h)
    s = _dot(a, a) + _dot(b, b) + _dot(c, c)
    q = _cr2(a, b) + _cr2(b, c) + _cr2(c, a)
    e = load_energy(s, q, zeta, form)[0]
    return e + gamma * e * e, s, q


def energy(n, h, zeta, gamma, form=0.0):
    return float(density(n, h, zeta, gamma, form)[0].sum() * h ** 3)


def grad(n, h, zeta, gamma, form=0.0):
    """dE/dn at every point (3, N, N, N), exact for the discrete energy, divided by h^3 (a density), zero on the
    boundary, and projected onto the sphere's tangent plane."""
    n0, a, b, c = _diffs(n, h)
    s = _dot(a, a) + _dot(b, b) + _dot(c, c)
    q = _cr2(a, b) + _cr2(b, c) + _cr2(c, a)
    e0, dg, k = load_energy(s, q, zeta, form)
    w = 1.0 + 2.0 * gamma * e0
    px, py, pz = _pq(a, b, c, dg, w, k)
    G = np.zeros_like(n)
    G[:, :-1, :-1, :-1] -= (px + py + pz) / h
    G[:, 1:, :-1, :-1] += px / h
    G[:, :-1, 1:, :-1] += py / h
    G[:, :-1, :-1, 1:] += pz / h
    G[:, 0, :, :] = G[:, -1, :, :] = 0
    G[:, :, 0, :] = G[:, :, -1, :] = 0
    G[:, :, :, 0] = G[:, :, :, -1] = 0
    return G - _dot(G, n) * n


# ------------------------------------------------------------------------------------------------- initial data

def grid(N, h):
    x = (np.arange(N) - (N - 1) / 2) * h
    return np.meshgrid(x, x, x, indexing="ij")


def _rot(seed_rng):
    q = seed_rng.normal(size=4)
    q /= np.linalg.norm(q)
    w, x, y, z = q
    return np.array([[1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)],
                     [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)],
                     [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)]])


def hopf_w(X, Y, Z, a, b, R):
    """W = Z1^a / Z0^b for the S^3 point (Z0, Z1) of each x: f(r) = pi exp(-(r/R)^2) runs from pi at 0 to 0 at infinity.
    The preimage curves are (a, b) torus knots or links; the Hopf charge is a*b (Sutcliffe 2007)."""
    r = np.sqrt(X * X + Y * Y + Z * Z) + 1e-300
    f = math.pi * np.exp(-(r / R) ** 2)
    sf = np.sin(f) / r
    z0 = np.cos(f) + 1j * Z * sf
    z1 = (X + 1j * Y) * sf
    return z1 ** a / z0 ** b


def n_from_w(W):
    """the unit vector of the stereographic coordinate W: (2W, 1 - |W|^2)/(1 + |W|^2); |W| -> infinity is the south
    pole (0, 0, -1), also where W is not finite (a pole of the map on a lattice point)."""
    with np.errstate(over="ignore", invalid="ignore", divide="ignore"):
        m = (W * W.conjugate()).real
        n = np.stack([2 * W.real, 2 * W.imag, 1 - m]) / (1 + m)
    bad = ~np.isfinite(n).all(0) | (m > 1e30)
    n[:, bad] = np.array([0.0, 0.0, -1.0])[:, None]
    return n


def init(N, h, Q, seed, R=1.0):
    """the initial field for charge Q and seed: a rule of Q and seed alone, the same for every Q (no per-case
    placements). seed 0..: even seeds are torus maps Z1^a/Z0^b over the factor pairs a*b = Q, rotated at random;
    odd seeds are Q unit hopfions summed in W at random points within R Q^(1/3) and random orientations."""
    rng = np.random.default_rng(1000 * Q + seed)
    X, Y, Z = grid(N, h)
    pts = np.stack([X, Y, Z])
    if seed % 2 == 0:
        pairs = [(a, Q // a) for a in range(1, Q + 1) if Q % a == 0]
        a, b = pairs[(seed // 2) % len(pairs)]
        M = _rot(rng)
        Xr, Yr, Zr = np.einsum("ij,jxyz->ixyz", M, pts)
        W = hopf_w(Xr, Yr, Zr, a, b, R * Q ** (1 / 3))
    else:
        W = np.zeros_like(X, dtype=np.complex128)
        rad = R * Q ** (1 / 3) if Q > 1 else 0.0
        for _ in range(Q):
            c = rng.uniform(-1, 1, size=3)
            c *= rad * rng.uniform() ** (1 / 3) / max(np.linalg.norm(c), 1e-12)
            M = _rot(rng)
            Xr, Yr, Zr = np.einsum("ij,jxyz->ixyz", M, pts - c[:, None, None, None])
            W = W + hopf_w(Xr, Yr, Zr, 1, 1, R)
    n = n_from_w(W)
    _pin(n)
    return n


def _pin(n):
    for ax in (1, 2, 3):
        idx = [slice(None)] * 4
        for end in (0, -1):
            idx[ax] = end
            n[tuple(idx)] = np.array([0.0, 0.0, 1.0])[:, None, None]


# ------------------------------------------------------------------------------------------------- the flow

def flow(n, v, h, zeta, gamma, dt, steps, E=None, form=0.0):
    """arrested Newton flow (Sutcliffe): n'' = -grad E, with the velocity zeroed whenever the energy would rise.
    A step that would raise the energy (or cross cavitation) is undone and dt halves; each accepted step grows dt
    by 1% (to at most h). Returns (n, v, E, dt)."""
    if E is None:
        E = energy(n, h, zeta, gamma, form)
    for _ in range(steps):
        v2 = v - dt * grad(n, h, zeta, gamma, form)
        m = n + dt * v2
        m /= np.sqrt(_dot(m, m))
        _pin(m)
        E2 = energy(m, h, zeta, gamma, form)
        if not E2 <= E:              # rose, or crossed cavitation (inf/nan): undo, arrest, shorten
            v = np.zeros_like(v)
            dt *= 0.5
            continue
        n, E, dt = m, E2, min(dt * 1.01, h)
        v = v2 - _dot(v2, n) * n
    return n, v, E, dt


# ------------------------------------------------------------------------------------------------- observables

def hopf_charge(n, h):
    """the Hopf charge (Whitehead): B_i = 1/2 eps_ijk F_jk, curl A = B in Coulomb gauge by FFT, Q = -1/(16 pi^2) int A.B
    (signed so a*b torus maps read +a*b). Centre differences; a diagnostic, not an exact integer."""
    d = [np.gradient(n, h, axis=k) for k in (1, 2, 3)]
    Bx, By, Bz = _dot(n, _cross(d[1], d[2])), _dot(n, _cross(d[2], d[0])), _dot(n, _cross(d[0], d[1]))
    N = n.shape[1]
    k = 2 * np.pi * np.fft.fftfreq(N, d=h)
    KX, KY, KZ = np.meshgrid(k, k, k, indexing="ij")
    K2 = KX ** 2 + KY ** 2 + KZ ** 2
    K2[0, 0, 0] = 1.0
    bx, by, bz = np.fft.fftn(Bx), np.fft.fftn(By), np.fft.fftn(Bz)
    ax = 1j * (KY * bz - KZ * by) / K2
    ay = 1j * (KZ * bx - KX * bz) / K2
    az = 1j * (KX * by - KY * bx) / K2
    Ax, Ay, Az = (np.fft.ifftn(t).real for t in (ax, ay, az))
    return float(-(Ax * Bx + Ay * By + Az * Bz).sum() * h ** 3 / (16 * math.pi ** 2))


def observe(n, h, zeta, gamma, form=0.0):
    e, s, q = density(n, h, zeta, gamma, form)
    N = n.shape[1]
    x = (np.arange(N - 1) - (N - 1) / 2 + 0.5) * h
    X, Y, Z = np.meshgrid(x, x, x, indexing="ij")
    w = e / e.sum()
    cx, cy, cz = (w * X).sum(), (w * Y).sum(), (w * Z).sum()
    r2 = (w * ((X - cx) ** 2 + (Y - cy) ** 2 + (Z - cz) ** 2)).sum()
    edge = float(e[[0, -1], :, :].sum() + e[:, [0, -1], :].sum() + e[:, :, [0, -1]].sum()) / float(e.sum())
    return {"E": float(e.sum() * h ** 3), "E_norm": float(e.sum() * h ** 3 / NORM), "Q": hopf_charge(n, h),
            "r_rms": float(math.sqrt(r2)), "load_max": float((zeta * s).max()), "edge": edge}


if __name__ == "__main__":   # smoke: gradient check, then relax Q = 1
    import sys
    import time
    rng = np.random.default_rng(0)
    N, h = 10, 0.4
    n = init(N, h, 1, 0)
    n[:, 1:-1, 1:-1, 1:-1] += 0.05 * rng.normal(size=(3, N - 2, N - 2, N - 2))
    n /= np.sqrt(_dot(n, n))
    smax = float(density(n, h, 0.0, 0.0)[1].max())
    for zeta, gamma in ((0.0, 0.0), (0.6 / smax, 0.0), (0.9 / smax, 0.5)):
        G = grad(n, h, zeta, gamma)
        t = rng.normal(size=n.shape)
        t -= _dot(t, n) * n
        t[:, [0, -1]] = 0; t[:, :, [0, -1]] = 0; t[:, :, :, [0, -1]] = 0
        eps = 1e-6
        fd = (energy(n + eps * t, h, zeta, gamma) - energy(n - eps * t, h, zeta, gamma)) / (2 * eps)
        an = float((G * t).sum() * h ** 3)
        print(f"grad check zeta={zeta} gamma={gamma}: fd {fd:.10g} analytic {an:.10g} rel {abs(fd - an) / abs(fd):.2e}")
    smid = 1.0137 * float(np.median(density(n, h, 0.0, 0.0)[1]))     # no cell sits exactly on the kink of min
    for form in (1.0, 2.0):          # half the cells cavitated, so both branches of min(s, 1/zeta) are differenced
        G = grad(n, h, 1.0 / smid, 0.5, form)
        t = rng.normal(size=n.shape)
        t -= _dot(t, n) * n
        t[:, [0, -1]] = 0; t[:, :, [0, -1]] = 0; t[:, :, :, [0, -1]] = 0
        eps = 1e-7
        fd = (energy(n + eps * t, h, 1.0 / smid, 0.5, form) - energy(n - eps * t, h, 1.0 / smid, 0.5, form)) / (2 * eps)
        an = float((G * t).sum() * h ** 3)
        print(f"grad check form={form} zeta={1.0 / smid:.4g}: fd {fd:.10g} analytic {an:.10g} rel {abs(fd - an) / abs(fd):.2e}")
    N, h = int(sys.argv[1]) if len(sys.argv) > 1 else 40, float(sys.argv[2]) if len(sys.argv) > 2 else 0.18
    for Q in (1, 2):
        n = init(N, h, Q, 0)
        v = np.zeros_like(n)
        t0 = time.time()
        E, dt = None, 0.25 * h
        for lap in range(8):
            n, v, E, dt = flow(n, v, h, 0.0, 0.0, dt, 100, E)
            o = observe(n, h, 0.0, 0.0)
            print(f"Q={Q} lap {lap} {time.time() - t0:6.1f}s", {k: round(v_, 4) for k, v_ in o.items()}, flush=True)


# ------------------------------------------------------------------------------------------------- kernel laws
# The flat, batched form the ILK columns implement (float64 here, float32 there). B configurations share one
# lattice of N points per axis, V = N^3, point index v = (i N + j) N + k. h = hq / 1024 (exact in binary).
#   n, v, na, ga, g [B, 3, V]   the field, its velocity, the last accepted field and its gradient, the gradient
#   e [B, V]                    energy density per cell (zero where a cell has no forward neighbours)
#   p [B, 9, V]                 per cell: P_x, P_y, P_z (dE/dD_i n), 3 components each
#   prm [B, 4]                  zeta, gamma, damp, form (0 L, 1 T00, 2 T00q: load_energy). damp < 0: relax (arrested Newton flow). damp >= 0: real
#                               time dynamics n'' = -grad E - damp n' (never arrested), for animation.
#   st [B, 4]                   E_acc (energy of the last accepted field), dt, flag (1 accepted, 0 undone), unused
#   E [B]                       h^3 sum e

def _hq(hq):
    return float(hq) / 1024.0


def k_cell(n, prm, B, N, hq):
    """(e, p) flat."""
    h, V = _hq(hq), N ** 3
    n = np.asarray(n, np.float64).reshape(B, 3, N, N, N)
    prm = np.asarray(prm, np.float64).reshape(B, 4)
    e = np.zeros((B, N, N, N))
    p = np.zeros((B, 9, N, N, N))
    for b in range(B):
        zeta, gamma, form = prm[b, 0], prm[b, 1], prm[b, 3]
        n0, a, bb, c = _diffs(n[b], h)
        s = _dot(a, a) + _dot(bb, bb) + _dot(c, c)
        q = _cr2(a, bb) + _cr2(bb, c) + _cr2(c, a)
        with np.errstate(over="ignore", invalid="ignore", divide="ignore"):
            ee, dg, k = load_energy(s, q, zeta, form)
            w = 1.0 + 2.0 * gamma * ee
            e[b, :-1, :-1, :-1] = ee + gamma * ee * ee
            px, py, pz = _pq(a, bb, c, dg, w, k)
            p[b, 0:3, :-1, :-1, :-1], p[b, 3:6, :-1, :-1, :-1], p[b, 6:9, :-1, :-1, :-1] = px, py, pz
    return e.reshape(B * V), p.reshape(B * 9 * V)


def k_force(p, n, B, N, hq):
    """g flat: the tangent part of dE/dn / h^3 at interior points, zero on the boundary."""
    h, V = _hq(hq), N ** 3
    p = np.asarray(p, np.float64).reshape(B, 9, N, N, N)
    n = np.asarray(n, np.float64).reshape(B, 3, N, N, N)
    G = -(p[:, 0:3] + p[:, 3:6] + p[:, 6:9]) / h
    G[:, :, 1:] += p[:, 0:3, :-1] / h
    G[:, :, :, 1:] += p[:, 3:6, :, :-1] / h
    G[:, :, :, :, 1:] += p[:, 6:9, :, :, :-1] / h
    G -= (G * n).sum(1, keepdims=True) * n
    G[:, :, [0, -1]] = 0
    G[:, :, :, [0, -1]] = 0
    G[:, :, :, :, [0, -1]] = 0
    return G.reshape(B * 3 * V)


def k_esum(e, B, N, hq):
    return np.asarray(e, np.float64).reshape(B, N ** 3).sum(1) * _hq(hq) ** 3


def k_arrest(st, E, prm, B, hq):
    """st flat: relax configs accept a step whose energy is <= E_acc (dt grows 1%, at most h) and undo any other
    (dt halves); dynamics configs always accept and keep dt."""
    st = np.asarray(st, np.float64).reshape(B, 4).copy()
    E = np.asarray(E, np.float64)
    prm = np.asarray(prm, np.float64).reshape(B, 4)
    h = _hq(hq)
    for b in range(B):
        if prm[b, 2] >= 0:
            st[b, 0], st[b, 2] = E[b], 1.0
        elif E[b] <= st[b, 0]:
            st[b, 0], st[b, 1], st[b, 2] = E[b], min(st[b, 1] * 1.01, h), 1.0
        else:
            st[b, 1], st[b, 2] = st[b, 1] * 0.5, 0.0
    return st.reshape(B * 4)


def k_move(n, v, na, ga, g, st, prm, B, N):
    """(n, v, na, ga) flat: on accept na, ga <- n, g, else n <- na and v <- 0; then
    v <- v (1 - damp dt if damp >= 0) - dt ga, n <- |na + dt v| normalised, boundary pinned to (0, 0, 1) with v = 0,
    v projected onto the new tangent plane."""
    V = N ** 3
    sh = (B, 3, N, N, N)
    n, v, na, ga, g = (np.asarray(a, np.float64).reshape(sh).copy() for a in (n, v, na, ga, g))
    st = np.asarray(st, np.float64).reshape(B, 4)
    prm = np.asarray(prm, np.float64).reshape(B, 4)
    for b in range(B):
        dt, flag, damp = st[b, 1], st[b, 2], prm[b, 2]
        if flag != 0:
            na[b], ga[b] = n[b], g[b]
        else:
            v[b] = 0.0
        if damp >= 0:
            v[b] *= 1.0 - damp * dt
        v[b] -= dt * ga[b]
        m = na[b] + dt * v[b]
        m /= np.sqrt((m * m).sum(0))
        vb = v[b]
        for ax in (1, 2, 3):
            for end in (0, -1):
                idx = [slice(None)] * 4
                idx[ax] = end
                m[tuple(idx)] = np.array([0.0, 0.0, 1.0])[:, None, None]
                vb[tuple(idx)] = 0.0
        v[b] = vb - (vb * m).sum(0) * m
        n[b] = m
    f = lambda a: a.reshape(B * 3 * V)
    return f(n), f(v), f(na), f(ga)


def k_relax(n, v, na, ga, st, prm, B, N, hq, steps):
    """(n, v, na, ga, st, E) flat after `steps` steps of cell, esum, force, arrest, move."""
    E = np.zeros(B)
    for _ in range(int(steps)):
        e, p = k_cell(n, prm, B, N, hq)
        E = k_esum(e, B, N, hq)
        g = k_force(p, n, B, N, hq)
        st = k_arrest(st, E, prm, B, hq)
        n, v, na, ga = k_move(n, v, na, ga, g, st, prm, B, N)
    return n, v, na, ga, st, E


_memo = {}


def relax_out(i, *args):
    """output i of k_relax, memoised on the arguments (the checker evaluates one law line per output)."""
    key = tuple(a.tobytes() if isinstance(a, np.ndarray) else a for a in args)
    if key not in _memo:
        _memo.clear()
        _memo[key] = k_relax(*args)
    return _memo[key][i]


def k_cell_out(i, *args):
    key = ("cell",) + tuple(a.tobytes() if isinstance(a, np.ndarray) else a for a in args)
    if key not in _memo:
        _memo.clear()
        _memo[key] = k_cell(*args)
    return _memo[key][i]


def k_move_out(i, *args):
    key = ("move",) + tuple(a.tobytes() if isinstance(a, np.ndarray) else a for a in args)
    if key not in _memo:
        _memo.clear()
        _memo[key] = k_move(*args)
    return _memo[key][i]
