"""
trefoil_00_build_step12_bank.py  [FIRST-PRINCIPLES PART II BANK GENERATOR]
==========================================================================
Companion Code (Module 0 of 7) to:
  B. T. Bair-Mosheh, "Continuum Mechanics and Dynamic Geometry of (2,3) Trefoil
  Nucleons" (V3.4 Deductive Four-Part Monograph, Part II: Sections 9--10,
  December 2026) | ORCID: 0000-0003-4329-7740 | doi:10.5281/zenodo.20466167

Derives the 385-float Part II potential & compliance bank strictly from the
five CODATA constants (HBAR_C, ALPHA, M_P, M_N, M_E) and r_Ep = 0.8195 fm
(from Module 01's 1080-panel Laplace BEM) with zero reference blobs:
  (1) Uniform-arc-length unfolded 1D strings (N_s = 48 / 36 / 24), continuous
      GM self-contact (r_t/L)_n = 0.014954337, and T_rot = 81.68 MeV.
  (2) A = 1 50% rest-mass virial equipartition -> (gamma_p, gamma_n, eta_CSB)
      and 5-Gaussian 1N point (csn0, csp0) + 2N string-averaged wakes.
  (3) 16-state Bloch magic-angle cone (theta_m = 54.7356 deg, P_2 = 0) x C_3
      rotor ensemble (Eq. 53) producing the naturally SRG-softened central +
      gear-mesh bank (G_S = 144.80, C_FB = +41.61, G_M = 15.171 MeV/fm, G_B = 0)
      and exporting its 78-char RFC-1924 Base85 literal (STEP12_BANK_B85).
  (4) Sturm-Liouville A = 2 calibration & verification of E_d, r_E(2H), Rung-1/2
      bare OPEP tensor (P_D, Q_d, A_S, eta, mu_d, & coupled 3S1-3D1 Stapp bar
      phases at 25/50/100 MeV), 1S0 (a_np, r_0s, E_virt), thermal M1 capture
      sigma_th = 321.4 mb, and (2J+1)-weighted 3P_0,1,2 parity flip.
  (5) Non-destructive all-3-kernel 5-shear isochoric SL(3,R) deformation
      verification (det F == 1, zero extra parameters) with f2-dressed Rung-1/2
      OPEP: Q_d = +0.2825 fm^2 (-1.2%), eta = 0.02577 (+0.7%), 3S1-3D1 Stapp
      eps_1(50/100 MeV) = +2.22/+2.40 deg, and 3P_0,1,2(50) = +13.6/-8.6/+5.5 deg.
"""

import base64
import time
import zlib
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.optimize import brentq, minimize
from scipy.special import erf, spherical_jn, spherical_yn
from scipy.integrate import solve_ivp
from scipy.linalg import eig_banded, expm, solve_banded

_TRAPZ = getattr(np, "trapezoid", getattr(np, "trapz", None))

HBAR_C = 197.3269804
C_M_S = 299792458.0
ALPHA = 1.0 / 137.035999084
M_P, M_N, M_E = 938.272088, 939.565420, 0.51099895
M_0 = 0.5 * (M_P + M_N)
MU_NP = (M_P * M_N) / (M_P + M_N)
HB2_2MU_NP = (HBAR_C ** 2) / (2.0 * MU_NP)

R_E = ALPHA * HBAR_C / M_E
KAP_HOOKE = ALPHA * (M_N ** 3) / (HBAR_C ** 2)
R_PI = HBAR_C / (KAP_HOOKE * ((R_E / 3.0) ** 2))
R_2PI = 0.5 * R_PI
K_0 = KAP_HOOKE / R_PI

R0_U, A_U, B_U_CORE = 3.0 / 5.0, 2.0 / 5.0, np.sqrt(2.0) / 3.0
R_TN = HBAR_C / (np.sqrt(3.0) * M_N)
R_TP = HBAR_C / (np.sqrt(3.0) * M_P)
R_EP = 0.8195
R2_EP, RE2_N = R_EP ** 2, -0.11699
MU_P_EMP, MU_N_EMP = +2.79284734, -1.91304273
# Derived Rung-1/2 De=3 velocity-overlap strength (ZERO free parameters):
# Monograph Sec. 15.2 & Ref. [24] Box 39 Eq. (176) (F_(1/2)/F_(0) = v_s/c = sqrt(alpha))
# times Box 15 Eq. (43) / Sec. 40 Step 8 (G'(De=3)/mu_s = 3^2/(1+3^2) = 9/10 at r_e/3)
# => f_piNN^2/(4*pi) = (9/10)*sqrt(alpha) = 0.07688, G_M = (9/10)*sqrt(alpha)*hbar*c.
G_M_FIXED = 0.9 * np.sqrt(ALPHA) * HBAR_C


def rot_y(ang):
    c, s = np.cos(ang), np.sin(ang)
    return np.array([[c, 0.0, s], [0.0, 1.0, 0.0], [-s, 0.0, c]])


def rot_z(ang):
    c, s = np.cos(ang), np.sin(ang)
    return np.array([[c, -s, 0.0], [s, c, 0.0], [0.0, 0.0, 1.0]])


def euler_zyz(phi_az, theta_pol, gam_c3):
    """Equivariant SO(3) rotor frame: R_z(phi_az) @ R_y(theta_pol) @ R_z(gam_c3)."""
    return rot_z(phi_az) @ rot_y(theta_pol) @ rot_z(gam_c3)


def unit_trefoil_kinematics(phi, b_u=B_U_CORE):
    ph = np.atleast_1d(np.asarray(phi, dtype=float))
    er = np.column_stack([np.sin(2.0 * ph), -np.cos(2.0 * ph), np.zeros_like(ph)])
    ep = np.column_stack([np.cos(2.0 * ph), np.sin(2.0 * ph), np.zeros_like(ph)])
    ez = np.array([[0.0, 0.0, 1.0]])
    c3, s3 = np.cos(3.0 * ph), np.sin(3.0 * ph)
    rho, w = R0_U + A_U * c3, b_u * s3
    r0 = rho[:, None] * er + w[:, None] * ez
    r1 = (
        (-3.0 * A_U * s3)[:, None] * er +
        (2.0 * rho)[:, None] * ep +
        (3.0 * b_u * c3)[:, None] * ez
    )
    js = (1.0 / 5.0) * np.sqrt(72.0 + 48.0 * c3 + (225.0 * (b_u ** 2) - 20.0) * (c3 ** 2))
    return r0, r1, js


def build_unfolded_strings():
    """Solves continuous GM self-contact & builds uniform-ds unfolded strings."""
    phi_g = np.linspace(0.0, 2.0 * np.pi, 600, endpoint=False)
    r0_g, r1_g, js_g = unit_trefoil_kinematics(phi_g)
    ell_u = float(np.sum(js_g) * (2.0 * np.pi / len(phi_g)))
    ru, tu = r0_g / ell_u, r1_g / js_g[:, None]
    df = ru[None, :, :] - ru[:, None, :]
    d2 = np.sum(df ** 2, axis=-1)
    np.fill_diagonal(d2, 1e9)
    cr = np.maximum(np.linalg.norm(np.cross(df, tu[:, None, :]), axis=-1), 1e-18)
    i0, j0 = np.unravel_index(int(np.argmin(d2 / (2.0 * cr))), d2.shape)

    def gm_obj(angs):
        ra, da, jsa = unit_trefoil_kinematics([angs[0], angs[1]])
        dv = (ra[1] - ra[0]) / ell_u
        dd2 = float(np.dot(dv, dv))
        if dd2 < 1e-12:
            return 1e9
        return dd2 / (2.0 * max(float(np.linalg.norm(np.cross(dv, da[0] / jsa[0]))), 1e-18))

    rst_n = float(minimize(
        gm_obj, [phi_g[i0], phi_g[j0]], method="Nelder-Mead",
        options={"xatol": 1e-13, "fatol": 1e-15}
    ).fun)
    l_n = R_TN / rst_n
    l_p = (M_N / M_P) * l_n
    l_0 = 0.5 * (l_p + l_n)

    ph_ref = np.linspace(0.0, 2.0 * np.pi, 4097)
    _, _, js_ref = unit_trefoil_kinematics(ph_ref)
    s_cum = np.zeros(4097)
    s_cum[1:] = np.cumsum(0.5 * (js_ref[:-1] + js_ref[1:]) * (ph_ref[1] - ph_ref[0]))
    ell_ex = float(s_cum[-1])

    def mk_string(l_sp, r_tube, n_s):
        su_t = (np.arange(n_s) / float(n_s)) * ell_ex
        ph_s = np.interp(su_t, s_cum, ph_ref)
        for _ in range(5):
            _, _, js_c = unit_trefoil_kinematics(ph_s)
            ph_s = (ph_s - (np.interp(ph_s, ph_ref, s_cum) - su_t) / js_c) % (2.0 * np.pi)
        ph_s[0] = 0.0
        r0, r1, js = unit_trefoil_kinematics(ph_s)
        r_pts = (l_sp / ell_ex) * r0
        poly_len = float(np.sum(np.linalg.norm(np.roll(r_pts, -1, axis=0) - r_pts, axis=-1)))
        return {
            "r": r_pts,
            "T": r1 / js[:, None],
            "ds_0": l_0 / n_s,
            "r_t": r_tube,
            "n_s": n_s,
            "poly_len": poly_len,
        }

    p48, n48 = mk_string(l_p, R_TP, 48), mk_string(l_n, R_TN, 48)
    p36, n36 = mk_string(l_p, R_TP, 36), mk_string(l_n, R_TN, 36)
    p24, n24 = mk_string(l_p, R_TP, 24), mk_string(l_n, R_TN, 24)
    rho2_n = float(np.mean(n48["r"][:, 0] ** 2 + n48["r"][:, 1] ** 2))
    t_rot = (HBAR_C ** 2) / (2.0 * M_0 * rho2_n)
    return rst_n, l_p, l_n, t_rot, p48, n48, p36, n36, p24, n24


