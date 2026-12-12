#!/usr/bin/env python3
"""amtflow: the float64 executable spec for amtflow.ilk (the laws call it). NumPy only, small N, written for clarity.

Incompressible Navier-Stokes on the periodic cube of side 2 pi (the solver rescales any box to it):

    du/dt = P[-(u.grad)u] + nu lap u,      div u = 0,      mean u = 0

Galerkin truncation to |k_i| <= K = (N-1)//3 in each direction (the 2/3 rule): with 3K < N every product of two kept
fields has exact kept modes, so the advective form here and the rotational form u x w of the fast tiers are the same
truncated ODE to round-off. The two codes therefore check each other instead of repeating one formula.

Fields are real, [B, 3, N, N, N], component first, x the slowest axis, x_i = i 2pi/N. Fourier coefficients carry the
forward 1/N^3. No AMT term appears here; those are added by the package's later columns.
"""
from __future__ import annotations

import numpy as np

TAU = 2 * np.pi
NDIAG = 8          # energy, enstrophy, helicity, max|w|, max|u|, max|S|, rms div, dissipation/nu


def cutoff(N: int) -> int:
    return (N - 1) // 3


def waves(N):
    k = np.fft.fftfreq(N, 1.0 / N)
    kx, ky, kz = np.meshgrid(k, k, k, indexing="ij")
    K = cutoff(N)
    keep = (abs(kx) <= K) & (abs(ky) <= K) & (abs(kz) <= K)
    k2 = kx * kx + ky * ky + kz * kz
    return np.stack([kx, ky, kz]), k2, keep


def fwd(f):
    return np.fft.fftn(f, axes=(-3, -2, -1), norm="forward")


def inv(fh):
    return np.fft.ifftn(fh, axes=(-3, -2, -1), norm="forward").real


def project(fh, k, k2, keep):
    """truncate, remove the gradient part and the mean"""
    k2i = np.where(k2 > 0, 1 / np.where(k2 > 0, k2, 1), 0)
    d = (k * fh).sum(-4) * k2i
    return (fh - k * d[..., None, :, :, :]) * keep * (k2 > 0)


def grad(uh, k):
    """G[..., i, j, :] = d_j u_i"""
    return inv(1j * k[None, None, :] * uh[:, :, None])


def k_clean(u, B, N):
    """truncated, solenoidal, zero-mean part of u"""
    k, k2, keep = waves(N)
    return inv(project(fwd(u.reshape(B, 3, N, N, N)), k, k2, keep))


def _nonlin(uh, k, k2, keep):
    u, G = inv(uh), grad(uh, k)
    return project(-fwd(np.einsum("bjxyz,bijxyz->bixyz", u, G)), k, k2, keep)


def k_rhs(u, nu, B, N):
    k, k2, keep = waves(N)
    uh = project(fwd(u.reshape(B, 3, N, N, N)), k, k2, keep)
    return inv(_nonlin(uh, k, k2, keep) - np.reshape(nu, (B, 1, 1, 1, 1)) * k2 * uh)


def k_step(u, nu, dt, B, N, steps):
    """classical RK4 on exp(nu k^2 t) uh (integrating factor: the viscous term is exact)"""
    k, k2, keep = waves(N)
    uh = project(fwd(u.reshape(B, 3, N, N, N)), k, k2, keep)
    nu, dt = np.reshape(nu, (B, 1, 1, 1, 1)), np.reshape(dt, (B, 1, 1, 1, 1))
    E = np.exp(-nu * k2 * dt / 2)
    f = lambda q: _nonlin(q, k, k2, keep)
    for _ in range(int(steps)):
        a = f(uh)
        b = f(E * (uh + dt / 2 * a))
        c = f(E * uh + dt / 2 * b)
        d = f(E * E * uh + dt * E * c)
        uh = E * E * uh + dt / 6 * (E * E * a + 2 * E * (b + c) + d)
    return inv(uh)


