#!/usr/bin/env python3
"""Export the pinned M04 alpha state and its signed one-body charge form factor."""

import argparse
import json
import platform
import resource
import socket
import sys
import time
from pathlib import Path
from textwrap import dedent

import numpy as np

import trinucleon_ff as ff
import trinucleon_ff_locv as locv


SHA_LOCV = "f62b149721e1eb806b9735f5e27ce9626d6fa95d1c90baf9908d4a615a375dbc"
REPORTED_ENERGY = -28.243249
GRID_STEP = 0.05
GRID_COUNT = 601
MAT_NAMES = ("N", "H_base", "V_LS", "rp2", "I_Lambda")


def export_alpha(m04, path):
    """Run the exact M04 main() setup and 1×1 alpha solve, capturing its inputs and state."""
    scope = vars(m04).copy()
    source = path.read_text().splitlines(keepends=True)
    capture = {}

    def solve_hw(*args):
        mats, (z, n) = args[:-2], args[-2:]
        energy, radius, vls, ilam, hw = locv.export_hw(m04.solve_hw_spectrum, mats, z, n)
        capture.update(mats=mats, hw=hw, energy=energy, radius=radius, vls=vls, ilam=ilam)
        return energy, radius, vls, ilam

    scope["solve_hw_spectrum"] = solve_hw
    for start, end in ((1713, 1719), (1725, 1726), (1764, 1766), (1791, 1796)):
        code = "\n" * (start - 1) + dedent("".join(source[start - 1:end]))
        exec(compile(code, str(path), "exec"), scope)
    return scope["c4"], capture


def point_kernel(cfg, q, vectors, shift=0.0):
    """LOCV kernel reduced to M04's one configuration of coincident co-width 0s packets."""
    zp, bp, sp, zn, bn, sn, cp, cn = cfg[:8]
    centers, widths = np.concatenate((zp, zn)), np.concatenate((bp, bn))
    if np.any(centers.imag) or np.any(centers != centers[0]) or np.any(widths != widths[0]):
        raise ValueError("This kernel requires the pinned alpha's coincident co-width packets")

    # Every same-species assignment has the same spatial factor. The signed sum is
    # therefore just the product of the two canonical-spin overlap determinants.
    overlap = 1.0 + 0j
    for spin, canonical in ((sp, cp), (sn, cn)):
        orbitals = canonical.T @ spin
        overlap *= np.linalg.det(orbitals.conj() @ orbitals.T)
    variance = (vectors**2) @ (widths**2 / 2)
    mean = np.linalg.norm(vectors @ (centers.real + shift), axis=-1)
    points = overlap * np.exp(-0.5 * q[:, None]**2 * variance)
    points *= np.sinc(q[:, None] * mean / np.pi)
    return overlap, np.stack((points[:, :2].sum(axis=1), points[:, 2:].sum(axis=1)), axis=1)


