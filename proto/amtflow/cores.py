#!/usr/bin/env python3
"""Everything measured on the vortex-core lines of one sample, on a CPU worker: core_job reads the fields that run.py put
in shared memory, traces the lines (topo.py), and returns numbers plus the polyline record. Also: closed-form checks."""
from __future__ import annotations

import os

import numpy as np

import topo
from strict import STRICT

# TRACKER v1 (default, what every campaign run used): Gc and axial_flux are medians over 16 stations placed from the first
# point of the traced line; dmin is the nearest pair of the 480 line points. Both depend on where the line starts, which
# is not covariant under a reflection (diagnose/mirror_t0.py: translation 1e-14, reflection 1e-3). v2 (AMTFLOW_TRACKER=v2,
# for new seeds under a new dated prereg only): the median over every one of the line's points, and dmin from the line
# spectrally upsampled x16 around the candidate pairs. Nothing else changes.
TRACKER = os.environ.get("AMTFLOW_TRACKER", "v1")


def min_gap_fine(X, excl, up=16):
    """smallest distance between points of a closed curve more than arc length `excl` apart, on the curve spectrally upsampled
    `up` times but only around the pairs the plain point search finds within 5 % of its minimum"""
    n = len(X)
    step = np.linalg.norm(np.roll(X, -1, 0) - X, axis=1).mean()
    d = np.linalg.norm(X[:, None] - X[None], axis=-1)
    k = abs(np.arange(n)[:, None] - np.arange(n)[None])
    d[np.minimum(k, n - k) * step < excl] = np.inf
    d0 = d.min()
    F = np.fft.fft(X, axis=0)
    G = np.zeros((n * up, 3), complex)
    G[: n // 2] = F[: n // 2]
    G[-(n // 2):] = F[-(n // 2):]
    Y = np.fft.ifft(G, axis=0).real * up
    best = d0
    for i, j in zip(*np.nonzero(d <= d0 * 1.05)):
        ia, ja = np.arange(i * up - up, i * up + up + 1) % len(Y), np.arange(j * up - up, j * up + up + 1) % len(Y)
        dd = np.linalg.norm(Y[ia][:, None] - Y[ja][None], axis=-1)
        kk = abs(ia[:, None] - ja[None])
        dd[np.minimum(kk, len(Y) - kk) * (step / up) < excl] = np.inf          # the exclusion applies to the dense points too
        best = min(best, float(dd.min()))
    return best


FILTER = 0.7          # traced field = vorticity x exp(-k^2 (FILTER sigma)^2/4): a tube of width sigma is seen 1.22 sigma wide.
                      # 0.7 and frac 0.45 were chosen on the benchmark trefoil (bench/track_test.py), not on any nucleon


def _curv(X, L):
    """tangent, curvature, torsion of an equally spaced closed curve of length L, after light smoothing"""
    n = len(X)
    k = np.fft.fftfreq(n, 1 / n) * 2 * np.pi / L
    F = np.fft.fft(X, axis=0)
    d = [np.fft.ifft((1j * k[:, None]) ** o * F, axis=0).real for o in (1, 2, 3)]
    T = d[0] / np.linalg.norm(d[0], axis=1)[:, None]
    c = np.cross(d[0], d[1])
    cn = np.linalg.norm(c, axis=1)
    if STRICT:       # curvature 0 (an inflection): torsion is undefined there, not 0 and not floored: NaN
        with np.errstate(divide="ignore", invalid="ignore"):
            return T, cn / np.linalg.norm(d[0], axis=1) ** 3, np.where(cn > 0, (c * d[2]).sum(1) / cn ** 2, np.nan)
    return T, cn / np.linalg.norm(d[0], axis=1) ** 3, (c * d[2]).sum(1) / np.maximum(cn, 1e-9) ** 2


def shared(name, N):
    """the [9, N, N, N] float32 hand-over block, in shared memory (no disk: at 0.05 tau0 a run passes ~100 GB through it)"""
    from multiprocessing import shared_memory
    m = shared_memory.SharedMemory(name=name) if name else shared_memory.SharedMemory(create=True, size=9 * N ** 3 * 4)
    return m, np.ndarray((9, N, N, N), np.float32, buffer=m.buf)


def core_job_shared(name, N, *a, **k):
    m, f = shared(name, N)
    try:
        return core_job(f, *a, **k)
    finally:
        del f
        m.close()


def core_job(f, L, sig0, Gam, wc, sig_t, n_out=480, frac=0.45):
    """f: [9, N, N, N], u, w, and w filtered at the core scale. sig0 the initial core radius, sig_t the one a
    spreading core would have by now, Gam the circulation, wc = omega_c of M2b. Lines are ridges of the filtered
    vorticity above frac x Gam/(pi (sig_t^2 + (FILTER sig0)^2)), the peak of one such tube."""
    u, w, wf = (np.ascontiguousarray(f[i:i + 3], np.float32) for i in (0, 3, 6))
    dx = L / u.shape[1]
    ref = Gam / np.pi / (sig_t ** 2 + (FILTER * sig0) ** 2)
    lines = topo.trace_cores(wf, L, frac=frac, core=sig0, ref=ref)
    recs, curves = [], []
    for l in lines:
        if l["closed"] and not any(l["winding"]):
            X, s = topo.resample(l["X"], n_out, l["winding"], L)
            X = topo.smooth(X, 0.2 * sig0)                    # takes out the sub-cell jitter of the ridge; shrinks < 1 %
            X, s = topo.resample(X, n_out)
            T, kap, tor = _curv(topo.smooth(X, 0.4 * sig0), s)
            r = dict(closed=True, length=s, det=topo.determinant(X[::2]), writhe=topo.writhe(X), winding=[0, 0, 0])
            curves.append((len(recs), X, s))
        else:
            X = l["X"]
            s = float(np.linalg.norm(np.diff(X, axis=0), axis=1).sum())
            T = np.gradient(X, axis=0)
            with np.errstate(divide="ignore", invalid="ignore"):
                T /= (np.maximum(np.linalg.norm(T, axis=1), 1e-12) if not STRICT else np.linalg.norm(T, axis=1))[:, None]   # strict: a zero tangent stays NaN
            kap = tor = np.zeros(len(X))
            r = dict(closed=bool(l["closed"]), length=s, det=0, writhe=0.0, winding=l["winding"])
        ww = np.linalg.norm(topo._tri(w, X, dx), axis=1)
        uu = topo._tri(u, X, dx)
        u2 = (uu ** 2).sum(1)
        chi = ww ** 2 / (ww ** 2 + wc ** 2)
        a2 = 1 - (1 - chi) * u2 - chi * u2 * 137.035999084                           # GOVERNING M2b
        if not STRICT:
            a2 = np.clip(a2, 0, None)                                                # legacy replay only; strict: negative = beyond his bound, reported
        arc = np.linspace(0, s, len(X), endpoint=not r["closed"])
        r.update(X=X.astype(np.float32), T=T, w_mean=float(ww.mean()), w_min=float(ww.min()),
                 attrs=np.stack([arc, ww, np.sqrt(Gam / np.pi / (np.maximum(ww, 1e-9) if not STRICT else np.where(ww > 0, ww, np.nan))), *T.T, kap, tor, a2, (uu * T).sum(1)], 1))
        recs.append(r)
    # strand gap: on one line, points more than L/6 apart along it; between lines, all pairs (periodic)
    gap = np.inf
    for _, X, s in curves:
        gap = min(gap, min_gap_fine(X, s / 6) if TRACKER == "v2" else topo.min_gap(X, s / 6))
    link = []
    for a in range(len(curves)):
        for b in range(a):
            Xa, Xb = curves[a][1], curves[b][1]
            Xb = Xb + L * np.round((Xa.mean(0) - Xb.mean(0)) / L)
            gap = min(gap, float(np.linalg.norm(Xa[:, None] - Xb[None], axis=-1).min()))
            link.append((curves[b][0], curves[a][0], topo.linking(Xa, Xb)))
    # circulation through discs of radius 3 sigma_core (Stokes: around their rims), and axial flux through 1.5 sigma_core
    G, F = [], []
    if curves:
        tot = sum(c[2] for c in curves)
        th = np.linspace(0, 2 * np.pi, 64, endpoint=False)
        rr = (np.arange(6) + 0.5) / 6 * 1.5 * sig0
        for _, X, s in curves:
            T, _, _ = _curv(X, s)
            m = max(1, int(round(16 * s / tot))) if TRACKER != "v2" else len(X)
            for i in (np.arange(m) * len(X) // m):
                a, b = topo._frame(T[i])
                ring = np.cos(th)[:, None] * a + np.sin(th)[:, None] * b
                tang = -np.sin(th)[:, None] * a + np.cos(th)[:, None] * b
                G.append(float((topo._tri(u, X[i] + 3 * sig0 * ring, dx) * tang).sum() * 3 * sig0 * 2 * np.pi / 64))
                F.append(sum(float((topo._tri(u, X[i] + q * ring, dx) @ T[i]).mean()) * 2 * np.pi * q * 1.5 * sig0 / 6 for q in rr))
    n_closed = len(curves)
    vals = dict(ncomp=len(recs), n_closed=n_closed, adet=max([r["det"] for r in recs], default=0) if n_closed == len(recs) else 0,
                Wr=sum(r["writhe"] for r in recs), link=sum(abs(x[2]) for x in link), dmin=gap if np.isfinite(gap) else np.nan,
                Gc=float(np.median(G)) if G else np.nan, axial_flux=float(np.median(F)) if F else np.nan,
                sigma_core=float(np.sqrt(Gam / np.pi / max(np.average([r["w_mean"] for r in recs], weights=[r["length"] for r in recs]), 1e-9 if not STRICT else 0.0))) if recs else np.nan,
                core_length=sum(r["length"] for r in recs))
    return dict(values=vals, lines=recs, links=[[a, b, round(x, 3)] for a, b, x in link])
