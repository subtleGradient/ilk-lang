"""M05-final audit, items 2 (Stage 1/3/4 quadrature), 4 (sensitivity of literals),
5 (box consistency) and 6 (comparators). Ours, not Binyamin's.

Needs the replay board (m05final_replay.py output) to rebuild Stage 2's `core_out`
and tournament winners without rerunning the tournament. Everything first checks
that the rebuilt inputs reproduce the author's Stage 3/4 printout digit for digit.

Where an upstream function hard-codes a grid inside its body (Stage 3 radial grid,
Breit-Wigner energy scan, heavy-alpha WKB grids), the function is copied here with
the grid made a parameter. Each copy is checked to reproduce the upstream number at
the upstream grid before it is used at any other grid. Upstream line numbers refer
to trefoil_05_supernucleon_periodic_ladder.py at 03af72a.

Usage: ilk-python nuclear/theory/machines/m05final_checks.py REPLAY_JSON OUT_JSON
"""

import contextlib
import io
import json
import math
import os
import sys
import time

import numpy as np
from scipy.optimize import brentq
from scipy.special import loggamma, spherical_jn, spherical_yn, genlaguerre, gammaln

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from m05final_common import env_info, load_m05, peak_rss_mib  # noqa: E402

CORES = [("16O", 4), ("20Ne", 5), ("24Mg", 6), ("28Si", 7), ("32S", 8), ("36Ar", 9),
         ("40Ca", 10), ("52Fe", 13), ("56Ni", 14)]
FINAL_GRIDS = ("euler(6,5,6)", "euler(6,6,6)")


def rebuild_stage2(m05, eng, rep):
    """core_out and _TOURNAMENT_WINNERS from the replay board (M05 L1185-1215)."""
    core_out, info = {}, {}
    for nm, na in CORES:
        fin = [b for b in rep["board"] if b["na"] == na and b["grid"] in FINAL_GRIDS and b["diag"]]
        fin.sort(key=lambda b: b["E_LOCV4"])
        w = fin[0]
        pts = np.array(rep["winners"][str(na)])
        cfg = m05.prep_su4_cfg(eng, pts)
        sig_m = 0.5 * (cfg[11] + cfg[12])
        lam_m = (1.0 - m05.ETA_CAV_PKT * (sig_m / (1.0 + sig_m))) ** (-0.5)
        re_v = float(np.sqrt(w["r2"] + lam_m * (m05.R2_EP + m05.RE2_N)))
        core_out[nm] = (w["E_C3"], w["E_LOCV4"], re_v, sig_m)
        info[nm] = {"arch": w["arch"], "sc": w["sc"], "E_C3": w["E_C3"], "E_LOCV4": w["E_LOCV4"],
                    "rE": re_v, "sig_m": sig_m}
        m05._TOURNAMENT_WINNERS[na] = pts.copy()
    return core_out, info


def capture(fn, *a, **k):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        r = fn(*a, **k)
    return r, buf.getvalue()