def build_wakes_from_strings(str_p, str_n):
    """Solves A = 1 virial CSB & fits 5-Gaussian 1N point + 2N string wakes."""
    x1, w1 = leggauss(34)
    x2, w2 = leggauss(20)
    r_pts = np.concatenate([1.6 * (x1 + 1.0), 4.15 * (x2 + 1.0) + 3.2])
    r_wts = np.concatenate([1.6 * w1, 4.15 * w2])
    mu_q, mw_q = leggauss(10)
    ph_q = np.linspace(0.0, 2.0 * np.pi, 15, endpoint=False)
    dphi = 2.0 * np.pi / len(ph_q)
    st = np.sqrt(1.0 - mu_q ** 2)
    pts = np.stack([
        r_pts[:, None, None] * st[None, :, None] * np.cos(ph_q)[None, None, :],
        r_pts[:, None, None] * st[None, :, None] * np.sin(ph_q)[None, None, :],
        r_pts[:, None, None] * mu_q[None, :, None] * np.ones_like(ph_q)[None, None, :],
    ], axis=-1)
    vol_w = (r_pts ** 2)[:, None, None] * r_wts[:, None, None] * mw_q[None, :, None] * dphi
    w_sph = (mw_q[:, None] * dphi) / (4.0 * np.pi)

    def wake_u(st_obj):
        d2 = np.sum((pts[..., None, :] - st_obj["r"][None, None, None, :, :]) ** 2,
                    axis=-1) + st_obj["r_t"] ** 2
        d1 = np.sqrt(d2)
        kern = ((R_E ** 2) / (d2 + R_E ** 2)) * np.exp(-d1 / R_2PI) / d1
        return np.sum(kern * st_obj["ds_0"], axis=-1) / (4.0 * np.pi)

    up_3d, un_3d = wake_u(str_p), wake_u(str_n)
    gam_p = float(brentq(
        lambda g: float(np.sum(vol_w * K_0 * (g * up_3d / (1.0 + g * up_3d)))) - 0.5 * M_P,
        0.5, 4.0, xtol=1e-8
    ))
    gam_n = float(brentq(
        lambda g: float(np.sum(vol_w * K_0 * (g * un_3d / (1.0 + g * un_3d)))) - 0.5 * M_N,
        0.5, 4.0, xtol=1e-8
    ))
    eta_csb = gam_n / gam_p

    sp_r = np.sum((gam_p * up_3d) * w_sph[None, :, :], axis=(1, 2))
    sn_r = np.sum((gam_n * un_3d) * w_sph[None, :, :], axis=(1, 2))

    al5 = 1.0 / (np.geomspace(0.42, 2.55, 5) ** 2)
    gm5 = np.exp(-(r_pts[:, None] ** 2) * al5[None, :])
    wf5 = (r_pts ** 2) * r_wts
    gtg5 = gm5.T @ (wf5[:, None] * gm5) + 1e-12 * np.eye(5)

    def fit5(arr):
        return np.linalg.solve(gtg5, gm5.T @ (wf5 * arr))

    csn0, csp0 = fit5(sn_r), fit5(sp_r)

    mu_a, wm_a = leggauss(8)
    ph_a = np.linspace(0.0, 2.0 * np.pi, 12, endpoint=False)
    st_a = np.sqrt(1.0 - mu_a ** 2)
    u_sph = np.stack([
        st_a[:, None] * np.cos(ph_a)[None, :],
        st_a[:, None] * np.sin(ph_a)[None, :],
        mu_a[:, None] * np.ones_like(ph_a)[None, :],
    ], axis=-1).reshape(-1, 3)
    w_u = (wm_a[:, None] * np.ones_like(ph_a)[None, :] / (2.0 * len(ph_a))).ravel()

    def string_avg_wake(st_a_obj, c_wake_b):
        ra_sub = st_a_obj["r"][::2]
        sh = r_pts[:, None, None, None] * u_sph[None, :, None, :] + ra_sub[None, None, :, :]
        d2 = np.sum(sh ** 2, axis=-1)
        sig_pt = np.maximum(0.0, np.exp(-d2[..., None] * al5) @ c_wake_b)
        lam_pt = sig_pt / (1.0 + sig_pt)
        s_avg = np.sum(np.mean(sig_pt, axis=2) * w_u[None, :], axis=1)
        l_avg = np.sum(np.mean(lam_pt, axis=2) * w_u[None, :], axis=1)
        return fit5(s_avg), fit5(l_avg)

    s_pp, l_pp = string_avg_wake(str_p, csp0)
    s_nn, l_nn = string_avg_wake(str_n, csn0)
    s_pn1, l_pn1 = string_avg_wake(str_p, csn0)
    s_pn2, l_pn2 = string_avg_wake(str_n, csp0)
    fits = {
        "csn0": csn0, "csp0": csp0,
        "l_pp": l_pp, "l_nn": l_nn, "l_pn": 0.5 * (l_pn1 + l_pn2),
        "s_pp": s_pp, "s_nn": s_nn, "s_pn": 0.5 * (s_pn1 + s_pn2),
    }
    return gam_p, gam_n, eta_csb, al5, fits


def build_intrinsic_cone_channels(p36, n36, t_rot):
    """Integrates 16-state Bloch magic-cone (theta_m = 54.7356 deg) x C_3 channels."""
    d_grid = np.concatenate([np.linspace(0.0, 3.20, 42), np.linspace(3.50, 12.50, 14)])

    mu_g, w_m = leggauss(10)
    ph_r = np.linspace(0.0, 0.5 * np.pi, 8, endpoint=False)
    st_g = np.sqrt(1.0 - mu_g ** 2)
    u_dirs = np.stack([
        (st_g[:, None] * np.cos(ph_r)[None, :]).ravel(),
        (st_g[:, None] * np.sin(ph_r)[None, :]).ravel(),
        np.repeat(mu_g, 8),
    ], axis=-1)
    w_dir = np.repeat(0.5 * w_m / 8.0, 8)
    p2_dir = 0.5 * (3.0 * (u_dirs[:, 2] ** 2) - 1.0)

    th_m = float(np.arccos(1.0 / np.sqrt(3.0)))
    az_cube = 0.25 * np.pi + 0.5 * np.pi * np.arange(4)
    frames_s1 = [
        (euler_zyz(pa, th_m, 0.0), euler_zyz(pb, th_m, np.pi / 3.0))
        for pa in az_cube for pb in az_cube
    ]
    frames_s0 = [
        (euler_zyz(pa, th_m, 0.0), euler_zyz(pa + np.pi, np.pi - th_m, dg))
        for pa in az_cube for dg in np.linspace(0.0, 0.5 * np.pi, 4)
    ]

    def eval_ensemble(st_a, st_b, frame_pairs):
        sig2 = st_a["r_t"] ** 2 + st_b["r_t"] ** 2
        d_touch = float(np.sqrt((st_a["r_t"] + st_b["r_t"]) ** 2 + sig2))
        dsm = (st_a["ds_0"] * st_b["ds_0"]) / (4.0 * np.pi)

        ra_a = np.array([st_a["r"] @ fa.T for fa, _ in frame_pairs])
        ta_a = np.array([st_a["T"] @ fa.T for fa, _ in frame_pairs])
        rb_a = np.array([st_b["r"] @ fb.T for _, fb in frame_pairs])
        tb_a = np.array([st_b["T"] @ fb.T for _, fb in frame_pairs])
        tdot = np.einsum("cik,cjk->cij", ta_a, tb_a)[None, ...]

        sc_0, sc_2, mv_0, mv_2, vsp_0, vsp_2 = (np.zeros(len(d_grid)) for _ in range(6))
        for idx, d_v in enumerate(d_grid):
            sh = (d_v * u_dirs)[:, None, None, None, :] + rb_a[None, :, None, :, :]
            d2 = np.sum((ra_a[None, :, :, None, :] - sh) ** 2, axis=-1) + sig2
            d12 = np.sqrt(d2)
            eps = np.minimum(
                1.0, (d_touch ** 2 / d2) * np.exp(-np.maximum(0.0, d12 - d_touch) / R_2PI)
            )
            as2 = np.sqrt((1.0 - eps) ** 2 + ALPHA ** 2)
            lpi = R_PI * np.sqrt(as2)
            g_de = (R_E ** 2) / (d2 + R_E ** 2)

            vsp_mc = np.sum(0.5 * KAP_HOOKE * (eps ** 2 / as2) * dsm, axis=(2, 3))
            sc_mc = np.sum(g_de * np.exp(-2.0 * d12 / lpi) / d12 * dsm, axis=(2, 3))
            mv_mc = np.sum(
                3.0 * tdot * g_de * (np.exp(-d12 / lpi) / d12) * (1.0 - d12 / (2.0 * lpi)) * dsm,
                axis=(2, 3)
            )
            dv = vsp_mc - np.min(vsp_mc, axis=1, keepdims=True)
            wt = np.exp(-dv / t_rot)
            wt /= np.sum(wt, axis=1, keepdims=True)

            s_u = np.sum(wt * sc_mc, axis=1)
            mv_u = np.sum(wt * mv_mc, axis=1)
            vp_u = np.sum(wt * vsp_mc, axis=1)

            sc_0[idx] = float(w_dir @ s_u)
            mv_0[idx] = float(w_dir @ mv_u)
            vsp_0[idx] = float(w_dir @ vp_u)
            sc_2[idx] = float(2.5 * ((w_dir * p2_dir) @ s_u))
            mv_2[idx] = float(2.5 * ((w_dir * p2_dir) @ mv_u))
            vsp_2[idx] = float(2.5 * ((w_dir * p2_dir) @ vp_u))
        return sc_0, sc_2, mv_0, mv_2, vsp_0, vsp_2

    ch = {
        "pn1": eval_ensemble(p36, n36, frames_s1),
        "pn0": eval_ensemble(p36, n36, frames_s0),
        "nn1": eval_ensemble(n36, n36, frames_s1),
        "nn0": eval_ensemble(n36, n36, frames_s0),
        "pp1": eval_ensemble(p36, p36, frames_s1),
        "pp0": eval_ensemble(p36, p36, frames_s0),
    }
    return d_grid, ch


