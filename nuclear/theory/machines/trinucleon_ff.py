#!/usr/bin/env python3
"""Calculator: elastic charge form factor |F_ch(q)| of 3H and 3He from Module 03's ground states.

Spec: FINAL.md section 1 of log/2026/12/2026-12-07-astrapair-gan-working-calculators/ (rank 1),
tasks task-nuclear-calc-trinucleon-ff-{prereg,score}. Upstream pin d2bda8d ("NG" = Nuclear
Geometry.tex at that pin, "M01"/"M03" = trefoil_01/03 scripts, byte-identical at d2bda8d and
01ada1f; the sha256 of each loaded file is asserted below).

Operator (OUR EXTENSION of NG L814, L820-823, which gives only the q -> 0 radius
r_E^2 = <x_p^2>_CM + r_Ep^2 + (N/Z)<r_E^2>_n in laboratory coordinates):

    F(q) = Z^-1 sum_i G_E^i(Q^2) < j0(q |r_i - R_cm|) >,   Q^2 = (hbar c q)^2 [GeV^2]

  * < > : M03 ground state c_gs of the antisymmetrised correlated-Gaussian basis, exactly as
    M03 L888-954 (run_a3_a4_benchmarks) builds and M03 L543-574 (solve_pocket_gevp) solves it.
    We do NOT re-type the basis: M03 is imported unmodified and its own
    build_pocket_cg_matrices / solve_pocket_gevp are wrapped to capture the inputs; c_gs is
    recomputed with a verbatim copy of L543-571 and its energy asserted equal to M03's.
  * r_i - R_cm = (u_jac[:, i] - u_cm) . x, u_cm the mass-weighted centre (M03 L931, L943).
  * uncontracted laboratory coordinates (primary). M03's proton contraction (1 - lambda)
    (M03 L940, L954) and its extension to neutrons are DIAGNOSTICS only.
  * G_E^i: M01 L507-579 build_gordon_sachs_evaluator, built as in M01 main L2648-2658 / L2228-2233
    (free proton pitch sqrt2/6 with the Laplace w_ind charge, free neutron pitch sqrt2/3),
    evaluated with dressed=False; G_E = F1 - tau F2 keeps the Foldy term. Using the FREE-nucleon
    finite-q factor inside the nucleus is ours: NG L740 changes the proton geometry in medium.
    No exchange charge, no measured radius enters.

Analytic matrix elements (ours; derived for this file). M03 basis functions are
exp(-x^T A x / 2) chi (S) and (a.x)_al (a.x)_be Xi_{al be} exp(-x^T A x / 2) (D, Xi symmetric
traceless spin tensor). With C = A_left + P^T A_right P, tau = v^T C^-1 v, I0 = ((2pi)^n/det C)^1.5,
q_ab = a^T C^-1 b, pa = a^T C^-1 v, pb = b^T C^-1 v, Q = |q|, and the direction average of
exp(i q.(v.x)) giving j0:
    S-S :  I0 <chi|chi'> exp(-Q^2 tau/2)
    D-D :  I0 M exp(-Q^2 tau/2) [2 q_ab^2 - (4/3) pa pb q_ab Q^2 + (2/15) pa^2 pb^2 Q^4]
    S-D :  0 (scalar operator, traceless spin tensor)
At Q -> 0 these reproduce M03's overlap (L645, L650) and -6 d/dQ^2 reproduces M03's <r_p^2>
blocks (L640-642, L656-660) term by term. A Monte Carlo check of all three is run in --phase checks.

Phases (order is the preregistration's proof; see nuclear/theory/results/trinucleon-ff-prereg.md):
    --phase checks : internal checks only (F(0), slope radius, MC check). Evaluates F at
                     q^2 <= 0.01 fm^-2 only; no Collard row is evaluated.
    --phase score  : F, diagnostics and comparator inputs at the frozen rows.

    python3 trinucleon_ff.py --ng "<repo>/repos/asymmetric-tensor/Nuclear Geometry" --phase checks --out x.json

Needs numpy + scipy. Run on tosh/cake (M01's BEM set-up dominates).
"""
import argparse
import hashlib
import importlib.util
import json
import os
import platform
import resource
import socket
import sys
import time

import numpy as np

