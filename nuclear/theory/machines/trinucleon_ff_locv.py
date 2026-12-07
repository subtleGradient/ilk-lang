#!/usr/bin/env python3
"""Export the pinned M04 A=3 states and evaluate the frozen intrinsic charge operator."""

import argparse
import json
import platform
import resource
import socket
import sys
import time
from pathlib import Path
from textwrap import dedent
from types import SimpleNamespace

import numpy as np

import trinucleon_ff as ff


PIN = "03af72a68c705d12448070b69044686253d787eb"
F_M04 = "trefoil_04_part2_quantum_gcm_z3_to_z7.py"
SHA_M04 = "7d8d41dd90788d25c5709f00ed635a2996aa0190c2a3ebb18595f24c7285582f"
SHA_OPERATOR = "14eeb34eba96785ee716c14baefac364c5957ede92486f897fe0383810df6d3e"
REPORTED_E = {"3H": -8.287, "3He": -7.419}


def export_axial_path(m04, path):
    """Execute the exact A=3 setup and nested builder from M04 main(), skipping other nuclei."""
    source = path.read_text().splitlines(keepends=True)
    scope = vars(m04).copy()
    for start, end in ((1713, 1719), (1725, 1725), (1764, 1766), (1913, 1952), (1959, 1965)):
        code = "\n" * (start - 1) + dedent("".join(source[start - 1:end]))
        exec(compile(code, str(path), "exec"), scope)
    return scope


def export_hw(solve, mats, z, n):
    """Read c_st at the return of M04's unmodified solve; no second eigenproblem."""
    previous = sys.getprofile()
    state = {}

    def capture(frame, event, result):
        if event == "return" and result is not None and frame.f_code is solve.__code__:
            state.update({key: frame.f_locals[key] for key in ("c_st", "act", "ev", "kp")})

    sys.setprofile(capture)
    try:
        energy, radius, vls, ilam = solve(*mats, z, n)
    finally:
        sys.setprofile(previous)
    return energy, radius, vls, ilam, state


def point_kernels(m04, left, right, euler, q, vectors, shift=0.0):
    """Overlap and sum_i <j0(q|v_i.r|)> kernels for individual Euler points.

    Expand the two same-species determinants in primitive assignments. A
    product of matched packets gives independent isotropic Gaussians in r_i
    with means mu_i and per-axis variances sigma_i. For any v the angular
    average of the characteristic function is
    exp(-q² sum_i v_i² sigma_i / 2) sinc(q |sum_i v_i mu_i| / pi).
    With sum_i v_i = 0 the CM integral is exact, including mixed-width terms.
    """
    lp, bp, sp, ln, bn, sn, cp, cn = left[:8]
    rp, brp, srp, rn, brn, srn, crp, crn = right[:8]
    rp, srp, rn, srn = m04.batch_euler_states(rp, srp, rn, srn, *euler)
    centers_l = np.concatenate([lp, ln])
    centers_r = np.concatenate([rp, rn], axis=1)
    if np.any(centers_l.imag) or np.any(centers_r.imag):
        raise ValueError("The pinned A=3 kernel requires real packet centers")
    centers_l = centers_l.real + shift
    centers_r = centers_r.real + shift
    widths_l = np.concatenate([bp, bn])
    widths_r = np.concatenate([brp, brn])
    spins_l = np.concatenate([sp, sn])
    spins_r = np.concatenate([srp, srn], axis=1)
    # Each canonicalization multiplies the primitive determinant by det(C).
    canonical = np.conj(np.linalg.det(cp) * np.linalg.det(cn)) * np.linalg.det(crp) * np.linalg.det(crn)
    swap = [1, 0, 2] if len(lp) == 2 else [0, 2, 1]
    overlap = np.zeros(len(rp), complex)
    points = np.zeros((len(rp), len(q), len(vectors)), complex)
    for sign, perm in ((1, [0, 1, 2]), (-1, swap)):
        wr = widths_r[perm]
        rr = centers_r[:, perm]
        ss = widths_l**2 + wr**2
        variance = widths_l**2 * wr**2 / ss
        mean = (wr[:, None]**2 * centers_l + widths_l[:, None]**2 * rr) / ss[:, None]
        delta2 = np.sum((centers_l - rr)**2, axis=-1)
        spin = np.einsum("is,eis->ei", spins_l.conj(), spins_r[:, perm])
        amp = sign * canonical * np.prod(
            spin * (2 * widths_l * wr / ss)**1.5 * np.exp(-delta2 / (2 * ss)), axis=1
        )
        intrinsic_var = vectors**2 @ variance
        intrinsic_mean = np.linalg.norm(np.einsum("vi,eic->evc", vectors, mean), axis=-1)
        points += (amp[:, None, None] * np.exp(-0.5 * q[:, None]**2 * intrinsic_var) *
                   np.sinc(q[None, :, None] * intrinsic_mean[:, None, :] / np.pi))
        overlap += amp
    z = len(lp)
    return overlap, np.stack([points[:, :, :z].sum(axis=-1), points[:, :, z:].sum(axis=-1)])


