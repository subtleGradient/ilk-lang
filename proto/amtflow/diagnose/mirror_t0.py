#!/usr/bin/env python3
"""Where does the t = 0 mirror miss in Gc and dmin (M0r2000.R1.A1 N 192, seed 0, p against p_bar) come from? From stored data only.

Takes u_trk (velocity on 80^3, t = 0) of a run and its mirror, recomputes the vorticity, filters it as run.py does, and runs the
campaign's core_job (cores.py, unmodified) on: the field as stored; the stored mirror; the stored field reflected exactly
(x -> -x about the box centre, vorticity a pseudovector); the field translated by whole cells. Reports the field difference, the
traced lines' point counts and start points, and Gc, dmin of each. u_trk at 80^3 is below the solver's resolution, so the
numbers are for the comparison between the four, not the stored values.   python3 mirror_t0.py STREAMS RUN MIRROR_RUN"""
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent), str(HERE.parent.parent / "amtstream")]
import amtstream as ams  # noqa: E402
import cores  # noqa: E402
import nucleon as NU  # noqa: E402

L = 4.0


def vort(u):
    n = u.shape[-1]
    k = np.fft.fftfreq(n, L / n / (2 * np.pi))
    kx, ky, kz = np.meshgrid(k, k, k, indexing="ij")
    uh = np.fft.fftn(u, axes=(1, 2, 3))
    d = lambda a, K: np.fft.ifftn(1j * K * uh[a], axes=(0, 1, 2)).real  # noqa: E731
    return np.stack([d(2, ky) - d(1, kz), d(0, kz) - d(2, kx), d(1, kx) - d(0, ky)])


def filt(w, sig):
    n = w.shape[-1]
    k = np.fft.fftfreq(n, L / n / (2 * np.pi))
    k2 = sum(q ** 2 for q in np.meshgrid(k, k, k, indexing="ij"))
    return np.fft.ifftn(np.fft.fftn(w, axes=(1, 2, 3)) * np.exp(-k2 * (cores.FILTER * sig) ** 2 / 4), axes=(1, 2, 3)).real


def reflect(a, pseudo):
    """x -> -x about index 0 of a periodic grid (exact: node i -> n - i)"""
    b = np.roll(a[..., ::-1, :, :], 1, axis=-3)
    b = b.copy()
    b[0] *= -1
    if pseudo:
        b *= -1
    return b


def run(u, prm):
    w = vort(u)
    f = np.concatenate([u, w, filt(w, prm["sig"])]).astype(np.float32)
    r = cores.core_job(f, L, prm["sig"], prm["Gam"], prm["wc"], prm["sig"])
    lines = r["lines"]
    return r["values"], [(len(l["X"]), l["X"][0].round(3).tolist(), l["w_min"]) for l in lines]


if __name__ == "__main__":
    root, a, b = Path(sys.argv[1]).expanduser(), sys.argv[2], sys.argv[3]
    ra, rb = ams.open_run(root / a), ams.open_run(root / b)
    ua = ra.records("field", "u_trk")[0].array().astype(np.float64)
    ub = rb.records("field", "u_trk")[0].array().astype(np.float64)
    pa = ra.meta["params"]
    ic = pa["ic_params"]
    sig, Gam = ic["sigma_core_fm"]["value"] if isinstance(ic["sigma_core_fm"], dict) else ic["sigma_core_fm"], ic["Gamma"]
    prm = dict(sig=float(sig), Gam=float(Gam), wc=1e9)
    fieldd = np.abs(reflect(ua, False) - ub).max() / np.abs(ua).max()
    print(f"{a} vs {b}: max |reflect(u_a) - u_b| / max |u_a| = {fieldd:.2e} (stored fields, before any tracking)")
    cases = {"as stored": ua, "stored mirror": ub, "reflected (exact)": reflect(ua, False),
             "translated 1 cell": np.roll(ua, 1, axis=-3), "translated 3 cells": np.roll(ua, 3, axis=-2)}
    out = {}
    for k, u in cases.items():
        v, ln = run(u, prm)
        out[k] = v
        print(f"{k:20s} Gc {v['Gc']:.7f}  dmin {v['dmin']:.7f}  det {v['adet']} Wr {v['Wr']:+.5f}  lines {[(n, p) for n, p, _ in ln]}")
    base = out["as stored"]
    for k, v in out.items():
        print(f"  {k:20s} rel. diff from as stored: Gc {abs(v['Gc'] - base['Gc']) / base['Gc']:.2e}  dmin {abs(v['dmin'] - base['dmin']) / base['dmin']:.2e}")