PIN = "d2bda8d83b861568d0b79c8ab5d3c7d25769c766"
SHA_M01 = "d5a0761088abe17581c13d42398a50de2557b8405518cef5bf5ed27525474062"
SHA_M03 = "6cdebff4e825d0caae28c0acb7830b6dbe7b209b3e99e884c962ec2b550fdd6a"
F_M01 = "trefoil_01_part1_hadron_and_static_suite.py"
F_M03 = "trefoil_03_part2_fewbody_quantum_a1_to_a5.py"

# Frozen rows: Collard et al. HEPL-336 Table II, 1 <= q^2 <= 6 fm^-2 (values NOT read here).
ROWS_Q2 = (1.0, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 4.5, 5.0, 6.0)
CHECK_Q2 = (0.0, 1e-3, 2e-3, 4e-3, 1e-2)


def sha256(path):
    with open(path, "rb") as fh:
        return hashlib.sha256(fh.read()).hexdigest()


def load(path, name, want):
    got = sha256(path)
    if got != want:
        raise SystemExit(f"{path}: sha256 {got} != pinned {want}")
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)  # module bodies define constants and functions only
    return mod


# ---------------------------------------------------------------- M03 ground states
def solve_with_vector(s_mat, t0_mat, ksig_mat, v_mat, rp2_mat=None, lam_mat=None):
    """Verbatim copy of M03 L543-571 (solve_pocket_gevp) that also returns c_gs."""
    from scipy.linalg import eigh
    s_m = 0.5 * (s_mat + s_mat.T)
    t0_m = 0.5 * (t0_mat + t0_mat.T)
    ks_m = 0.5 * (ksig_mat + ksig_mat.T)
    v_m = 0.5 * (v_mat + v_mat.T)

    di = 1.0 / np.sqrt(np.maximum(np.diag(s_m), 1e-24))
    ev_s, vc_s = eigh(s_m * np.outer(di, di))
    kp = ev_s > 1e-8
    u_orth = (vc_s[:, kp] / np.sqrt(ev_s[kp])[None, :]) * di[:, None]

    t0_raw = u_orth.T @ t0_m @ u_orth
    ks_raw = u_orth.T @ ks_m @ u_orth
    t0_o = 0.5 * (t0_raw + t0_raw.T)
    ks_o = 0.5 * (ks_raw + ks_raw.T)
    v_o = u_orth.T @ v_m @ u_orth

    ev_t, vc_t = eigh(t0_o)
    t_half = (vc_t * np.sqrt(np.maximum(ev_t, 1e-12))[None, :]) @ vc_t.T
    t_invh = (vc_t / np.sqrt(np.maximum(ev_t, 1e-12))[None, :]) @ vc_t.T
    denom = np.eye(len(ev_t)) + t_invh @ ks_o @ t_invh
    t_pkt_o = t_half @ np.linalg.solve(0.5 * (denom + denom.T), t_half)

    h_tot = 0.5 * (t_pkt_o + t_pkt_o.T) + 0.5 * (v_o + v_o.T)
    evals, evecs = eigh(h_tot)
    v0 = evecs[:, 0]
    c_gs = u_orth @ v0
    rp2_v = float(c_gs @ (0.5 * (rp2_mat + rp2_mat.T)) @ c_gs) if rp2_mat is not None else 0.0
    lam_v = float(c_gs @ (0.5 * (lam_mat + lam_mat.T)) @ c_gs) if lam_mat is not None else 0.0
    return float(evals[0]), c_gs, rp2_v, lam_v


def capture_m03_trinucleons(m03):
    """Runs M03 main()'s A=1..4 path (L1246-1251) with capture wrappers; returns 3H and 3He."""
    meta, betas, al5, fits, sog = m03.unpack_step12_bank()
    _, _, _, t_rot = m03.verify_a1_virial_csb()
    a2 = m03.run_a2_scattering_capture_and_pwave(meta, betas, al5, fits, sog, t_rot)
    orig_build, orig_solve = m03.build_pocket_cg_matrices, m03.solve_pocket_gevp
    caps = []

    def build(*args):
        mats = orig_build(*args)
        caps.append({"args": args, "mats": mats})
        return mats

    def solve(*mats):
        out = orig_solve(*mats)
        for c in caps:
            if c["mats"][0] is mats[0] and "c_gs" not in c:
                e, c_gs, rp2, lam = solve_with_vector(*mats)
                assert e == out[0] and rp2 == out[2] and lam == out[3], "replica != M03 solve"
                c.update(e=e, c_gs=c_gs, rp2=rp2, lam=lam, dt=out[1])
        return out

    m03.build_pocket_cg_matrices, m03.solve_pocket_gevp = build, solve
    try:
        a34 = m03.run_a3_a4_benchmarks(al5, fits, sog, betas, a2["e_d"])
    finally:
        m03.build_pocket_cg_matrices, m03.solve_pocket_gevp = orig_build, orig_solve
    h3, he3 = caps[0], caps[1]
    assert h3["e"] == a34["e_3h"] and he3["e"] == a34["e_3he"]
    assert list(h3["args"][1]) == [m03.M_N, m03.M_N, m03.M_P]
    assert list(he3["args"][1]) == [m03.M_P, m03.M_P, m03.M_N]
    bank = (al5, fits, sog, betas)
    return {"3H": h3, "3He": he3}, a34, a2, bank, orig_build