def k_blobs(X, A, a, B, S, N):
    """velocity (zero mean, truncated) of S Gaussian vortex blobs w = A exp(-r^2/a^2) / (pi^1.5 a^3) and all their
    periodic images. A closed curve sampled with A = Gamma X'(s) ds is a vortex tube of circulation Gamma whose
    cross-section is exp(-r^2/a^2)/(pi a^2); constant a makes it solenoidal, otherwise the projection does."""
    k, k2, keep = waves(N)
    X, A, a = X.reshape(B, S, 3), A.reshape(B, S, 3), a.reshape(B, S)
    u = np.zeros((B, 3, N, N, N))
    idx = np.argwhere(keep & (k2 > 0))
    kk = k[:, idx[:, 0], idx[:, 1], idx[:, 2]]            # [3, M]
    q2 = k2[idx[:, 0], idx[:, 1], idx[:, 2]]
    for b in range(B):
        ph = np.exp(-1j * (X[b] @ kk) - a[b][:, None] ** 2 * q2 / 4)        # [S, M]
        wh = (A[b].T @ ph) / TAU ** 3                                       # [3, M]
        uh = np.zeros((3, N, N, N), complex)
        uh[:, idx[:, 0], idx[:, 1], idx[:, 2]] = 1j * np.cross(kk.T, wh.T).T / q2
        u[b] = inv(uh)
    return u


def k_diag(u, B, N):
    """per run: <u^2>/2, <w^2>/2, <u.w>, max|w|, max|u|, max sqrt(S:S), rms div, 2<S:S>. Volume means; maxima over
    grid points. S = sym grad u."""
    k, _, _ = waves(N)
    u = u.reshape(B, 3, N, N, N)
    G = grad(fwd(u), k)
    w = np.stack([G[:, 2, 1] - G[:, 1, 2], G[:, 0, 2] - G[:, 2, 0], G[:, 1, 0] - G[:, 0, 1]], 1)
    SS = ((G + G.swapaxes(1, 2)) ** 2).sum((1, 2)) / 4
    div = G[:, 0, 0] + G[:, 1, 1] + G[:, 2, 2]
    m = lambda q: q.mean((-3, -2, -1))
    x = lambda q: np.sqrt(q.max((-3, -2, -1)))
    w2, u2 = (w * w).sum(1), (u * u).sum(1)
    return np.stack([m(u2) / 2, m(w2) / 2, m((u * w).sum(1)), x(w2), x(u2), x(SS), np.sqrt(m(div ** 2)), 2 * m(SS)], 1)


def k_hist(u, B, N, M, lo, per):
    """h[b, 0] counts |w|, h[b, 1] counts sqrt(S:S), in M log2 bins: bin = clamp(floor(per log2(v) - lo), 0, M-1)"""
    k, _, _ = waves(N)
    G = grad(fwd(u.reshape(B, 3, N, N, N)), k)
    w2 = (G[:, 2, 1] - G[:, 1, 2]) ** 2 + (G[:, 0, 2] - G[:, 2, 0]) ** 2 + (G[:, 1, 0] - G[:, 0, 1]) ** 2
    SS = ((G + G.swapaxes(1, 2)) ** 2).sum((1, 2)) / 4
    out = np.zeros((B, 2, M))
    for j, q in enumerate((w2, SS)):
        with np.errstate(divide="ignore"):  # log2(0) = -inf goes to the first bin
            i = np.clip(np.floor(per * 0.5 * np.log2(q) - lo), 0, M - 1).astype(int)
        for b in range(B):
            out[b, j] = np.bincount(i[b].ravel(), minlength=M)
    return out


def lagrange4(f):
    """weights of the 4-point cubic Lagrange interpolant at offsets -1, 0, 1, 2 for fraction f in [0, 1)"""
    return np.stack([-f * (f - 1) * (f - 2) / 6, (f + 1) * (f - 1) * (f - 2) / 2, -(f + 1) * f * (f - 2) / 2,
                     (f + 1) * f * (f - 1) / 6], -1)


def k_sample(u, X, B, N, P):
    """u at P points per run, tricubic Lagrange (64 nodes), periodic; X in radians"""
    u, g = u.reshape(B, 3, N, N, N), X.reshape(B, P, 3) * N / TAU
    i = np.floor(g).astype(int)
    W = lagrange4(g - i)                                                      # [B, P, 3, 4]
    J = (i[..., None] + np.arange(-1, 3)) % N
    out = np.zeros((B, P, 3))
    for b in range(B):
        v = u[b][:, J[b, :, 0][:, :, None, None], J[b, :, 1][:, None, :, None], J[b, :, 2][:, None, None, :]]
        out[b] = np.einsum("cpijk,pi,pj,pk->pc", v, W[b, :, 0], W[b, :, 1], W[b, :, 2])
    return out
