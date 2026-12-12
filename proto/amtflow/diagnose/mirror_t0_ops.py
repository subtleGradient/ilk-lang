#!/usr/bin/env python3
"""Second step of the t = 0 mirror diagnosis: which operation of core_job depends on where the traced line starts?
For the stored field of a run and its exact reflection, take the traced line and compute
  dmin  as cores.py does (nearest pair of the 480 points), and refined (the same curve spectrally upsampled x16);
  Gc    as cores.py does (median over 16 stations from the line's first point), with the stations shifted by every
        multiple of one point (phase), and the mean over all 480 stations.
A quantity that depends on the start moves with the phase; a covariant one does not.
python3 mirror_t0_ops.py STREAMS RUN"""
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent), str(HERE.parent.parent / "amtstream")]
import amtstream as ams  # noqa: E402
import cores  # noqa: E402
import mirror_t0 as M0  # noqa: E402
import topo  # noqa: E402


def gc_stations(u, X, sig0, dx, idx):
    s = np.linalg.norm(np.roll(X, -1, 0) - X, axis=1).sum()
    T, _, _ = cores._curv(X, s)
    th = np.linspace(0, 2 * np.pi, 64, endpoint=False)
    out = []
    for i in idx:
        a, b = topo._frame(T[i])
        ring = np.cos(th)[:, None] * a + np.sin(th)[:, None] * b
        tang = -np.sin(th)[:, None] * a + np.cos(th)[:, None] * b
        out.append(float((topo._tri(u, X[i] + 3 * sig0 * ring, dx) * tang).sum() * 3 * sig0 * 2 * np.pi / 64))
    return np.array(out)


def upsample(X, f):
    n = len(X)
    F = np.fft.fft(X, axis=0)
    G = np.zeros((n * f, 3), complex)
    G[: n // 2] = F[: n // 2]
    G[-(n // 2):] = F[-(n // 2):]
    return np.fft.ifft(G, axis=0).real * f


def main():
    root, run = Path(sys.argv[1]).expanduser(), sys.argv[2]
    r = ams.open_run(root / run)
    ic = r.meta["params"]["ic_params"]
    sig, Gam = float(ic["sigma_core_fm"]), float(ic["Gamma"])
    ua = r.records("field", "u_trk")[0].array().astype(np.float64)
    prm = dict(sig=sig, Gam=Gam, wc=1e9)
    for name, u in (("stored", ua), ("reflected", M0.reflect(ua, False))):
        w = M0.vort(u)
        f = np.concatenate([u, w, M0.filt(w, sig)]).astype(np.float32)
        res = cores.core_job(f, M0.L, sig, Gam, 1e9, sig)
        X = res["lines"][0]["X"].astype(np.float64)
        s = np.linalg.norm(np.roll(X, -1, 0) - X, axis=1).sum()
        d0 = topo.min_gap(X[::2], s / 6)                           # as core_job calls it? (it passes the 480-point curve)
        d1 = topo.min_gap(X, s / 6)
        d16 = topo.min_gap(upsample(X, 16), s / 6)
        n = len(X)
        dx = M0.L / u.shape[1]
        g = [np.median(gc_stations(u, np.roll(X, -ph, 0), sig, dx, (np.arange(16) * n // 16))) for ph in range(0, 30, 3)]
        ga = gc_stations(u, X, sig, dx, np.arange(0, n, 4))
        print(f"{name:10s} dmin (480 pts) {d1:.7f}  refined x16 {d16:.7f}   Gc median/16 by start phase: min {min(g):.7f} max {max(g):.7f} spread {(max(g) - min(g)) / np.mean(g):.1e}; mean of 120 stations {ga.mean():.7f}")


def more():
    """median over m stations (m = 16, 48, 120, 240, 480): its spread over start phases and its distance between stored and reflected"""
    root, run = Path(sys.argv[1]).expanduser(), sys.argv[2]
    r = ams.open_run(root / run)
    ic = r.meta["params"]["ic_params"]
    sig, Gam = float(ic["sigma_core_fm"]), float(ic["Gamma"])
    ua = r.records("field", "u_trk")[0].array().astype(np.float64)
    dx = M0.L / ua.shape[1]
    Xs = {}
    for name, u in (("stored", ua), ("reflected", M0.reflect(ua, False))):
        w = M0.vort(u)
        f = np.concatenate([u, w, M0.filt(w, sig)]).astype(np.float32)
        Xs[name] = (u, cores.core_job(f, M0.L, sig, Gam, 1e9, sig)["lines"][0]["X"].astype(np.float64))
    n = 480
    for m in (16, 48, 120, 240, 480):
        row = {}
        for name, (u, X) in Xs.items():
            v = [np.median(gc_stations(u, np.roll(X, -ph, 0), sig, dx, np.arange(m) * n // m)) for ph in range(0, n // m if m < 480 else 1, max(1, n // m // 4))]
            row[name] = (np.mean(v), (max(v) - min(v)) / np.mean(v))
        print(f"median over {m:3d} stations: stored {row['stored'][0]:.7f} (phase spread {row['stored'][1]:.1e}) reflected {row['reflected'][0]:.7f} (phase spread {row['reflected'][1]:.1e}) stored-vs-reflected {abs(row['stored'][0] - row['reflected'][0]) / row['stored'][0]:.1e}")


if __name__ == "__main__":
    main()
    more()