def species_vectors(u_jac, masses, m_p):
    """r_i - R_cm = (u_jac[:, i] - u_cm) . x, u_cm as M03 L931/L943."""
    u_cm = (u_jac * masses[None, :]) @ np.ones(len(masses)) / np.sum(masses)
    vp = [u_jac[:, i] - u_cm for i in range(len(masses)) if masses[i] == m_p]
    vn = [u_jac[:, i] - u_cm for i in range(len(masses)) if masses[i] != m_p]
    return vp, vn


def j0_matrices(m03, args, vecs, q_list):
    """sum_{v in vecs} <phi_i| j0(q|v.x|) |A phi_j> for each q (fm^-1), M03 permutation weights."""
    u_jac, _, bas_s, bas_d, perms = args[:5]
    ns, nd = len(bas_s), len(bas_d)
    n_jac = u_jac.shape[0]
    two_pi_n = (2.0 * np.pi) ** n_jac
    q2 = np.asarray(q_list, float) ** 2
    out = np.zeros((len(q2), ns + nd, ns + nd))
    as_m = np.array([b["A"] for b in bas_s])
    chis = np.array([b["chi"] for b in bas_s])
    ad_m = np.array([b["A"] for b in bas_d])
    ad_v = np.array([b["a"] for b in bas_d])
    xid = np.array([b["Xi"] for b in bas_d])
    for sgn, p_j, u_s in perms:  # same transforms as M03 L627-633
        wt_p = sgn / float(len(perms))
        bs_m = np.einsum("ba,jbc,cd->jad", p_j, as_m, p_j)
        chis_p = (u_s @ chis.T).T
        bd_m = np.einsum("ba,jbc,cd->jad", p_j, ad_m, p_j)
        bd_p = (p_j.T @ ad_v.T).T
        xid_p = np.einsum("st,jabt->jabs", u_s, xid)
        cinv_ss, det_ss = m03.inv_det_sym(as_m[:, None, :, :] + bs_m[None, :, :, :])
        i0_ss = (two_pi_n / det_ss) ** 1.5
        sp_ov = np.real(np.conj(chis) @ chis_p.T)
        cinv_dd, det_dd = m03.inv_det_sym(ad_m[:, None, :, :] + bd_m[None, :, :, :])
        i0_dd = (two_pi_n / det_dd) ** 1.5
        q_ab = np.einsum("im,ijmn,jn->ij", ad_v, cinv_dd, bd_p)
        m_dd = np.real(np.einsum("iabs,jabs->ij", np.conj(xid), xid_p))
        for v in vecs:
            tau_s = np.einsum("m,ijmn,n->ij", v, cinv_ss, v)
            tau_d = np.einsum("m,ijmn,n->ij", v, cinv_dd, v)
            pa = np.einsum("im,ijmn,n->ij", ad_v, cinv_dd, v)
            pb = np.einsum("jm,ijmn,n->ij", bd_p, cinv_dd, v)
            for k, qq in enumerate(q2):
                out[k, :ns, :ns] += wt_p * sp_ov * i0_ss * np.exp(-0.5 * qq * tau_s)
                poly = (2.0 * q_ab ** 2 - (4.0 / 3.0) * pa * pb * q_ab * qq
                        + (2.0 / 15.0) * (pa ** 2) * (pb ** 2) * qq ** 2)
                out[k, ns:, ns:] += wt_p * m_dd * i0_dd * np.exp(-0.5 * qq * tau_d) * poly
    return 0.5 * (out + np.transpose(out, (0, 2, 1)))