def complex_data(array):
    return {"real": array.real.tolist(), "imag": array.imag.tolist()}


def export_config(cfg):
    return {key: complex_data(value) if np.iscomplexobj(value) else value.tolist()
            for key, value in zip(("zp", "bp", "spp", "zn", "bn", "spn", "cp", "cn"), cfg[:8])}


def evaluate_isotope(m04, m03_bank, scope, raw_configs, z, n, ge, kelly, moments):
    mats, = scope["run_ax_z3"](raw_configs, [(0.5, m04.wigner_d12_12, +1)])
    energy, radius, vls, ilam, hw = export_hw(m04.solve_hw_spectrum, mats, z, n)
    eng = scope["eng"]
    configs = [eng.prep_config(*raw) for raw in raw_configs]
    euler = tuple(scope[key] for key in ("av_ax", "bv_ax", "av_ax", "pv_ax"))
    weights = scope["wv_ax"] * m04.wigner_d12_12(euler[1])
    ncfg = len(configs)
    masses = np.array([m04.M_P] * z + [m04.M_N] * n)
    vp, vn = ff.species_vectors(np.eye(z + n), masses, m04.M_P)
    vectors = np.array(vp + vn)

    # Same M03 Lambda_p diagnostic operator: sum over pairs with 0, 1/Z or 2/Z
    # for nn, pn or pp. M04 exposes the same Gaussian pair integrals in r2_ilam_cov.
    _, _, al5, fits, _ = m03_bank
    lam_fits = SimpleNamespace(al5=al5, fits={
        "l_pp": (2 / z) * fits["l_pp"], "l_pn": fits["l_pn"] / z, "l_nn": 0 * fits["l_nn"],
    })
    lam_matrix = np.zeros((ncfg, ncfg), complex)
    for i, left in enumerate(configs):
        for j, right in enumerate(configs[i:], i):
            _, lk = m04.r2_ilam_cov(lam_fits, left, right, *euler)
            lam_matrix[i, j] = weights @ lk
            if i != j:
                lam_matrix[j, i] = lam_matrix[i, j].conjugate()

    c = hw["c_st"]
    norm = float(np.real(c.conj() @ mats[0] @ c))
    np.testing.assert_allclose(norm, 1, atol=1e-12, rtol=0)
    lam = float(np.real(c.conj() @ lam_matrix @ c)) / norm

    q_check = np.sqrt(ff.CHECK_Q2)
    q_rows = np.sqrt(ff.ROWS_Q2)
    q_all = np.concatenate([q_check, q_rows, q_rows * np.sqrt(max(1 - lam, 0))])
    overlap = np.zeros((ncfg, ncfg), complex)
    point_mats = np.zeros((2, len(q_all), ncfg, ncfg), complex)
    shift = np.array([1.7, -0.9, 2.3])
    shift_error, lab_shift = 0.0, 0.0
    for i, left in enumerate(configs):
        for j, right in enumerate(configs[i:], i):
            ov, pt = point_kernels(m04, left, right, euler, q_all, vectors)
            ov_shift, pt_shift = point_kernels(m04, left, right, euler, q_check, vectors, shift)
            shift_error = max(shift_error, float(np.max(np.abs(ov - ov_shift))),
                              float(np.max(np.abs(pt[:, :, :len(q_check)] - pt_shift))))
            # Positive control: leaving the observable in raw laboratory coordinates
            # should make it sensitive to the origin of the same translated packets.
            _, lab = point_kernels(m04, left, right, euler, q_check[-1:], np.eye(z + n))
            _, lab_shifted = point_kernels(
                m04, left, right, euler, q_check[-1:], np.eye(z + n), shift
            )
            lab_shift = max(lab_shift, float(np.max(np.abs(lab - lab_shifted))))
            overlap[i, j] = weights @ ov
            point_mats[:, :, i, j] = weights @ pt
            if i != j:
                overlap[j, i] = overlap[i, j].conjugate()
                point_mats[:, :, j, i] = point_mats[:, :, i, j].conjugate()
    np.testing.assert_allclose(overlap, mats[0], atol=1e-12, rtol=0)
    np.testing.assert_allclose(point_mats[:, 0], np.array([z, n])[:, None, None] * mats[0],
                               atol=1e-12, rtol=0)
    assert shift_error < 1e-12 < lab_shift, (shift_error, lab_shift)
    sp, sn = np.einsum("i,sqij,j->sq", c.conj(), point_mats, c).real / norm
    f_check = [ff.charge_ff(q, pp, pn, z, ge(q)) for q, pp, pn in zip(q_check, sp, sn)]
    r2_slope = float(ff.slope_r2(ff.CHECK_Q2[:4], f_check[:4]))
    rp2 = float(np.real(c.conj() @ mats[3] @ c)) / norm
    r2_indep = rp2 + moments["re2_p_bare"] + (n / z) * moments["re2_n_bare"]
    assert abs(f_check[0] - 1) < 1e-6
    assert abs(r2_slope / r2_indep - 1) < 0.005

    # Nonzero Cov(R_cm, r_i-R_cm) in a primitive diagonal Gaussian precludes
    # factorization of that mode; differing CM variances also preclude one
    # common CM Gaussian per GCM superposition.
    mass_fraction = masses / masses.sum()
    widths = np.array([np.concatenate([cfg[1], cfg[4]]) for cfg in configs])
    var = widths**2 / 2
    cm_var = var @ mass_fraction**2
    cm_cov = (var * mass_fraction) @ vectors.T
    rows = []
    for k, q in enumerate(q_rows):
        i = k + len(q_check)
        j = i + len(q_rows)
        g_free, g_kelly = ge(q), kelly(q)
        rows.append({
            "q2_fm2": ff.ROWS_Q2[k], "q_fm": float(q),
            "point_p": float(sp[i] / z), "point_n": float(sn[i] / n),
            "GEp_free": g_free[0], "GEn_free": g_free[1],
            "GEp_kelly": g_kelly[0], "GEn_kelly": g_kelly[1],
            "F_primary": float(ff.charge_ff(q, sp[i], sn[i], z, g_free)),
            "diag_F_contract_p": float(ff.charge_ff(q, sp[j], sn[i], z, g_free)),
            "diag_F_contract_pn": float(ff.charge_ff(q, sp[j], sn[j], z, g_free)),
            "diag_F_model_kelly": float(ff.charge_ff(q, sp[i], sn[i], z, g_kelly)),
        })
    return {
        "Z": z, "N": n, "E_m04": energy, "r_ch_m04": radius, "V_LS_m04": vls, "I_Lambda_m04": ilam,
        "lambda_m03_operator": lam, "norm_cSc": norm, "F0": float(f_check[0]),
        "r2_point_p_m04": rp2, "r2_ch_independent": r2_indep, "r2_ch_slope": r2_slope,
        "r_ch_slope": r2_slope**0.5,
        "overlap_m04_max_abs_delta": float(np.max(np.abs(overlap - mats[0]))),
        "F0_species_matrix_max_abs_delta": float(
            np.max(np.abs(point_mats[:, 0] - np.array([z, n])[:, None, None] * mats[0]))
        ),
        "shift_fm": shift.tolist(), "shift_intrinsic_kernel_max_abs_delta": shift_error,
        "shift_laboratory_kernel_max_abs_delta": lab_shift,
        "primitive_cm_variance_fm2": cm_var.tolist(),
        "primitive_cm_intrinsic_cov_max_abs_fm2": np.max(np.abs(cm_cov), axis=1).tolist(),
        "state": {
            "cfgs": [export_config(cfg) for cfg in configs], "c_gs": complex_data(c),
            "active": hw["act"].tolist(), "normalized_overlap_eigenvalues": hw["ev"].tolist(),
            "kept_mask": hw["kp"].tolist(),
            "mats": {k: complex_data(mat) for k, mat in zip(("N", "H_base", "V_LS", "rp2", "I_Lambda"), mats)},
        },
        "rows": rows,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ng", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    start = time.perf_counter()
    if ff.sha256(ff.__file__) != SHA_OPERATOR:
        raise SystemExit("Frozen trinucleon_ff.py hash mismatch")
    m04_path = args.ng / F_M04
    m04 = ff.load(m04_path, "m04", SHA_M04)
    m01 = ff.load(args.ng / ff.F_M01, "m01", ff.SHA_M01)
    m03 = ff.load(args.ng / ff.F_M03, "m03", ff.SHA_M03)
    scope = export_axial_path(m04, m04_path)
    ge, kelly, moments = ff.build_m01_sachs(m01)
    bank = m03.unpack_step12_bank()
    isotopes = {
        name: evaluate_isotope(m04, bank, scope, scope[raw], z, n, ge, kelly, moments)
        for name, raw, z, n in (("3H", "cfgs_3h", 1, 2), ("3He", "cfgs_3he", 2, 1))
    }
    for name, iso in isotopes.items():
        iso["NG_reported_E"] = REPORTED_E[name]
        iso["reproduces_NG_E_at_1keV_rounding"] = round(iso["E_m04"], 3) == REPORTED_E[name]
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    run = {"host": socket.gethostname(), "platform": platform.platform(),
           "python": sys.version.split()[0], "numpy": np.__version__,
           "wall_s": round(time.perf_counter() - start, 2),
           "peak_rss_mib": round(rss / (2**20 if sys.platform == "darwin" else 2**10), 1)}
    result = {
        "wavefunction_pin": PIN, "sha256": {
            F_M04: SHA_M04, ff.F_M01: ff.SHA_M01, ff.F_M03: ff.SHA_M03,
            "trinucleon_ff.py": SHA_OPERATOR, Path(__file__).name: ff.sha256(__file__),
        },
        "nucleon": moments, "run": run,
        "m04_axial_projection": {
            "J": 0.5, "K": 0.5, "parity": 1, "beta_rad": scope["bv_ax"].tolist(),
            "parities": scope["pv_ax"].tolist(),
            "weights": (scope["wv_ax"] * m04.wigner_d12_12(scope["bv_ax"])).tolist(),
            "d0_3s1_fm": scope["eng"].d0_3s1, "sig_a0": scope["sig_a0"],
        },
        "isotopes": isotopes,
    }
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(result, indent=1, allow_nan=False) + "\n")
    print(json.dumps(run))
    for name, iso in isotopes.items():
        print(name, {k: v for k, v in iso.items() if k not in ("rows", "state")})


if __name__ == "__main__":
    main()
