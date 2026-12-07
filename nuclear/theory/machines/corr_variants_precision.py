"""Precision estimates on the frozen states. The probe mode only computes norms."""
import argparse
from itertools import product
import json
from math import factorial
import multiprocessing
from pathlib import Path
import socket
import time

import numpy as np
from scipy.stats import qmc

from corr_variants import Radials, VARIANTS
from corr_variants_dev import draw_ket, read
from corr_variants_gt import amplitude
from corr_variants_norm_probe import composite_grid, overlap_integral
from corr_variants_slater_draw import DirectMixture
from corr_variants_validation import ValidationState, weights
from m05final_common import peak_rss_mib


def relative_angles(n, seed):
    # One independent scramble per block and independent of particle samples.
    u = qmc.Sobol(4, scramble=True, seed=seed).random_base2((n-1).bit_length())[:n]
    return (2*np.pi*u[:, 0], np.arccos(2*u[:, 1]-1), 2*np.pi*u[:, 2],
            np.where(u[:, 3] > .5, 1, -1))


def lab_tensors(m04, order=4):
    """Haar integrals for the lab scalar, vector and rank-two insertions, J=M=1.

    Only beta and gamma enter. n = R(U)^T z. The common alpha phase cancels.
    The gamma Fourier sum kills all nonzero modes; surviving polar integrands
    are polynomials of degree <=4 in cos(beta).
    """
    u, w = np.polynomial.legendre.leggauss(order)
    gamma = np.arange(2*order+1)*2*np.pi/(2*order+1)
    i, g = np.meshgrid(np.arange(order), gamma, indexing="ij")
    z, g = u[i.ravel()], g.ravel()
    s = np.sqrt(1-z*z)
    axes = np.column_stack([-s*np.cos(g), s*np.sin(g), z])
    d = weights(1, (np.zeros_like(z), np.arccos(z), g, np.ones_like(z)), m04)[:, 0]
    pair = d.conj()[:, :, None]*d[:, None, :] * (w[i.ravel()]/(2*len(gamma)))[:, None, None]
    scalar = pair.sum(axis=0)
    np.testing.assert_allclose(scalar, 3*np.eye(3), atol=1e-13)
    return scalar, np.einsum("ukh,ua->akh", pair, axes), np.einsum("ukh,ua,ub->abkh", pair, axes, axes)


class Columns:
    """Three coherent intrinsic K spinors; the same sampled pair path acts on each."""
    def __init__(self, state, bank, angles):
        self.a, self.z = state.a, state.z
        self.cfgs, self.pairs = state.cfgs, state.pairs
        self.loads, self.state_load = state.loads, state.state_load
        d = None if angles is None else weights(1, angles, bank.m04)/3
        self.expansion = []
        bits = np.array(list(product((0, 1), repeat=3)))
        for p, coeff in zip(state.packets, state.coeffs_by_k):
            if angles is None:
                cen, spin, c = p.centers[None], p.spin[None], coeff[None]
            else:
                cen, spin = p.rotate(bank.m04, angles)
                c = d @ coeff
            spin_by_charge = [np.where(bits[None, :, :, None], spin[:, None, None, sl, 1],
                                       spin[:, None, None, sl, 0]) for sl in (slice(3), slice(3, 6))]
            self.expansion.append((cen, p.widths, spin_by_charge, c*p.canonical/factorial(3)))

    def wave(self, coords, indices):
        out = np.zeros((len(coords), 64, 3), complex)
        for k in indices:
            cen, width, spin, c = self.expansion[k]
            dets = []
            for sl, sp in zip((slice(3), slice(3, 6)), spin):
                diff = coords[:, sl, None, :] - cen[:, None, sl, :]
                orb = (np.pi*width[sl]**2)**(-.75)*np.exp(-(diff**2).sum(axis=-1)/(2*width[sl]**2))
                mat = orb[:, None]*sp
                dets.append((mat[:, :, 0]*np.cross(mat[:, :, 1], mat[:, :, 2])).sum(axis=-1))
            spatial = (dets[0][:, :, None]*dets[1][:, None, :]).reshape(len(coords), 64)
            out += spatial[:, :, None]*c[:, None, :]
        return out


def draw(columns, bank, variant, pts, rng):
    if variant == "identity":
        return [columns.wave(x, range(len(columns.cfgs))) for x in pts]
    return draw_ket(columns, bank, variant, pts, rng, rng.permutation(len(columns.pairs)))


def spin_components(ket):
    """Sum_i g_i sigma_i^a / 2 acting on all 64 spin rows and three K columns."""
    ix = np.arange(64)
    x, y, z = (np.zeros_like(ket) for _ in range(3))
    for i, g in enumerate(np.repeat([5.5856946893, -3.82608552], 3)/2):
        mask = 1 << (5-i)
        sign = np.where(ix & mask, -1, 1)[None, :, None]
        flipped = ket[:, ix ^ mask]
        x += g*flipped
        y -= 1j*g*sign*flipped
        z += g*sign*ket
    return x, y, z


