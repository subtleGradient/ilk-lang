#!/usr/bin/env python3
"""Fields to numbers, on the GPU, for one run (batch of one): the series and snapshots of REPORT-SHAPE section 3.

Strain-rate convention, fixed here and nowhere else: |S| = sqrt(2 S:S) (PREREG section 5). solver.diag returns sqrt(S:S);
test_measure() holds |S| = sqrt2 * that, and |S| = |du/dy| for a plain shear."""
from __future__ import annotations

from strict import STRICT, compliance_divisor
import math

import numpy as np
import torch

import solver as S

ALPHA = 1 / 137.035999084
NFINE, NBIN = 4096, 128                      # fine log bins for percentiles; every 32 make one stored bin
SHELLS, LMAX, R_SH = 24, 12, 2.5
QR_N, QR_MAX = 64, 8.0


def grads(g, uh):
    """G[i][j] = du_i/dx_j on the grid (one run)"""
    k = (g.kx, g.ky, g.kz)
    G = [[None] * 3 for _ in range(3)]
    for i in range(3):
        for j in range(3):
            if (i, j) != (2, 2):
                G[i][j] = g.phys(1j * k[j][None] * uh[:, i])[0]
    G[2][2] = -G[0][0] - G[1][1]
    return G


def compliance(u2, w2, wc):
    """alpha_s^2 in the two readings of GOVERNING section 2 (A-001): (M2a, M2b)."""
    chi = w2 / (w2 + wc * wc)
    alpha = compliance_divisor(u2, ALPHA)
    a, b = 1 - u2 / alpha, 1 - (1 - chi) * u2 - chi * u2 / alpha
    if not STRICT:                      # legacy replay only: negative alpha_s^2 flushed to 0
        a, b = a.clamp_min(0), b.clamp_min(0)
    return a, b                         # strict: alpha_s^2 < 0 stays negative (beyond his bound, his law undefined there)


def sph_harm(lmax, nth, nph):
    """real orthonormal spherical harmonics on a Gauss x uniform grid: Y [n_lm, nth*nph], weights, unit vectors, l of each"""
    x, w = np.polynomial.legendre.leggauss(nth)
    ph = np.arange(nph) * 2 * np.pi / nph
    st = np.sqrt(1 - x * x)
    P = {(0, 0): np.full(nth, math.sqrt(1 / (4 * np.pi)))}
    for m in range(1, lmax + 1):
        P[m, m] = -math.sqrt((2 * m + 1) / (2 * m)) * st * P[m - 1, m - 1]
    for m in range(lmax):
        P[m + 1, m] = math.sqrt(2 * m + 3) * x * P[m, m]
    for m in range(lmax + 1):
        for l in range(m + 2, lmax + 1):
            a = math.sqrt((4 * l * l - 1) / (l * l - m * m))
            b = math.sqrt(((l - 1) ** 2 - m * m) / (4 * (l - 1) ** 2 - 1))
            P[l, m] = a * (x * P[l - 1, m] - b * P[l - 2, m])
    Y, ls = [], []
    for (l, m), p in sorted(P.items()):
        for f in ([np.ones(nph)] if m == 0 else [math.sqrt(2) * np.cos(m * ph), math.sqrt(2) * np.sin(m * ph)]):
            Y.append((p[:, None] * f[None]).ravel()); ls.append(l)
    n = np.stack([(st[:, None] * np.cos(ph)).ravel(), (st[:, None] * np.sin(ph)).ravel(), np.repeat(x, nph)], 1)
    return np.array(Y), np.repeat(w, nph) * 2 * np.pi / nph, n, np.array(ls)


def count(i, n):
    """bincount of an integer tensor, int64 numpy. On Metal, torch.bincount serialises when most entries share a bin
    (6 s for 96^3 cells), so count on the CPU there"""
    if i.device.type == "mps":
        return np.bincount(i.flatten().to(torch.int32).cpu().numpy(), minlength=n)
    return torch.bincount(i.flatten(), minlength=n).cpu().numpy()