def mc_check(m03, args, v, q, n_samp=400000, seed=20261207):
    """Monte Carlo check of the S-S, D-D and S-D formulas for a few basis pairs (identity perm)."""
    u_jac, _, bas_s, bas_d, perms = args[:5]
    n_jac = u_jac.shape[0]
    rng = np.random.default_rng(seed)
    rows = []
    # S-D picks: the pairs with the largest spin factor |sum_s conj(chi_s) Xi_{cd s}| (if this is
    # identically zero the S-D block also vanishes by spin, and the record says so)
    spin_sd = np.array([[float(np.linalg.norm(np.einsum("s,cds->cd", np.conj(bs["chi"]), bd["Xi"])))
                         for bd in bas_d] for bs in bas_s])
    flat = np.argsort(spin_sd.ravel())[::-1]
    sd_picks = [tuple(int(t) for t in np.unravel_index(k, spin_sd.shape)) for k in flat[:2]]
    sd_picks.append((5, len(bas_d) - 1))
    ss_ov = np.array([[float(np.real(np.conj(x["chi"]) @ y["chi"])) for y in bas_s] for x in bas_s])
    ss_picks = [(0, 0), (3, 17), next((3, j) for j in range(100, len(bas_s)) if abs(ss_ov[3, j]) > 0.5)]
    rows.append({"kind": "SD_spin_factor_max", "value": float(spin_sd.max())})
    for kind in ("SS", "DD", "SD"):
        picks = {"SS": ss_picks, "DD": [(0, 0), (3, 17), (4, 30)], "SD": sd_picks}[kind]
        for (i, j) in picks:
            if kind == "SS":
                bl, br = bas_s[i % len(bas_s)], bas_s[j % len(bas_s)]
            elif kind == "DD":
                bl, br = bas_d[i % len(bas_d)], bas_d[j % len(bas_d)]
            else:
                bl, br = bas_s[i % len(bas_s)], bas_d[j % len(bas_d)]
            c = bl["A"] + br["A"]
            cinv = np.linalg.inv(c)
            i0 = ((2.0 * np.pi) ** n_jac / np.linalg.det(c)) ** 1.5
            chol = np.linalg.cholesky(cinv)
            x = np.einsum("mn,snc->smc", chol, rng.standard_normal((n_samp, n_jac, 3)))
            y = np.einsum("m,smc->sc", v, x)
            j0 = np.sinc(q * np.linalg.norm(y, axis=1) / np.pi)
            tau = v @ cinv @ v
            if kind == "SS":
                spin = float(np.real(np.conj(bl["chi"]) @ br["chi"]))
                f = j0 * spin
                ana = i0 * spin * np.exp(-0.5 * q * q * tau)
            elif kind == "DD":
                u = np.einsum("m,smc->sc", bl["a"], x)
                w = np.einsum("m,smc->sc", br["a"], x)
                # sum_s conj(XiL)_{ab s} u_a u_b * XiR_{cd s} w_c w_d
                lt = np.einsum("abt,sa,sb->st", np.conj(bl["Xi"]), u, u)
                rt = np.einsum("cdt,sc,sd->st", br["Xi"], w, w)
                f = j0 * np.real(np.sum(lt * rt, axis=1))
                qab, pa, pb = bl["a"] @ cinv @ br["a"], bl["a"] @ cinv @ v, br["a"] @ cinv @ v
                mm = float(np.real(np.einsum("abs,abs->", np.conj(bl["Xi"]), br["Xi"])))
                q2 = q * q
                ana = i0 * mm * np.exp(-0.5 * q2 * tau) * (
                    2 * qab ** 2 - (4 / 3) * pa * pb * qab * q2 + (2 / 15) * pa ** 2 * pb ** 2 * q2 ** 2)
            else:
                w = np.einsum("m,smc->sc", br["a"], x)
                rt = np.einsum("cdt,sc,sd->st", br["Xi"], w, w)
                f = j0 * np.real(rt @ np.conj(bl["chi"]))
                ana = 0.0
            mc = i0 * float(np.mean(f))
            err = i0 * float(np.std(f)) / np.sqrt(n_samp)
            rows.append({"kind": kind, "pair": [i, j], "analytic": float(ana), "mc": mc,
                         "mc_err": err, "pull": float((mc - ana) / err) if err > 0 else 0.0})
    return rows


