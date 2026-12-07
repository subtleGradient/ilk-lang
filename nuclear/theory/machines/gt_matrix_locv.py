#!/usr/bin/env python3
"""Apply the same one-body tritium operator to M04's committed axial packet export."""
import argparse
import json
from pathlib import Path
import socket
import time

import numpy as np

import trinucleon_ff as ff
from m05final_common import ROOT, peak_rss_mib
from trinucleon_ff_locv import F_M04, PIN, SHA_M04


EXPORT_SHA = "6aac5012b151a4fc8c9b173da29411c1b007bc6fd9ecf2c235c2282f934554f7"


def unpack(data):
    return np.asarray(data["real"]) + 1j * np.asarray(data["imag"])


def quadrature(n):
    # Each axial |J=M=K=1/2> projector supplies d^J_MK(beta) exp(+i M alpha).
    # O_z is invariant under a common z rotation: only alpha_i-alpha_f remains.
    # Parity commutes with O_z, so P+ P+ = P+ on the ket.
    x, w = np.polynomial.legendre.leggauss(n)
    i, j, k, parity = [a.ravel() for a in np.meshgrid(
        np.arange(n), np.arange(n), np.arange(2*n), [-1, 1], indexing="ij")]
    alpha = k * np.pi / n
    bl, br = np.arccos(x[i]), np.arccos(x[j])
    zeros = np.zeros_like(bl)
    weight = (w[i] * w[j] * np.cos(bl/2) * np.cos(br/2) *
              np.exp(0.5j * alpha) / (4*n))
    return (zeros, bl, zeros, np.ones_like(bl)), (alpha, br, zeros, parity), weight


def rotated(m04, cfg, euler):
    zp, sp, zn, sn = m04.batch_euler_states(
        *(unpack(cfg[key]) for key in ("zp", "spp", "zn", "spn")), *euler)
    centers = np.concatenate([zp, zn], axis=1)
    np.testing.assert_array_equal(centers.imag, 0)
    charge = np.arange(3) < len(cfg["bp"])
    canon = np.linalg.det(unpack(cfg["cp"])) * np.linalg.det(unpack(cfg["cn"]))
    return (centers.real, np.r_[cfg["bp"], cfg["bn"]], np.concatenate([sp, sn], axis=1),
            charge, canon)


def kernel(m04, left, right, weight, charge_change):
    zl, bl, sl, pl, cl = left
    zr, br, sr, pr, cr = right
    width = bl[:, None]**2 + br**2
    spatial = ((2*bl[:, None]*br / width)**1.5 *
               np.exp(-np.sum((zl[:, :, None] - zr[:, None])**2, axis=-1) / (2*width)))
    spin = np.einsum("eis,ejs->eij", sl.conj(), sr)
    same = spatial * spin * (pl[:, None] == pr)
    if not charge_change:
        return cl.conjugate() * cr * (weight @ np.linalg.det(same))
    # Cross-charge overlap itself is singular. Cofactors, unlike inverse-overlap
    # formulas, still give the exact determinant with one n -> p insertion.
    _, minors, _ = m04.det_and_minors(same)
    factor = minors * spatial * (pl[:, None] & ~pr)
    sigma_z = np.einsum("eis,ejs->eij", sl.conj() * [1, -1], sr)
    return cl.conjugate() * cr * np.array([weight @ np.sum(factor * op, axis=(1, 2))
                                           for op in (spin, sigma_z)])


def evaluate(m04, isotopes, n):
    bra_angles, ket_angles, weight = quadrature(n)
    bra, ket, coef, norms = {}, {}, {}, {}
    mismatch = {}
    for name, iso in isotopes.items():
        st = iso["state"]
        bra[name] = [rotated(m04, cfg, bra_angles) for cfg in st["cfgs"]]
        ket[name] = [rotated(m04, cfg, ket_angles) for cfg in st["cfgs"]]
        coef[name] = unpack(st["c_gs"])
        norm = np.array([[kernel(m04, l, r, weight, False) for r in ket[name]]
                         for l in bra[name]])
        # Upstream uses half the normalized spin-1/2 projector; this common
        # factor cancels on normalizing both states. Its angular grid is coarser.
        mismatch[name] = float(abs(norm/2 - unpack(st["mats"]["N"])).max())
        norms[name] = float(np.real(coef[name].conj() @ norm @ coef[name]))
    mat = np.array([[kernel(m04, l, r, weight, True) for r in ket["3H"]] for l in bra["3He"]])
    singlet = abs(mat[0, 0])
    np.testing.assert_allclose(singlet, 1, atol=1e-8, rtol=0)
    fg = np.einsum("i,ijv,j->v", coef["3He"].conj(), mat, coef["3H"])
    fg /= np.sqrt(norms["3He"] * norms["3H"])
    np.testing.assert_allclose(fg.imag, 0, atol=1e-8)
    f, g = abs(fg)
    return {"beta_order": n, "azimuth_order": 2*n, "norms": norms,
            "max_abs_N_minus_upstream_after_scaling": mismatch,
            "singlet_check_abs_F_GTz": singlet.tolist(), "F": f, "g": g,
            "B_GT": 3*g**2, "reduced_squared": 6*g**2}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    start = time.monotonic()
    source = Path(ROOT) / "nuclear/theory/results/trinucleon-ff-locv-model.json"
    if ff.sha256(source) != EXPORT_SHA:
        raise ValueError("state export differs from commit 0156457")
    model = json.loads(source.read_text())
    m04 = ff.load(Path(ROOT) / "repos/asymmetric-tensor/Nuclear Geometry" / F_M04, "m04", SHA_M04)
    runs = [evaluate(m04, model["isotopes"], n) for n in (6, 12)]
    np.testing.assert_allclose(runs[0]["g"], runs[1]["g"], atol=1e-5, rtol=0)
    result = dict(runs[-1], coarse=runs[0], pin=PIN, state_export_sha256=EXPORT_SHA,
                  host=socket.gethostname(), wall_s=time.monotonic() - start,
                  peak_rss_MiB=peak_rss_mib())
    args.out.write_text(json.dumps(result, indent=2, allow_nan=False) + "\n")


if __name__ == "__main__":
    main()