def lithium(state, bank, variant, particle_draw, angles, tensors, rng, norm_only):
    coords, _, inv = particle_draw
    n = len(coords)
    left = Columns(state, bank, None)
    right = Columns(state, bank, angles)
    bra, = draw(left, bank, variant, [coords], rng)
    pts = [coords]
    if not norm_only:
        rel = coords-(state.mass @ coords)[:, None]
        # Sum the three orbital derivative components by unbiased axis sampling.
        axis = rng.integers(3, size=n)
        shift = np.cross(np.eye(3)[axis, None], rel)
        shift[:, state.z:] = 0
        shift -= (state.mass @ shift)[:, None]
        h = .0003
        pts += [coords+h*shift, coords-h*shift]
    ket, *displaced = draw(right, bank, variant, pts, rng)
    cross = bra.conj().swapaxes(1, 2) @ ket
    scalar, vector, quad = tensors
    norm = np.einsum("nkh,kh->n", cross, scalar)
    if norm_only:
        return np.array([inv @ norm / n])
    rp2 = rel[:, :state.z].swapaxes(1, 2) @ rel[:, :state.z]
    quadrupole = 3*np.einsum("nkh,nab,abkh->n", cross, rp2, quad) - norm*rp2.trace(axis1=1, axis2=2)
    magnetic = np.zeros(n, complex)
    for mat, component in zip(vector, spin_components(ket)):
        magnetic += np.einsum("nkh,kh->n", bra.conj().swapaxes(1, 2) @ component, mat)
    deriv = (displaced[0]-displaced[1])/(2j*h)
    magnetic += 3*np.einsum("nkh,nkh->n", bra.conj().swapaxes(1, 2) @ deriv, vector[axis])
    return np.array([inv @ val/n for val in (norm, quadrupole, magnetic)])


def carbon(state, bank, variant, sample, angles, grid, ge, rng, norm_only):
    x, spin, inv = sample
    left = amplitude(state, bank, variant, x, spin, None, rng)
    right = amplitude(state, bank, variant, x, spin, angles, rng)
    w = inv*left.conj()*right
    if norm_only:
        return np.array([w.mean()])
    r = np.linalg.norm(x-(state.mass @ x)[:, None], axis=2)
    j0 = np.sinc(r[:, :, None]*grid/np.pi)
    f = (j0[:, :6].sum(axis=1)*ge[0]+j0[:, 6:].sum(axis=1)*ge[1])/6
    return np.r_[w.mean(), w@f/len(w)]


def replica(job):
    args, index = job
    bank = Radials()
    bank.max_radius = max(row[0][-1] for rows in bank.tables.values() for row in rows)
    state = ValidationState(args.isotope, read("corr-variants-states")["states"][args.isotope], bank)
    mixture = DirectMixture(state)
    tensors = lab_tensors(bank.m04)
    for coarse, fine in zip(tensors, lab_tensors(bank.m04, 6)):
        np.testing.assert_allclose(coarse, fine, atol=1e-13)
    is_li = args.isotope == "6Li"
    if not is_li and not args.norm_only:
        grid = np.arange(121)*.025
        fold = read("he4-ff-model")["grid"]
        ge = [np.interp(grid**2, np.arange(fold["count"])*fold["q2_step_fm2"], fold[k])
              for k in ("GEp_free", "GEn_free")]
    else:
        grid, ge = None, None
    variants = ("identity",) if args.norm_only else ("identity", *VARIANTS)
    sums = {v: [] for v in variants}
    for i in range(index, args.blocks, 8):
        coord_seed, angle_seed, path_seed = np.random.SeedSequence([args.seed, i]).generate_state(3)
        sample = mixture.draw(args.batch, np.random.default_rng(coord_seed), sum_spin=is_li)
        angles = relative_angles(args.batch, int(angle_seed))
        for v in variants:
            rng = np.random.default_rng(path_seed)
            if is_li:
                b = lithium(state, bank, v, sample, angles, tensors, rng, args.norm_only)
            else:
                b = carbon(state, bank, v, sample, angles, grid, ge, rng, args.norm_only)
            sums[v].append(b)
    print("finished independent replicate", index, flush=True)
    return {v: np.mean(b, axis=0) for v, b in sums.items()}, peak_rss_mib()


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("isotope", choices=("6Li", "12C"))
    p.add_argument("out", type=Path)
    p.add_argument("--blocks", type=int, required=True)
    p.add_argument("--batch", type=int, required=True)
    p.add_argument("--seed", type=int, required=True)
    p.add_argument("--workers", type=int, choices=range(1, 9), default=1)
    p.add_argument("--norm-only", action="store_true")
    args = p.parse_args()
    if args.blocks % 8 or args.batch < 32:
        p.error("need a multiple of eight blocks and at least 32 samples per block")
    start = time.monotonic()
    bank = Radials()
    state = ValidationState(args.isotope, read("corr-variants-states")["states"][args.isotope], bank)
    ref = [overlap_integral(state, bank, *composite_grid(k)) for k in (4, 8)]
    out = {"state": args.isotope, "reference_norm": ref, "seed": args.seed, "workers": args.workers,
           "blocks": args.blocks, "batch": args.batch, "norm_only": args.norm_only,
           "host": socket.gethostname(), "variants": {}}
    if args.isotope == "12C" and not args.norm_only:
        out["q_fm_inverse"] = (np.arange(121)*.025).tolist()
    jobs = [(args, i) for i in range(8)]
    if args.workers == 1:
        reps = list(map(replica, jobs))
    else:
        with multiprocessing.get_context("spawn").Pool(args.workers) as pool:
            reps = pool.map(replica, jobs)
    for v in reps[0][0]:
        b = np.array([values[v] for values, _ in reps])
        out["variants"][v] = {"real": b.real.tolist(), "imag": b.imag.tolist()}
    out.update(wall_s=time.monotonic()-start, parent_peak_rss_MiB=peak_rss_mib(),
               max_worker_peak_rss_MiB=max(rss for _, rss in reps))
    args.out.write_text(json.dumps(out, indent=2, allow_nan=False)+"\n")


if __name__ == "__main__":
    main()