# ---------------------------------------------------------------- M01 Sachs factors
def build_m01_sachs(m01):
    """M01 main L2648-2658 set-up, then the evaluators exactly as M01 L2228-2233."""
    st_p = m01.build_unit_radius_state(m01.B_U_P, 1440)
    st_n = m01.build_unit_radius_state(m01.B_U_N, 1440)
    rst_n, _ = m01.gonzalez_maddocks_exact_thickness(st_n)
    rst_p, _ = m01.gonzalez_maddocks_exact_thickness(st_p)
    sc = m01.compute_v32_relaxed_scales(st_p, st_n, rst_p, rst_n)
    pts_i, w_i, x2_i, _ = m01.solve_exterior_metric_induced_charge(st_p, sc["l_p"], sc["r_tp"])
    ind_pack = (pts_i, w_i, x2_i)
    eval_p, mom_p = m01.build_gordon_sachs_evaluator(
        st_p, sc["l_p"], sc["r_tp"], m01.M_P, 1.0, +1.0, ind_pack)
    eval_n, mom_n = m01.build_gordon_sachs_evaluator(
        st_n, sc["l_n"], sc["r_tn"], m01.M_N, 0.0, -1.0, None)
    hbarc_gev = m01.HBAR_C / 1000.0

    def ge(q_fm):
        q2g = (hbarc_gev * q_fm) ** 2
        return eval_p(q2g, False)[0], eval_n(q2g, False)[0]

    def kelly(q_fm):
        gep, _, gen = m01.kelly_empirical_sachs((hbarc_gev * q_fm) ** 2)
        return gep, gen
    # moments_0 = (mu, re2_dres, re2_bare, ...): bare = the dressed=False slope (M01 L560-565)
    return ge, kelly, {"re2_p_bare": float(mom_p[2]), "re2_n_bare": float(mom_n[2]),
                       "mu_p": float(mom_p[0]), "mu_n": float(mom_n[0]), "hbarc_gev_fm": hbarc_gev}


# ---------------------------------------------------------------- point form factors
def point_ff(m03, cap, q_list):
    args, c = cap["args"], cap["c_gs"]
    s_m = 0.5 * (cap["mats"][0] + cap["mats"][0].T)
    norm = float(c @ s_m @ c)
    vp, vn = species_vectors(args[0], np.asarray(args[1]), m03.M_P)
    fp = j0_matrices(m03, args, vp, q_list)
    fn = j0_matrices(m03, args, vn, q_list)
    return (np.array([c @ m @ c for m in fp]) / norm, np.array([c @ m @ c for m in fn]) / norm,
            len(vp), len(vn), norm)


def charge_ff(q, sp, sn, z, ge_pair):
    gp, gn = ge_pair
    return (gp * sp + gn * sn) / z