# ---------------------------------------------------------------- Stage 3A levels on a chosen radial grid
def stage3_levels(m05, eng, core_out, r_m, n_g):
    """Our copy of M05 L1374-1453 with (r_m, n_g) as parameters."""
    rc = (np.arange(n_g) + 0.5) * (r_m / n_g)
    S = m05.solve_quasiparticle_sturm_liouville
    out = {}
    for core_nm, na_c, sc_c in [("16O", 4, 1.60), ("40Ca", 10, 2.42)]:
        _, e_core, _, _ = core_out[core_nm]
        m_a0 = 2.0 * na_c * (m05.M_P + m05.M_N) + e_core
        mup_n = (m05.M_N * m_a0) / (m05.M_N + m_a0)
        mup_p = (m05.M_P * m_a0) / (m05.M_P + m_a0)
        muh_n = (m05.M_N * (m_a0 - m05.M_N)) / m_a0
        muh_p = (m05.M_P * (m_a0 - m05.M_P)) / m_a0
        vpn, vhn, vcpn, vchn, sgn, dln = m05.build_core_quasiparticle_fields(eng, rc, na_c, sc_c, False)
        vpp, vhp, vcpp, vchp, sgp, dlp = m05.build_core_quasiparticle_fields(eng, rc, na_c, sc_c, True)
        if na_c == 4:
            out["17O d5/2"] = S(rc, mup_n, 2, 2.5, 0, vpn, vcpn, sgn, dln)[0]
            out["17O s1/2"] = S(rc, mup_n, 0, 0.5, 1, vpn, vcpn, sgn, dln)[0]
            out["17O d3/2"] = S(rc, mup_n, 2, 1.5, 0, vpn, vcpn, sgn, dln)[0]
            out["17F d5/2"] = S(rc, mup_p, 2, 2.5, 0, vpp, vcpp, sgp, dlp)[0]
            eh12 = S(rc, muh_p, 1, 0.5, 0, vhp, vchp, sgp, dlp)[0]
            eh32 = S(rc, muh_p, 1, 1.5, 0, vhp, vchp, sgp, dlp)[0]
            out["15N p1/2^-1"] = -eh12
            out["15N Ex3/2-"] = eh12 - eh32
            out["15O p1/2^-1"] = -S(rc, muh_n, 1, 0.5, 0, vhn, vchn, sgn, dln)[0]
        else:
            out["41Ca f7/2"] = S(rc, mup_n, 3, 3.5, 0, vpn, vcpn, sgn, dln)[0]
            out["41Ca p3/2"] = S(rc, mup_n, 1, 1.5, 1, vpn, vcpn, sgn, dln)[0]
            out["41Sc f7/2"] = S(rc, mup_p, 3, 3.5, 0, vpp, vcpp, sgp, dlp)[0]
            out["39K d3/2^-1"] = -S(rc, muh_p, 2, 1.5, 0, vhp, vchp, sgp, dlp)[0]
            out["39Ca d3/2^-1"] = -S(rc, muh_n, 2, 1.5, 0, vhn, vchn, sgn, dln)[0]
    return out


# ---------------------------------------------------------------- Breit-Wigner pole with a chosen energy scan
def bw_pole(m05, eng, m_16o, r_match=18.0, n_g=900, e_lo=0.15, e_hi=1.80, n_e=60):
    """Our copy of M05 L489-521 with the energy scan as parameters."""
    dr = r_match / n_g
    rc = (np.arange(n_g) + 0.5) * dr
    rfi = (np.arange(n_g) + 1.0) * dr
    vpn, _, vcpn, _, sgn, dln = m05.build_core_quasiparticle_fields(eng, rc, 4, 1.60, False)
    mu = (m05.M_N * m_16o) / (m05.M_N + m_16o)
    hb = (m05.HBAR_C ** 2) / (2.0 * mu)
    dsg = np.abs(np.gradient(sgn, dr))
    fr = 1.0 / (1.0 + ((dsg / max(float(np.max(dsg)), 1e-12)) ** 2) * np.maximum(0.0, sgn))
    fi = np.interp(rfi, rc, fr)
    v_st = hb * fr * 6.0 / (rc ** 2) + vpn + vcpn - 3.0 * m05.HB2_2M0 * (-dln / rc) * (-1.5)

    def phase_at(e_mev):
        r_curr = rc[1] ** 2
        flux = (rfi[0] ** 2) * fi[0] * (r_curr - (rc[0] ** 2)) / dr
        for j in range(1, n_g):
            flux += (rc[j] ** 2) * dr * ((v_st[j] - e_mev) / hb) * r_curr
            dr_v = flux / ((rfi[j] ** 2) * fi[j])
            if j < n_g - 1:
                r_curr += dr * dr_v
            else:
                r_end, dr_end = r_curr + 0.5 * dr * dr_v, dr_v
        k = np.sqrt(e_mev / hb)
        kr = k * r_match
        j2, dj2 = float(spherical_jn(2, kr)), float(k * spherical_jn(2, kr, derivative=True))
        y2, dy2 = float(spherical_yn(2, kr)), float(k * spherical_yn(2, kr, derivative=True))
        return float(np.arctan2(dr_end * j2 - r_end * dj2, dr_end * y2 - r_end * dy2))

    e_scan = np.linspace(e_lo, e_hi, n_e)
    ph = np.unwrap([phase_at(e) for e in e_scan])
    dd = np.gradient(ph, e_scan[1] - e_scan[0])
    i = int(np.argmax(dd))
    return float(e_scan[i]), float(2.0 / dd[i]), float(ph[-1] - ph[0])