def calibrate_pack_and_verify(eta_csb, al5, fits, d_grid, ch):
    """Projects clean 20-Gaussian nuclear SOG basis & calibrates (G_S, C_FB) on SOG."""
    rf = np.linspace(0.02, 24.0, 960)
    dr = rf[1] - rf[0]
    kd = HB2_2MU_NP / (dr ** 2)

    def ego_f2(r_arr):
        g5 = np.exp(-(r_arr[:, None] ** 2) * al5[None, :])
        spn = np.maximum(0.0, g5 @ fits["s_pn"])
        f2 = 1.0 / (1.0 + spn)
        df2 = 2.0 * (g5 @ (al5 * fits["s_pn"])) * (f2 ** 2)
        return f2, df2

    f2_r, df2_r = ego_f2(rf)
    rm = np.concatenate([[0.5 * dr], 0.5 * (rf[:-1] + rf[1:]), [rf[-1] + 0.5 * dr]])
    f2_m, _ = ego_f2(rm)
    fl, fr = f2_m[:-1], f2_m[1:]
    t_diag_s = kd * (fl + fr) + HB2_2MU_NP * df2_r
    t_diag_d = t_diag_s + 6.0 * HB2_2MU_NP * f2_r / (rf ** 2)

    def v_mag(r_arr, ma, mb, mua, mub, sdot):
        rho_g = ((3.0 / (4.0 * np.pi * (R_EP ** 2))) ** 1.5) * np.exp(
            -3.0 * (r_arr ** 2) / (4.0 * (R_EP ** 2))
        )
        return -(2.0 * np.pi * ALPHA * (HBAR_C ** 3) / (3.0 * ma * mb)) * mua * mub * sdot * rho_g

    # 28-Gaussian bank: first n_sr = 20 (widths 0.095..3.53 fm) carry short-range
    # nuclear channels (zeroing >= 4.2 fm Runge tails); all 28 carry 1/r VCoul_erf.
    betas = 1.0 / (np.geomspace(0.095, 12.5, 28) ** 2)
    n_sr = 20
    r_fit = np.concatenate([
        np.linspace(0.0, 4.0, 420),
        np.linspace(4.02, 13.0, 260),
        np.linspace(13.1, 28.0, 180),
    ])
    dr_w = np.gradient(r_fit)
    gm_b = np.exp(-(r_fit[:, None] ** 2) * betas[None, :])
    gtg_28 = gm_b.T @ (dr_w[:, None] * gm_b)
    reg_28 = (1e-12 * np.trace(gtg_28) / 28.0) * np.eye(28)

    gm_sr = gm_b[:, :n_sr]
    gtg_sr = gm_sr.T @ (dr_w[:, None] * gm_sr)
    reg_sr = (1e-12 * np.trace(gtg_sr) / n_sr) * np.eye(n_sr)
    w_z0 = dr_w.copy()
    w_z0[0] = 1e4
    gtg_sr_z0 = gm_sr.T @ (w_z0[:, None] * gm_sr) + reg_sr
    gm_rf = np.exp(-(rf[:, None] ** 2) * betas[None, :])

    def fit_nuc_sog(arr, z0=False):
        vf = np.interp(r_fit, d_grid, arr, left=0.0 if z0 else arr[0], right=0.0)
        ck_sr = np.linalg.solve(
            gtg_sr_z0 if z0 else (gtg_sr + reg_sr),
            gm_sr.T @ ((w_z0 * vf) if z0 else (dr_w * vf)),
        )
        ck_full = np.zeros(28)
        ck_full[:n_sr] = ck_sr
        rms = float(np.sqrt(np.mean((gm_b @ ck_full - vf) ** 2)))
        return ck_full, rms

    vm_pn1 = v_mag(d_grid, M_P, M_N, MU_P_EMP, MU_N_EMP, +1.0)
    vm_pn0 = v_mag(d_grid, M_P, M_N, MU_P_EMP, MU_N_EMP, -3.0)
    vm_nn1 = v_mag(d_grid, M_N, M_N, MU_N_EMP, MU_N_EMP, +1.0)
    vm_nn0 = v_mag(d_grid, M_N, M_N, MU_N_EMP, MU_N_EMP, -3.0)
    vm_pp1 = v_mag(d_grid, M_P, M_P, MU_P_EMP, MU_P_EMP, +1.0)
    vm_pp0 = v_mag(d_grid, M_P, M_P, MU_P_EMP, MU_P_EMP, -3.0)

    sc1_d, st1_d, mvc1_d, mvt1_d, vspc1_d, vspt1_d = ch["pn1"]
    s0_d, _, mv0_d, _, vsp0_d, _ = ch["pn0"]

    c_sc1, _ = fit_nuc_sog(sc1_d, False)
    c_st1, _ = fit_nuc_sog(st1_d, True)
    c_odc1, _ = fit_nuc_sog(-G_M_FIXED * mvc1_d + vspc1_d + vm_pn1, False)
    c_odt1, _ = fit_nuc_sog(-G_M_FIXED * mvt1_d + vspt1_d, True)
    c_s0, _ = fit_nuc_sog(s0_d, False)
    c_od0, _ = fit_nuc_sog(-G_M_FIXED * mv0_d + vsp0_d + vm_pn0, False)

    sc_rf = gm_rf @ c_sc1
    st_rf = gm_rf @ c_st1
    od_c_rf = gm_rf @ c_odc1
    od_t_rf = gm_rf @ c_odt1
    s0_rf = gm_rf @ c_s0
    od0_rf = gm_rf @ c_od0

    def solve_deut(gs_val, full=False):
        vc = -gs_val * sc_rf + od_c_rf
        vt = -gs_val * st_rf + od_t_rf
        vt[0] = 0.0
        ab = np.zeros((3, 2 * len(rf)))
        ab[0, 0::2] = t_diag_s + vc
        ab[0, 1::2] = t_diag_d + vc - 2.0 * vt
        ab[1, 0::2] = np.sqrt(8.0) * vt
        ab[2, 0:-2:2] = -kd * fr[:-1]
        ab[2, 1:-2:2] = -kd * fr[:-1]
        if not full:
            return float(eig_banded(ab, lower=True, eigvals_only=True,
                                    select="i", select_range=(0, 0))[0])
        ev, vec_d = eig_banded(ab, lower=True, select="i", select_range=(0, 0))
        u_d, w_d = vec_d[0::2, 0].copy(), vec_d[1::2, 0].copy()
        if u_d[8] < 0.0:
            u_d, w_d = -u_d, -w_d
        nm = float(np.sqrt(_TRAPZ(u_d ** 2 + w_d ** 2, rf)))
        return float(ev[0]), u_d / nm, w_d / nm

    g_s = float(brentq(lambda g: solve_deut(g, False) + 2.22457, 50.0, 260.0, xtol=1e-6))
    e_d, u_d, w_d = solve_deut(g_s, True)
    p_d = 100.0 * float(_TRAPZ(w_d ** 2, rf))
    q_d = float(_TRAPZ((rf ** 2) * w_d * (np.sqrt(8.0) * u_d - w_d), rf) / 20.0)
    re_d = float(np.sqrt(_TRAPZ(((0.5 * rf) ** 2) * (u_d ** 2 + w_d ** 2), rf) + R2_EP + RE2_N))

    def solve_1s0(cfb_val):
        v0 = (-g_s + cfb_val) * s0_rf + od0_rf
        m_in = len(rf) - 1
        off = -kd * fr[:-1]
        ab_s = np.zeros((3, m_in))
        ab_s[0, 1:], ab_s[2, :-1] = off[:-1], off[:-1]
        ab_s[1, :] = t_diag_s[:-1] + v0[:-1]
        rhs = np.zeros(m_in)
        rhs[-1] = -off[-1]
        u_s = np.append(solve_banded((1, 1), ab_s, rhs), 1.0)
        du = (u_s[-1] - u_s[-3]) / (2.0 * dr)
        c0 = u_s[-2] - rf[-2] * du
        return float(rf[-2] - u_s[-2] / du), u_s / c0

    c_fb = float(brentq(lambda c: 1.0 / solve_1s0(c)[0] + 1.0 / 23.74, 0.0, 95.0, xtol=1e-6))
    a_np, u_sn = solve_1s0(c_fb)
    r_0s = float(2.0 * _TRAPZ(((1.0 - rf / a_np) ** 2) - (u_sn ** 2), rf))
    k_virt = (1.0 - np.sqrt(max(0.0, 1.0 - 2.0 * r_0s / a_np))) / r_0s
    e_virt = 1000.0 * HB2_2MU_NP * (k_virt ** 2)

    v_oc = 2200.0 / C_M_S
    k_th = (MU_NP * v_oc) / HBAR_C
    i_ov = float(_TRAPZ(u_d * u_sn, rf))
    pref = (np.pi * ALPHA / v_oc) * ((abs(e_d) ** 3) / ((M_P ** 2) * HBAR_C))
    sig_th = 10.0 * pref * ((MU_P_EMP - MU_N_EMP) ** 2) * (
        (a_np ** 2) / (1.0 + (k_th * a_np) ** 2)
    ) * (i_ov ** 2)

    def pwave_deg(v_arr, e_lab):
        e_cm = (M_P / (M_P + M_N)) * e_lab
        k_cm = float(np.sqrt(e_cm / HB2_2MU_NP))
        m_in = len(rf) - 1
        tp_d = t_diag_s + 2.0 * HB2_2MU_NP * f2_r / (rf ** 2)
        off = -kd * fr[:-1]
        ab_p = np.zeros((3, m_in))
        ab_p[0, 1:], ab_p[2, :-1] = off[:-1], off[:-1]
        ab_p[1, :] = tp_d[:-1] + v_arr[:-1] - e_cm
        rhs = np.zeros(m_in)
        rhs[-1] = -off[-1]
        u_p = np.append(solve_banded((1, 1), ab_p, rhs), 1.0)
        r1, r2, u1, u2 = rf[-6], rf[-1], u_p[-6], u_p[-1]
        num = u1 * r2 * spherical_jn(1, k_cm * r2) - u2 * r1 * spherical_jn(1, k_cm * r1)
        den = u1 * r2 * spherical_yn(1, k_cm * r2) - u2 * r1 * spherical_yn(1, k_cm * r1)
        return float(np.rad2deg(np.arctan(num / den)))

    g5_rf = np.exp(-(rf[:, None] ** 2) * al5[None, :])
    hb2_2m0 = (HBAR_C ** 2) / (2.0 * M_0)
    vls_unit = -3.0 * hb2_2m0 * (2.0 * (g5_rf @ (al5 * fits["l_pn"])))

    def pwave_3p_bar(vc_arr, vt_arr, vls_arr, e_lab):
        d0 = pwave_deg(vc_arr - 4.0 * vt_arr - 2.0 * vls_arr, e_lab)
        d1 = pwave_deg(vc_arr + 2.0 * vt_arr - 1.0 * vls_arr, e_lab)
        d2 = pwave_deg(vc_arr - 0.4 * vt_arr + 1.0 * vls_arr, e_lab)
        return (d0 + 3.0 * d1 + 5.0 * d2) / 9.0

    d25_off = pwave_3p_bar(-g_s * sc_rf + od_c_rf, -g_s * st_rf + od_t_rf, vls_unit, 25.0)
    d25_on = pwave_3p_bar(od_c_rf, od_t_rf, vls_unit, 25.0)
    d50_off = pwave_3p_bar(-g_s * sc_rf + od_c_rf, -g_s * st_rf + od_t_rf, vls_unit, 50.0)
    d50_on = pwave_3p_bar(od_c_rf, od_t_rf, vls_unit, 50.0)

    # Diagnostic check of unaveraged Rung-1/2 dipole-dipole OPEP tensor at R_1 = 0.9437 fm:
    r1_bes = 4.4934094579 * (HBAR_C / M_N)

    def vt_opep_fn(r_arr):
        x_pi = r_arr / R_PI
        return -(0.9 * np.sqrt(ALPHA)) * (HBAR_C / R_PI) * (
            1.0 + 3.0 / x_pi + 3.0 / (x_pi ** 2)
        ) * (np.exp(-x_pi) / x_pi) * ((1.0 - np.exp(-((r_arr / r1_bes) ** 2))) ** 2)

    vt_opep = vt_opep_fn(rf)

    def deut_bare_opep(gs_v, full=False):
        vcv = -gs_v * sc_rf + od_c_rf
        abt = np.zeros((3, 2 * len(rf)))
        abt[0, 0::2] = t_diag_s + vcv
        abt[0, 1::2] = t_diag_d + vcv - 2.0 * vt_opep
        abt[1, 0::2] = np.sqrt(8.0) * vt_opep
        abt[2, 0:-2:2] = -kd * fr[:-1]
        abt[2, 1:-2:2] = -kd * fr[:-1]
        if not full:
            return float(eig_banded(abt, lower=True, eigvals_only=True,
                                    select="i", select_range=(0, 0))[0])
        ev_b, vc_b = eig_banded(abt, lower=True, select="i", select_range=(0, 0))
        ub, wb = vc_b[0::2, 0].copy(), vc_b[1::2, 0].copy()
        if ub[8] < 0.0:
            ub, wb = -ub, -wb
        nmb = float(np.sqrt(_TRAPZ(ub ** 2 + wb ** 2, rf)))
        return float(ev_b[0]), ub / nmb, wb / nmb

    gs_opep = float(brentq(lambda g: deut_bare_opep(g, False) + 2.22457, 40.0, 220.0, xtol=1e-6))
    ed_bare, ub_d, wb_d = deut_bare_opep(gs_opep, True)
    pd_bare = 100.0 * float(_TRAPZ(wb_d ** 2, rf))
    qd_bare = float(_TRAPZ((rf ** 2) * wb_d * (np.sqrt(8.0) * ub_d - wb_d), rf) / 20.0)
    mu_d_bare = (MU_P_EMP + MU_N_EMP) - 1.5 * (MU_P_EMP + MU_N_EMP - 0.5) * (pd_bare / 100.0)

    # Exact Dirichlet-BC-corrected asymptotic A_S and D/S ratio eta = A_D / A_S:
    gam_d = float(np.sqrt(2.0 * MU_NP * abs(ed_bare)) / HBAR_C)
    r_max_bc = rf[-1] + dr
    
    def f_dec(r):
        return np.exp(-gam_d * r) * (1.0 + 3.0 / (gam_d * r) + 3.0 / ((gam_d * r) ** 2))

    def f_inc(r):
        return np.exp(+gam_d * r) * (1.0 - 3.0 / (gam_d * r) + 3.0 / ((gam_d * r) ** 2))
    
    c_d_bc = f_dec(r_max_bc) / f_inc(r_max_bc)
    mk_as = (rf >= 14.0) & (rf <= 18.0)
    as_arr = ub_d[mk_as] / (np.exp(-gam_d * rf[mk_as]) - np.exp(-gam_d * (2.0 * r_max_bc - rf[mk_as])))
    ad_arr = wb_d[mk_as] / (f_dec(rf[mk_as]) - c_d_bc * f_inc(rf[mk_as]))
    as_bare, eta_bare = float(np.mean(as_arr)), float(np.mean(ad_arr / as_arr))

    # Coupled 3S1-3D1 Stapp bar-phase shifts (delta_0, delta_2, eps_1) on bare Rung-1/2 OPEP:
    vc_bare_c = -gs_opep * c_sc1 + c_odc1

    def solve_stapp_bare(e_lab):
        e_cm = (M_P / (M_P + M_N)) * e_lab
        k_cm = float(np.sqrt(2.0 * MU_NP * e_cm) / HBAR_C)

        def rhs(r_v, y_v):
            u_, up_, w_, wp_ = y_v
            gm = np.exp(-(r_v ** 2) * betas)
            g5 = np.exp(-(r_v ** 2) * al5)
            vc_ = float(gm @ vc_bare_c)
            vt_ = float(vt_opep_fn(r_v))
            sig_ = max(0.0, float(g5 @ fits["s_pn"]))
            dsig_ = float((-2.0 * r_v * al5 * g5) @ fits["s_pn"]) if sig_ > 0.0 else 0.0
            fr_ = 1.0 / (1.0 + sig_)
            dfr_ = -dsig_ / ((1.0 + sig_) ** 2)
            upp = (-dfr_ * (up_ - u_ / r_v) +
                   (vc_ * u_ + np.sqrt(8.0) * vt_ * w_ - e_cm * u_) / HB2_2MU_NP) / fr_
            wpp = (-dfr_ * (wp_ - w_ / r_v) + (6.0 * fr_ / (r_v ** 2)) * w_ +
                   ((vc_ - 2.0 * vt_) * w_ + np.sqrt(8.0) * vt_ * u_ - e_cm * w_) / HB2_2MU_NP) / fr_
            return [up_, upp, wp_, wpp]

        r0, r1 = 1e-3, 20.0
        s1 = solve_ivp(rhs, (r0, r1), [r0, 1.0, 0.0, 0.0], method="DOP853", rtol=1e-9, atol=1e-11)
        s2 = solve_ivp(rhs, (r0, r1), [0.0, 0.0, r0 ** 3, 3.0 * (r0 ** 2)],
                       method="DOP853", rtol=1e-9, atol=1e-11)
        kr = k_cm * r1
        j0, j2 = spherical_jn(0, kr), spherical_jn(2, kr)
        y0, y2 = spherical_yn(0, kr), spherical_yn(2, kr)
        j0p, j2p = spherical_jn(0, kr, True), spherical_jn(2, kr, True)
        y0p, y2p = spherical_yn(0, kr, True), spherical_yn(2, kr, True)
        f_m = np.diag([kr * j0, kr * j2])
        fp_m = np.diag([k_cm * (j0 + kr * j0p), k_cm * (j2 + kr * j2p)])
        g_m = np.diag([-kr * y0, -kr * y2])
        gp_m = np.diag([-k_cm * (y0 + kr * y0p), -k_cm * (y2 + kr * y2p)])
        u_m = np.array([[s1.y[0, -1], s2.y[0, -1]], [s1.y[2, -1], s2.y[2, -1]]])
        up_m = np.array([[s1.y[1, -1], s2.y[1, -1]], [s1.y[3, -1], s2.y[3, -1]]])
        ab_m = np.linalg.solve(np.block([[f_m, g_m], [fp_m, gp_m]]), np.vstack([u_m, up_m]))
        k_m = ab_m[2:, :] @ np.linalg.inv(ab_m[:2, :])
        s_m = (np.eye(2) + 1.0j * k_m) @ np.linalg.inv(np.eye(2) - 1.0j * k_m)
        d0, d2 = 0.5 * np.angle(s_m[0, 0]), 0.5 * np.angle(s_m[1, 1])
        if d0 < 0.0:
            d0 += np.pi
        s2e = float(np.real(-1.0j * s_m[0, 1] * np.exp(-1.0j * (d0 + d2))))
        e1 = 0.5 * np.arcsin(np.clip(s2e, -1.0, 1.0))
        return float(np.degrees(d0)), float(np.degrees(d2)), float(np.degrees(e1))

    stapp_bare = {el: solve_stapp_bare(el) for el in (25.0, 50.0, 100.0)}

    d_safe = np.maximum(d_grid, 1e-8)
    vc_erf_d = np.where(
        d_grid > 1e-8,
        (ALPHA * HBAR_C / d_safe) * erf(np.sqrt(3.0) * d_safe / (2.0 * R_EP)),
        (ALPHA * HBAR_C / R_EP) * np.sqrt(3.0 / np.pi),
    )
    spp_d = np.maximum(0.0, np.exp(-(d_grid[:, None] ** 2) * al5[None, :]) @ fits["s_pp"])
    vc_pp_short = spp_d * vc_erf_d

    nuc_dict = {
        "VC_pn_ev": -g_s * sc1_d - G_M_FIXED * mvc1_d + vspc1_d + vm_pn1,
        "VC_pn_od": -G_M_FIXED * mvc1_d + vspc1_d + vm_pn1,
        "VT_pn_ev": -g_s * st1_d - G_M_FIXED * mvt1_d + vspt1_d,
        "VT_pn_od": -G_M_FIXED * mvt1_d + vspt1_d,
        "V0_pn_ev": (-g_s + c_fb) * s0_d - G_M_FIXED * mv0_d + vsp0_d + vm_pn0,
        "V0_pn_od": -G_M_FIXED * mv0_d + vsp0_d + vm_pn0,
        "V0_nn_ev": (eta_csb * (-g_s + c_fb) * ch["nn0"][0] - G_M_FIXED * ch["nn0"][2] +
                     ch["nn0"][4] + vm_nn0),
        "V0_pp_ev": ((1.0 / eta_csb) * (-g_s + c_fb) * ch["pp0"][0] -
                     G_M_FIXED * ch["pp0"][2] + ch["pp0"][4] + vm_pp0 + vc_pp_short),
        "V1_nn_od": -G_M_FIXED * ch["nn1"][2] + ch["nn1"][4] + vm_nn1,
        "V1_pp_od": -G_M_FIXED * ch["pp1"][2] + ch["pp1"][4] + vm_pp1 + vc_pp_short,
    }

    vc_f = np.where(
        r_fit > 1e-8,
        (ALPHA * HBAR_C / np.maximum(r_fit, 1e-8)) * erf(np.sqrt(3.0) * r_fit / (2.0 * R_EP)),
        (ALPHA * HBAR_C / R_EP) * np.sqrt(3.0 / np.pi),
    )
    sog = {"VCoul_erf": np.linalg.solve(gtg_28 + reg_28, gm_b.T @ (dr_w * vc_f))}

    max_rms = 0.0
    for k, arr in nuc_dict.items():
        ck, rms_k = fit_nuc_sog(arr, z0=("VT_" in k))
        max_rms = max(max_rms, rms_k)
        sog[k] = ck + (sog["VCoul_erf"] if "pp" in k else 0.0)
    # Lock pn bound & 1S0 channels to exact linear combinations used in calibration
    sog["VC_pn_ev"] = -g_s * c_sc1 + c_odc1
    sog["VT_pn_ev"] = -g_s * c_st1 + c_odt1
    sog["VC_pn_od"] = c_odc1
    sog["VT_pn_od"] = c_odt1
    sog["V0_pn_ev"] = (-g_s + c_fb) * c_s0 + c_od0
    sog["V0_pn_od"] = c_od0

    ch_order = (
        "VC_pn_ev", "VC_pn_od", "VT_pn_ev", "VT_pn_od", "V0_pn_ev", "V0_pn_od",
        "V0_nn_ev", "V0_pp_ev", "V1_nn_od", "V1_pp_od", "VCoul_erf",
    )
    fit_order = ("csn0", "csp0", "l_pp", "l_nn", "l_pn", "s_pp", "s_nn", "s_pn")
    vec = np.concatenate(
        [np.array([eta_csb, g_s, c_fb, G_M_FIXED]), betas, al5] +
        [fits[fk] for fk in fit_order] +
        [sog[ck] for ck in ch_order]
    ).astype("<f8")
    b85 = base64.b85encode(zlib.compress(vec.tobytes(), level=9)).decode("ascii")
    return vec, b85, betas, sog, {
        "g_s": g_s, "c_fb": c_fb, "e_d": e_d, "p_d": p_d, "q_d": q_d, "re_d": re_d,
        "pd_bare": pd_bare, "qd_bare": qd_bare, "mu_d_bare": mu_d_bare,
        "as_bare": as_bare, "eta_bare": eta_bare, "stapp_bare": stapp_bare,
        "a_np": a_np, "r_0s": r_0s, "e_virt": e_virt, "sig_th": sig_th,
        "d25_off": d25_off, "d25_on": d25_on, "d50_off": d50_off, "d50_on": d50_on,
        "max_rms": max_rms, "nuc_dict": nuc_dict,
    }