class Meter:
    """meter = Meter(g, w_ref, w0, nu, M2 threshold): w_ref sets the histogram edges (one constant per amplitude, so
    that p and n share bins), w0 = the run's own initial peak vorticity."""

    def __init__(self, g, w_ref, w0, centre):
        self.g, self.w_ref, self.w0, self.wc = g, float(w_ref), float(w0), 0.05 * float(w0)
        self.c = np.array(centre, float)
        x = torch.arange(g.N, device=g.dev, dtype=g.dt) * g.dx
        self.x = (x[:, None, None], x[None, :, None], x[None, None, :])
        Y, w, n, l = sph_harm(LMAX, 48, 96)
        T = lambda a: torch.as_tensor(a, dtype=g.dt, device=g.dev)
        self.Yw, self.dirs, self.ls = T(Y * w), T(n), l
        self.edges = self.w_ref * 10 ** np.linspace(-5, 1, NBIN + 1)

    def rel(self):
        """coordinates relative to the centroid, nearest image"""
        L = self.g.L
        return [(q - float(c) + L / 2) % L - L / 2 for q, c in zip(self.x, self.c)]

    def _fine(self, q2, mask=None):
        """fine log histogram of sqrt(q2) (int64 numpy), bins w_ref 10^(-5 + 6 i/NFINE), ends clamped"""
        i = ((0.5 * torch.log10(q2.clamp_min(1e-30) if not STRICT else q2) - math.log10(self.w_ref) + 5) * (NFINE / 6)).floor().clamp(0, NFINE - 1).long()   # zero -> -inf -> first bin: the histogram's end bins are a range convention
        if mask is not None:
            i = i[mask]
        return count(i, NFINE)

    def _pct(self, h, q):
        c = np.cumsum(h)
        if c[-1] == 0:
            return float("nan")
        t = q * c[-1]
        i = int(np.searchsorted(c, t))
        f = (t - (c[i - 1] if i else 0)) / max(h[i], 1)
        return float(self.w_ref * 10 ** (-5 + 6 * (i + f) / NFINE))

    def sample(self, flow, nu_eff=None, full=False):
        """-> (scalars, hists or None). One pass over u and its gradient."""
        g, uh = self.g, flow.uh[:, :3]
        dV = g.dx ** 3
        u = g.phys(uh)[0]
        G = grads(g, uh)
        w = torch.stack([G[2][1] - G[1][2], G[0][2] - G[2][0], G[1][0] - G[0][1]])
        S2 = 2 * (G[0][0] ** 2 + G[1][1] ** 2 + G[2][2] ** 2) + (G[0][1] + G[1][0]) ** 2 + (G[0][2] + G[2][0]) ** 2 + (G[1][2] + G[2][1]) ** 2
        u2, w2 = (u ** 2).sum(0), (w ** 2).sum(0)
        out = {}
        # |w|^2 centroid, kept continuous across the box
        for _ in range(2):
            X = self.rel()
            m = w2.sum()
            d = torch.stack([(w2 * q).sum() / m for q in X]).cpu().numpy().astype(float)
            self.c += d
        X = self.rel()
        a2a, a2b = compliance(u2, w2, self.wc)
        eps = S2 if nu_eff is None else S2 * nu_eff
        eps = float(eps.mean()) * g.L ** 3 * (float(flow.nu.flatten()[0]) if nu_eff is None else 1.0)
        I = [0.5 * (X[1] * w[2] - X[2] * w[1]).sum(), 0.5 * (X[2] * w[0] - X[0] * w[2]).sum(), 0.5 * (X[0] * w[1] - X[1] * w[0]).sum()]
        xw = X[0] * w[0] + X[1] * w[1] + X[2] * w[2]                                # x x (x x w) = x (x.w) - w x^2
        r2 = X[0] ** 2 + X[1] ** 2 + X[2] ** 2
        A = [((X[i] * xw - w[i] * r2) / 3).sum() for i in range(3)]
        d = g.kx * uh[:, 0] + g.ky * uh[:, 1] + g.kz * uh[:, 2]
        div = ((d.real ** 2 + d.imag ** 2) * g.wt).sum().sqrt()
        e = (uh[0].real ** 2 + uh[0].imag ** 2).sum(0) * g.wt * g.k2                # enstrophy per mode
        tail = e[g.k2 > (0.8 * g.K * g.k0) ** 2].sum() / e.sum()                    # share beyond 0.8 K: is the grid fine enough?
        c3 = (w2 - w2.permute(1, 2, 0)).abs().max() / w2.max()                      # seed 0: x -> y -> z is a symmetry
        v = torch.stack([u2.mean(), w2.mean(), (u * w).sum(0).mean(), w2.max(), S2.max(), u2.max(), div, a2a.min(), a2b.min(),
                         (a2a <= ALPHA).to(g.dt).mean(), (a2b <= ALPHA).to(g.dt).mean(), (u2 > 1).to(g.dt).mean(), c3, tail,
                         *I, *A]).cpu().numpy().astype(float)
        V = g.L ** 3
        mask = w2 > (0.01 * self.w0) ** 2
        hw, hs = self._fine(w2, mask), self._fine(S2, mask)
        out.update(E=v[0] / 2 * V, Z=v[1] / 2 * V, H=v[2] * V, wmax=math.sqrt(v[3]), smax=math.sqrt(v[4]), umax=math.sqrt(v[5]),
                   w999=self._pct(hw, 0.999), s999=self._pct(hs, 0.999), eps=eps,
                   div_rms=v[6] / (max(math.sqrt(v[1]), 1e-30) if not STRICT else math.sqrt(v[1])) if (v[1] > 0 or not STRICT) else float("nan"), Vcav=v[10] * V, as_min=v[8], Vcav_M2a=v[9] * V, as_min_M2a=v[7],
                   V_superluminal=v[11] * V, V_vortical=float(hw.sum()) * dV, c3_err=v[12], tail=v[13])
        out.update({f"centroid_{a}": self.c[i] for i, a in enumerate("xyz")})
        out.update({f"impulse_{a}": v[14 + i] * dV for i, a in enumerate("xyz")})
        out.update({f"ang_impulse_{a}": v[17 + i] * dV for i, a in enumerate("xyz")})
        H = None
        if full:
            fw, fs = self._fine(w2), self._fine(S2)
            ss = 0.5 * S2.mean()                                                    # <S:S>
            Q = 0.25 * (w2 - S2)                                                    # (|W|^2 - |S|^2)/2 with |W|^2 = w^2/2, |S|^2 = S2/2
            R = -(G[0][0] * (G[1][1] * G[2][2] - G[1][2] * G[2][1]) - G[0][1] * (G[1][0] * G[2][2] - G[1][2] * G[2][0])
                  + G[0][2] * (G[1][0] * G[2][1] - G[1][1] * G[2][0]))              # -det grad u
            b = lambda q: ((torch.asinh(q) + QR_MAX) * (QR_N / 2 / QR_MAX)).floor().clamp(0, QR_N - 1).long()
            qr = count(b(Q / ss) * QR_N + b(R / ss ** 1.5), QR_N ** 2).reshape(QR_N, QR_N)
            H = dict(hist_w=fw.reshape(NBIN, -1).sum(1), hist_s=fs.reshape(NBIN, -1).sum(1), hist_qr=qr,
                     spec_E=(S.spectrum(g, uh)[0] * V).cpu().numpy(), sh_w2=self.sh(w2))
        return out, H

    def sh(self, w2):
        """P_l(r) = sum_m |<|w|^2, Y_lm>|^2 on 24 shells, r = 2.5 (i + 1/2)/24 fm, l = 0..12 (c^4/fm^4)"""
        r = (torch.arange(SHELLS, device=self.g.dev, dtype=self.g.dt) + 0.5) * (R_SH / SHELLS)
        c = torch.as_tensor(self.c, dtype=self.g.dt, device=self.g.dev)
        P = (c + r[:, None, None] * self.dirs[None]).reshape(1, -1, 3)
        f = S.sample(self.g, w2[None, None], P)[0, :, 0].reshape(SHELLS, -1)
        a = (f @ self.Yw.T) ** 2
        out = np.zeros((SHELLS, LMAX + 1), np.float32)
        a = a.cpu().numpy()
        for l in range(LMAX + 1):
            out[:, l] = a[:, self.ls == l].sum(1)
        return out