# ---------------------------------------------------------------- heavy-alpha WKB with chosen grids
def alpha_wkb_factory(m05, eng):
    """Our copy of M05 L1629-1680 with grid sizes and typed constants as parameters."""
    rf, drf = eng.rf, eng.dr_f
    s_a2 = 0.75 * eng.b2
    ker_a = (rf[None, :] / (np.sqrt(np.pi * s_a2) * rf[:, None])) * (
        np.exp(-((rf[:, None] - rf[None, :]) ** 2) / s_a2) -
        np.exp(-((rf[:, None] + rf[None, :]) ** 2) / s_a2))
    p_ex = np.exp(-(rf ** 2) / (2.0 * eng.b2))
    g5_f = np.exp(-(rf[:, None] ** 2) * eng.al5[None, :])
    w_ev_pn, w_od_pn = 0.5 * (1.0 + p_ex), 0.5 * (1.0 - p_ex)
    w_ev_s, w_od_s = 0.5 * (1.0 + p_ex), 1.5 * (1.0 - p_ex)
    ie, gm_f = eng.ie, eng.gm_f
    vp2_n = (w_ev_s * (gm_f @ ie["v0_nn"]) + w_od_s * eng.odd_rad["V1_nn_od"] +
             1.5 * (w_ev_pn * (gm_f @ ie["v0_c1"]) + w_od_pn * eng.odd_rad["VC_pn_od"]) +
             0.5 * (w_ev_pn * (gm_f @ ie["v0_c0"]) + w_od_pn * eng.odd_rad["V0_pn_od"]))
    vp3_n = (w_ev_s * (gm_f @ ie["dv_nn"]) + 1.5 * w_ev_pn * (gm_f @ ie["dv_c1"]) +
             0.5 * w_ev_pn * (gm_f @ ie["dv_c0"]))
    vp2_a = (ker_a * drf) @ vp2_n
    vp3_a = (ker_a * drf) @ vp3_n
    s_a_rf = (ker_a * drf) @ ((2.0 - p_ex) * (g5_f @ eng.fits["s_nn"]) + 2.0 * (g5_f @ eng.fits["s_pn"]))
    e4_0 = eng.alpha_immersion_eos(0.0)[0]
    m_alpha = 2.0 * m05.M_P + 2.0 * m05.M_N + e4_0
    c_fm_s = 2.99792458e23

    def wkb(a_d, z_d, g_saito, q_mev, n_rg=6000, n_r1=320, r0c=1.18, aws=0.54, bpn=7.8, hw=41.0):
        r1_h = np.linspace(0.02, 13.0, n_r1)
        r_0 = r0c * (float(a_d) ** (1.0 / 3.0))
        rho_raw = 1.0 / (1.0 + np.exp((r1_h - r_0) / aws))
        rho_d = rho_raw / float(np.sum(4.0 * np.pi * (r1_h ** 2) * rho_raw) * (r1_h[1] - r1_h[0]))
        r_out = (2.0 * z_d * m05.E2_COUL) / q_mev
        rg = np.linspace(0.5, max(r_out + 2.0, 38.0), n_rg)
        dr = rg[1] - rg[0]
        na_eff = float(a_d) / 4.0
        m_in = rg <= 14.5
        sg_r = np.zeros_like(rg)
        sg_r[m_in] = na_eff * m05.spherical_fold(rg[m_in], r1_h, rho_d, rf, s_a_rf)
        v_nuc = np.zeros_like(rg)
        u2_r = na_eff * m05.spherical_fold(rg[m_in], r1_h, rho_d, rf, vp2_a)
        u3_r = na_eff * m05.spherical_fold(rg[m_in], r1_h, rho_d, rf, vp3_a)
        v_nuc[m_in] = u2_r + 2.0 * sg_r[m_in] * u3_r
        v_coul = (2.0 * z_d * m05.E2_COUL) * (1.0 + 0.5 * sg_r) * m05.exact_coulomb_fold_sphere(
            rg, r1_h, rho_d, eng.b_core)
        v_tot = v_nuc + v_coul
        v_max = float(np.max(v_tot[rg > 5.0]))
        bar_idx = np.where((rg < r_out + 0.5) & (rg > 5.0) & (v_tot > q_mev))[0]
        r_in, r_exit = float(rg[bar_idx[0]]), float(rg[bar_idx[-1]])
        m_d = z_d * m05.M_P + (a_d - z_d) * m05.M_N - bpn * a_d
        mu = (m_alpha * m_d) / (m_alpha + m_d)
        kappa = np.sqrt(2.0 * mu * (1.0 + sg_r[bar_idx]) * (v_tot[bar_idx] - q_mev)) / m05.HBAR_C
        s2 = float(2.0 * np.sum(kappa) * dr)
        e_kin = 0.5 * (g_saito + 1.5) * (hw / (float(a_d + 4) ** (1.0 / 3.0)))
        two_tin = (4.0 * r_in) / (np.sqrt(2.0 * e_kin / mu) * c_fm_s)
        return v_max, r_in, r_exit, s2, float(np.log(2.0) * two_tin * np.exp(s2))
    return wkb


