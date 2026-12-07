"""Norm-only quadrature and sampling diagnostics; never evaluates a validation operator."""
import argparse
import json
from pathlib import Path
import socket
import time

import numpy as np
from scipy.stats import qmc

from c14_gt import euler_grid, kernel
from corr_variants import Radials
from corr_variants_dev import read
from corr_variants_sampling import Ensemble
from corr_variants_validation import LithiumKet, ValidationState, euler, weights
from m05final_common import peak_rss_mib


def composite_grid(order):
    # Keep the two frozen Gauss orders; apply each on both halves of cos(beta).
    u, w = np.polynomial.legendre.leggauss(order)
    u = np.r_[(u - 1) / 2, (u + 1) / 2]
    w = np.tile(w / 2, 2)
    az = np.arange(4 * order) * (2 * np.pi / (4 * order))
    a, k, g, p = [x.ravel() for x in np.meshgrid(az, np.arange(len(u)), az, [-1, 1],
                                                   indexing="ij")]
    return (a, np.arccos(u[k]), g, p), w[k] / (4 * len(az)**2)


def overlap_integral(state, bank, angles, measure):
    """Full (both triangles) Gaussian determinant integral, with no particle sampling."""
    result = 0j
    for start in range(0, len(measure), 256):
        sl = slice(start, start + 256)
        angle = [x[sl] for x in angles]
        w = weights(state.j, angle, bank.m04) * measure[sl, None, None]
        for right, cr in zip(state.packets, state.coeffs_by_k):
            cen, spin = right.rotate(bank.m04, angle)
            wc = w @ cr
            for left, cl in zip(state.packets, state.coeffs_by_k):
                result += (wc @ cl.conj()) @ kernel(left, right, cen, spin, "norm")
    return float(result.real)


def angular_replicate(state, bank, seed, power=10):
    u = qmc.Sobol(4, scramble=True, seed=seed).random_base2(power)
    angles = (2*np.pi*u[:, 0], np.arccos(2*u[:, 1]-1), 2*np.pi*u[:, 2],
              np.where(u[:, 3] > .5, 1, -1))
    return overlap_integral(state, bank, angles, np.full(len(u), 1 / len(u)))


def lithium_original(state, bank, n, rng):
    scales = (1.35, 2.55)
    x = rng.normal(size=(n, 6, 3)) * rng.choice(scales, n)[:, None, None]
    r2 = (x*x).sum(axis=(1, 2))
    density = sum(np.exp(-r2/(2*s*s))/(np.sqrt(2*np.pi)*s)**18 for s in scales)/2
    cs = range(len(state.packets))
    left = LithiumKet(state, bank, euler(rng, n)).wave(x, cs)
    right = LithiumKet(state, bank, euler(rng, n)).wave(x, cs)
    return (left.conj()*right).sum(axis=1).real / density


def carbon_original(state, bank, draw, rng):
    x, s, inv = draw
    cs = range(len(state.packets))
    left = state.determinant(bank.m04, x, s, None, cs)
    right = state.determinant(bank.m04, x, s, euler(rng, len(x)), cs)
    return (left.conj()*right).real * inv


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("name", choices=("6Li", "12C"))
    p.add_argument("out", type=Path)
    args = p.parse_args()
    start = time.monotonic()
    bank = Radials()
    state = ValidationState(args.name, read("corr-variants-states")["states"][args.name], bank)
    result = {"isotope": args.name, "host": socket.gethostname()}
    for grid in (euler_grid, composite_grid):
        result[grid.__name__] = {str(k): overlap_integral(state, bank, *grid(k)) for k in (4, 8)}
    result["scrambled_haar_exact_spatial"] = [angular_replicate(state, bank, 428100+i) for i in range(8)]
    runs = []
    for i in range(8):
        rng = np.random.default_rng(591600+i)
        batch = 1024
        if args.name == "12C":
            ensemble = Ensemble(state.packets, batch, 618400+i)
        blocks = 64 if args.name == "12C" else 32
        samples = []
        for _ in range(blocks):
            if args.name == "12C":
                samples.append(carbon_original(state, bank, ensemble.advance(4), rng))
            else:
                samples.append(lithium_original(state, bank, batch, rng))
        x = np.array(samples)
        runs.append({"count": x.size, "mean_first_quarter": x[:blocks//4].mean(),
                     "mean": x.mean(), "min": x.min(), "max": x.max(),
                     "abs_weight_top_one_percent_share":
                         np.sort(abs(x.ravel()))[-max(1, x.size//100):].sum()/abs(x).sum()})
    result.update(original_sampling=runs, wall_s=time.monotonic()-start, peak_rss_MiB=peak_rss_mib())
    args.out.write_text(json.dumps(result, indent=2, allow_nan=False)+"\n")


if __name__ == "__main__":
    main()