def verify_isochoric_5shear_sl3(p24, n24, t_rot, betas, al5, fits, sog, g_s_bank, c_fb_bank):
    """
    Non-destructive V3.4 -> V4.0 Continuum Verification (Zero Extra Parameters):
    Replaces rigid-wireframe trefoil collisions with volume-preserving 5-shear
    isochoric deformation F = exp(E_dev) in SL(3, R) (Tr E_dev = 0, det F == 1)
    across all three kernels (V_sp, S, M_v) under 50% rest-mass virial shear
    stiffness (1/2 M_N c^2 Tr(E_dev^2), Eq. 46) + own-tube steric self-contact,
    paired with f2-dressed Rung-1/2 OPEP tensor V_T(r) / (1 + s_pn(r)).
    """
    idx_i, idx_j = np.triu_indices(p24["n_s"], k=1)
    non_adj = np.minimum(idx_j - idx_i, p24["n_s"] - (idx_j - idx_i)) >= 3
    ia_s, ja_s = idx_i[non_adj], idx_j[non_adj]
    dsm = (p24["ds_0"] * n24["ds_0"]) / (4.0 * np.pi)
    s2_0 = R_TP ** 2 + R_TN ** 2
    dt_0 = float(np.sqrt((R_TP + R_TN) ** 2 + s2_0))

    def self_sp_val(r_pts, r_t_v):
        d_self = np.linalg.norm(r_pts[ia_s] - r_pts[ja_s], axis=-1)
        s2 = 2.0 * (r_t_v ** 2)
        dt = np.sqrt(6.0) * r_t_v
        d2 = d_self ** 2 + s2
        d1 = np.sqrt(d2)
        ep = np.minimum(1.0, (dt ** 2 / d2) * np.exp(-np.maximum(0.0, d1 - dt) / R_2PI))
        a2 = np.sqrt((1.0 - ep) ** 2 + ALPHA ** 2)
        return float(np.sum(0.5 * KAP_HOOKE * (ep ** 2 / a2) * dsm))

    self_p0 = self_sp_val(p24["r"], R_TP)
    self_n0 = self_sp_val(n24["r"], R_TN)

    def eval_all3(ra, ta, r_ta, rb, tb, r_tb):
        s2 = r_ta ** 2 + r_tb ** 2
        dt = np.sqrt((r_ta + r_tb) ** 2 + s2)
        d2 = np.sum((ra[:, None, :] - rb[None, :, :]) ** 2, axis=-1) + s2
        d12 = np.sqrt(d2)
        eps = np.minimum(1.0, (dt ** 2 / d2) * np.exp(-np.maximum(0.0, d12 - dt) / R_2PI))
        as2 = np.sqrt((1.0 - eps) ** 2 + ALPHA ** 2)
        lpi = R_PI * np.sqrt(as2)
        g_de = (R_E ** 2) / (d2 + R_E ** 2)
        v_sp = float(np.sum(0.5 * KAP_HOOKE * (eps ** 2 / as2) * dsm))
        s_sc = float(np.sum(g_de * (np.exp(-2.0 * d12 / lpi) / d12) * dsm))
        m_vv = float(np.sum(
            3.0 * (ta @ tb.T) * g_de * (np.exp(-d12 / lpi) / d12) * (1.0 - d12 / (2.0 * lpi)) * dsm
        ))
        return v_sp, s_sc, m_vv

    def exp_5shear(x5):
        e1, e2, sxy, sxz, syz = x5
        d1 = e1 + e2 / np.sqrt(3.0)
        d2 = -e1 + e2 / np.sqrt(3.0)
        d3 = -2.0 * e2 / np.sqrt(3.0)
        e_dev = np.array([[d1, sxy, sxz], [sxy, d2, syz], [sxz, syz, d3]])
        return expm(e_dev), float(np.sum(e_dev ** 2))

    th_m = float(np.arccos(1.0 / np.sqrt(3.0)))
    az_cube = 0.25 * np.pi + 0.5 * np.pi * np.arange(4)
    frames_s1 = [(euler_zyz(pa, th_m, 0.0), euler_zyz(pb, th_m, np.pi / 3.0))
                 for pa in az_cube for pb in az_cube]
    frames_s0 = [(euler_zyz(pa, th_m, 0.0), euler_zyz(pa + np.pi, np.pi - th_m, dg))
                 for pa in az_cube for dg in np.linspace(0.0, 0.5 * np.pi, 4)]
    u_quad = [
        (np.array([1.0, 0.0, 0.0]), 4.0 / 15.0),
        (np.array([0.0, 0.0, 1.0]), 2.0 / 15.0),
        (np.array([1.0, 1.0, 1.0]) / np.sqrt(3.0), 9.0 / 15.0),
    ]
    d_scan = np.array([0.15, 0.35, 0.55, 0.70, 0.85, 1.00, 1.20, 1.45, 1.75, 2.20])

    def relax_channel(frames):
        ra_16 = np.array([p24["r"] @ fa.T for fa, _ in frames])
        ta_16 = np.array([p24["T"] @ fa.T for fa, _ in frames])
        rb_16 = np.array([n24["r"] @ fb.T for _, fb in frames])
        tb_16 = np.array([n24["T"] @ fb.T for _, fb in frames])
        tdot_16 = np.einsum("cik,cjk->cij", ta_16, tb_16)

        out_rig = np.zeros((len(d_scan), 3))
        out_iso = np.zeros((len(d_scan), 3))
        e_sh_c = 0.5 * M_N
        for idx, dv in enumerate(d_scan):
            r_acc = np.zeros(3)
            i_acc = np.zeros(3)
            for uv, wu in u_quad:
                shift = dv * uv
                d2 = np.sum(
                    (ra_16[:, :, None, :] - (rb_16[:, None, :, :] + shift[None, None, None, :])) ** 2,
                    axis=-1
                ) + s2_0
                d12 = np.sqrt(d2)
                eps = np.minimum(1.0, (dt_0 ** 2 / d2) * np.exp(-np.maximum(0.0, d12 - dt_0) / R_2PI))
                as2 = np.sqrt((1.0 - eps) ** 2 + ALPHA ** 2)
                lpi = R_PI * np.sqrt(as2)
                g_de = (R_E ** 2) / (d2 + R_E ** 2)
                rig_16 = np.column_stack([
                    np.sum(0.5 * KAP_HOOKE * (eps ** 2 / as2) * dsm, axis=(1, 2)),
                    np.sum(g_de * (np.exp(-2.0 * d12 / lpi) / d12) * dsm, axis=(1, 2)),
                    np.sum(3.0 * tdot_16 * g_de * (np.exp(-d12 / lpi) / d12) *
                           (1.0 - d12 / (2.0 * lpi)) * dsm, axis=(1, 2)),
                ])
                wt_r = np.exp(-(rig_16[:, 0] - rig_16[:, 0].min()) / t_rot)
                wt_r /= np.sum(wt_r)
                r_acc += wu * (wt_r @ rig_16)
                if dv > 1.75 or rig_16[:, 0].min() < 0.05:
                    i_acc += wu * (wt_r @ rig_16)
                    continue
                order = np.argsort(rig_16[:, 0])[:2]
                iso_2 = np.zeros((2, 3))
                for m_i, k_st in enumerate(order):
                    ra0, ta0, rb0, tb0 = ra_16[k_st], ta_16[k_st], rb_16[k_st], tb_16[k_st]

                    def unpack_eval(x):
                        ua, te2a = exp_5shear(x[:5])
                        ub, te2b = exp_5shear(x[5:10])
                        ra, rb = ra0 @ ua.T, rb0 @ ub.T
                        ta = ta0 @ ua.T
                        ta /= np.linalg.norm(ta, axis=-1, keepdims=True)
                        tb = tb0 @ ub.T
                        tb /= np.linalg.norm(tb, axis=-1, keepdims=True)
                        la = float(np.sum(np.linalg.norm(np.roll(ra, -1, 0) - ra, axis=-1)))
                        lb = float(np.sum(np.linalg.norm(np.roll(rb, -1, 0) - rb, axis=-1)))
                        rta = R_TP * np.sqrt(p24["poly_len"] / max(la, 1e-6))
                        rtb = R_TN * np.sqrt(n24["poly_len"] / max(lb, 1e-6))
                        es = (e_sh_c * (te2a + te2b) +
                              max(0.0, self_sp_val(ra, rta) - self_p0) +
                              max(0.0, self_sp_val(rb, rtb) - self_n0))
                        vsp, ssc, mvv = eval_all3(ra, ta, rta, rb + shift[None, :], tb, rtb)
                        return vsp + es, ssc, mvv

                    res = minimize(lambda x: unpack_eval(x)[0], np.zeros(10), method="Powell",
                                   options={"xtol": 5e-3, "ftol": 0.25, "maxiter": 12})
                    vt_v, ss_v, mv_v = unpack_eval(res.x)
                    iso_2[m_i] = [vt_v, ss_v, mv_v] if vt_v < rig_16[k_st, 0] else rig_16[k_st]
                wt_i = np.exp(-(iso_2[:, 0] - iso_2[:, 0].min()) / t_rot)
                wt_i /= np.sum(wt_i)
                i_acc += wu * (wt_i @ iso_2)
            out_rig[idx], out_iso[idx] = r_acc, i_acc
        return out_rig, out_iso

    rig_s1, iso_s1 = relax_channel(frames_s1)
    rig_s0, iso_s0 = relax_channel(frames_s0)

    rf = np.linspace(0.02, 24.0, 960)
    dr = rf[1] - rf[0]
    kd = HB2_2MU_NP / (dr ** 2)
    g5_rf = np.exp(-(rf[:, None] ** 2) * al5[None, :])
    spn = np.maximum(0.0, g5_rf @ fits["s_pn"])
    f2_r = 1.0 / (1.0 + spn)
    df2_r = 2.0 * (g5_rf @ (al5 * fits["s_pn"])) * (f2_r ** 2)
    rm = np.concatenate([[0.5 * dr], 0.5 * (rf[:-1] + rf[1:]), [rf[-1] + 0.5 * dr]])
    f2_m = 1.0 / (1.0 + np.maximum(0.0, np.exp(-(rm[:, None] ** 2) * al5[None, :]) @ fits["s_pn"]))
    fl, fr = f2_m[:-1], f2_m[1:]
    t_diag_s = kd * (fl + fr) + HB2_2MU_NP * df2_r
    t_diag_d = t_diag_s + 6.0 * HB2_2MU_NP * f2_r / (rf ** 2)
    gm_rf = np.exp(-(rf[:, None] ** 2) * betas[None, :])

    c_odc1 = sog["VC_pn_od"]
    c_sc1 = (sog["VC_pn_od"] - sog["VC_pn_ev"]) / g_s_bank
    c_od0 = sog["V0_pn_od"]
    c_s0 = (sog["V0_pn_od"] - sog["V0_pn_ev"]) / (g_s_bank - c_fb_bank)

    dv1 = (iso_s1[:, 0] - rig_s1[:, 0]) - G_M_FIXED * (iso_s1[:, 2] - rig_s1[:, 2])
    dv0 = (iso_s0[:, 0] - rig_s0[:, 0]) - G_M_FIXED * (iso_s0[:, 2] - rig_s0[:, 2])
    rs1 = iso_s1[:, 1] / np.maximum(rig_s1[:, 1], 1e-9)
    rs0 = iso_s0[:, 1] / np.maximum(rig_s0[:, 1], 1e-9)

    od1_iso = (gm_rf @ c_odc1) + np.interp(rf, d_scan, dv1, left=dv1[0], right=0.0)
    od0_iso = (gm_rf @ c_od0) + np.interp(rf, d_scan, dv0, left=dv0[0], right=0.0)
    sc1_iso = (gm_rf @ c_sc1) * np.interp(rf, d_scan, rs1, left=rs1[0], right=1.0)
    sc0_iso = (gm_rf @ c_s0) * np.interp(rf, d_scan, rs0, left=rs0[0], right=1.0)

    r1_bes = 4.4934094579 * (HBAR_C / M_N)

    def vt_f2_fn(r_v):
        x = r_v / R_PI
        ra = np.atleast_1d(r_v)
        sp = np.maximum(0.0, np.exp(-(ra[:, None] ** 2) * al5[None, :]) @ fits["s_pn"])
        sp = float(sp[0]) if np.ndim(r_v) == 0 else sp
        return (-(0.9 * np.sqrt(ALPHA)) * (HBAR_C / R_PI) *
                (1.0 + 3.0 / x + 3.0 / (x ** 2)) * (np.exp(-x) / x) *
                ((1.0 - np.exp(-((r_v / r1_bes) ** 2))) ** 2)) / (1.0 + sp)

    vt_rf = vt_f2_fn(rf)

    def solve_d_iso(gs_v, full=False):
        vc = -gs_v * sc1_iso + od1_iso
        ab = np.zeros((3, 2 * len(rf)))
        ab[0, 0::2] = t_diag_s + vc
        ab[0, 1::2] = t_diag_d + vc - 2.0 * vt_rf
        ab[1, 0::2] = np.sqrt(8.0) * vt_rf
        ab[2, 0:-2:2] = ab[2, 1:-2:2] = -kd * fr[:-1]
        if not full:
            return float(eig_banded(ab, lower=True, eigvals_only=True, select="i", select_range=(0, 0))[0])
        ev, vc_ = eig_banded(ab, lower=True, select="i", select_range=(0, 0))
        u, w = vc_[0::2, 0].copy(), vc_[1::2, 0].copy()
        if u[8] < 0.0:
            u, w = -u, -w
        nm = float(np.sqrt(_TRAPZ(u ** 2 + w ** 2, rf)))
        return float(ev[0]), u / nm, w / nm

    gs_iso = float(brentq(lambda g: solve_d_iso(g, False) + 2.22457, 10.0, 220.0, xtol=1e-6))
    ed_i, ud_i, wd_i = solve_d_iso(gs_iso, True)
    pd_i = 100.0 * float(_TRAPZ(wd_i ** 2, rf))
    qd_i = float(_TRAPZ((rf ** 2) * wd_i * (np.sqrt(8.0) * ud_i - wd_i), rf) / 20.0)
    gam_d = float(np.sqrt(2.0 * MU_NP * abs(ed_i)) / HBAR_C)
    rmax_bc = rf[-1] + dr
    def f_dec(r):
        return np.exp(-gam_d * r) * (1.0 + 3.0 / (gam_d * r) + 3.0 / ((gam_d * r) ** 2))

    def f_inc(r):
        return np.exp(+gam_d * r) * (1.0 - 3.0 / (gam_d * r) + 3.0 / ((gam_d * r) ** 2))
    
    c_d = f_dec(rmax_bc) / f_inc(rmax_bc)
    mk = (rf >= 14.0) & (rf <= 18.0)
    as_i = float(np.mean(ud_i[mk] / (np.exp(-gam_d * rf[mk]) - np.exp(-gam_d * (2.0 * rmax_bc - rf[mk])))))
    eta_i = float(np.mean(wd_i[mk] / (f_dec(rf[mk]) - c_d * f_inc(rf[mk])))) / as_i

    vc_iso_arr = -gs_iso * sc1_iso + od1_iso

    def stapp_iso(e_lab):
        e_cm = (M_P / (M_P + M_N)) * e_lab
        k = float(np.sqrt(2.0 * MU_NP * e_cm) / HBAR_C)

        def rhs(r_v, y_v):
            u_, up_, w_, wp_ = y_v
            vc_ = float(np.interp(r_v, rf, vc_iso_arr))
            vt_ = float(vt_f2_fn(r_v))
            g5 = np.exp(-(r_v ** 2) * al5)
            sig_ = max(0.0, float(g5 @ fits["s_pn"]))
            dsig_ = float((-2.0 * r_v * al5 * g5) @ fits["s_pn"]) if sig_ > 0.0 else 0.0
            fr_ = 1.0 / (1.0 + sig_)
            dfr_ = -dsig_ / ((1.0 + sig_) ** 2)
            return [
                up_,
                (-dfr_ * (up_ - u_ / r_v) + (vc_ * u_ + np.sqrt(8.0) * vt_ * w_ - e_cm * u_) / HB2_2MU_NP) / fr_,
                wp_,
                (-dfr_ * (wp_ - w_ / r_v) + (6.0 * fr_ / (r_v ** 2)) * w_ +
                 ((vc_ - 2.0 * vt_) * w_ + np.sqrt(8.0) * vt_ * u_ - e_cm * w_) / HB2_2MU_NP) / fr_,
            ]

        r0, r1 = 1e-3, 20.0
        s1 = solve_ivp(rhs, (r0, r1), [r0, 1.0, 0.0, 0.0], method="DOP853", rtol=1e-8, atol=1e-10)
        s2 = solve_ivp(rhs, (r0, r1), [0.0, 0.0, r0 ** 3, 3.0 * (r0 ** 2)], method="DOP853", rtol=1e-8, atol=1e-10)
        kr = k * r1
        j0, j2, y0, y2 = spherical_jn(0, kr), spherical_jn(2, kr), spherical_yn(0, kr), spherical_yn(2, kr)
        j0p, j2p = spherical_jn(0, kr, True), spherical_jn(2, kr, True)
        y0p, y2p = spherical_yn(0, kr, True), spherical_yn(2, kr, True)
        f_m = np.diag([kr * j0, kr * j2])
        fp_m = np.diag([k * (j0 + kr * j0p), k * (j2 + kr * j2p)])
        g_m = np.diag([-kr * y0, -kr * y2])
        gp_m = np.diag([-k * (y0 + kr * y0p), -k * (y2 + kr * y2p)])
        ab_m = np.linalg.solve(
            np.block([[f_m, g_m], [fp_m, gp_m]]),
            np.vstack([[[s1.y[0, -1], s2.y[0, -1]], [s1.y[2, -1], s2.y[2, -1]]],
                       [[s1.y[1, -1], s2.y[1, -1]], [s1.y[3, -1], s2.y[3, -1]]]])
        )
        k_m = ab_m[2:, :] @ np.linalg.inv(ab_m[:2, :])
        s_m = (np.eye(2) + 1.0j * k_m) @ np.linalg.inv(np.eye(2) - 1.0j * k_m)
        d0, d2 = 0.5 * np.angle(s_m[0, 0]), 0.5 * np.angle(s_m[1, 1])
        if d0 < 0.0:
            d0 += np.pi
        e1 = 0.5 * np.arcsin(np.clip(float(np.real(-1.0j * s_m[0, 1] * np.exp(-1.0j * (d0 + d2)))), -1.0, 1.0))
        return float(np.degrees(d0)), float(np.degrees(d2)), float(np.degrees(e1))

    stapp_i = {el: stapp_iso(el) for el in (25.0, 50.0, 100.0)}

    def solve_1s0_iso(cfb_v):
        v0 = (-gs_iso + cfb_v) * sc0_iso + od0_iso
        m_in = len(rf) - 1
        off = -kd * fr[:-1]
        ab_s = np.zeros((3, m_in))
        ab_s[0, 1:], ab_s[2, :-1] = off[:-1], off[:-1]
        ab_s[1, :] = t_diag_s[:-1] + v0[:-1]
        rhs = np.zeros(m_in)
        rhs[-1] = -off[-1]
        u_s = np.append(solve_banded((1, 1), ab_s, rhs), 1.0)
        du = (u_s[-1] - u_s[-3]) / (2.0 * dr)
        return float(rf[-2] - u_s[-2] / du)

    c_sc = np.linspace(-30.0, 50.0, 81)
    f_sc = np.array([1.0 / solve_1s0_iso(ct) + 1.0 / 23.74 for ct in c_sc])
    ib = int(np.where((f_sc[:-1] > 0.0) & (f_sc[1:] < 0.0))[0][0])
    cfb_iso = float(brentq(lambda c: 1.0 / solve_1s0_iso(c) + 1.0 / 23.74, c_sc[ib], c_sc[ib + 1], xtol=1e-6))

    def p1s0_iso(e_lab):
        e_cm = (M_P / (M_P + M_N)) * e_lab
        k = float(np.sqrt(2.0 * MU_NP * e_cm) / HBAR_C)
        v0_a = (-gs_iso + cfb_iso) * sc0_iso + od0_iso

        def rhs(r_v, y_v):
            u_, up_ = y_v
            v0_ = float(np.interp(r_v, rf, v0_a))
            g5 = np.exp(-(r_v ** 2) * al5)
            sig_ = max(0.0, float(g5 @ fits["s_pn"]))
            dsig_ = float((-2.0 * r_v * al5 * g5) @ fits["s_pn"]) if sig_ > 0.0 else 0.0
            fr_ = 1.0 / (1.0 + sig_)
            dfr_ = -dsig_ / ((1.0 + sig_) ** 2)
            return [up_, (-dfr_ * (up_ - u_ / r_v) + (v0_ - e_cm) * u_ / HB2_2MU_NP) / fr_]

        sol = solve_ivp(rhs, (1e-3, 18.0), [1e-3, 1.0], method="DOP853", rtol=1e-8, atol=1e-10)
        ang = (np.arctan2(k * sol.y[0, -1], sol.y[1, -1]) - k * 18.0 + 0.5 * np.pi) % np.pi - 0.5 * np.pi
        if ang < 0.0:
            ang += np.pi
        return float(np.degrees(ang))

    def pwave_iso(v_arr, e_lab):
        e_cm = (M_P / (M_P + M_N)) * e_lab
        k_cm = float(np.sqrt(e_cm / HB2_2MU_NP))
        m_in = len(rf) - 1
        tp_d = t_diag_s + 2.0 * HB2_2MU_NP * f2_r / (rf ** 2)
        off = -kd * fr[:-1]
        ab_p = np.zeros((3, m_in))
        ab_p[0, 1:], ab_p[2, :-1] = off[:-1], off[:-1]
        ab_p[1, :] = tp_d[:-1] + v_arr[:-1] - e_cm
        rhs = np.zeros(m_in)
        rhs[-1] = -off[-1]
        u_p = np.append(solve_banded((1, 1), ab_p, rhs), 1.0)
        r1, r2, u1, u2 = rf[-6], rf[-1], u_p[-6], u_p[-1]
        return float(np.rad2deg(np.arctan(
            (u1 * r2 * spherical_jn(1, k_cm * r2) - u2 * r1 * spherical_jn(1, k_cm * r1)) /
            (u1 * r2 * spherical_yn(1, k_cm * r2) - u2 * r1 * spherical_yn(1, k_cm * r1))
        )))

    vls_u = -3.0 * ((HBAR_C ** 2) / (2.0 * M_0)) * (2.0 * (g5_rf @ (al5 * fits["l_pn"])))
    vt_3p = -(1.0 / 3.0) * vt_rf
    p3_50 = (
        pwave_iso(od1_iso - 4.0 * vt_3p - 2.0 * vls_u, 50.0),
        pwave_iso(od1_iso + 2.0 * vt_3p - 1.0 * vls_u, 50.0),
        pwave_iso(od1_iso - 0.4 * vt_3p + 1.0 * vls_u, 50.0),
    )
    return {
        "gs_iso": gs_iso, "cfb_iso": cfb_iso, "pd_i": pd_i, "qd_i": qd_i,
        "as_i": as_i, "eta_i": eta_i, "stapp_i": stapp_i,
        "p1s0_50": p1s0_iso(50.0), "p1s0_100": p1s0_iso(100.0), "p3_50": p3_50,
    }