def evaluate(m04, cfg, captured, ge, kelly, moments):
    overlap_m04, _, _, rp2_mat, _ = captured["mats"]
    c = captured["hw"]["c_st"]
    norm = (c.conj() @ overlap_m04 @ c).real
    np.testing.assert_allclose(norm, 1, atol=1e-12, rtol=0)

    masses = np.repeat([m04.M_P, m04.M_N], 2)
    vp, vn = ff.species_vectors(np.eye(4), masses, m04.M_P)
    vectors = np.array(vp + vn)
    q2 = np.concatenate((ff.CHECK_Q2, np.arange(GRID_COUNT) * GRID_STEP))
    q = np.sqrt(q2)
    overlap, points = point_kernel(cfg, q, vectors)
    shift = np.array([1.7, -0.9, 2.3])
    ov_shift, points_shift = point_kernel(cfg, q, vectors, shift)
    _, points_lab = point_kernel(cfg, q, np.eye(4))
    _, points_lab_shift = point_kernel(cfg, q, np.eye(4), shift)
    translation_delta = max(abs(overlap - ov_shift), float(np.max(np.abs(points - points_shift))))
    lab_delta = float(np.max(np.abs(points_lab - points_lab_shift)))
    np.testing.assert_allclose(overlap, overlap_m04[0, 0], atol=1e-12, rtol=0)
    np.testing.assert_allclose(points[0], 2 * overlap_m04[0, 0], atol=1e-12, rtol=0)
    assert translation_delta < 1e-12 < lab_delta

    species = (points * abs(c[0])**2).real / norm
    ge_free = np.array([ge(k) for k in q])
    charge = np.array([ff.charge_ff(k, *pn, 2, g) for k, pn, g in zip(q, species, ge_free)])
    radius2 = ff.slope_r2(ff.CHECK_Q2[:4], charge[:4])
    rp2 = (c.conj() @ rp2_mat @ c).real / norm
    radius2_independent = rp2 + moments["re2_p_bare"] + moments["re2_n_bare"]
    assert abs(charge[0] - 1) < 1e-6
    assert abs(radius2 / radius2_independent - 1) < 0.005

    var = np.concatenate((cfg[1], cfg[4]))**2 / 2
    mass_fraction = masses / masses.sum()
    selected = slice(len(ff.CHECK_Q2), None)
    ge_kelly = np.array([kelly(k) for k in q[selected]])
    return {
        "state": {
            "J": 0, "parity": 1, "Z": 2, "N": 2,
            "config": locv.export_config(cfg),
            "mats": {k: locv.complex_data(m) for k, m in zip(MAT_NAMES, captured["mats"])},
            "c_gs": locv.complex_data(c),
            "active": captured["hw"]["act"].tolist(),
            "normalized_overlap_eigenvalues": captured["hw"]["ev"].tolist(),
            "kept_mask": captured["hw"]["kp"].tolist(),
            "energy_m04_mev": captured["energy"],
            "energy_reported_mev": REPORTED_ENERGY,
            "energy_matches_at_1kev": round(captured["energy"], 3) == round(REPORTED_ENERGY, 3),
            "r_ch_m04_fm": captured["radius"], "v_ls_m04_mev": captured["vls"],
            "i_lambda_m04": captured["ilam"],
            "primitive_cm_variance_fm2": float(var @ mass_fraction**2),
            "primitive_cm_intrinsic_covariance_fm2": ((var * mass_fraction) @ vectors.T).tolist(),
        },
        "checks": {
            "norm_cSc": float(norm), "F0": float(charge[0]),
            "r2_point_p_m04_fm2": float(rp2),
            "r2_ch_independent_fm2": float(radius2_independent),
            "r2_ch_slope_fm2": float(radius2),
            "overlap_m04_abs_delta": float(abs(overlap - overlap_m04[0, 0])),
            "F0_species_matrix_max_abs_delta": float(np.max(np.abs(points[0] - 2 * overlap_m04[0, 0]))),
            "shift_fm": shift.tolist(),
            "shift_intrinsic_kernel_max_abs_delta": translation_delta,
            "shift_laboratory_kernel_max_abs_delta": lab_delta,
        },
        "grid": {
            "q2_start_fm2": 0.0, "q2_step_fm2": GRID_STEP, "count": GRID_COUNT,
            "F_primary": charge[selected].tolist(),
            "point_p": (species[selected, 0] / 2).tolist(),
            "point_n": (species[selected, 1] / 2).tolist(),
            "GEp_free": ge_free[selected, 0].tolist(), "GEn_free": ge_free[selected, 1].tolist(),
            "GEp_kelly": ge_kelly[:, 0].tolist(), "GEn_kelly": ge_kelly[:, 1].tolist(),
        },
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ng", required=True, type=Path)
    parser.add_argument("--out", required=True, type=Path)
    args = parser.parse_args()
    start = time.perf_counter()
    if ff.sha256(ff.__file__) != locv.SHA_OPERATOR or ff.sha256(locv.__file__) != SHA_LOCV:
        raise SystemExit("Frozen A=3 operator or basis adapter hash mismatch")
    m04_path = args.ng / locv.F_M04
    m04 = ff.load(m04_path, "m04", locv.SHA_M04)
    m01 = ff.load(args.ng / ff.F_M01, "m01", ff.SHA_M01)
    cfg, state = export_alpha(m04, m04_path)
    ge, kelly, moments = ff.build_m01_sachs(m01)
    result = evaluate(m04, cfg, state, ge, kelly, moments)
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    result.update(wavefunction_pin=locv.PIN, nucleon=moments, sha256={
        locv.F_M04: locv.SHA_M04, ff.F_M01: ff.SHA_M01, "trinucleon_ff.py": locv.SHA_OPERATOR,
        "trinucleon_ff_locv.py": SHA_LOCV, Path(__file__).name: ff.sha256(__file__),
    }, run={
        "host": socket.gethostname(), "platform": platform.platform(), "python": sys.version.split()[0],
        "numpy": np.__version__, "wall_s": round(time.perf_counter() - start, 3),
        "peak_rss_mib": round(rss / (2**20 if sys.platform == "darwin" else 2**10), 1),
    })
    args.out.write_text(json.dumps(result, indent=1, allow_nan=False) + "\n")
    print(result["run"])
    print(f"M04 E = {state['energy']:.9f} MeV")
    print(result["checks"])


if __name__ == "__main__":
    main()