def lowpass(g, uh, n):
    """the velocity on an n^3 grid, by spectral truncation (n < N)"""
    h = S.Grid(n, g.L, g.dev, g.dt)
    K = min(h.K if n >= g.N else (n - 1) // 2, g.K)
    out = torch.zeros(*uh.shape[:-3], n, n, n // 2 + 1, dtype=g.cdt, device=g.dev)
    a, A = slice(0, K + 1), slice(0, K + 1)
    b, B = slice(2 * g.K + 1 - K, 2 * g.K + 1), slice(n - K, n)
    for i, I in ((a, A), (b, B)):
        for j, J in ((a, A), (b, B)):
            out[..., I, J, : K + 1] = uh[..., i, j, : K + 1]
    return torch.fft.irfftn(out, s=(n, n, n), dim=(-3, -2, -1), norm="forward")


def crop_box(g, w2, c, thr2):
    """index ranges (start, n) per axis of the centroid-centred box holding every cell with w2 > thr2"""
    out = []
    N = g.N
    on = w2 > thr2
    for ax in range(3):
        o = on.amax(tuple(i for i in range(3) if i != ax)) if on.dtype != torch.bool else on.any(dim=tuple(i for i in range(3) if i != ax)[1]).any(dim=tuple(i for i in range(3) if i != ax)[0])
        o = o.cpu().numpy()
        i0 = int(round(c[ax] / g.dx))
        d = (np.nonzero(o)[0] - i0 + N // 2) % N - N // 2
        lo, hi = (int(d.min()) - 2, int(d.max()) + 2) if len(d) else (-2, 2)
        lo, hi = max(lo, -(N // 2)), min(hi, N - N // 2 - 1)
        out.append(((i0 + lo), hi - lo + 1))
    return out


def crop(f, box):
    N = f.shape[-1]
    idx = [(torch.arange(s, s + n, device=f.device) % N) for s, n in box]
    return f[..., idx[0][:, None, None], idx[1][None, :, None], idx[2][None, None, :]]


def test_measure(dev=None):
    dev = S.pick_device(dev)
    g = S.Grid(48, device=dev)
    x = torch.arange(48, device=dev, dtype=g.dt) * g.dx
    u = torch.zeros(1, 3, 48, 48, 48, device=dev, dtype=g.dt)
    u[0, 0] = 2 * torch.sin(x)[None, :, None]                                       # u_x = 2 sin y: |S| = |w| = 2 |cos y|
    f = S.Flow(g, g.clean(u), 0.01)
    m = Meter(g, 1.0, 2.0, [np.pi] * 3)
    v, h = m.sample(f, full=True)
    assert abs(v["smax"] - 2) < 1e-5 and abs(v["wmax"] - 2) < 1e-5, v
    f = S.Flow(g, S.taylor_green(g), 0.01)
    v, h = m.sample(f, full=True)
    d = dict(zip(S.DIAGS, f.diag()[0].tolist()))
    V = g.L ** 3
    assert abs(v["smax"] / (math.sqrt(2) * d["s_max"]) - 1) < 1e-5 and abs(v["eps"] / (0.01 * V * d["two_ss"]) - 1) < 1e-5
    assert abs(v["E"] / V / d["energy"] - 1) < 1e-5 and abs(v["wmax"] / d["w_max"] - 1) < 1e-5
    assert abs(h["spec_E"].sum() / v["E"] - 1) < 1e-5 and h["hist_w"].sum() == 48 ** 3 == h["hist_qr"].sum()
    Y, w, n, l = sph_harm(LMAX, 48, 96)
    assert abs((Y * w) @ Y.T - np.eye(len(Y))).max() < 1e-12
    # rotational power spectrum: a rotated, shifted blob cluster gives the same P_l(r)
    rng = np.random.default_rng(0)
    g = S.Grid(128, 4.0, dev)
    P = rng.normal(0, 0.35, (1, 12, 3)); A = rng.normal(size=(1, 12, 3)) * 0.05; a = np.full((1, 12), 0.2)
    Q, _ = np.linalg.qr(rng.normal(size=(3, 3))); Q *= np.sign(np.linalg.det(Q))
    got = []
    for R, c in ((np.eye(3), 0.0), (Q, 0.013)):
        f = S.Flow(g, S.blobs(g, P @ R.T + 2.0 + c, A @ R.T, a), 0.01)
        got.append(Meter(g, 1.0, 1.0, [2.0] * 3).sample(f, full=True)[1]["sh_w2"])
    e = np.linalg.norm(got[0] - got[1]) / np.linalg.norm(got[0])
    print("measure: ok; rotational spectrum of a rotated, shifted copy differs by", float(e))
    assert e < 1e-2


if __name__ == "__main__":
    test_measure()