def main():
    t0 = time.time()
    rst_n, l_p, l_n, t_rot, p48, n48, p36, n36, p24, n24 = build_unfolded_strings()
    gp, gn, eta_csb, al5, fits = build_wakes_from_strings(p48, n48)
    d_grid, ch = build_intrinsic_cone_channels(p36, n36, t_rot)
    vec, b85, betas, sog, obs = calibrate_pack_and_verify(eta_csb, al5, fits, d_grid, ch)
    iso = verify_isochoric_5shear_sl3(
        p24, n24, t_rot, betas, al5, fits, sog, obs["g_s"], obs["c_fb"]
    )

    print("=== MODULE 00: FIRST-PRINCIPLES PART II BANK BUILDER ===", flush=True)
    print(f"  1. Unfolded Strings : (r_t/L)_n = {rst_n:.9f} | L_p = {l_p:.4f} > L_n = {l_n:.4f} fm "
          f"| T_rot = {t_rot:.2f} MeV")
    print(f"  2. A=1 Virial CSB   : gamma_p = {gp:.5f}, gamma_n = {gn:.5f} "
          f"-> eta_CSB = {eta_csb:.5f}")
    print(f"  3. A=2 Calibration  : G_S = {obs['g_s']:.2f}, C_FB = {obs['c_fb']:+.2f}, "
          f"G_M = {G_M_FIXED:.1f} (G_B == 0) | SOG max RMS = {obs['max_rms']:.4f} MeV")
    print(f"     2H SRG-Cone Bank : E_d = {obs['e_d']:+.4f} MeV, P_D = {obs['p_d']:.2f}%, "
          f"Q_d = {obs['q_d']:+.4f} fm^2, r_E = {obs['re_d']:.3f} fm")
    print(f"     2H Bare Rung-1/2 : P_D = {obs['pd_bare']:.2f}%, Q_d = {obs['qd_bare']:+.4f} fm^2, "
          f"A_S = {obs['as_bare']:.4f} fm^-1/2, eta = {obs['eta_bare']:.5f} (Exp 0.0256), "
          f"mu_d = {obs['mu_d_bare']:+.4f} u_N")
    s25, s50, s100 = obs["stapp_bare"][25.0], obs["stapp_bare"][50.0], obs["stapp_bare"][100.0]
    print(f"     3S1-3D1 (Rigid)  : 25 MeV ({s25[0]:+.1f}, {s25[1]:+.1f}, eps1={s25[2]:+.2f}) | "
          f"50 MeV ({s50[0]:+.1f}, {s50[1]:+.1f}, eps1={s50[2]:+.2f}) | "
          f"100 MeV ({s100[0]:+.1f}, {s100[1]:+.1f}, eps1={s100[2]:+.2f}) deg")
    print(f"     1S0 & M1 Capture : a_np = {obs['a_np']:+.2f} fm, r_0s = {obs['r_0s']:.2f} fm, "
          f"E_virt = +{obs['e_virt']:.1f} keV | sigma_th = {obs['sig_th']:.1f} mb (Exp 332.6)")
    print(f"     3P Parity Flip   : 25 MeV: {obs['d25_off']:+.2f} -> {obs['d25_on']:+.2f} deg | "
          f"50 MeV: {obs['d50_off']:+.2f} -> {obs['d50_on']:+.2f} deg")
    print(f"  4. 5-Shear SL(3,R)  : G_S = {iso['gs_iso']:.2f}, C_FB = {iso['cfb_iso']:+.2f} | "
          f"P_D = {iso['pd_i']:.2f}%, Q_d = {iso['qd_i']:+.4f} fm^2 (Exp +0.2859), "
          f"A_S = {iso['as_i']:.4f}, eta = {iso['eta_i']:.5f}")
    i25, i50, i100 = iso["stapp_i"][25.0], iso["stapp_i"][50.0], iso["stapp_i"][100.0]
    print(f"     3S1-3D1 (SL(3))  : 25 MeV ({i25[0]:+.1f}, {i25[1]:+.1f}, eps1={i25[2]:+.2f}) | "
          f"50 MeV ({i50[0]:+.1f}, {i50[1]:+.1f}, eps1={i50[2]:+.2f}) [Nijm +62.8,-6.5,+2.11] | "
          f"100 MeV ({i100[0]:+.1f}, {i100[1]:+.1f}, eps1={i100[2]:+.2f}) [Nijm +43.2,-12.2,+2.42]")
    print(f"     1S0 & 3P (SL(3)) : 1S0(50/100) = ({iso['p1s0_50']:+.1f}, {iso['p1s0_100']:+.1f}) "
          f"[Nijm +40.5,+26.8] | 3P_0,1,2(50) = ({iso['p3_50'][0]:+.1f}, {iso['p3_50'][1]:+.1f}, "
          f"{iso['p3_50'][2]:+.1f}) [Nijm +10.7,-8.3,+5.9] deg")
    print("\n  5. Exported 385-Float Part II Bank (78-char Base85 literal for Modules 03--06):")
    print("STEP12_BANK_B85 = (")
    for idx in range(0, len(b85), 78):
        print(f'    "{b85[idx:idx + 78]}"')
    print(")")
    print(f"=== MODULE 00 COMPLETE (Elapsed: {time.time() - t0:.2f} s) ===", flush=True)
    

if __name__ == "__main__":
    main()