ALPHA_SPECS = [("212Po", 208, 82, 22, 8.9541, 2.99e-7), ("216Rn", 212, 84, 22, 8.2000, 4.50e-5),
               ("220Ra", 216, 86, 22, 7.5920, 1.79e-2), ("224Th", 220, 88, 22, 7.3040, 1.05e+0),
               ("238U", 234, 90, 24, 4.2699, 1.41e+17)]   # M05 L1696-1702 (daughter A, Z; G; Q; T_exp)

BETA_SPECS = [("n", 1, 1, False, 782.33, 1.0, 3.0, 0.00, 608.9),     # M05 L1721-1728 + parent A
              ("3H", 3, 2, False, 18.59, 1.0, 3.0, 0.18, 12.32 * 365.25 * 86400.0),
              ("15O", 15, 7, True, 1732.0, 1.0, 1.0 / 3.0, 0.30, 122.24),
              ("17F", 17, 8, True, 1738.4, 1.0, 7.0 / 5.0, 0.25, 64.49),
              ("39Ca", 39, 19, True, 5490.0, 1.0, 3.0 / 5.0, 0.32, 0.8596),
              ("41Sc", 41, 20, True, 5472.7, 1.0, 9.0 / 7.0, 0.28, 0.5962)]


def m05_beta(m05, zd, ibp, qk, mf2, mgt2, sgs):
    """M05 L1714-1736 as a function, so single inputs can be varied."""
    e_act = 2.0 * m05.O_NP_MOD * m05.M_N / m05.ALPHA
    gf = 1.0 / (np.sqrt(2.0) * e_act ** 2)
    w0 = 1.0 + (qk / 1e3) / m05.M_E
    fv = m05.sargent_fermi_integral(w0, zd, ibp)
    ga = m05.GA_GV_MOD / np.sqrt(1.0 + sgs)
    gam = (gf ** 2) * (m05.M_E ** 5) / (2.0 * np.pi ** 3) * (m05.O_NP_MOD ** 2) * (mf2 + ga ** 2 * mgt2) * fv
    return float(np.log(2.0) * m05.HBAR_MEV_S / gam), float(fv)


# ---------------------------------------------------------------- standard comparators
ALPHA_FS = 1.0 / 137.035999084
M_E = 0.51099895
HBARC = 197.3269804