def slope_r2(q2s, f):
    """-6 dF/dq^2 at 0 from F at q^2 = 0, h, 2h, 4h (Richardson on forward differences)."""
    f0, f1, f2, f4 = f
    h = q2s[1]
    d1, d2, d4 = (f1 - f0) / h, (f2 - f0) / (2 * h), (f4 - f0) / (4 * h)
    r1 = 2 * d1 - d2
    r2 = 2 * d2 - d4
    return -6.0 * (4 * r1 - r2) / 3.0


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--ng", required=True, help="directory holding the pinned M01/M03 files")
    ap.add_argument("--phase", choices=("checks", "score"), required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args(argv)
    t0 = time.time()
    m03 = load(os.path.join(a.ng, F_M03), "m03", SHA_M03)
    m01 = load(os.path.join(a.ng, F_M01), "m01", SHA_M01)
    caps, a34, a2, bank, orig_build = capture_m03_trinucleons(m03)
    t_m03 = time.time() - t0
    ge, kelly, nuc = build_m01_sachs(m01)
    t_m01 = time.time() - t0 - t_m03

    res = {"pin": PIN, "phase": a.phase, "sha256": {
        "trinucleon_ff.py": sha256(os.path.abspath(__file__)), F_M01: SHA_M01, F_M03: SHA_M03},
        "nucleon": nuc, "m03": {"e_d": a2["e_d"], "e_3h": a34["e_3h"], "e_3he": a34["e_3he"],
                                "re_3h_m03": a34["re_3h"], "re_3he_m03": a34["re_3he"]},
        "isotopes": {}}
    z_of = {"3H": 1, "3He": 2}
    q_chk = np.sqrt(np.array(CHECK_Q2))
    for name, cap in caps.items():
        z = z_of[name]
        sp, sn, n_p, n_n, norm = point_ff(m03, cap, q_chk)
        gq = [ge(q) for q in q_chk]
        f = np.array([charge_ff(q, sp[k], sn[k], z, gq[k]) for k, q in enumerate(q_chk)])
        # independent squared radius: M03's own <r^2> matrix (protons: from M03's call; neutrons:
        # M03's builder re-run with neutron vectors) + M01's analytic undressed nucleon moments
        vp, vn = species_vectors(cap["args"][0], np.asarray(cap["args"][1]), m03.M_P)
        args_n = list(cap["args"])
        args_n[7] = vn
        mats_n = orig_build(*args_n)
        c = cap["c_gs"]
        rp2_n = float(c @ (0.5 * (mats_n[4] + mats_n[4].T)) @ c) / norm
        rp2_p = cap["rp2"] / norm
        # NG L822: r_E^2 = <x_p^2>_CM + r_Ep^2 + (N/Z) r_En^2 (G_E^n(0) = 0: no neutron point term)
        r2_indep = (n_p * (rp2_p + nuc["re2_p_bare"]) + n_n * nuc["re2_n_bare"]) / z
        r2_slope = slope_r2(CHECK_Q2[:4], f[:4])
        r2_slope_pt = slope_r2(CHECK_Q2[:4], (sp[:4] / n_p))
        iso = {
            "Z": z, "N": n_n, "E_m03": cap["e"], "lambda_m03": cap["lam"], "norm_cSc": norm,
            "basis": [len(cap["args"][2]), len(cap["args"][3])],
            "F0": float(f[0]), "F0_minus_1": float(f[0] - 1.0),
            "sum_point_q0": float(sp[0] + sn[0]),
            "r2_point_p_m03": rp2_p, "r2_point_n_m03": rp2_n,
            "r2_point_p_slope": float(r2_slope_pt),
            "r2_ch_independent": r2_indep, "r2_ch_slope": float(r2_slope),
            "r_ch_slope": float(np.sqrt(r2_slope)),
            "slope_rel_diff": float(r2_slope / r2_indep - 1.0),
            "check_F0": bool(abs(f[0] - 1.0) < 1e-6),
            "check_slope": bool(abs(r2_slope / r2_indep - 1.0) < 0.005),
        }
        if a.phase == "checks":
            iso["mc_check_q2fm"] = mc_check(m03, cap["args"], vp[0], 2.0)
        else:
            q_rows = np.sqrt(np.array(ROWS_Q2))
            sp_r, sn_r, _, _, _ = point_ff(m03, cap, q_rows)
            lam = cap["lam"]
            sc = np.sqrt(max(1.0 - lam, 0.0))
            sp_c, sn_c, _, _, _ = point_ff(m03, cap, q_rows * sc)
            rows = []
            for k, q in enumerate(q_rows):
                g_free, g_kel = ge(q), kelly(q)
                rows.append({
                    "q2_fm2": ROWS_Q2[k], "q_fm": float(q),
                    "point_p": float(sp_r[k] / n_p), "point_n": float(sn_r[k] / max(n_n, 1)),
                    "GEp_free": g_free[0], "GEn_free": g_free[1],
                    "GEp_kelly": g_kel[0], "GEn_kelly": g_kel[1],
                    "F_primary": float(charge_ff(q, sp_r[k], sn_r[k], z, g_free)),
                    "diag_F_contract_p": float(charge_ff(q, sp_c[k], sn_r[k], z, g_free)),
                    "diag_F_contract_pn": float(charge_ff(q, sp_c[k], sn_c[k], z, g_free)),
                    "diag_F_model_kelly": float(charge_ff(q, sp_r[k], sn_r[k], z, g_kel)),
                })
            iso["rows"] = rows
        res["isotopes"][name] = iso
    ru = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    res["run"] = {"host": socket.gethostname(), "platform": platform.platform(),
                  "python": sys.version.split()[0], "numpy": np.__version__,
                  "wall_s": round(time.time() - t0, 2), "wall_m03_s": round(t_m03, 2),
                  "wall_m01_s": round(t_m01, 2),
                  "peak_rss_mb": round(ru / (1024.0 if sys.platform != "darwin" else 1024.0 ** 2), 1)}
    with open(a.out, "w") as fh:
        json.dump(res, fh, indent=1, default=float)
    print(json.dumps({k: res[k] for k in ("run", "m03", "nucleon")}, indent=1, default=float))
    for name, iso in res["isotopes"].items():
        print(name, {k: v for k, v in iso.items() if k not in ("rows", "mc_check_q2fm")})


if __name__ == "__main__":
    main()
