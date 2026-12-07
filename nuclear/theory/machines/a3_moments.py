#!/usr/bin/env python3
"""Raw IA magnetic moments on the two frozen A=3 state exports."""
import argparse
import json
import os
from pathlib import Path
import platform
import socket
import time

import numpy as np

import a3_moments_locv as locv
import gt_matrix as gt
from m05final_common import ROOT, peak_rss_mib
import trinucleon_ff as ff


G_SPIN = np.array([5.5856946893, -3.82608552])


def orbital_d(inv, al, ar, right_width, xi_l, xi_r, u, v):
    """<D_left|l_z|D_right>/I0 per matrix entry, with global D vectors al and ar."""
    deriv = right_width @ u
    lab = np.einsum("im,ijmn,jn->ij", al, inv, ar)
    ly = np.einsum("im,ijmn,n->ij", al, inv, v)
    yr = np.einsum("m,ijmn,jn->ij", v, inv, ar)
    lz = np.einsum("im,ijmn,jn->ij", al, inv, deriv)
    zr = np.einsum("jm,ijmn,jn->ij", deriv, inv, ar)
    angular = (np.einsum("ids,jds->ij", xi_l[:, 0].conj(), xi_r[:, 1])
               - np.einsum("ids,jds->ij", xi_l[:, 1].conj(), xi_r[:, 0]))
    # -i times the derivative on the polynomial, +i on the Gaussian.
    return 4j * lab * angular * (ly * zr - lz * yr - ly * (ar @ u))


def m03_sector(m03, cap, d_wave):
    u, masses = cap["args"][:2]
    proton = masses == m03.M_P
    relative = u - (u @ (masses / masses.sum()))[:, None]
    sigma_z = np.array(m03.build_spin_algebra(3))[:, 2] / 2
    spin_operators = np.stack([sigma_z[proton].sum(axis=0), sigma_z[~proton].sum(axis=0)])
    spin_quartet = sum(m03.qubit_swap(3, i, j) for i, j in ((0, 1), (0, 2), (1, 2))) / 3
    spatial_perms = [(sign, u[:, perm] @ u.T) for perm, sign in locv.SPATIAL_PERMS]
    terms = list(gt.projected_terms(cap, d_wave))
    values = np.zeros(8, complex)  # norm, quartet, S_p/n, L_p/n, spatial [3]/[111]
    for cl, left, sl, al in terms:
        s_l = sl.conj().reshape(len(cl), -1)
        for cr, right, sr, ar in terms:
            weights = cl.conj()[:, None] * cr
            inv, det = m03.inv_det_sym(left[:, None] + right[None, :])
            amp = weights * ((2*np.pi)**2 / det)**1.5
            geom = 2 * np.einsum("im,ijmn,jn->ij", al, inv, ar)**2 if d_wave else 1
            spin = s_l @ sr.reshape(len(cr), -1).T
            values[0] += np.sum(amp * geom * spin)
            for k, op in enumerate([spin_quartet, *spin_operators], 1):
                spin_op = s_l @ (sr @ op.T).reshape(len(cr), -1).T
                values[k] += np.sum(amp * geom * spin_op)
            if d_wave:
                for i in range(3):
                    orbital = orbital_d(inv, al, ar, right, sl, sr, u[:, i], relative[:, i])
                    values[4 if proton[i] else 5] += np.sum(amp * orbital)
            else:
                for sign, perm in spatial_perms:
                    # Only the coordinates are permuted; the spin labels stay fixed.
                    _, perm_det = m03.inv_det_sym(left[:, None] + perm.T @ right[None, :] @ perm)
                    overlap = np.sum(weights * ((2*np.pi)**2 / perm_det)**1.5 * spin) / 6
                    values[6:] += overlap * np.array([1, sign])
    np.testing.assert_allclose(values.imag, 0, atol=1e-8, rtol=0)
    return values.real


def probabilities(values):
    np.testing.assert_array_less(-1e-8, list(values.values()))
    np.testing.assert_allclose(sum(values.values()), 1, atol=1e-8, rtol=0)
    return values


def moment(spin, orbital):
    return {"S_z_pn": spin.tolist(), "L_z_pn": orbital.tolist(),
            "spin_mu_N_pn": (G_SPIN * spin).tolist(), "orbital_mu_N_pn": [orbital[0], 0.0],
            "mu_mu_N": G_SPIN @ spin + orbital[0]}


def evaluate_m03(m03, cap):
    p_odd = cap["args"][1][-1] == m03.M_P
    u, masses, s_basis, _, perms = cap["args"][:5]
    singlet = s_basis[0]
    n0 = ((2*np.pi)**2 / np.linalg.det(2*singlet["A"]))**1.5
    fixture = {"args": (u, masses, [singlet], [], perms), "c_gs": np.array([n0**-0.5])}
    fixture_terms = m03_sector(m03, fixture, False)
    fixture_mu = moment(fixture_terms[2:4] / fixture_terms[0], fixture_terms[4:6])["mu_mu_N"]
    np.testing.assert_allclose(fixture_mu, G_SPIN[0 if p_odd else 1] / 2, atol=1e-8, rtol=0)

    s, d = (m03_sector(m03, cap, d_wave) for d_wave in (False, True))
    norm = s[0] + d[0]
    expected = cap["c_gs"] @ cap["mats"][0] @ cap["c_gs"]
    np.testing.assert_allclose(norm, expected, atol=1e-7, rtol=0)
    np.testing.assert_allclose([s[1], d[1] - d[0]], 0, atol=1e-8, rtol=0)
    obs = (s + d) / norm
    jz = obs[2:6].sum()
    np.testing.assert_allclose(jz, 0.5, atol=1e-7, rtol=0)
    prob = probabilities({"S": obs[6], "S_prime": (s[0] - s[6] - s[7]) / norm,
                          "S_antisymmetric": obs[7], "D": d[0] / norm})
    return dict(moment(obs[2:4], obs[4:6]), probabilities=prob, J_z=jz,
                energy_MeV=cap["e"], norm=norm, norm_error=abs(norm - expected),
                S_D_quartet_weights=(np.array([s[1], d[1]]) / norm).tolist(),
                pure_S_fixture_mu_mu_N=fixture_mu)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    start = time.perf_counter()
    ng = Path(ROOT) / "repos/asymmetric-tensor/Nuclear Geometry"
    m03 = ff.load(ng / ff.F_M03, "m03", ff.SHA_M03)
    caps, *_ = ff.capture_m03_trinucleons(m03)
    m03_states = {name: evaluate_m03(m03, cap) for name, cap in caps.items()}
    m04_source, m04_states = locv.evaluate(ng, G_SPIN, moment, probabilities)
    result = {
        "operator": {"g_spin_pn": G_SPIN.tolist(), "g_orbital_pn": [1, 0]},
        "M03": {"pin": ff.PIN, "source_sha256": ff.SHA_M03, "isotopes": m03_states},
        "M04": dict(m04_source, isotopes=m04_states),
        "run": {"host": socket.gethostname(), "python": platform.python_version(),
                "numpy": np.__version__, "wall_s": time.perf_counter() - start,
                "peak_rss_MiB": peak_rss_mib(), "blas_threads": os.environ.get("OPENBLAS_NUM_THREADS")},
    }
    args.out.write_text(json.dumps(result, indent=2, allow_nan=False) + "\n")


if __name__ == "__main__":
    main()
