#!/usr/bin/env python3
"""Tritium impulse GT, from M03's two independently solved ground states."""
import argparse
import json
from pathlib import Path
import platform
import socket
import time

import numpy as np

import trinucleon_ff as ff
from m05final_common import ROOT, peak_rss_mib


def projected_terms(cap, d_wave):
    """Expand c.A01|basis> explicitly on BOTH sides of a changing-charge operator."""
    _, _, s_basis, d_basis, permutations = cap["args"][:5]
    basis = d_basis if d_wave else s_basis
    coef = cap["c_gs"][len(s_basis):] if d_wave else cap["c_gs"][:len(s_basis)]
    a = np.array([b["A"] for b in basis])
    spin = np.array([b["Xi"] if d_wave else b["chi"] for b in basis])
    vectors = np.array([b["a"] for b in basis]) if d_wave else None
    for sign, p, spin_perm in permutations:
        yield (sign * coef / len(permutations), p.T @ a @ p,
               spin @ spin_perm.T, vectors @ p if d_wave else None)


def blocks(m03, initial, final, d_wave):
    """Integrate F and GT_z. Basis convention: both like particles first."""
    u = initial["args"][0]
    np.testing.assert_array_equal(u, final["args"][0])
    sigmas = m03.build_spin_algebra(3)
    result = np.zeros(2, dtype=complex)
    for active in (0, 1):
        # Flip 'active'; exchange its unflipped partner with the odd particle,
        # leaving an ordered daughter. Every such relabeling is an odd permutation.
        order = np.arange(3)
        spectator = 1 - active
        order[[spectator, 2]] = order[[2, spectator]]
        p = u[:, order] @ u.T
        swap = m03.qubit_swap(3, spectator, 2)
        for ci, ai, si, vi in projected_terms(initial, d_wave):
            ai = p.T @ ai @ p
            si_f = si @ swap.T
            si_gt = (si @ sigmas[active][2].T) @ swap.T
            for cf, af, sf, vf in projected_terms(final, d_wave):
                inv, det = m03.inv_det_sym(af[:, None] + ai[None, :])
                geom = ((2 * np.pi)**2 / det)**1.5
                if d_wave:
                    # Wick's two cross-pairings survive for traceless Xi.
                    geom *= 2 * np.einsum("im,ijmn,jn->ij", vf, inv, vi @ p)**2
                weights = cf.conj()[:, None] * ci * geom
                for j, right in enumerate((si_f, si_gt)):
                    sp = sf.conj().reshape(len(sf), -1) @ right.reshape(len(si), -1).T
                    result[j] -= np.sum(weights * sp)
    return result


def evaluate(m03, caps):
    initial, final = caps["3H"], caps["3He"]
    norms = {name: float(cap["c_gs"] @ cap["mats"][0] @ cap["c_gs"])
             for name, cap in caps.items()}
    np.testing.assert_allclose(list(norms.values()), 1, atol=1e-6, rtol=0)
    # A unit-normalized isotropic Gaussian with the M03 singlet spinor.
    args = initial["args"]
    s = args[2][0]
    scalar_norm = ((2*np.pi)**2 / np.linalg.det(2*s["A"]))**1.5
    test = {"args": (*args[:2], [s], [], args[4]), "c_gs": np.array([scalar_norm**-0.5])}
    su4 = blocks(m03, test, test, False)
    np.testing.assert_allclose(abs(su4), 1, atol=1e-8, rtol=0)

    scale = np.sqrt(np.prod(list(norms.values())))
    vals = np.array([blocks(m03, initial, final, d) for d in (False, True)]) / scale
    back = np.array([blocks(m03, final, initial, d) for d in (False, True)]) / scale
    np.testing.assert_allclose(vals, back.conj(), atol=1e-7, rtol=0)
    np.testing.assert_allclose(vals.imag, 0, atol=1e-8)
    adjoint_error = float(np.max(abs(vals - back.conj())))
    # A simultaneous phase choice makes F positive; S and D add coherently.
    vals = vals.real * np.sign(vals[:, 0].real.sum())
    f, gt = vals.sum(axis=0)
    return {"energies_MeV": {k: v["e"] for k, v in caps.items()}, "norms": norms,
            "singlet_check_abs_F_GTz": abs(su4).tolist(),
            "adjoint_max_abs_diff": adjoint_error,
            "signed_F_GTz_by_L": dict(zip(("S", "D"), vals.tolist())),
            "F": f, "g": abs(gt), "B_GT": 3*gt**2, "reduced_squared": 6*gt**2}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    start = time.monotonic()
    path = Path(ROOT) / "repos/asymmetric-tensor/Nuclear Geometry" / ff.F_M03
    m03 = ff.load(path, "m03", ff.SHA_M03)
    caps, *_ = ff.capture_m03_trinucleons(m03)
    result = evaluate(m03, caps)
    result.update(pin=ff.PIN, m03_sha256=ff.SHA_M03, host=socket.gethostname(),
                  python=platform.python_version(), numpy=np.__version__,
                  wall_s=time.monotonic() - start, peak_rss_MiB=peak_rss_mib())
    args.out.write_text(json.dumps(result, indent=2, allow_nan=False) + "\n")


if __name__ == "__main__":
    main()