def f_standard(q_kev, z_d, a, beta_plus):
    """Phase-space integral f with the relativistic Fermi function F0(Z, W) for a
    uniformly charged sphere's surface value, R = 1.2 A^(1/3) fm (e.g. Konopinski,
    Theory of Beta Radioactivity, 1966; Wilkinson, NIM 1982). No L0, C(W) or
    radiative corrections: those are percent-level (stated in the audit)."""
    w0 = 1.0 + q_kev / 1e3 / M_E
    z = -z_d if beta_plus else z_d
    g = math.sqrt(1.0 - (ALPHA_FS * z_d) ** 2)
    r = 1.2 * a ** (1.0 / 3.0) / (HBARC / M_E)

    def F0(w):
        p = math.sqrt(w * w - 1.0)
        if z == 0:
            return 1.0
        eta = ALPHA_FS * z * w / p
        lg = loggamma(complex(g, eta))
        val = 4.0 * (2.0 * p * r) ** (2.0 * (g - 1.0)) * math.exp(math.pi * eta) * \
            math.exp(2.0 * lg.real) / math.exp(2.0 * float(gammaln(2.0 * g + 1.0)))
        return val
    ws = np.linspace(1.0, w0, 4001)[1:-1]
    vals = np.array([F0(w) * math.sqrt(w * w - 1) * w * (w0 - w) ** 2 for w in ws])
    return float(np.trapezoid(vals, ws)) if hasattr(np, "trapezoid") else float(np.trapz(vals, ws))


FT_K = 6144.48       # s; 2 * Ft(0+->0+) = 2 * 3072.24 s (Hardy & Towner, PRC 102, 045501 (2020))
LAMBDA_GA = 1.2754   # |g_A/g_V|, PDG 2024


def viola_seaborg(z, q):    # Sobiczewski, Patyk, Cwiok, PLB 224 (1989) 1; even-even (h = 0); parent Z
    return (1.66175 * z - 8.5166) / math.sqrt(q) - 0.20228 * z - 33.9069


def royer(a, z, q):         # Royer, J. Phys. G 26 (2000) 1149, even-even; parent A, Z
    return -25.31 - 1.1629 * a ** (1.0 / 6.0) * math.sqrt(z) + 1.5864 * z / math.sqrt(q)


def ld_binding(a, z, c):
    n = a - z
    pair = (1 - n % 2 - z % 2) * c["P"] / math.sqrt(a)
    return (c["V"] * a - c["S"] * a ** (2 / 3) - c["A"] * (a / 2 - z) ** 2 / a * (4.0 if c.get("A4") else 1.0)
            - c["C"] * z * z / a ** (1 / 3) + pair)


# Geant4 G4NucleiProperties liquid drop, as in our block_bond.py LD_G4 (asym coefficient multiplies (A/2-Z)^2/A)
LD_G4 = {"V": 15.67, "S": 17.23, "A": 93.15, "C": 0.6984523, "P": 12.0}
# Rohlf, Modern Physics from alpha to Z0 (1994): a_A multiplies (A-2Z)^2/A = 4 (A/2-Z)^2/A
LD_ROHLF = {"V": 15.75, "S": 17.8, "A": 23.7, "A4": True, "C": 0.711, "P": 11.18}


def ho_r2_0d_1s(b):
    """<0d|r^2|1s> for HO radial functions of length b (numerical)."""
    r = np.linspace(1e-6, 12 * b, 20001)

    def R(n, l):
        x = (r / b) ** 2
        norm = math.sqrt(2.0 * math.exp(gammaln(n + 1)) / (b ** 3 * math.exp(gammaln(n + l + 1.5))))
        return norm * (r / b) ** l * np.exp(-x / 2) * genlaguerre(n, l + 0.5)(x)
    f = R(0, 2) * R(1, 0) * r ** 4
    return abs(float(np.sum(f) * (r[1] - r[0])))


def main():
    rep_path, out_path = sys.argv[1], sys.argv[2]
    t_all = time.time()
    with open(rep_path) as fh:
        rep = json.load(fh)
    with open(os.path.join(os.path.dirname(rep_path), "m05final-run.txt")) as fh:
        run_txt = fh.read()
    m05 = load_m05()
    eng = m05.SuperNucleonEngine(b_core=1.43)
    core_out, info = rebuild_stage2(m05, eng, rep)
    R = {"env": env_info(), "stage2_rebuilt": info}

    # --- self-check: rebuilt Stage 3 + 4 printout must equal the replay's
    (_, s3b), s3txt = capture(m05.run_stage3_particle_hole_and_iron_peak, eng, core_out)
    _, s4txt = capture(m05.run_stage4_continuum_halflife_mapper, eng, core_out)
    R["selfcheck_stage3_4_identical"] = (s3txt + s4txt) in run_txt
    R["stage3b_replay"] = dict(zip(("dE_step1", "dE_step2", "dM"), s3b))

    # --- item 2: Stage 1 box and box-free threshold
    t0 = time.time()
    st1 = {}
    for lbl, rb, ng in (("22fm/300 (author)", 22.0, 300), ("44fm/600", 44.0, 600), ("88fm/1200", 88.0, 1200)):
        s2n = brentq(lambda s: eng.singlet_pair_eos(s, False, rb, ng)[0], 0.0, 0.8, xtol=1e-6)
        s2p = brentq(lambda s: eng.singlet_pair_eos(s, True, rb, ng)[0], 0.0, 1.5, xtol=1e-6)
        st1[lbl] = {"sig_crit_2n": s2n, "sig_crit_2p": s2p}
    bf = {}
    for rm in (14.0, 18.0, 24.0, 36.0):
        for ng in (int(60 * rm), int(120 * rm)):
            bf[f"r_match={rm}, n={ng}"] = {
                "2n": brentq(lambda s: m05.singlet_zero_energy_flux(eng, s, False, rm, ng), 0.0, 0.8, xtol=1e-7),
                "2p": brentq(lambda s: m05.singlet_zero_energy_flux(eng, s, True, rm, ng), 0.0, 1.5, xtol=1e-7)}
    R["stage1_box"] = {"box": st1, "box_free": bf, "s": round(time.time() - t0, 1)}

    # --- item 5: Stage 3B gate under larger boxes (fixed dr = 22/300 fm)
    t0 = time.time()
    orig_spe = eng.singlet_pair_eos
    s3b_box = {}
    for rb, ng in ((22.0, 300), (44.0, 600), (88.0, 1200), (176.0, 2400)):
        eng.singlet_pair_eos = (lambda s, is_pp=False, r_box=rb, n_grid=ng: orig_spe(s, is_pp, r_box, n_grid))
        (_, v), txt = capture(m05.run_stage3_particle_hole_and_iron_peak, eng, core_out)
        gate = [ln.strip() for ln in txt.splitlines() if "Sigma_surf" in ln]
        rows = [ln.strip() for ln in txt.splitlines() if ln.strip().startswith(("54Fe", "56Fe"))]
        s3b_box[f"{rb:g}fm"] = {"dE_step1": v[0], "dE_step2": v[1], "dM": v[2], "gate_lines": gate, "rows": rows}
    eng.singlet_pair_eos = orig_spe
    R["stage3b_box"] = s3b_box
    R["stage3b_box_s"] = round(time.time() - t0, 1)

    # --- item 2: Stage 3A radial grid
    t0 = time.time()
    s3a = {}
    for lbl, rm, ng in (("18fm/320 (author)", 18.0, 320), ("18fm/640", 18.0, 640),
                        ("36fm/640", 36.0, 640), ("72fm/1280", 72.0, 1280)):
        s3a[lbl] = stage3_levels(m05, eng, core_out, rm, ng)
    R["stage3a_grid"] = s3a
    R["stage3a_grid_s"] = round(time.time() - t0, 1)

    # --- item 2: Breit-Wigner pole quadrature
    t0 = time.time()
    m_16o = 8.0 * (m05.M_P + m05.M_N) + core_out["16O"][1]
    bw = {}
    for lbl, kw in (("author r18 n900 E60", {}),
                    ("E600", {"n_e": 600}),
                    ("r24 n1200 E600", {"r_match": 24.0, "n_g": 1200, "n_e": 600}),
                    ("r14 n700 E600", {"r_match": 14.0, "n_g": 700, "n_e": 600}),
                    ("r18 n1800 E600", {"n_g": 1800, "n_e": 600}),
                    ("E 0.05-3.0, 1200", {"e_lo": 0.05, "e_hi": 3.0, "n_e": 1200})):
        bw[lbl] = dict(zip(("E_res", "Gamma_MeV", "phase_rise_rad"), bw_pole(m05, eng, m_16o, **kw)))
    up = m05.d32_breit_wigner_pole(eng, m_16o)
    bw["upstream_fn"] = {"E_res": up[0], "Gamma_MeV": up[1]}
    R["bw_pole"] = bw
    R["bw_pole_s"] = round(time.time() - t0, 1)

    # --- items 2/4: heavy-alpha WKB grids and typed constants
    t0 = time.time()
    wkb = alpha_wkb_factory(m05, eng)
    aw = {}
    for nm, ad, zd, gs, qa, tx in ALPHA_SPECS:
        base = wkb(ad, zd, gs, qa)
        aw[nm] = {"author": base, "rg x2, r1 x2": wkb(ad, zd, gs, qa, n_rg=12000, n_r1=640),
                  "rg x4, r1 x4": wkb(ad, zd, gs, qa, n_rg=24000, n_r1=1280),
                  "r0 1.18->1.20": wkb(ad, zd, gs, qa, r0c=1.20),
                  "a 0.54->0.65": wkb(ad, zd, gs, qa, aws=0.65),
                  "hw 41->45": wkb(ad, zd, gs, qa, hw=45.0),
                  "G -2": wkb(ad, zd, gs - 2, qa),
                  "Q +0.1 MeV": wkb(ad, zd, gs, qa + 0.1),
                  "T_exp": tx}
    R["alpha_wkb"] = aw
    R["alpha_wkb_s"] = round(time.time() - t0, 1)

    # --- item 6: alpha comparators (exposed; replay only)
    ac = {}
    for nm, ad, zd, gs, qa, tx in ALPHA_SPECS:
        ap, zp = ad + 4, zd + 2
        ac[nm] = {"log10_T_exp": math.log10(tx), "log10_T_M05": math.log10(aw[nm]["author"][4]),
                  "log10_T_VS": viola_seaborg(zp, qa), "log10_T_Royer": royer(ap, zp, qa)}
    R["alpha_comparators"] = ac

    # --- items 4/6: beta
    bc = {}
    for nm, a, zd, ibp, qk, mf2, mgt2, sgs, tx in BETA_SPECS:
        t_m, f_m = m05_beta(m05, zd, ibp, qk, mf2, mgt2, sgs)
        t_s0, _ = m05_beta(m05, zd, ibp, qk, mf2, mgt2, 0.0)
        f_s = f_standard(qk, zd, a, ibp)
        t_std = FT_K / (f_s * (mf2 + LAMBDA_GA ** 2 * mgt2))
        bc[nm] = {"T_exp": tx, "T_M05": t_m, "ratio_M05": t_m / tx, "f_M05": f_m,
                  "T_M05_sgs0": t_s0, "ratio_M05_sgs0": t_s0 / tx, "sgs": sgs,
                  "f_std": f_s, "T_std_sameM2": t_std, "ratio_std": t_std / tx,
                  "ft_exp_std_f": f_s * tx, "ft_needed_over_sp": (f_s * tx) * (mf2 + LAMBDA_GA ** 2 * mgt2) / FT_K}
    R["beta"] = bc
    e_act = 2.0 * m05.O_NP_MOD * m05.M_N / m05.ALPHA
    R["beta_constants"] = {"E_act_MeV": e_act, "G_F_eff_MeV-2": 1 / (math.sqrt(2) * e_act ** 2),
                           "G_F_eff_times_O_np": m05.O_NP_MOD / (math.sqrt(2) * e_act ** 2),
                           "G_F_Vud_PDG": 1.1663788e-11 * 0.97367, "g_A_M05": m05.GA_GV_MOD}

    # --- item 6: E2
    rc_17 = (np.arange(320) + 0.5) * (18.0 / 320.0)
    vpn16, _, vcpn16, _, sgn16, dln16 = m05.build_core_quasiparticle_fields(eng, rc_17, 4, 1.60, False)
    m_16o = 8.0 * (m05.M_P + m05.M_N) + core_out["16O"][1]
    mu_17o = (m05.M_N * m_16o) / (m05.M_N + m_16o)
    u_d52 = m05.solve_quasiparticle_wave(rc_17, mu_17o, 2, 2.5, 0, vpn16, vcpn16, sgn16, dln16)
    u_s12 = m05.solve_quasiparticle_wave(rc_17, mu_17o, 0, 0.5, 1, vpn16, vcpn16, sgn16, dln16)
    r2_mod = abs(float(np.sum((rc_17 ** 2) * u_d52 * u_s12)))
    en = m05.bernoulli_tidal_eeff(0, 1, 16, 8, core_out["16O"][3])
    ep = m05.bernoulli_tidal_eeff(1, 1, 16, 8, core_out["16O"][3])
    k = 3.0 / (4.0 * np.pi)

    def t_half(be2, eg):
        return 1e12 * np.log(2.0) * m05.HBAR_MEV_S / ((4.0 * np.pi * m05.ALPHA / 75.0) * (eg ** 5 / m05.HBAR_C ** 4) * be2)
    hw = 41.0 * 17 ** (-1.0 / 3.0)
    b_ho = m05.HBAR_C / math.sqrt(m05.M_0 * hw)
    r2_ho = ho_r2_0d_1s(b_ho)
    e2 = {"r2_M05_fm2": r2_mod, "eeff_n_M05": en, "eeff_p_M05": ep, "b_HO_fm (hw=41A^-1/3)": b_ho,
          "r2_HO_fm2": r2_ho,
          "B_17O_M05": k * en ** 2 * r2_mod ** 2, "B_17F_M05": k * ep ** 2 * (1.12 * r2_mod) ** 2,
          "B_17F_M05_without_1.12": k * ep ** 2 * r2_mod ** 2,
          "B_exp_implied_17O": None, "B_exp_implied_17F": None}
    # 'Exp' B(E2) implied by the code's own literal T_exp through the code's own rate formula
    e2["B_exp_implied_17O"] = e2["B_17O_M05"] * t_half(e2["B_17O_M05"], 0.8707) / 178.6
    e2["B_exp_implied_17F"] = e2["B_17F_M05"] * t_half(e2["B_17F_M05"], 0.4953) / 286.0
    for tag, (cn, cp) in {"BM (0.5, 1.5)": (0.5, 1.5), "USD (0.45, 1.36)": (0.45, 1.36)}.items():
        for rtag, r2 in (("M05 radial", r2_mod), ("HO radial", r2_ho)):
            e2[f"B_17O {tag} {rtag}"] = k * cn ** 2 * r2 ** 2
            e2[f"B_17F {tag} {rtag}"] = k * cp ** 2 * r2 ** 2
    R["e2"] = e2

    # --- item 6: liquid-drop masses (exposed; replay only)
    exp_e = {"16O": -127.619, "20Ne": -160.645, "24Mg": -198.257, "28Si": -236.537, "32S": -271.781,
             "36Ar": -306.717, "40Ca": -342.052, "52Fe": -447.698, "56Ni": -483.996}  # M05 L1134-1144
    ld = {}
    for nm, na in CORES:
        a, z = 4 * na, 2 * na
        ld[nm] = {"E_exp": exp_e[nm], "E_C3": info[nm]["E_C3"], "E_LOCV4": info[nm]["E_LOCV4"],
                  "E_LD_G4": -ld_binding(a, z, LD_G4), "E_LD_Rohlf": -ld_binding(a, z, LD_ROHLF)}
    ld["54Fe"] = {"E_exp": -471.764, "E_LD_G4": -ld_binding(54, 26, LD_G4), "E_LD_Rohlf": -ld_binding(54, 26, LD_ROHLF)}
    ld["56Fe"] = {"E_exp": -492.254, "E_LD_G4": -ld_binding(56, 26, LD_G4), "E_LD_Rohlf": -ld_binding(56, 26, LD_ROHLF)}
    R["masses"] = ld

    R["wall_s"] = round(time.time() - t_all, 1)
    R["peak_rss_MiB"] = round(peak_rss_mib(), 1)
    with open(out_path, "w") as fh:
        json.dump(R, fh, indent=1, default=float)
    print(json.dumps({k: R[k] for k in ("selfcheck_stage3_4_identical", "wall_s", "peak_rss_MiB")}))


if __name__ == "__main__":
    main()
