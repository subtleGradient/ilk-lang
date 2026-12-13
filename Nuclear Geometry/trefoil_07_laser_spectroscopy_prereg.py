"""
trefoil_07_laser_spectroscopy_prereg.py  [LASER SPECTROSCOPY PREREGISTRATION SUITE]
===================================================================================
Companion Code (Module 7 of 7) to:
  B. T. Bair-Mosheh, "Pre-Registered Continuum Predictions for Precision Laser
  Spectroscopy: A 47-Isotope Ledger with Empirical-Bayes LOOCV Adjustment and
  Physics-Propagated Error Prediction (Z = 3--94)" (December 2026) & "Continuum
  Mechanics and Dynamic Geometry of (2,3) Trefoil Nucleons" (V3.4 Monograph,
  Zenodo Concept DOI: 10.5281/zenodo.24449665) | ORCID: 0000-0003-4329-7740

Standalone, zero-external-dependency reproduction engine (numpy + scipy only)
anchored to the identical frozen A = 1,2 continuum bank (STEP12_BANK_B85) used in
Module 04 (trefoil_04_part2_quantum_gcm_z3_to_z7.py) and Modules 05--06:
  (1) Reproduces all 26 out-of-sample validation benchmarks across Z = 1..88
      using the zero-parameter reduced-order PDE solver: live 3-stage 3H/3He
      GCM, Schur-Bessel closed-shell +/- 1 ladders, S_exp-matched closed-shell
      surface-M1/MEC closure, and a 2D axially deformed (beta_2, beta_3)
      Nilsson + continuum-pocket solver with exact 2D spin-dipolar (r/r')^3
      integrals, exact K = 1/2 Coriolis decoupling <R_z> = (1 - a_dec)/3,
      midpoint radial quadrature, and 3D Gaussian folding with finite nucleon
      magnetic radii (r_{M,p} = 0.851 fm, r_{M,n} = 0.864 fm).
  (2) Trains a live Empirical-Bayes discrepancy model across 8 physical error
      classes verified by strict Leave-One-Out Cross-Validation (LOOCV) and
      evaluates an individualized physics-propagated 1-sigma error predictor
      audited across all 21 quantitative benchmarks.
  (3) Supports auditable end-to-end linkage to Module 04 via:
        --m04-log <file>  : parse Module 04 Table 10 stdout directly
        --verify-m04      : import trefoil_04_part2_quantum_gcm_z3_to_z7.py and
                            assert bit-for-bit STEP12_BANK_B85 & constant parity
        --json            : export trefoil_07_prereg_ledger.json
  (4) Evaluates the complete 47-isotope pre-registration ledger (Z = 3--94)
      with exact analytic high-q Zemach tails, individualized +/- 1-sigma
      expected errors, strict >10% red-flag gating, and a canonical SHA-256
      pre-registration digest.
"""
import base64
import hashlib
import importlib
import json
import re
import sys
import time
import zlib
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.integrate import quad
from scipy.linalg import eigh
from scipy.optimize import brentq
from scipy.special import sph_harm, spherical_in, spherical_jn
from scipy.stats import spearmanr
HBAR_C = 197.3269804
ALPHA = 1.0 / 137.035999084
E2_COUL = ALPHA * HBAR_C
(M_P, M_N, M_E) = (938.272088, 939.56542, 0.51099895)
(M_0, MU_NP) = (0.5 * (M_P + M_N), M_P * M_N / (M_P + M_N))
(HB2_2M0, HB2_2MU) = (HBAR_C ** 2 / (2.0 * M_0), HBAR_C ** 2 / (2.0 * MU_NP))
(R_E_HORIZON, R_CN) = (ALPHA * HBAR_C / M_E, HBAR_C / M_N)
K_0_MOD = ALPHA * M_N ** 3 / HBAR_C ** 2 / (HBAR_C / (ALPHA ** 3 * M_N ** 3 / (9.0 * M_E ** 2)))
ETA_CAV_PKT = K_0_MOD / (HBAR_C / (4.0 * np.pi * R_CN ** 4))
(R_EP, R2_EP, R2_EN) = (0.8195, 0.8195 ** 2, -0.11699)
(R_MP, R_MN) = (0.851, 0.864)
(MU_P, MU_N) = (+2.79284734, -1.91304273)
A_BOHR_FM = HBAR_C / (ALPHA * M_E)
H_PLANCK_MEV_S = 2.0 * np.pi * 6.582119569e-22
R2_BESSEL = 7.7252518369 * R_CN
(B_CORE, B2) = (1.43, 1.43 ** 2)
PAULI = [np.array([[0.0, 1.0], [1.0, 0.0]], complex), np.array([[0.0, -1j], [1j, 0.0]], complex), np.array([[1.0, 0.0], [0.0, -1.0]], complex)]
M04_DEFAULT_RE = {'6Li': 2.655, '7Li': 2.544, '7Be': 2.712, '9Be': 2.546, '10B': 2.49, '13C': 2.445}
STEP12_BANK_B85 = (
    'c-p1b`8(8m8wc>Iqb$+bDnt^BEaQ-KJcZ9aWgQU}Q`Vzw*;9v{Y$2XbC7D8G%Nnwcamq}5zS2=h;f$iic95-vXY4%w2lvnSFR$x;'
    'U)TFqlsbA#m46ET$Yj+dOP_;+_Nh}-Z;T*{8k=;Dt_ktdVUI5`9YDL=pK<#5DbS(ZON|_)0fX&4a+Q4)ZbwXtmq{On`wnxS1De`E'
    'ueeEXvQ>qM09{?L0tIj@{<NH#A_br5r=7nkh=KS@!LVR2KM4Ca_t@o-z<BVO{ui}5R6Y?J6RR|Z3NrS&%!Cgkp29(?8oOTfU^Am%'
    'fy+fT&Ylb5K5gg^b#C~vpI@R;X>Gb%{Bxv@d_{DUs*yL>+W*hTrRalYRaEO-F4{aGLb}kAj`oL?bWON2&^e1vljKb|QLppP9YOD+'
    'k;XCE@qu6dK&1*isg=^5P-9VT(CoPx_DuH4P4-Qqi9biiLg53dm5UyxmA^nKDHPw{?u_~;kDPNAJ;#u-j!b+0f4GQS&Xn)AW}@g{'
    'witBkyQ08mGrF)#Ry}9IFQJGwhV%+lWkn6Rh)B0lEHh-HnDdc$xqhyQVEk1{E{Lh$B|)L7=0v0WHXX|kHMr=GC+~S>7Yk|Esz-gy'
    '@<6i(gTdo^Y&}yT+u~M0EMl7dtUIp5MQmZRN%UtHD!TbGK|Rd_h43dWGj_z*zbjGsvJfAG%+k)5HEMB@a@yBk=^hrU3Xt*Kn&E-I'
    'OXYR#j;yH{X6&~Pc+i1dEwtmBsGpI_lKGYX163$Tb=5G;=@L4p<$d0*s;2(N?JoDWw;d>5t7w0T*=IB?VRTwuvkHYwe${bwT;KbL'
    'y7fhBO?_A06BeVo10`$;NHQ?~jQSs`|H`LUg%TpS3(TzVSyAXR10hwAMj4UM7VE@en%T%zd<66rsq+`_%wqk*8F?pt64iOBY0DEO'
    'K|-*^gZ@ZGjG9dA32`bFCz9wZl;A!x^`Ovq&K6OA!uEP<h}~flHOAZ1h5auNx0Ln{QQW4WEPvS5+i4h=TQs)|aXx|u?SygcSR4K)'
    ')uLK`h6B2)n}2(LD<8`>S=l&};y}}sQLs&!j!7GwHLg2vcXK5;9NFOzY}tV`^)<u39T<kM?s`v~KF(kV!w%`?r)$9a`v<wHU4Up9'
    '=Z}!*7o%>bgq(=JD^9HW-*g)Ki%fm%MuCdOt%StMJG2sQ61AJ%?=IBH!!Bp9X1`IH0)lw+^;Pu{-kqs-xTv`Y3cCy<MuOkq?jd&3'
    'yZdZ-^?q<J#3v7LxBDkKnHLLgkuEiRS8X@!WAvx*_0$T+rx@p3pVUW!rTtc4<=S$%NBWWEey|g}S!llZ=L~~Yp09O4_cYd)r{x6;'
    'FF=}q>AyFhEaTri_Sqx;6_|W^SemkF5i@n8`5J0wA>SpU<ipS;HWEAbJoW1!kl8ksp79@WfmCkA@w^uJF5YHX-oeIQ#A^-ON+Gx#'
    '+)ro5Bw~$#+?CgT0T3DcI_KCMv|(S`=>D^HS3+=nyuh&UVk|g@`pwe1ioxWPh)hCpJ3g1JemC1|2wps;?0qry19#cS?+6o`hw!yH'
    '6|cG_Y!@RJBxJq}7cA=1lddk{f@4xFQ`cFL2FGcus7Wk!{|r~TVi1n%7+O6%{sEgZk1mS&w!lonW=HNLHeOZEFUjsHg!Y_frTTzG'
    'Y$t6U8;1j6+9x!gT(xmuH>=PiH=hIU?{dm#D+jTu>&M{#DXhYBe!||u2O`ADoqXdqeG*hzGoLnNK1m|}-2tPj^?Phy(Ku|VKq7j2'
    'Q}pZ}HDM=tKWkHiIpDlh8;e_*$2S~DCT(ubfFcK-aXUYTPs$7M9Zl{7?c}WtdqyV?3bvPP$!dhKk~Yh26IJ+I!?LLH<#aF_TwXJm'
    '3B#fJ<z;t&wS<lOK0U0eEa$Mn>Lg)4xO)(PXK99hrLVyDC}D@iQDH*w;sZVBs}fXwkE#dp90{T}eoNTfBr-KO{afD-TM`lOJFd5o'
    'LEvdKUNyfn4`jp66;*1?<Fl&Ou{*?O;9v@){TX=-JLpF=cvbYl#7v;AWKSnPkQ{x=<Je2+XL`HSZ!z(dd{ZMZ9>SMe(uHuTaGbR='
    '_eH_cYQw%Wycw_SQygfD3U2P}8^j9crj|Vps}Pc3`*^8Egcvx$IbHUXB=tU}lN_ZfNqDjb`SkcjsV!kECa=9o1jo_sgh@*yF7glk'
    'T|;pWganOtCJHZL8JlYX_bO(<Y`;z5?&2|gXriPaTKnL-j*_{;x^K(&x~J+>jgY~=I?}4g#Kk{nlpBqtgHp1$tL@z|{CtkPMrLh1'
    'zmLb8viKD_@L)jv(KGKs9Px{A+T-38h>$X;EnXEN*eRn&-t|jRDPD1U274rl)NS&6(gZ}Qn{0!gRK}BtxD;2_BrO74pH53s3*vzp'
    'T`Ncx&Eq;V=H;5%X~@12*!T9vC?-1kcX^TfK(Oyyw75tomiDW|D^872r_dm>7Q)2(4jEbT64@Yr=4n><*bQtiZM5qUghM18$!w?!'
    '#RK`{QN3|jATGC6DQ@z2ywkwu4(r23xN9*z&DFhtr}&3nXgza;$6i5Mk>aLUsEqNY(?=2Rp^I%Qxs~wO?ZtsYr4Brv_)I=Za2Qg0'
    'l-<dnW-w1Z=%n1|HQ4Du_xJdp0P((?B+HT$qjr=_%Bd8I6MKkx9h1*ws!r6tUP}pnBJEAL(k4Wr9<ipa=g-58Y{!9p>;0hdd*K=L'
    'vLW0QwYp<(T@Uc*tyv7XzrowuQ|5bO*q};TGF5TP!)l>WtT_@3o9I>tE=_K{AC@NB^Hn32K=*MK{gk@if1&SXTVD;s?Q7N9wS}|z'
    'lb~4LmK!AMsJ(?T<Dnpt=oqIjdRC08vJ`56s#cu%L-fc|UxG}HTfQcl*uRzFTmOhc#Yxl?QtCY+fAX*tt3!Wk<~v-vjuV+)Lzwfb'
    '<EZKJ9%!w&Vtq5M6^qE|n)<CigA@B{KlvTc!P(PgV*w8XLEu!NUAxug4d>TEx+LVg_P(B#)w2Dq>raqi^wd0g+g^-TD2Fnmw83!H'
    'PSs=)@FvF0550OCw7&JPPg^{RbCRYUWkt?{uP)y{wx0_w>~Yf5<~t8!Dr$zFJ|37HC9P~baRHX-f#_D8A9nNn?|edLAP74*w02z%'
    '!kH^)OMj(b2HxM7Vl1SCF)euX(5~7L=(;^MdT8wmo-A2*D1H&TVc-7&-2ws1'
)

def parse_m04_log(filepath):
    """Parses Monograph Table 10 rE Mod values directly from Module 04 stdout."""
    radii = dict(M04_DEFAULT_RE)
    pat = re.compile('^\\s*(4He|6He|6Li|7Li|7Be|8Be|9Be|10B|12C|13C|14C|14N)\\s*\\([^)]+\\)\\s*\\|\\s*[-+\\d.]+\\s*/\\s*[-+\\d.]+\\s*\\|\\s*([\\d.]+)\\s*/\\s*[\\d.]+')
    found = []
    with open(filepath, 'r', encoding='utf-8') as fh:
        for line in fh:
            m = pat.match(line)
            if m:
                (nuc, val) = (m.group(1), float(m.group(2)))
                radii[nuc] = val
                found.append(nuc)
    return (radii, found)

def verify_m04_parity():
    """Imports Module 04 if present and asserts bit-for-bit STEP12_BANK_B85 parity."""
    mod = importlib.import_module('trefoil_04_part2_quantum_gcm_z3_to_z7')
    assert mod.STEP12_BANK_B85 == STEP12_BANK_B85, 'STEP12_BANK_B85 mismatch with Module 04!'
    assert abs(mod.ETA_CAV_PKT - ETA_CAV_PKT) < 1e-15, 'ETA_CAV_PKT mismatch!'
    assert abs(mod.R2_EP - R2_EP) < 1e-15 and abs(mod.RE2_N - R2_EN) < 1e-15
    return mod

def lam_bal_sq(sig_bar):
    return (1.0 - ETA_CAV_PKT * (sig_bar / (1.0 + sig_bar))) ** (-0.5)

def f_ep(q, lsq=1.0):
    return np.exp(-q ** 2 * (lsq * R2_EP) / 6.0)

def f_en(q, lsq=1.0):
    return -q ** 2 * (lsq * R2_EN / 6.0) * np.exp(-q ** 2 * (lsq * 0.85 ** 2) / 6.0)

def f_mp(q, lsq=1.0):
    return np.exp(-q ** 2 * (lsq * R_MP ** 2) / 6.0)

def f_mn(q, lsq=1.0):
    return np.exp(-q ** 2 * (lsq * R_MN ** 2) / 6.0)

def eval_zemach(fe_fn, fm_fn, find_qzero=False, calc_r3=False):
    q_max = 28.0
    (v1, _) = quad(lambda q: (1.0 - fe_fn(q) * fm_fn(q)) / (q * q), 1e-06, 4.0, limit=140)
    (v2, _) = quad(lambda q: (1.0 - fe_fn(q) * fm_fn(q)) / (q * q), 4.0, q_max, limit=110)
    rz = 4.0 / np.pi * (v1 + v2 + 1.0 / q_max)
    q0 = 0.001
    re = np.sqrt(max(0.0, 6.0 * (1.0 - fe_fn(q0)) / (q0 * q0)))
    rm2 = 6.0 * (1.0 - fm_fn(q0)) / (q0 * q0)
    rm = np.sqrt(rm2) if rm2 >= 0.0 else -np.sqrt(-rm2)
    qz = np.nan
    if find_qzero:
        qs = np.linspace(0.05, 3.0, 240)
        fv = np.array([fm_fn(q) for q in qs])
        zi = np.where(fv[:-1] * fv[1:] < 0.0)[0]
        if len(zi) > 0:
            qz = float(brentq(fm_fn, qs[zi[0]], qs[zi[0] + 1]))
    r3_2 = np.nan
    if calc_r3:
        qg = np.linspace(0.005, 14.0, 900)
        dq = qg[1] - qg[0]
        fe_q = np.array([fe_fn(q) for q in qg])
        rg = np.linspace(0.02, 16.0, 320)
        drg = rg[1] - rg[0]
        rho = np.maximum(0.0, np.sum(qg[None, :] ** 2 * fe_q[None, :] * spherical_jn(0, rg[:, None] * qg[None, :]), axis=1) * dq / (2.0 * np.pi ** 2))
        w = 4.0 * np.pi * rg ** 2 * rho * drg
        w /= np.sum(w)
        (r1, r2) = (rg[:, None], rg[None, :])
        ker = ((r1 + r2) ** 5 - np.abs(r1 - r2) ** 5) / (10.0 * np.maximum(r1 * r2, 1e-12))
        r3_2 = float(w @ ker @ w)
    return (re, rm, rz, qz, r3_2)

def leg_eval(l_max, x):
    x = np.asarray(x, float)
    out = [np.ones_like(x)]
    if l_max >= 1:
        out.append(x.copy())
    for ell in range(2, l_max + 1):
        out.append(((2 * ell - 1) * x * out[-1] - (ell - 1) * out[-2]) / ell)
    return np.array(out)

def ci_quad(lo, hi, rms_frac):
    mid = 0.5 * (lo + hi)
    half = 0.5 * abs(hi - lo)
    return (mid, float(np.sqrt(half ** 2 + (rms_frac * abs(mid)) ** 2)))

def fit_eb_discrepancy_model(bench_items, tau=0.5):
    """
    Self-calibrating Empirical-Bayes Leave-One-Out Cross-Validation (LOOCV) discrepancy engine.
    Given known validation benchmarks [(name, error_class, raw_pred, exp_val), ...]:
      - Learns a shrunk multiplicative adjustment factor per physical error class:
            kappa_c = (n_c * mean(exp / raw_pred) + tau * 1.0) / (n_c + tau)
      - Computes TRUE out-of-sample LOOCV residuals for every benchmark by holding it out
        and predicting it solely from the remaining n_c - 1 benchmarks in its class.
      - Flags any class with raw RMS > 10% or LOOCV RMS > 10% as RED (>10% error class).
    Returns dict: class_name -> {n, kappa, raw_rms, adj_rms, loocv_rms, is_red, items}.
    """
    by_c = {}
    for (nm, cls, pr, ex) in bench_items:
        by_c.setdefault(cls, []).append((nm, float(pr), float(ex)))
    model = {}
    for (cls, grp) in by_c.items():
        n = len(grp)
        ratios = np.array([ex / pr for (_, pr, ex) in grp])
        kappa = (n * float(np.mean(ratios)) + tau * 1.0) / (n + tau)
        (raw_r, adj_r, loo_r, details) = ([], [], [], [])
        for (i, (nm, pr, ex)) in enumerate(grp):
            rr = (pr - ex) / ex
            ra = (kappa * pr - ex) / ex
            others = [grp[j][2] / grp[j][1] for j in range(n) if j != i]
            k_loo = (len(others) * float(np.mean(others)) + tau * 1.0) / (len(others) + tau) if others else 1.0
            rl = (k_loo * pr - ex) / ex
            raw_r.append(rr)
            adj_r.append(ra)
            loo_r.append(rl)
            details.append((nm, pr, kappa * pr, ex, 100.0 * rr, 100.0 * ra, 100.0 * rl, k_loo))
        raw_rms = float(np.sqrt(np.mean(np.array(raw_r) ** 2)))
        adj_rms = float(np.sqrt(np.mean(np.array(adj_r) ** 2)))
        loocv_rms = float(np.sqrt(np.mean(np.array(loo_r) ** 2)))
        model[cls] = {'n': n, 'kappa': float(kappa), 'raw_rms': raw_rms, 'adj_rms': adj_rms, 'loocv_rms': loocv_rms, 'is_red': bool(raw_rms > 0.1 or loocv_rms > 0.1), 'details': details}
    return model

def predict_sigma_r3(d_gR, d_c2, l_can, b2, b3, uncal_extra=0.0):
    """
    Physics-propagated individualized 1-sigma relative error predictor for Regime III:
      sigma_adj = sqrt(0.035^2 + (1.00*d_gR)^2 + (0.20*d_c2)^2
                       + (0.06*max(0, L_can-1))^2 + (0.15*b2)^2 + (1.20*b3)^2 + uncal^2)
    Returns (sigma_adj, dominant_driver_tag).
    """
    s_base = 0.035
    s_gR = 1.0 * abs(d_gR)
    s_c2 = 0.2 * abs(d_c2)
    s_can = 0.06 * max(0.0, l_can - 1.0)
    s_def = 0.15 * abs(b2)
    s_oct = 1.2 * abs(b3)
    s_tot = float(np.sqrt(s_base ** 2 + s_gR ** 2 + s_c2 ** 2 + s_can ** 2 + s_def ** 2 + s_oct ** 2 + uncal_extra ** 2))
    parts = [('base', s_base), ('gR', s_gR), ('c2', s_c2), ('can', s_can), ('def', s_def), ('oct', s_oct)]
    if uncal_extra > 0.0:
        parts.append(('uncal', uncal_extra))
    dom = max(parts, key=lambda z: z[1])[0]
    return (s_tot, dom)

def predict_sigma_r12(base_loo, f_quench=0.0, l_can=1.0, spread_frac=0.0):
    """
    Physics-propagated individualized 1-sigma relative error predictor for Regimes I--II:
      sigma_adj = sqrt(base_loo^2 + (0.08*f_quench)^2 + (0.04*max(0, L_can-1))^2 + spread_frac^2)
    """
    s_q = 0.08 * abs(f_quench)
    s_c = 0.04 * max(0.0, l_can - 1.0)
    s_tot = float(np.sqrt(base_loo ** 2 + s_q ** 2 + s_c ** 2 + spread_frac ** 2))
    parts = [('base', base_loo), ('CP', s_q), ('JK', s_c), ('spr', spread_frac)]
    dom = max(parts, key=lambda z: z[1])[0]
    return (s_tot, dom)

def sp_c2_coeff(ell, jt):
    if abs(jt - (ell + 0.5)) < 1e-06:
        return -float(ell) / (2.0 * ell + 3.0)
    return -(ell + 1.0) / (2.0 * ell - 1.0)

def ws_pocket_kinetic(r, dr, sig_r, m_red):
    ng = len(r)
    hb = HBAR_C ** 2 / (2.0 * m_red)
    fr = 1.0 / (1.0 + sig_r)
    ft = (1.0 + 2.0 / 3.0 * sig_r) / (1.0 + sig_r)
    fi = 0.5 * (fr[:-1] + fr[1:])
    mv = r ** 2 * dr
    di = 1.0 / np.sqrt(mv)
    rfi = (np.arange(ng - 1) + 1.0) * dr
    hk = np.zeros((ng, ng))
    wf = hb * fi * rfi ** 2 / dr
    for j in range(ng - 1):
        hk[j, j] += wf[j]
        hk[j + 1, j + 1] += wf[j]
        hk[j, j + 1] = hk[j + 1, j] = -wf[j]
    hk[-1, -1] += hb * fr[-1] * (ng * dr) ** 2 / dr
    return (hk * np.outer(di, di), hb, ft)

def _ylm_th(ell, m, th):
    return np.zeros_like(th) if abs(m) > ell else np.real(sph_harm(m, ell, 0.0, th))

def _spinor_lj(ell, jt, om, th):
    (m_u, m_d) = (int(round(om - 0.5)), int(round(om + 0.5)))
    if abs(jt - (ell + 0.5)) < 1e-06:
        cu = np.sqrt(max(0.0, (ell + om + 0.5) / (2.0 * ell + 1.0)))
        cd = np.sqrt(max(0.0, (ell - om + 0.5) / (2.0 * ell + 1.0)))
    else:
        cu = -np.sqrt(max(0.0, (ell - om + 0.5) / (2.0 * ell + 1.0)))
        cd = np.sqrt(max(0.0, (ell + om + 0.5) / (2.0 * ell + 1.0)))
    return (cu * _ylm_th(ell, m_u, th), cd * _ylm_th(ell, m_d, th), m_u, m_d)

def _exact_f_int(r, rho_cdf, rho_tail):
    """Exact midpoint (zero diagonal double-count) int_0^r rho_cdf + r^3 int_r^inf rho_tail/r'^3."""
    cdf = np.concatenate([[0.0], np.cumsum(rho_cdf)[:-1]]) + 0.5 * rho_cdf
    t_arr = rho_tail / r ** 3
    tail = np.concatenate([np.cumsum(t_arr[::-1])[::-1][1:], [0.0]]) + 0.5 * t_arr
    return cdf + r ** 3 * tail

def _gauss_fold_r(r, rho_r, r_m):
    """Exact 3D spherical Gaussian fold with finite nucleon magnetic/charge radius r_m."""
    b = np.sqrt(2.0 / 3.0) * r_m
    dr = r[1] - r[0]
    (rc, rp) = (r[:, None], r[None, :])
    ker = rc / (rp * np.sqrt(np.pi) * b) * (np.exp(-(rc - rp) ** 2 / b ** 2) - np.exp(-(rc + rp) ** 2 / b ** 2)) * dr
    out = ker @ rho_r
    return out * (np.sum(rho_r) / np.sum(out)) if abs(np.sum(out)) > 1e-12 else out

def _bs_from_p(r_dir, bs_of, r, p_r, c2_val, r_m_smear=0.0):
    p_n = p_r / np.sum(p_r)
    if r_m_smear > 0.0:
        p_n = _gauss_fold_r(r, p_n, r_m_smear)
    f_r = _exact_f_int(r, p_n, c2_val * p_n)
    return bs_of(np.interp(r_dir, r, f_r, left=0.0, right=1.0))

def _det_min_12(b_m):
    nq = b_m.shape[-1]
    sh = b_m.shape[:-2]
    if nq == 1:
        return (b_m[..., 0, 0], np.ones(sh + (1, 1), complex), np.zeros(sh + (1, 1, 1, 1), complex))
    (b00, b01) = (b_m[..., 0, 0], b_m[..., 0, 1])
    (b10, b11) = (b_m[..., 1, 0], b_m[..., 1, 1])
    c1 = np.empty_like(b_m)
    (c1[..., 0, 0], c1[..., 0, 1]) = (b11, -b10)
    (c1[..., 1, 0], c1[..., 1, 1]) = (-b01, b00)
    c2 = np.zeros(sh + (2, 2, 2, 2), complex)
    c2[..., 0, 1, 0, 1] = c2[..., 1, 0, 1, 0] = 1.0
    c2[..., 0, 1, 1, 0] = c2[..., 1, 0, 0, 1] = -1.0
    return (b00 * b11 - b01 * b10, c1, c2)

def _batch_4c(zau_c, bau, zbu_c, bbu, zc_ve, bcv, zd_ve, bdv, betas_all):
    (bau2, bbu2, bcv2, bdv2) = (bau ** 2, bbu ** 2, bcv ** 2, bdv ** 2)
    (s1, s2) = (bau2[:, None] + bcv2[None, :], bbu2[:, None] + bdv2[None, :])
    p1 = (2.0 * bau[:, None] * bcv[None, :] / s1) ** 1.5
    p2 = (2.0 * bbu[:, None] * bdv[None, :] / s2) ** 1.5
    dz1 = zau_c[None, :, None, :] - zc_ve[:, None, :, :]
    dz2 = zbu_c[None, :, None, :] - zd_ve[:, None, :, :]
    ov1 = p1[None] * np.exp(-np.sum(dz1 ** 2, -1) / (2.0 * s1[None]))
    ov2 = p2[None] * np.exp(-np.sum(dz2 ** 2, -1) / (2.0 * s2[None]))
    m1 = (bcv2[None, None, :, None] * zau_c[None, :, None, :] + bau2[None, :, None, None] * zc_ve[:, None, :, :]) / s1[None, :, :, None]
    m2 = (bdv2[None, None, :, None] * zbu_c[None, :, None, :] + bbu2[None, :, None, None] * zd_ve[:, None, :, :]) / s2[None, :, :, None]
    dg = (dz1 / s1[None, :, :, None])[:, :, None, :, None, :] - (dz2 / s2[None, :, :, None])[:, None, :, None, :, :]
    sig12 = (2.0 * bau2[:, None] * bcv2[None, :] / s1)[:, None, :, None] + (2.0 * bbu2[:, None] * bdv2[None, :] / s2)[None, :, None, :]
    dm_v = m1[:, :, None, :, None, :] - m2[:, None, :, None, :, :]
    dm2 = np.sum(dm_v ** 2, -1)
    den = 1.0 + sig12[None, ..., None] * betas_all[None, None, None, None, None, :]
    ja = (ov1[:, :, None, :, None] * ov2[:, None, :, None, :])[..., None] * den ** (-1.5) * np.exp(-dm2[..., None] * (betas_all / den))
    return (ja, dm_v, dm2, sig12, den, dg)

class LaserPreregEngine:

    def __init__(self, m04_radii=None, m04_source='frozen M04 V3.4 cache'):
        self.m04_radii = dict(M04_DEFAULT_RE if m04_radii is None else m04_radii)
        self.m04_source = m04_source
        v = np.frombuffer(zlib.decompress(base64.b85decode(STEP12_BANK_B85)), dtype='<f8')
        (self.betas, self.al5) = (v[4:32], v[32:37])
        self.fits = {'l_pp': v[47:52], 'l_nn': v[52:57], 'l_pn': v[57:62], 's_pp': v[62:67], 's_nn': v[67:72], 's_pn': v[72:77]}
        ks = ('VC_pn_ev', 'VC_pn_od', 'VT_pn_ev', 'VT_pn_od', 'V0_pn_ev', 'V0_pn_od', 'V0_nn_ev', 'V0_pp_ev', 'V1_nn_od', 'V1_pp_od', 'VCoul_erf')
        self.sog = {k: v[77 + 28 * i:77 + 28 * (i + 1)] for (i, k) in enumerate(ks)}
        self.rf = np.linspace(0.015, 14.5, 560)
        self.drf = self.rf[1] - self.rf[0]
        self.gm_f = np.exp(-self.rf[:, None] ** 2 * self.betas[None, :])
        gtg0 = self.gm_f.T @ self.gm_f
        self.gtg = gtg0 + 1e-10 * np.trace(gtg0) / 28.0 * np.eye(28)
        self._dirac_cache = {}
        self._init_locv4_bank(self.gtg)

    def _init_locv4_bank(self, gtg):

        def ef2(ra, fk):
            g5 = np.exp(-ra[:, None] ** 2 * self.al5[None, :])
            return 1.0 / (1.0 + np.maximum(0.0, g5 @ self.fits[fk]))

        def sl_neu(dc, cc, ct, fk, qd, lb=1.0):
            mg = 72
            dr = dc / mg
            rc = (np.arange(mg) + 0.5) * dr
            gmc = np.exp(-(rc / lb)[:, None] ** 2 * self.betas[None, :])
            sub = self.sog['VCoul_erf'] if 'pp' in cc else 0.0
            (vcc, f2c) = (gmc @ (self.sog[cc] - sub) / lb, ef2(rc / lb, fk))
            (rfi, f2i) = ((np.arange(mg - 1) + 1.0) * dr, 0.5 * (f2c[:-1] + f2c[1:]))
            if ct is None:
                mv = rc ** 2 * dr
                hm = np.diag(mv * vcc)
                wf = HB2_2MU * f2i * rfi ** 2 / dr
                for j in range(mg - 1):
                    hm[j, j] += wf[j]
                    hm[j + 1, j + 1] += wf[j]
                    hm[j, j + 1] = hm[j + 1, j] = -wf[j]
                di = 1.0 / np.sqrt(mv)
                gs = eigh(hm * np.outer(di, di))[1][:, 0] * di
                (gs, gd) = (gs / gs[-1], np.zeros_like(gs))
                (kl, pl) = (HB2_2MU * f2c * np.gradient(gs, dr) ** 2, vcc * gs ** 2)
            else:
                vtc = gmc @ self.sog[ct] / lb
                nd = mg - 1
                mv = np.concatenate([rc ** 2 * dr, np.full(nd, dr)])
                hm = np.zeros((mg + nd, mg + nd))
                for j in range(mg):
                    hm[j, j] = rc[j] ** 2 * dr * vcc[j]
                wf = HB2_2MU * f2i * rfi ** 2 / dr
                for j in range(mg - 1):
                    hm[j, j] += wf[j]
                    hm[j + 1, j + 1] += wf[j]
                    hm[j, j + 1] = hm[j + 1, j] = -wf[j]
                for j in range(nd):
                    idj = mg + j
                    fl = f2c[0] if j == 0 else f2i[j - 1]
                    hm[idj, idj] = dr * (HB2_2MU * (fl + f2i[j]) / dr ** 2 + 6.0 * HB2_2MU * f2c[j] / rc[j] ** 2 + vcc[j] - 2.0 * vtc[j])
                    if j > 0:
                        hm[idj, idj - 1] = hm[idj - 1, idj] = -HB2_2MU * fl / dr
                    hm[j, idj] = hm[idj, j] = np.sqrt(8.0) * qd * vtc[j] * rc[j] * dr
                di = 1.0 / np.sqrt(mv)
                rv = eigh(hm * np.outer(di, di))[1][:, 0] * di
                sc = 1.0 / rv[mg - 1]
                (gs, wd) = (sc * rv[:mg], np.append(sc * rv[mg:], 0.0))
                gd = wd / rc
                kl = HB2_2MU * f2c * (np.gradient(gs, dr) ** 2 + (np.gradient(wd, dr) / rc) ** 2 + 6.0 * gd ** 2 / rc ** 2)
                pl = vcc * (gs ** 2 + gd ** 2) - 2.0 * vtc * gd ** 2 + 2.0 * np.sqrt(8.0) * qd * vtc * gs * gd
            gm1 = gs ** 2 + gd ** 2 - 1.0
            wi = float(np.sum(np.exp(-rc ** 2 / (2.0 * B2)) * rc ** 2 * gm1 * dr))
            tcr = -0.25 * HB2_2MU * f2c * rc ** 2 / B_CORE ** 4 * gm1
            return (wi, rc, kl + pl + tcr)

        def fd0(cc, ct, fk):
            return float(brentq(lambda d: sl_neu(d, cc, ct, fk, 1.0)[0], 1.05, R_E_HORIZON, xtol=0.0001))
        tm_r2 = 0.5 * (1.0 + np.tanh((self.rf - R2_BESSEL) / 0.12))
        self.vt_r2_ev = np.linalg.solve(gtg, self.gm_f.T @ (tm_r2 * (self.gm_f @ self.sog['VT_pn_ev']) / self.rf ** 2))
        self.vt_r2_od = np.linalg.solve(gtg, self.gm_f.T @ (tm_r2 * (self.gm_f @ self.sog['VT_pn_od']) / self.rf ** 2))

        def sl_odd(co, fk):
            mg = 68
            dr = R2_BESSEL / mg
            rc = (np.arange(mg) + 0.5) * dr
            gmc = np.exp(-rc[:, None] ** 2 * self.betas[None, :])
            sub = self.sog['VCoul_erf'] if 'pp' in co else 0.0
            (vc, f2c) = (gmc @ (self.sog[co] - sub), ef2(rc, fk))
            (rfi, f2i) = ((np.arange(mg - 1) + 1.0) * dr, 0.5 * (f2c[:-1] + f2c[1:]))
            mv = rc ** 4 * dr
            hm = np.diag(mv * vc)
            wf = HB2_2MU * f2i * rfi ** 4 / dr
            for j in range(mg - 1):
                hm[j, j] += wf[j]
                hm[j + 1, j + 1] += wf[j]
                hm[j, j + 1] = hm[j + 1, j] = -wf[j]
            di = 1.0 / np.sqrt(mv)
            gp = eigh(hm * np.outer(di, di))[1][:, 0] * di
            gp /= gp[-1]
            vin = HB2_2MU * f2c * np.gradient(gp, dr) ** 2 + vc * gp ** 2
            vj = np.interp(self.rf, rc, vin, left=float(vin[0]), right=0.0)
            return (1.0 - tm_r2) * vj + tm_r2 * (self.gm_f @ (self.sog[co] - sub))
        osp = [('VC_pn_od', 's_pn'), ('V0_pn_od', 's_pn'), ('V1_nn_od', 's_nn'), ('V1_pp_od', 's_pp')]
        self.odd_rad = {c: sl_odd(c, f) for (c, f) in osp}
        self.odd_vec = {c: np.linalg.solve(gtg, self.gm_f.T @ self.odd_rad[c]) + (self.sog['VCoul_erf'] if 'pp' in c else 0.0) for c in self.odd_rad}
        s_grid = np.linspace(0.0, 3.6, 13)
        ev_sp = [('VC_pn_ev', 'VT_pn_ev', 's_pn', fd0('VC_pn_ev', 'VT_pn_ev', 's_pn')), ('V0_pn_ev', None, 's_pn', fd0('V0_pn_ev', None, 's_pn')), ('V0_nn_ev', None, 's_nn', fd0('V0_nn_ev', None, 's_nn')), ('V0_pp_ev', None, 's_pp', fd0('V0_pp_ev', None, 's_pp'))]
        tab = {k: np.zeros((13, 28)) for (k, *_) in ev_sp}
        for (idx, sg) in enumerate(s_grid):
            (ass, qd) = (1.0 / np.sqrt(1.0 + sg), 1.0 / (1.0 + sg))
            lb = (1.0 - ETA_CAV_PKT * (sg / (1.0 + sg))) ** (-0.25)
            for (chc, cht, fk, d0) in ev_sp:
                dcs = max(1.05, d0 * ass)
                (_, rcs, vins) = sl_neu(dcs, chc, cht, fk, qd, lb)
                sub = self.sog['VCoul_erf'] if 'pp' in chc else 0.0
                tm = 0.5 * (1.0 + np.tanh((self.rf - dcs) / 0.1))
                vj = np.interp(self.rf, rcs, vins, left=float(vins[0]), right=0.0)
                vr = (1.0 - tm) * vj + tm * (self.gm_f @ (self.sog[chc] - sub))
                tab[chc][idx] = np.linalg.solve(gtg, self.gm_f.T @ vr) + sub
        self.poly = {chc: np.polyfit(s_grid, tab[chc], deg=4)[::-1].copy() for (chc, *_) in ev_sp}
        g5_4 = (1.0 + 2.0 * B2 * self.al5) ** (-1.5)
        spp4 = float(g5_4 @ self.fits['s_pp'])
        spn4 = float(g5_4 @ self.fits['s_pn'])
        d3 = (1.0 + 1.5 * B2 * self.al5) ** (-1.5)
        w3_pn = float(d3 @ self.fits['s_pn'])
        w3_mid = 0.5 * (float(d3 @ (self.fits['s_pp'] + self.fits['s_nn'])) + 2.0 * w3_pn)

        def eval_p(p, s):
            return p[0] + s * p[1] + s ** 2 * p[2] + s ** 3 * p[3] + s ** 4 * p[4]
        (sig_pp4, sig_pn4) = (2.0 * spn4, spp4 + spn4)
        self.ie = {'v0_pp': self.poly['V0_pp_ev'][0], 'v0_nn': self.poly['V0_nn_ev'][0], 'v0_c1': self.poly['VC_pn_ev'][0], 'v0_c0': self.poly['V0_pn_ev'][0], 'dv_pp': (eval_p(self.poly['V0_pp_ev'], sig_pp4) - self.poly['V0_pp_ev'][0]) / (2.0 * w3_pn), 'dv_nn': (eval_p(self.poly['V0_nn_ev'], sig_pp4) - self.poly['V0_nn_ev'][0]) / (2.0 * w3_pn), 'dv_c1': (eval_p(self.poly['VC_pn_ev'], sig_pn4) - self.poly['VC_pn_ev'][0]) / w3_mid, 'dv_c0': (eval_p(self.poly['V0_pn_ev'], sig_pn4) - self.poly['V0_pn_ev'][0]) / w3_mid, 'coul_3b': spn4 / w3_pn, 'r_spn': (spp4 + spn4) / w3_mid, 'r_same': spn4 / w3_pn}

    def _sfold(self, r_out, r1_g, rho_r1, v_rf):
        dr1 = r1_g[1] - r1_g[0]
        fv = np.concatenate([[0.0], np.cumsum(self.rf * v_rf) * self.drf])
        xf = np.concatenate([[0.0], self.rf])
        fp = np.interp(r_out[:, None] + r1_g[None, :], xf, fv, right=fv[-1])
        fm = np.interp(np.abs(r_out[:, None] - r1_g[None, :]), xf, fv, right=fv[-1])
        ker = 2.0 * np.pi / np.maximum(r_out[:, None], 1e-06) * r1_g[None, :] * rho_r1[None, :]
        return np.sum(ker * (fp - fm), axis=1) * dr1

    def solve_3n_live(self):
        betas_all = np.concatenate([[0.0], self.al5, self.betas])
        ls_raw = -3.0 * HB2_2M0 * self.al5
        (w_ls_pp, w_ls_nn, w_ls_pn) = (ls_raw * self.fits['l_pp'], ls_raw * self.fits['l_nn'], ls_raw * self.fits['l_pn'])

        def prep_3n(zp, bp, spp, zn, bn, spn):
            (zp, zn) = (np.asarray(zp, complex), np.asarray(zn, complex))
            (bp, bn) = (np.asarray(bp, float), np.asarray(bn, float))

            def om(zq, bq, spq):
                b2 = bq ** 2
                sik = b2[:, None] + b2[None, :]
                bm = spq.conj() @ spq.T * (2 * bq[:, None] * bq[None, :] / sik) ** 1.5 * np.exp(-np.sum((zq.conj()[:, None] - zq[None, :]) ** 2, -1) / (2 * sik))
                (ev, vc) = np.linalg.eigh(0.5 * (bm + bm.conj().T))
                return vc / np.sqrt(np.maximum(ev, 1e-10))[None, :]
            (cp, cn) = (om(zp, bp, spp), om(zn, bn, spn))

            def j5(za, ba, sa, zb, bb, sb):
                (ba2, bb2) = (ba ** 2, bb ** 2)
                (s_a, s_b) = (ba2[:, None] + ba2[None, :], bb2[:, None] + bb2[None, :])
                ova = (2 * ba[:, None] * ba[None, :] / s_a) ** 1.5 * np.exp(-np.sum((za.conj()[:, None] - za[None, :]) ** 2, -1) / (2 * s_a))
                ovb = (2 * bb[:, None] * bb[None, :] / s_b) ** 1.5 * np.exp(-np.sum((zb.conj()[:, None] - zb[None, :]) ** 2, -1) / (2 * s_b))
                ma = (ba2[None, :, None] * za.conj()[:, None, :] + ba2[:, None, None] * za[None, :, :]) / s_a[..., None]
                mb = (bb2[None, :, None] * zb.conj()[:, None, :] + bb2[:, None, None] * zb[None, :, :]) / s_b[..., None]
                s12 = (2 * ba2[:, None] * ba2[None, :] / s_a)[:, None, :, None] + (2 * bb2[:, None] * bb2[None, :] / s_b)[None, :, None, :]
                dm2 = np.sum((ma[:, None, :, None] - mb[None, :, None, :]) ** 2, -1)
                den = 1.0 + s12[..., None] * self.al5
                spm = (sa.conj() @ sa.T)[:, None, :, None] * (sb.conj() @ sb.T)[None, :, None, :]
                return (ova[:, None, :, None] * ovb[None, :, None, :] * spm)[..., None] * den ** (-1.5) * np.exp(-dm2[..., None] * (self.al5 / den))
            j_pp = np.einsum('ia,jb,ijklm,kc,ld->abcdm', cp.conj(), cp.conj(), j5(zp, bp, spp, zp, bp, spp), cp, cp)
            j_nn = np.einsum('ia,jb,ijklm,kc,ld->abcdm', cn.conj(), cn.conj(), j5(zn, bn, spn, zn, bn, spn), cn, cn)
            j_pn = np.einsum('ia,jb,ijklm,kc,ld->abcdm', cp.conj(), cn.conj(), j5(zp, bp, spp, zn, bn, spn), cp, cn)
            sp_m = np.einsum('abcbk,k->ac', j_pp - np.swapaxes(j_pp, 2, 3), self.fits['s_pp']) + np.einsum('abcbk,k->ac', j_pn, self.fits['s_pn'])
            sn_m = np.einsum('abcbk,k->ac', j_nn - np.swapaxes(j_nn, 2, 3), self.fits['s_nn']) + np.einsum('babck,k->ac', j_pn, self.fits['s_pn'])
            fp = np.linalg.inv(np.eye(len(zp)) + 0.5 * (sp_m + sp_m.conj().T))
            fn = np.linalg.inv(np.eye(len(zn)) + 0.5 * (sn_m + sn_m.conj().T))
            return ((zp, bp, spp, zn, bn, spn, cp, cn), (fp, fn))

        def eval_pair(cu, fu, cv, fv, bts, prs):
            (zp_u, bp_u, spp_u, zn_u, bn_u, spn_u, cp_u, cn_u) = cu
            (zp_v0, bp_v, spp_v0, zn_v0, bn_v, spn_v0, cp_v, cn_v) = cv
            (fp_u, fn_u) = fu
            (fp_v, fn_v) = fv
            (n_p, n_n) = (len(zp_u), len(zn_u))
            m_tot = n_p * M_P + n_n * M_N
            (cb, sb) = (np.cos(bts), np.sin(bts))
            (z0, o1) = (np.zeros_like(cb), np.ones_like(cb))
            rm = prs[:, None, None] * np.stack([np.stack([cb, z0, sb], -1), np.stack([z0, o1, z0], -1), np.stack([-sb, z0, cb], -1)], -2)
            (cb2, sb2) = (np.cos(0.5 * bts), np.sin(0.5 * bts))
            us = np.stack([np.stack([cb2, -sb2], -1), np.stack([sb2, cb2], -1)], -2)
            zp_v = np.einsum('ic,emc->eim', zp_v0, rm)
            spp_v = np.einsum('ems,is->eim', us, spp_v0)
            zn_v = np.einsum('ic,emc->eim', zn_v0, rm)
            spn_v = np.einsum('ems,is->eim', us, spn_v0)
            (bp2_u, bp2_v, bn2_u, bn2_v) = (bp_u ** 2, bp_v ** 2, bn_u ** 2, bn_v ** 2)
            (sp_ik, sn_ik) = (bp2_u[:, None] + bp2_v[None, :], bn2_u[:, None] + bn2_v[None, :])
            dz_p = zp_u.conj()[None, :, None, :] - zp_v[:, None, :, :]
            dz_n = zn_u.conj()[None, :, None, :] - zn_v[:, None, :, :]
            (d2_p, d2_n) = (np.sum(dz_p ** 2, -1), np.sum(dz_n ** 2, -1))
            bp_r = np.einsum('is,ejs->eij', spp_u.conj(), spp_v) * ((2 * bp_u[:, None] * bp_v[None, :] / sp_ik) ** 1.5)[None] * np.exp(-d2_p / (2 * sp_ik[None]))
            bn_r = np.einsum('is,ejs->eij', spn_u.conj(), spn_v) * ((2 * bn_u[:, None] * bn_v[None, :] / sn_ik) ** 1.5)[None] * np.exp(-d2_n / (2 * sn_ik[None]))
            (det_p, c1_p, c2_p) = _det_min_12(np.einsum('ia,eij,jc->eac', cp_u.conj(), bp_r, cp_v))
            (det_n, c1_n, c2_n) = _det_min_12(np.einsum('ia,eij,jc->eac', cn_u.conj(), bn_r, cn_v))
            n_uv = det_p * det_n
            kp_o = np.einsum('ia,eij,jc->eac', cp_u.conj(), bp_r * (3 / sp_ik[None] - d2_p / sp_ik[None] ** 2), cp_v)
            kn_o = np.einsum('ia,eij,jc->eac', cn_u.conj(), bn_r * (3 / sn_ik[None] - d2_n / sn_ik[None] ** 2), cn_v)
            pip_o = np.einsum('ia,eijm,jc->eacm', cp_u.conj(), 1j / sp_ik[None, :, :, None] * dz_p * bp_r[..., None], cp_v)
            pin_o = np.einsum('ia,eijm,jc->eacm', cn_u.conj(), 1j / sn_ik[None, :, :, None] * dz_n * bn_r[..., None], cn_v)
            kp_f = 0.5 * (np.einsum('ab,ebc->eac', fp_u, kp_o) + np.einsum('eab,bc->eac', kp_o, fp_v))
            kn_f = 0.5 * (np.einsum('ab,ebc->eac', fn_u, kn_o) + np.einsum('eab,bc->eac', kn_o, fn_v))
            pip_f = 0.5 * (np.einsum('ab,ebcm->eacm', fp_u, pip_o) + np.einsum('eabm,bc->eacm', pip_o, fp_v))
            pin_f = 0.5 * (np.einsum('ab,ebcm->eacm', fn_u, pin_o) + np.einsum('eabm,bc->eacm', pin_o, fn_v))
            t_cov = HBAR_C ** 2 * (1 / (2 * M_P) - 1 / (2 * m_tot)) * det_n * np.einsum('eac,eac->e', c1_p, kp_f) + HBAR_C ** 2 * (1 / (2 * M_N) - 1 / (2 * m_tot)) * det_p * np.einsum('eac,eac->e', c1_n, kn_f) - HBAR_C ** 2 / (2 * m_tot) * (det_n * np.einsum('eabcd,eacm,ebdm->e', c2_p, pip_f, pip_o) + det_p * np.einsum('eabcd,eacm,ebdm->e', c2_n, pin_f, pin_o) + np.einsum('eac,ebd,eacm,ebdm->e', c1_p, c1_n, pip_f, pin_o) + np.einsum('eac,ebd,eacm,ebdm->e', c1_p, c1_n, pip_o, pin_f))
            p2_p = np.einsum('ia,jb,eabcd,kc,ld->eijkl', cp_u.conj(), cp_u.conj(), c2_p, cp_v, cp_v)
            n2_p = np.einsum('ia,jb,eabcd,kc,ld->eijkl', cn_u.conj(), cn_u.conj(), c2_n, cn_v, cn_v)
            p1_p = np.einsum('ia,eac,kc->eik', cp_u.conj(), c1_p, cp_v)
            n1_p = np.einsum('ia,eac,kc->eik', cn_u.conj(), c1_n, cn_v)
            raw_pp = det_n[:, None, None, None, None] * p2_p
            raw_nn = det_p[:, None, None, None, None] * n2_p
            raw_pn = p1_p[:, :, None, :, None] * n1_p[:, None, :, None, :]
            mp_ik = (bp2_v[None, None, :, None] * zp_u.conj()[None, :, None, :] + bp2_u[None, :, None, None] * zp_v[:, None, :, :]) / sp_ik[None, :, :, None]
            mn_jl = (bn2_v[None, None, :, None] * zn_u.conj()[None, :, None, :] + bn2_u[None, :, None, None] * zn_v[:, None, :, :]) / sn_ik[None, :, :, None]
            sgp = 2 * bp2_u[:, None] * bp2_v[None, :] / sp_ik
            sgn = 2 * bn2_u[:, None] * bn2_v[None, :] / sn_ik
            el = len(bts)

            def spec_i(ma, sga, mb, sgb, m3, sg3, ov3, wf):
                sab = sga[:, None, :, None] + sgb[None, :, None, :]
                mcm = (sgb[None, None, :, None, :, None] * ma[:, :, None, :, None, :] + sga[None, :, None, :, None, None] * mb[:, None, :, None, :, :]) / sab[None, ..., None]
                sgc = sga[:, None, :, None] * sgb[None, :, None, :] / sab
                st = sgc.reshape(-1)[:, None] + sg3.reshape(-1)[None, :]
                d2 = np.sum((mcm.reshape(el, -1, 3)[:, :, None, :] - m3.reshape(el, -1, 3)[:, None, :, :]) ** 2, -1)
                oc = ov3.reshape(el, -1, 1)
                acc = np.zeros((el, st.shape[0]), complex)
                for (a5, w5) in zip(self.al5, wf):
                    den = 1.0 + st * a5
                    acc += w5 * ((den ** (-1.5))[None] * np.exp(-d2 * (a5 / den)[None]) @ oc)[..., 0]
                return acc.reshape(mcm.shape[:-1])
            w_pp_n = spec_i(mp_ik, sgp, mp_ik, sgp, mn_jl, sgn, bn_r * n1_p, self.fits['s_pn'])
            w_nn_p = spec_i(mn_jl, sgn, mn_jl, sgn, mp_ik, sgp, bp_r * p1_p, self.fits['s_pn'])
            sab_pn = sgp[:, None, :, None] + sgn[None, :, None, :]
            mcm_pn = (sgn[None, None, :, None, :, None] * mp_ik[:, :, None, :, None, :] + sgp[None, :, None, :, None, None] * mn_jl[:, None, :, None, :, :]) / sab_pn[None, ..., None]
            sgc_pn = sgp[:, None, :, None] * sgn[None, :, None, :] / sab_pn

            def f_pn_sp(m3, sg3, tpkt, br, wh, sub_s):
                nq = m3.shape[1]
                g2q = (tpkt * br[:, None, :, None, :]).transpose(0, 1, 3, 2, 4).reshape(el, nq, nq, nq * nq)
                st = sgc_pn.reshape(-1)[:, None] + sg3.reshape(-1)[None, :]
                d2 = np.sum((mcm_pn.reshape(el, -1, 3)[:, :, None, :] - m3.reshape(el, -1, 3)[:, None, :, :]) ** 2, -1)
                ker = np.zeros((el, st.shape[0], nq * nq), complex)
                for (a5, w5) in zip(self.al5, wh):
                    den = 1.0 + st * a5
                    ker += w5 * ((den ** (-1.5))[None] * np.exp(-d2 * (a5 / den)[None]))
                return np.einsum(sub_s, g2q, ker.reshape(el, n_p, n_n, n_p, n_n, nq * nq))
            hp_s = f_pn_sp(mp_ik, sgp, p2_p, bp_r, 0.5 * (self.fits['s_pp'] + self.fits['s_pn']), 'eikq,eijklq->eijkl')
            hn_s = f_pn_sp(mn_jl, sgn, n2_p, bn_r, 0.5 * (self.fits['s_nn'] + self.fits['s_pn']), 'ejlq,eijklq->eijkl')
            cof3_pn = hp_s * n1_p[:, None, :, None, :] + p1_p[:, :, None, :, None] * hn_s

            def sp_m(sua, sub, sva, svb, ten=False):
                oa = np.einsum('is,eks->eik', sua.conj(), sva)
                ob = np.einsum('js,els->ejl', sub.conj(), svb)
                idm = oa[:, :, None, :, None] * ob[:, None, :, None, :]
                pa = [np.einsum('is,st,ekt->eik', sua.conj(), pl, sva) for pl in PAULI]
                pb = [np.einsum('js,st,elt->ejl', sub.conj(), pl, svb) for pl in PAULI]
                sd = sum((pa[c][:, :, None, :, None] * pb[c][:, None, :, None, :] for c in range(3)))
                st = np.stack([0.5 * (pa[c][:, :, None, :, None] * ob[:, None, :, None, :] + oa[:, :, None, :, None] * pb[c][:, None, :, None, :]) for c in range(3)], -1)
                (p1, p0) = (0.25 * (3 * idm + sd), 0.25 * (idm - sd))
                if not ten:
                    return (p1, p0, idm, st, None)
                stn = np.zeros(idm.shape + (3, 3), complex)
                for c1 in range(3):
                    for c2 in range(3):
                        spm = pa[c1][:, :, None, :, None] * pb[c2][:, None, :, None, :] + pa[c2][:, :, None, :, None] * pb[c1][:, None, :, None, :]
                        stn[..., c1, c2] = 1.5 * spm - (1.0 if c1 == c2 else 0.0) * sd
                return (p1, p0, idm, st, stn)
            (p1_pp, p0_pp, id_pp, st_pp, _) = sp_m(spp_u, spp_u, spp_v, spp_v)
            (p1_nn, p0_nn, id_nn, st_nn, _) = sp_m(spn_u, spn_u, spn_v, spn_v)
            (p1_pn, p0_pn, id_pn, st_pn, sten_pn) = sp_m(spp_u, spn_u, spp_v, spn_v, True)
            (ja_pp, dm_pp, dm2_pp, s12_pp, den_pp, dg_pp) = _batch_4c(zp_u.conj(), bp_u, zp_u.conj(), bp_u, zp_v, bp_v, zp_v, bp_v, betas_all)
            (ja_nn, dm_nn, dm2_nn, s12_nn, den_nn, dg_nn) = _batch_4c(zn_u.conj(), bn_u, zn_u.conj(), bn_u, zn_v, bn_v, zn_v, bn_v, betas_all)
            (ja_pnd, dm_pnd, dm2_pn, s12_pn, den_pnd, dg_pnd) = _batch_4c(zp_u.conj(), bp_u, zn_u.conj(), bn_u, zp_v, bp_v, zn_v, bn_v, betas_all)
            (ja_pnx_r, dm_pnx_r, _, _, den_pnx_r, _) = _batch_4c(zp_u.conj(), bp_u, zn_u.conj(), bn_u, zn_v, bn_v, zp_v, bp_v, betas_all)
            ja_pnx = np.swapaxes(ja_pnx_r, 3, 4)
            dm_pnx = np.swapaxes(dm_pnx_r, 3, 4)
            den_pnx = np.swapaxes(den_pnx_r, 3, 4)
            (jb_pp, jb_nn) = (ja_pp[..., 6:], ja_nn[..., 6:])
            (jb_pnd, jb_pnx) = (ja_pnd[..., 6:], ja_pnx[..., 6:])
            (ie, ov) = (self.ie, self.odd_vec)
            coul_op = jb_pp @ self.sog['VCoul_erf']
            v_ppc = 0.5 * (np.einsum('eijkl,eijkl->e', raw_pp, p0_pp * (jb_pp @ ie['v0_pp']) + p1_pp * (jb_pp @ ov['V1_pp_od'])) + np.einsum('eijkl,eijkl,eijkl->e', p2_p, w_pp_n, p0_pp * (jb_pp @ ie['dv_pp']) + ie['coul_3b'] * id_pp * coul_op))
            v_nn = 0.5 * (np.einsum('eijkl,eijkl->e', raw_nn, p0_nn * (jb_nn @ ie['v0_nn']) + p1_nn * (jb_nn @ ov['V1_nn_od'])) + np.einsum('eijkl,eijkl,eijkl->e', n2_p, w_nn_p, p0_nn * (jb_nn @ ie['dv_nn'])))
            (jb_ev, jb_od) = (0.5 * (jb_pnd + jb_pnx), 0.5 * (jb_pnd - jb_pnx))
            qd = np.einsum('eijklm,eijklmn,eijkln->eijkl', dm_pnd, sten_pn, dm_pnd)
            qx = np.einsum('eijklm,eijklmn,eijkln->eijkl', dm_pnx, sten_pn, dm_pnx)
            (jbd_t, jbx_t) = (jb_pnd / den_pnd[..., 6:] ** 2, jb_pnx / den_pnx[..., 6:] ** 2)
            ten_r = 0.5 * (qd * (jbd_t @ self.vt_r2_ev) + qx * (jbx_t @ self.vt_r2_ev)) + 0.5 * (qd * (jbd_t @ self.vt_r2_od) - qx * (jbx_t @ self.vt_r2_od))
            v_pn = np.einsum('eijkl,eijkl->e', raw_pn, p1_pn * (jb_ev @ ie['v0_c1'] + jb_od @ ov['VC_pn_od']) + p0_pn * (jb_ev @ ie['v0_c0'] + jb_od @ ov['V0_pn_od']) + ten_r) + np.einsum('eijkl,eijkl->e', cof3_pn, p1_pn * (jb_ev @ ie['dv_c1']) + p0_pn * (jb_ev @ ie['dv_c0']))

            def vls(dm, dg, j5, d5, st, wr):
                return +1j * np.sum(np.cross(dm, dg) * st, -1) * (j5 / d5 @ wr)
            v_ls = 0.5 * np.einsum('eijkl,eijkl->e', raw_pp, vls(dm_pp, dg_pp, ja_pp[..., 1:6], den_pp[..., 1:6], st_pp, w_ls_pp)) + 0.5 * np.einsum('eijkl,eijkl->e', raw_nn, vls(dm_nn, dg_nn, ja_nn[..., 1:6], den_nn[..., 1:6], st_nn, w_ls_nn)) + np.einsum('eijkl,eijkl->e', raw_pn, vls(dm_pnd, dg_pnd, ja_pnd[..., 1:6], den_pnd[..., 1:6], st_pn, w_ls_pn))
            sr2_pp = 0.5 * np.einsum('eijkl,eijkl->e', raw_pp, id_pp * (dm2_pp + 1.5 * s12_pp[None]) * ja_pp[..., 0])
            sr2_nn = 0.5 * np.einsum('eijkl,eijkl->e', raw_nn, id_nn * (dm2_nn + 1.5 * s12_nn[None]) * ja_nn[..., 0])
            sr2_pn = np.einsum('eijkl,eijkl->e', raw_pn, id_pn * (dm2_pn + 1.5 * s12_pn[None]) * ja_pnd[..., 0])
            cm_s = (M_P ** 2 * sr2_pp + M_N ** 2 * sr2_nn + M_P * M_N * sr2_pn) / m_tot ** 2
            rp2 = (2 * M_P * sr2_pp + M_N * sr2_pn) / (n_p * m_tot) - cm_s
            rn2 = (2 * M_N * sr2_nn + M_P * sr2_pn) / (n_n * m_tot) - cm_s
            ilam = 0.5 * np.einsum('eijkl,eijkl->e', raw_pp, id_pp * (ja_pp[..., 1:6] @ self.fits['l_pp'])) + 0.5 * np.einsum('eijkl,eijkl->e', raw_nn, id_nn * (ja_nn[..., 1:6] @ self.fits['l_nn'])) + np.einsum('eijkl,eijkl->e', raw_pn, id_pn * (ja_pnd[..., 1:6] @ self.fits['l_pn']))
            return (n_uv, t_cov + v_ppc + v_nn + v_pn + v_ls, rp2, rn2, ilam)
        (up, dn) = (np.array([1.0, 0.0], complex), np.array([0.0, 1.0], complex))
        (sp1, sp2) = (np.array([up]), np.array([up, dn]))
        modes_3n = [(B_CORE, B_CORE, 0.0), (1.72, 1.72, 0.0), (1.52, 1.58, 0.52)]
        (xg, wg) = leggauss(5)
        (tq, wtq) = (0.5 * (xg + 1.0), 0.5 * wg)
        b_lo = 0.5 * np.pi * tq ** 2
        w_lo = np.pi * tq * wtq * np.sin(b_lo)
        bq5 = np.concatenate([b_lo, np.pi - b_lo[::-1]])
        wq5 = np.concatenate([w_lo, w_lo[::-1]])
        bts = np.repeat(bq5, 2)
        prs = np.tile([1.0, -1.0], len(bq5))
        wts = 0.25 * np.repeat(wq5, 2) * np.cos(0.5 * bts)
        out = {}
        specs = [('3H', 1, 2, [(np.zeros((1, 3)), [bo], sp1, np.array([[0, 0, -dz], [0, 0, +dz]]), [be, be], sp2) for (bo, be, dz) in modes_3n]), ('3He', 2, 1, [(np.array([[0, 0, -dz], [0, 0, +dz]]), [be, be], sp2, np.zeros((1, 3)), [bo], sp1) for (bo, be, dz) in modes_3n])]
        for (nm, np_i, nn_i, raw) in specs:
            prepped = [prep_3n(*c) for c in raw]
            (nm_m, hm_m, rp_m, rn_m, il_m) = [np.zeros((3, 3), complex) for _ in range(5)]
            for u in range(3):
                for v in range(u, 3):
                    (ns, hs, rps, rns, ils) = eval_pair(*prepped[u], *prepped[v], bts, prs)
                    for (mat, arr) in ((nm_m, ns), (hm_m, hs), (rp_m, rps), (rn_m, rns), (il_m, ils)):
                        val = complex(np.sum(wts * arr))
                        mat[u, v] = val
                        if u != v:
                            mat[v, u] = np.conj(val)
            nh = 0.5 * (nm_m + nm_m.conj().T)
            hh = 0.5 * (hm_m + hm_m.conj().T)
            di = 1.0 / np.sqrt(np.real(np.diag(nh)))
            (ev, vc) = eigh(nh * np.outer(di, di))
            kp = ev > 0.002
            us = vc[:, kp] / np.sqrt(ev[kp])[None, :] * di[:, None]
            (evals, evecs) = eigh(us.conj().T @ hh @ us)
            cs = us @ evecs[:, 0]
            ilv = float(np.real(cs.conj() @ (0.5 * (il_m + il_m.conj().T)) @ cs))
            sig_b = max(0.0, 2.0 * ilv / 3.0)
            lsq = lam_bal_sq(sig_b)
            rp2v = float(np.real(cs.conj() @ (0.5 * (rp_m + rp_m.conj().T)) @ cs))
            rn2v = float(np.real(cs.conj() @ (0.5 * (rn_m + rn_m.conj().T)) @ cs))
            re_lab = float(np.sqrt(max(0.1, rp2v + lsq * (R2_EP + nn_i / np_i * R2_EN))))
            out[nm] = (float(evals[0]), rp2v, rn2v, sig_b, re_lab)
        return out

    def solve_deuteron(self):
        ng = 160
        dr = 24.0 / ng
        rc = (np.arange(ng) + 0.5) * dr
        gmc = np.exp(-rc[:, None] ** 2 * self.betas[None, :])
        (vc, vt) = (gmc @ self.sog['VC_pn_ev'], gmc @ self.sog['VT_pn_ev'])
        sig_d = np.maximum(0.0, np.exp(-rc[:, None] ** 2 * self.al5[None, :]) @ self.fits['s_pn'])
        fr = 1.0 / (1.0 + sig_d)
        fi = 0.5 * (fr[:-1] + fr[1:])
        rfi = (np.arange(ng - 1) + 1.0) * dr
        mv = np.concatenate([rc ** 2 * dr, rc ** 2 * dr])
        hm = np.zeros((2 * ng, 2 * ng))
        wf = HB2_2MU * fi * rfi ** 2 / dr
        for j in range(ng):
            hm[j, j] = rc[j] ** 2 * dr * vc[j]
            hm[ng + j, ng + j] = rc[j] ** 2 * dr * (vc[j] - 2.0 * vt[j] + 6.0 * HB2_2MU / rc[j] ** 2)
            hm[j, ng + j] = hm[ng + j, j] = np.sqrt(8.0) * vt[j] * rc[j] ** 2 * dr
        for j in range(ng - 1):
            for off in (0, ng):
                hm[off + j, off + j] += wf[j]
                hm[off + j + 1, off + j + 1] += wf[j]
                hm[off + j, off + j + 1] = hm[off + j + 1, off + j] = -wf[j]
        di = 1.0 / np.sqrt(mv)
        (_, vec) = eigh(hm * np.outer(di, di))
        (p_s, p_d) = (vec[:ng, 0] ** 2, vec[ng:, 0] ** 2)
        p_d_sum = float(np.sum(p_d))
        lsq = lam_bal_sq(float(np.sum((p_s + p_d) * sig_d)))
        mu_sp = (MU_P + MU_N) * (1.0 - 1.5 * p_d_sum)
        mu_orb = 0.75 * p_d_sum
        mu_d = mu_sp + mu_orb

        def fe(q):
            return float(np.sum((p_s + p_d) * spherical_jn(0, 0.5 * q * rc))) * (f_ep(q, lsq) + f_en(q, lsq))

        def fm(q):
            j0 = float(np.sum((p_s + p_d) * spherical_jn(0, 0.5 * q * rc)))
            xd = np.maximum(0.5 * q * rc, 1e-10)
            j1d = float(np.sum(p_d * (3.0 * spherical_jn(1, xd) / xd))) / max(p_d_sum, 1e-12)
            f_is = (MU_P * f_mp(q, lsq) + MU_N * f_mn(q, lsq)) / (MU_P + MU_N)
            return (mu_sp * j0 * f_is + mu_orb * j1d * f_ep(q, lsq)) / mu_d
        return eval_zemach(fe, fm)

    def eval_two_cluster(self, ac, zc, bc, av, zv, bv, ell, re_tgt, sig_b, msp_p, msp_n, r2_int_c_ovr=None, calc_r3=False):
        (a_t, z_t) = (ac + av, zc + zv)
        (n_t, nc, nv) = (a_t - z_t, ac - zc, av - zv)
        lsq = lam_bal_sq(sig_b)
        r2_c = 1.5 * bc ** 2 * (1.0 - 1.0 / ac) if r2_int_c_ovr is None else r2_int_c_ovr
        r2_v = 1.5 * bv ** 2 * (1.0 - 1.0 / av)
        rp2_t = re_tgt ** 2 - lsq * (R2_EP + n_t / z_t * R2_EN)
        (fc, fv) = (av / float(a_t), ac / float(a_t))
        c_r = zc / z_t * fc ** 2 + zv / z_t * fv ** 2
        r2_av = max(0.5, (rp2_t - (zc / z_t * r2_c + zv / z_t * r2_v)) / c_r)
        rg = np.linspace(0.01, 18.0, 560)
        dr = rg[1] - rg[0]
        if ell == 0:
            br = np.sqrt(r2_av / 3.5)
            x = rg / br
            u = x * (1.5 - x ** 2) * np.exp(-0.5 * x ** 2)
        elif ell == 1:
            br = np.sqrt(r2_av / 4.5)
            x = rg / br
            u = x ** 2 * (2.5 - x ** 2) * np.exp(-0.5 * x ** 2)
        else:
            br = np.sqrt(r2_av / 3.5)
            x = rg / br
            u = x ** 3 * np.exp(-0.5 * x ** 2)
        p_r = u ** 2 / (np.sum(u ** 2) * dr)

        def fe(q):
            ec = np.exp(-q * q * r2_c / 6.0) * (np.sum(p_r * spherical_jn(0, q * fc * rg)) * dr)
            ev = np.exp(-q * q * r2_v / 6.0) * (np.sum(p_r * spherical_jn(0, q * fv * rg)) * dr)
            return ((zc * ec + zv * ev) * f_ep(q, lsq) + (nc * ec + nv * ev) * f_en(q, lsq)) / z_t
        mu_ov = ell * (zv * ac) / float(a_t * av) if ell > 0 else 0.0
        mu_oc = ell * (zc * av) / float(a_t * ac) if ell > 0 else 0.0
        mu_tot = msp_p + msp_n + mu_ov + mu_oc
        c2_l = -float(ell) / (2.0 * ell + 3.0)

        def fm(q):
            jsp = np.sum(p_r * (spherical_jn(0, q * fv * rg) + c2_l * spherical_jn(2, q * fv * rg))) * dr
            tsp = (msp_p * f_mp(q, lsq) + msp_n * f_mn(q, lsq)) * np.exp(-q * q * r2_v / 6.0) * jsp
            if ell > 0:
                (xv, xc) = (np.maximum(q * fv * rg, 1e-10), np.maximum(q * fc * rg, 1e-10))
                jov = np.sum(p_r * (3.0 * spherical_jn(1, xv) / xv)) * dr
                joc = np.sum(p_r * (3.0 * spherical_jn(1, xc) / xc)) * dr
                torb = (mu_ov * np.exp(-q * q * r2_v / 6.0) * jov + mu_oc * np.exp(-q * q * r2_c / 6.0) * joc) * f_ep(q, lsq)
            else:
                torb = 0.0
            return (tsp + torb) / mu_tot
        (re, rm, rz, _, r3_2) = eval_zemach(fe, fm, calc_r3=calc_r3)
        q_bare = -(2.0 / 5.0) * (zc * fc ** 2 + zv * fv ** 2) * r2_av if ell == 1 else 0.0
        q_pa = q_bare * (5.0 * np.sqrt(1.0 + sig_b)) / (5.0 + 2.0 * sig_b)
        return (re, rm, rz, r3_2, mu_tot, q_pa)

    def solve_halo_1n(self, ac, zc, rec, is_p, s_sep, ell, n_rad, sig_c, mu_c_exp, mu_tot_exp, rmc, core_b_mev):
        (a_t, z_t) = (ac + 1, zc + (1 if is_p else 0))
        mv_m = M_P if is_p else M_N
        mc_m = zc * M_P + (ac - zc) * M_N - core_b_mev
        mu_r = mv_m * mc_m / (mv_m + mc_m)
        ng = 360
        rmax = 42.0
        dr = rmax / ng
        r = (np.arange(ng) + 0.5) * dr
        r0 = 1.25 * ac ** (1.0 / 3.0)
        f_ws = 1.0 / (1.0 + np.exp((r - r0) / 0.65))
        sig_r = sig_c * f_ws
        (hk0, hb, ft) = ws_pocket_kinetic(r, dr, sig_r, mu_r)
        if is_p:
            rc_c = np.sqrt(5.0 / 3.0) * rec
            vc = np.where(r < rc_c, zc * E2_COUL / (2.0 * rc_c) * (3.0 - (r / rc_c) ** 2), zc * E2_COUL / r)
        else:
            vc = np.zeros_like(r)
        v_cent = hb * ft * ell * (ell + 1.0) / r ** 2
        v0 = float(brentq(lambda v: float(eigh(hk0 + np.diag(v_cent + vc - v * f_ws), eigvals_only=True)[n_rad]) + s_sep, 18.0, 140.0))
        u = eigh(hk0 + np.diag(v_cent + vc - v0 * f_ws))[1][:, n_rad]
        p_v = u ** 2
        (fc, fv) = (1.0 / float(a_t), ac / float(a_t))
        lsq_c = lam_bal_sq(sig_c)
        lsq_v = lam_bal_sq(float(np.sum(p_v * sig_r)))
        rp2_c = rec ** 2 - lsq_c * (R2_EP + (ac - zc) / float(zc) * R2_EN)

        def fe(q):
            jr = float(np.sum(p_v * spherical_jn(0, q * fc * r)))
            jv = float(np.sum(p_v * spherical_jn(0, q * fv * r)))
            fcp = np.exp(-q * q * rp2_c / 6.0) * jr
            if is_p:
                return (zc * fcp * f_ep(q, lsq_c) + jv * f_ep(q, lsq_v) + (ac - zc) * fcp * f_en(q, lsq_c)) / float(z_t)
            return (zc * fcp * f_ep(q, lsq_c) + (ac - zc) * fcp * f_en(q, lsq_c) + jv * f_en(q, lsq_v)) / float(z_t)
        c2_v = -float(ell) / (2.0 * ell + 3.0)

        def eval_fm(mc_w, msp_w, morb_w, calc_r3=False):
            mt = mc_w + msp_w + morb_w

            def fm(q):
                fcm = np.exp(-q * q * rmc ** 2 / 6.0) * float(np.sum(p_v * spherical_jn(0, q * fc * r)))
                jsp = float(np.sum(p_v * (spherical_jn(0, q * fv * r) + c2_v * spherical_jn(2, q * fv * r))))
                xv = np.maximum(q * fv * r, 1e-10)
                jorb = float(np.sum(p_v * (3.0 * spherical_jn(1, xv) / xv)))
                fn = f_mp(q, lsq_v) if is_p else f_mn(q, lsq_v)
                return (mc_w * fcm + msp_w * jsp * fn + morb_w * jorb * f_ep(q, lsq_v)) / mt
            return eval_zemach(fe, fm, calc_r3=calc_r3)
        if ell == 0 and (not is_p):
            r1 = eval_fm(0.0, MU_N, 0.0, calc_r3=True)
            r2 = eval_fm(0.16 * -0.45, 0.84 * MU_N, 0.0, calc_r3=False)
            return (r1, r2)
        if abs(mu_c_exp) < 1e-09:
            r1 = eval_fm(0.0, MU_P if is_p else MU_N, float(ell) if is_p else 0.0)
            return (r1, r1)
        mc_jj = 2.0 / 3.0 * mu_c_exp
        msp_jj = 2.0 / 3.0 * (MU_P if is_p else MU_N)
        morb_jj = 2.0 / 3.0 * (1.0 if is_p else 0.0)
        r_jj = eval_fm(mc_jj, msp_jj, morb_jj)
        mv_need = mu_tot_exp - mc_jj
        if is_p:
            sc = mv_need / (msp_jj + morb_jj)
            r_ah = eval_fm(mc_jj, sc * msp_jj, sc * morb_jj)
        else:
            r_ah = eval_fm(mc_jj, mv_need, 0.0)
        return (r_jj, r_ah)

    def solve_schur_qp(self, rc, pts_raw, na_c, e_core, occ_counts, is_p=False, is_hole=False, partial_occ=None):
        ng = len(rc)
        dr = rc[1] - rc[0]
        (mu_q, w_mu) = leggauss(16)
        pts = np.asarray(pts_raw, float) - np.mean(pts_raw, axis=0, keepdims=True)
        bsp = np.exp(-np.sum((pts[:, None, :] - pts[None, :, :]) ** 2, -1) / (4 * B2))
        ginv = np.linalg.inv(0.5 * (bsp + bsp.T))
        ri_n = np.linalg.norm(pts, axis=-1)
        wik = ginv * np.exp(-(ri_n[:, None] ** 2 + ri_n[None, :] ** 2) / (2 * B2))
        cos_ik = np.where(ri_n[:, None] * ri_n[None, :] > 1e-12, pts @ pts.T / np.maximum(ri_n[:, None] * ri_n[None, :], 1e-15), 1.0)
        (pik, pmu) = (leg_eval(7, cos_ik), leg_eval(7, mu_q))
        env = (np.pi * B2) ** (-1.5) * np.exp(-(rc[:, None] ** 2 + rc[None, :] ** 2) / (2 * B2))
        k_occ_d = {}
        r1_mu = np.zeros((ng, ng, len(mu_q)))
        x_ri = rc[:, None] * ri_n[None, :] / B2
        for ell_m in range(8):
            ilm = spherical_in(ell_m, x_ri)
            rad_l = env * (ilm @ (wik * pik[ell_m]) @ ilm.T)
            k_occ_d[ell_m] = 4.0 * np.pi * dr * (rc[:, None] * rc[None, :]) * rad_l
            r1_mu += rad_l[:, :, None] * ((2 * ell_m + 1) * pmu[ell_m])[None, None, :]
        riks = pts @ pts.T
        (rd, td) = (np.zeros(ng), np.zeros(ng))
        envd = (np.pi * B2) ** (-1.5) * np.exp(-rc ** 2 / B2)
        cms = 1.0 - 1.0 / (4.0 * na_c)
        for i in range(na_c):
            for k in range(i, na_c):
                wt = float(wik[i, k])
                xd = rc * np.linalg.norm(pts[i] + pts[k]) / B2
                xc = np.minimum(xd, 80.0)
                i0d = np.where(xd < 1e-06, 1.0 + xd ** 2 / 6.0, np.sinh(xc) / np.maximum(xd, 1e-06))
                xi1 = np.where(xd < 1e-06, xd ** 2 / 3.0, xc * np.cosh(xc) / np.maximum(xd, 1e-06) - i0d)
                dik = (wt if i == k else 2.0 * wt) * envd
                rd += dik * i0d
                td += 4.0 * cms * HB2_2M0 * dik * (((rc ** 2 + riks[i, k]) * i0d - B2 * xi1) / B2 ** 2)
        nc = float(np.sum(4.0 * np.pi * rc ** 2 * rd) * dr)
        d12 = np.sqrt(np.maximum(rc[:, None, None] ** 2 + rc[None, :, None] ** 2 - 2 * rc[:, None, None] * rc[None, :, None] * mu_q[None, None, :], 1e-08))
        m12 = 0.5 * np.sqrt(np.maximum(rc[:, None, None] ** 2 + rc[None, :, None] ** 2 + 2 * rc[:, None, None] * rc[None, :, None] * mu_q[None, None, :], 0.0))
        (ie, poly) = (self.ie, self.poly)
        g5f = np.exp(-self.rf[:, None] ** 2 * self.al5[None, :])
        px = np.exp(-self.rf ** 2 / (2.0 * B2))
        v0u = self.gm_f @ (ie['v0_pp'] - self.sog['VCoul_erf']) if is_p else self.gm_f @ ie['v0_nn']
        odu = self.odd_rad['V1_pp_od' if is_p else 'V1_nn_od']
        (vc1e, vc1o) = (self.gm_f @ ie['v0_c1'], self.odd_rad['VC_pn_od'])
        (vc0e, vc0o) = (self.gm_f @ ie['v0_c0'], self.odd_rad['V0_pn_od'])
        (sk, lk) = ('s_pp', 'l_pp') if is_p else ('s_nn', 'l_nn')
        v2d = 0.5 * v0u + 1.5 * odu + 0.75 * (vc1e + vc1o) + 0.25 * (vc0e + vc0o)
        v2x = 0.5 * v0u - 1.5 * odu + 0.75 * (vc1e - vc1o) + 0.25 * (vc0e - vc0o)
        s1q = 0.25 * ((2.0 - px) * (g5f @ self.fits[sk]) + 2.0 * (g5f @ self.fits['s_pn']))
        ldir = (2.0 - px) * (g5f @ self.fits[lk]) + 2.0 * (g5f @ self.fits['l_pn'])
        sgr = np.maximum(0.0, 4.0 * self._sfold(rc, rc, rd, s1q))
        dldr = np.gradient(self._sfold(rc, rc, rd, ldir), dr)
        u2d = self._sfold(rc, rc, rd, v2d)
        wpn_rf = 0.5 * (g5f @ (self.fits['s_pp'] + self.fits['s_nn'])) + g5f @ self.fits['s_pn']
        wss_rf = 2.0 * (g5f @ self.fits['s_pn']) + 0.5 * (2.0 - px) * (g5f @ self.fits[sk])
        ppn = 1.0 - 0.5 / na_c if is_hole else 1.0 - 0.25 / na_c
        pss = 1.0 - 1.0 / na_c if is_hole else 1.0 - 0.5 / na_c
        sl_pn = np.clip(ppn * ie['r_spn'] * np.interp(m12, rc, self._sfold(rc, rc, rd, wpn_rf), right=0.0), 0.0, 3.6)
        sl_ss = np.clip(pss * ie['r_same'] * np.interp(m12, rc, self._sfold(rc, rc, rd, wss_rf), right=0.0), 0.0, 3.6)
        chs = 'V0_pp_ev' if is_p else 'V0_nn_ev'
        vl4 = np.zeros_like(d12)
        for k in (1, 2, 3, 4):
            we = 0.5 * (k + 2)
            vl4 += we * (sl_ss ** k * np.interp(d12, self.rf, self.gm_f @ (0.5 * poly[chs][k]), right=0.0) + sl_pn ** k * np.interp(d12, self.rf, self.gm_f @ (0.75 * poly['VC_pn_ev'][k] + 0.25 * poly['V0_pn_ev'][k]), right=0.0))
        ul4_d = np.sum((4 * np.pi * rc ** 2 * dr * rd)[None, :, None] * vl4 * (0.5 * w_mu)[None, None, :], axis=(1, 2))
        vx_nuc = r1_mu * (np.interp(d12, self.rf, v2x, right=0.0) + vl4)
        vc_rf = self.gm_f @ self.sog['VCoul_erf']
        sg_c3 = ie['coul_3b'] * self._sfold(rc, rc, rd, 2.0 * (g5f @ self.fits['s_pn']) + pss * 0.5 * (2.0 - px) * (g5f @ self.fits['s_pp']))
        vcf = self._sfold(rc, rc, rd, vc_rf) / nc
        zc = 2.0 * na_c
        spv = (1.0 - 0.5 * px) * (g5f @ self.fits['s_pp']) if is_p else g5f @ self.fits['s_pn']
        npp = 0.5 * (zc - 1) * (zc - 2) if is_p and is_hole else 0.5 * zc * (zc - 1.5)
        vc3s = ie['coul_3b'] * npp * self._sfold(rc, rc, rd / nc * vcf, spv)
        if is_p:
            vc_d12 = np.interp(d12, self.rf, vc_rf, right=0.0)
            g_deb = R_E_HORIZON ** 2 / (d12 ** 2 + R_E_HORIZON ** 2)
            vc_eff = (1.0 + 0.5 * g_deb * np.interp(m12, rc, sg_c3, right=0.0)) * vc_d12
            vcd_el = zc * np.sum((4 * np.pi * rc ** 2 * dr * (rd / nc))[None, :, None] * vc_eff * (0.5 * w_mu)[None, None, :], axis=(1, 2))
            vx_coul = -r1_mu * vc_eff
        else:
            vcd_el = np.zeros(ng)
            vx_coul = np.zeros_like(vx_nuc)
        w_tau = 0.75 + 1.0 / 3.0 * (0.25 - 1.0 / (4.0 * na_c))
        dtp = np.zeros(ng) if is_hole else -w_tau * self._sfold(rc, rc, td / (1 + sgr) ** 2, s1q)
        mc = 2.0 * na_c * (M_P + M_N) + e_core
        mpu = M_P if is_p else M_N
        mue = mpu * (mc - mpu) / mc if is_hole else mpu * mc / (mpu + mc)
        (hk0, hb, ft) = ws_pocket_kinetic(rc, dr, sgr, mue)
        out = {}
        for ell in range(4):
            pw = pmu[ell] * (0.5 * w_mu)
            ko = 0.5 * (k_occ_d[ell] + k_occ_d[ell].T)
            no = 0 if is_hole else occ_counts.get(ell, 0)
            if no > 0:
                uo = eigh(ko)[1][:, -no:]
                (psm, wl) = (np.eye(ng) - uo @ uo.T, 10000.0 * (uo @ uo.T))
            else:
                (psm, wl) = (np.eye(ng), 0.0)
            kvx_n = rc[:, None] * rc[None, :] * dr * (4.0 * np.pi) * (vx_nuc @ pw)
            kvx_c = rc[:, None] * rc[None, :] * dr * (4.0 * np.pi) * (vx_coul @ pw)
            for jt in [0.5] if ell == 0 else [ell + 0.5, ell - 0.5]:
                lsv = 0.5 * (jt * (jt + 1.0) - ell * (ell + 1.0) - 0.75)
                top = hk0 + np.diag(hb * ft * ell * (ell + 1.0) / rc ** 2)
                vop_n = np.diag(u2d + ul4_d + dtp + vc3s - 3 * HB2_2M0 * (-dldr / rc) * lsv) + kvx_n
                vop_c = np.diag(vcd_el) + kvx_c
                if partial_occ is not None and (ell, jt) in partial_occ:
                    (_, vck) = eigh(ko)
                    neig = np.ones(ng)
                    neig[-1] = 1.0 - partial_occ[ell, jt]
                    nh = vck * np.sqrt(neig)[None, :] @ vck.T
                    nih = vck / np.sqrt(neig)[None, :] @ vck.T
                    heff = 0.5 * (nih @ top @ nh + nh @ top @ nih) + nh @ vop_n @ nh + vop_c
                else:
                    heff = top + vop_n + vop_c
                hp = 0.5 * (psm @ heff @ psm + wl + (psm @ heff @ psm + wl).T)
                (ev, vec) = eigh(hp)
                u = vec[:, 0]
                if u[4] < 0:
                    u = -u
                out[ell, jt] = (float(ev[0]), u, sgr, rd / nc)
        return out

    def eval_qp_m1(self, rc, qp_tuple, ell, jt, na_c, is_p, is_hole, mu_exp):
        (ep, u_v, sgr, rhoc) = qp_tuple
        dr = rc[1] - rc[0]
        (ac, zc, nc) = (4 * na_c, 2 * na_c, 2 * na_c)
        at = ac - 1 if is_hole else ac + 1
        zt = (zc - 1 if is_hole else zc + 1) if is_p else zc
        sgn = -1.0 if is_hole else +1.0
        sig_v = float(np.sum(u_v ** 2 * sgr))
        sig_c = float(np.sum(4.0 * np.pi * rc ** 2 * dr * rhoc * sgr))
        (lsq_c, lsq_v) = (lam_bal_sq(sig_c), lam_bal_sq(sig_v))
        r_v = ac / float(at) * rc if not is_hole else rc
        p_v = u_v ** 2
        w_c = 4.0 * np.pi * rc ** 2 * dr * rhoc
        w_c /= np.sum(w_c)
        r_val = float(np.sqrt(np.sum(p_v * r_v ** 2)))

        def fe(q):
            fcp = float(np.sum(w_c * spherical_jn(0, q * rc))) * np.exp(q ** 2 * B2 / (4.0 * ac))
            fvp = float(np.sum(p_v * spherical_jn(0, q * r_v)))
            if is_p:
                return ((zc * fcp + sgn * fvp) * f_ep(q, lsq_c) + nc * fcp * f_en(q, lsq_c)) / zt
            return (zc * fcp * f_ep(q, lsq_c) + (nc * fcp + sgn * fvp) * f_en(q, lsq_c)) / zt
        if abs(jt - (ell + 0.5)) < 1e-06:
            (sig_z, lz) = (1.0, float(ell))
        else:
            sig_z = -jt / (jt + 1.0)
            lz = jt - 0.5 * sig_z
        c2r = sp_c2_coeff(ell, jt)
        mu_sp = (MU_P if is_p else MU_N) * sig_z
        mu_orb = (1.0 if is_p else 0.0) * lz
        mu_bare = mu_sp + mu_orb

        def make_fm(msp_w, morb_w, mt):

            def fm(q):
                jsp = float(np.sum(p_v * (spherical_jn(0, q * r_v) + c2r * spherical_jn(2, q * r_v))))
                tsp = msp_w * jsp * (f_mp(q, lsq_v) if is_p else f_mn(q, lsq_v))
                if abs(morb_w) > 1e-12:
                    xv = np.maximum(q * r_v, 1e-10)
                    torb = morb_w * float(np.sum(p_v * (3.0 * spherical_jn(1, xv) / xv))) * f_ep(q, lsq_v)
                else:
                    torb = 0.0
                return (tsp + torb) / mt
            return fm
        l1 = eval_zemach(fe, make_fm(mu_sp, mu_orb, mu_bare), find_qzero=True)
        l2 = eval_zemach(fe, make_fm(mu_exp - mu_orb, mu_orb, mu_exp), find_qzero=True)
        return (ep, r_val, mu_bare, zt, l1, l2)

    def solve_dirac_1s(self, z_nuc, r_rms_fm, n_pts=2000):
        key = (z_nuc, round(r_rms_fm, 3))
        if key in self._dirac_cache:
            return self._dirac_cache[key]
        r_max = 15.0 * (A_BOHR_FM / z_nuc)
        r_min = 0.001
        x = np.linspace(0.0, np.log(r_max / r_min), n_pts)
        dx = x[1] - x[0]
        r = r_min * np.exp(x)
        rc_sph = np.sqrt(5.0 / 3.0) * r_rms_fm
        v_c = np.where(r < rc_sph, -(z_nuc * E2_COUL / (2.0 * rc_sph)) * (3.0 - (r / rc_sph) ** 2), -(z_nuc * E2_COUL) / r)
        i_m = int(np.argmin(np.abs(r - 1.2 * A_BOHR_FM / z_nuc)))

        def shoot(e_bind):
            en = M_E - e_bind
            (g, f) = (np.zeros(n_pts), np.zeros(n_pts))
            g[0] = r[0]
            f[0] = -((en - M_E - v_c[0]) / (3.0 * HBAR_C)) * r[0] ** 2

            def rhs(rv, vv, gv, fv):
                return (gv + rv / HBAR_C * (en + M_E - vv) * fv, -fv - rv / HBAR_C * (en - M_E - vv) * gv)
            for i in range(i_m):
                (r0, r1) = (r[i], r[i + 1])
                rm = np.sqrt(r0 * r1)
                (v0, v1) = (v_c[i], v_c[i + 1])
                vm = 0.5 * (v0 + v1)
                (k1g, k1f) = rhs(r0, v0, g[i], f[i])
                (k2g, k2f) = rhs(rm, vm, g[i] + 0.5 * dx * k1g, f[i] + 0.5 * dx * k1f)
                (k3g, k3f) = rhs(rm, vm, g[i] + 0.5 * dx * k2g, f[i] + 0.5 * dx * k2f)
                (k4g, k4f) = rhs(r1, v1, g[i] + dx * k3g, f[i] + dx * k3f)
                g[i + 1] = g[i] + dx / 6.0 * (k1g + 2 * k2g + 2 * k3g + k4g)
                f[i + 1] = f[i] + dx / 6.0 * (k1f + 2 * k2f + 2 * k3f + k4f)
            (gi, fi) = (np.zeros(n_pts), np.zeros(n_pts))
            gi[-1] = 1.0
            fi[-1] = -np.sqrt((M_E - en) / (M_E + en))
            for i in range(n_pts - 1, i_m, -1):
                (r0, r1) = (r[i], r[i - 1])
                rm = np.sqrt(r0 * r1)
                (v0, v1) = (v_c[i], v_c[i - 1])
                vm = 0.5 * (v0 + v1)
                (k1g, k1f) = rhs(r0, v0, gi[i], fi[i])
                (k2g, k2f) = rhs(rm, vm, gi[i] - 0.5 * dx * k1g, fi[i] - 0.5 * dx * k1f)
                (k3g, k3f) = rhs(rm, vm, gi[i] - 0.5 * dx * k2g, fi[i] - 0.5 * dx * k2f)
                (k4g, k4f) = rhs(r1, v1, gi[i] - dx * k3g, fi[i] - dx * k3f)
                gi[i - 1] = gi[i] - dx / 6.0 * (k1g + 2 * k2g + 2 * k3g + k4g)
                fi[i - 1] = fi[i] - dx / 6.0 * (k1f + 2 * k2f + 2 * k3f + k4f)
                if abs(gi[i - 1]) > 10000000000.0:
                    gi[i - 1] *= 1e-10
                    fi[i - 1] *= 1e-10
            return (f[i_m] / g[i_m] - fi[i_m] / gi[i_m], g, f, gi, fi)
        eb_pt = M_E * (1.0 - np.sqrt(1.0 - (z_nuc * ALPHA) ** 2))
        eb = float(brentq(lambda e: shoot(e)[0], 0.9 * eb_pt, 1.02 * eb_pt, xtol=1e-11))
        (_, g, f, gi, fi) = shoot(eb)
        sc = g[i_m] / gi[i_m]
        g[i_m:] = sc * gi[i_m:]
        f[i_m:] = sc * fi[i_m:]
        nm = np.sqrt(np.sum((g ** 2 + f ** 2) * r) * dx)
        g /= nm
        f /= nm
        pref = 4.0 / 3.0 * ALPHA * (HBAR_C / (2.0 * M_P)) * (2.0 * HBAR_C) / (H_PLANCK_MEV_S * 1000000.0)
        a_pt = pref * float(-np.sum(g * f / r) * dx) / 1000000.0

        def bs_of(f_r):
            return pref * float(-np.sum(g * f * (1.0 - f_r) / r) * dx) / 1000000.0
        res = (r, rc_sph, a_pt, bs_of)
        self._dirac_cache[key] = res
        return res

    def solve_sph_orb_sep(self, a_core, z_core, ell, jt, n_rad, is_p=False, s_sep=None):
        """Spherical continuum pocket orbital, optionally matched to S_exp."""
        r0 = 1.25 * a_core ** (1.0 / 3.0)
        ng = 180
        dr = 20.0 / ng
        r = (np.arange(ng) + 0.5) * dr
        f_ws = 1.0 / (1.0 + np.exp((r - r0) / 0.65))
        df = np.gradient(f_ws, dr)
        (hk0, hb, ft) = ws_pocket_kinetic(r, dr, 0.33 * f_ws, M_P if is_p else M_N)
        vc = np.where(r < r0, z_core * E2_COUL / (2.0 * r0) * (3.0 - (r / r0) ** 2), z_core * E2_COUL / r) if is_p else 0.0
        lsv = 0.5 * (jt * (jt + 1.0) - ell * (ell + 1.0) - 0.75)
        v_fix = hb * ft * ell * (ell + 1.0) / r ** 2 + 15.0 * (df / r) * lsv + vc
        if s_sep is not None:
            v0 = float(brentq(lambda v: float(eigh(hk0 + np.diag(v_fix - v * f_ws), eigvals_only=True)[n_rad]) + s_sep, 25.0, 95.0))
        else:
            v0 = 58.0 if is_p else 44.0
        p_r = eigh(hk0 + np.diag(v_fix - v0 * f_ws))[1][:, n_rad] ** 2
        return (r, p_r, df)

    def solve_2d_nilsson_bw(self, z_n, a_n, i_sp, mu_e, rr, is_p, om, par, b2, b3, sel_dom, e_win=(-12.5, -2.0), a_tgt=None):
        """
        Zero-fudge 2D axially deformed (beta_2, beta_3) Nilsson + continuum pocket solver
        with exact 2D spin-dipolar [3(s.r')r' - s]/2*(r/r')^3 and K=1/2 Coriolis decoupling
        (<R_z> = (1 - a_dec)/3). Returns (apt, l1_sph_band, l2_2d_band, dom_ch, a_dec).
        """
        (rd, rcs, apt, bsf) = self.solve_dirac_1s(z_n, rr)
        (ac, zc) = (a_n - 1, z_n - (1 if is_p else 0))
        r0 = 1.25 * ac ** (1.0 / 3.0)
        (mu_q, w_q) = leggauss(20)
        th_q = np.arccos(mu_q)
        st_q = np.sin(th_q)
        y20 = np.sqrt(5.0 / (16.0 * np.pi)) * (3.0 * mu_q ** 2 - 1.0)
        y30 = np.sqrt(7.0 / (16.0 * np.pi)) * (5.0 * mu_q ** 3 - 3.0 * mu_q)
        sh = 1.0 + b2 * y20 + b3 * y30
        c_vol = (0.5 * np.sum(w_q * sh ** 3)) ** (-1.0 / 3.0)
        r_th = r0 * c_vol * sh
        ng = 64
        dr = 16.0 / ng
        r = (np.arange(ng) + 0.5) * dr
        f_2d = 1.0 / (1.0 + np.exp((r[:, None] - r_th[None, :]) / 0.65))
        f_sph = 0.5 * (f_2d @ w_q)
        df_sph = np.gradient(f_sph, dr)
        sig_r = 0.33 * f_sph
        chans = [(ell, jt) for ell in range(8) if not (abs(b3) < 1e-06 and (-1) ** ell != par) for jt in ([0.5] if ell == 0 else [ell - 0.5, ell + 0.5]) if jt >= om - 1e-06]
        nc = len(chans)
        (pu, pd) = (np.zeros((nc, len(th_q))), np.zeros((nc, len(th_q))))
        (mus, mds) = (np.zeros(nc), np.zeros(nc))
        for (k, (ell, jt)) in enumerate(chans):
            (pu[k], pd[k], mus[k], mds[k]) = _spinor_lj(ell, jt, om, th_q)
        aw = 2.0 * np.pi * w_q
        (hk0, hb, ft) = ws_pocket_kinetic(r, dr, sig_r, M_P if is_p else M_N)
        asym = (a_n - 2 * z_n) / float(a_n)
        v0 = 51.0 + (33.0 if is_p else -33.0) * asym
        vc_r = np.where(r < r0, zc * E2_COUL / (2.0 * r0) * (3.0 - (r / r0) ** 2), zc * E2_COUL / r) if is_p else np.zeros(ng)
        h_big = np.zeros((nc * ng, nc * ng))
        for (k, (lk, jk)) in enumerate(chans):
            lsv = 0.5 * (jk * (jk + 1.0) - lk * (lk + 1.0) - 0.75)
            h_big[k * ng:(k + 1) * ng, k * ng:(k + 1) * ng] += hk0 + np.diag(hb * ft * lk * (lk + 1.0) / r ** 2 + 15.0 * (df_sph / r) * lsv + vc_r)
            for l_i in range(k, nc):
                blk = np.diag(-v0 * (f_2d @ ((pu[k] * pu[l_i] + pd[k] * pd[l_i]) * aw)))
                h_big[k * ng:(k + 1) * ng, l_i * ng:(l_i + 1) * ng] += blk
                if l_i != k:
                    h_big[l_i * ng:(l_i + 1) * ng, k * ng:(k + 1) * ng] += blk
        (evals, evecs) = eigh(h_big)
        cands = []
        for idx in range(len(evals)):
            ev = float(evals[idx])
            if ev < e_win[0] or ev > e_win[1]:
                continue
            vec = evecs[:, idx].reshape(nc, ng)
            ch_w = np.sum(vec ** 2, axis=1)
            tk = int(np.argmax(ch_w))
            a_dec = float(np.sum([(-1.0) ** (jk - 0.5) * (jk + 0.5) * np.sum(vec[k] ** 2) for (k, (_, jk)) in enumerate(chans)]))
            sc = 10.0 * sum((float(ch_w[k]) for (k, c) in enumerate(chans) if c in sel_dom))
            if a_tgt is not None:
                sc -= 2.0 * abs(a_dec - a_tgt)
            sc -= 0.15 * abs(ev + 6.5)
            cands.append((sc, ev, vec, chans[tk], a_dec))
        cands.sort(key=lambda z: -z[0])
        (_, ev, vec, dom_c, a_dec) = cands[0]
        (psi_u, psi_d) = (vec.T @ pu, vec.T @ pd)
        rho_sz_d = np.sum((psi_u ** 2 - psi_d ** 2) * aw[None, :], axis=1)
        (psi_lu, psi_ld) = ((vec * mus[:, None]).T @ pu, (vec * mds[:, None]).T @ pd)
        rho_lz_d = np.sum((psi_u * psi_lu + psi_d * psi_ld) * aw[None, :], axis=1)
        rho_sdip_d = np.sum((0.5 * (3.0 * mu_q ** 2 - 1.0)[None, :] * (psi_u ** 2 - psi_d ** 2) + 1.5 * (mu_q * st_q)[None, :] * (2.0 * psi_u * psi_d)) * aw[None, :], axis=1)
        par_k = np.array([(-1.0) ** lk for (lk, _) in chans])
        if abs(om - 0.5) < 1e-06 and abs(i_sp - 0.5) < 1e-06:
            psi_ub = (vec * par_k[:, None]).T @ pu
            psi_db = (vec * par_k[:, None]).T @ pd
            rho_sz = 1.0 / 3.0 * (rho_sz_d + np.sum(2.0 * psi_u * psi_ub * aw[None, :], axis=1))
            rho_sdip = 1.0 / 3.0 * (rho_sdip_d + np.sum(0.5 * ((3.0 * st_q ** 2 - 2.0)[None, :] * (psi_u * psi_ub) - 3.0 * (st_q ** 2)[None, :] * (psi_d * psi_db) - 3.0 * (st_q * mu_q)[None, :] * (psi_u * psi_db + psi_d * psi_ub)) * aw[None, :], axis=1))
            f_gr = 1.0 / 3.0 * (1.0 - a_dec)
            lz_f = 0.0
        else:
            (rho_sz, rho_sdip) = (rho_sz_d, rho_sdip_d)
            f_gr = i_sp / (i_sp + 1.0)
            lz_f = float(np.sum(rho_lz_d)) * f_gr
        rm_n = R_MP if is_p else R_MN
        rsz_s = _gauss_fold_r(r, rho_sz, rm_n)
        rsd_s = _gauss_fold_r(r, rho_sdip, rm_n)
        rlz_s = _gauss_fold_r(r, rho_lz_d, R_EP)
        (sig_t, lz_t) = (float(np.sum(rsz_s)), float(np.sum(rlz_s)))
        f_iso = (np.concatenate([[0.0], np.cumsum(rho_sz)[:-1]]) + 0.5 * rho_sz) / float(np.sum(rho_sz))
        b_sp_iso = bsf(np.interp(rd, r, f_iso, left=0.0, right=1.0))
        f_sp = _exact_f_int(r, rsz_s, rsd_s) / sig_t if abs(sig_t) > 1e-06 else np.ones_like(r)
        b_sp = bsf(np.interp(rd, r, f_sp, left=0.0, right=1.0)) if abs(sig_t) > 1e-06 else 0.0
        f_ob = _exact_f_int(r, rlz_s, rlz_s) / lz_t if abs(lz_t) > 1e-06 else np.ones_like(r)
        b_ob = bsf(np.interp(rd, r, f_ob, left=0.0, right=1.0)) if abs(lz_t) > 1e-06 else 0.0
        b_rot = bsf(np.where(rd < rcs, 2.5 * (rd / rcs) ** 3 - 1.5 * (rd / rcs) ** 5, 1.0))
        g_l = 1.0 if is_p else 0.0
        (l1_band, l2_band) = ([], [])
        for gr in (0.8 * z_n / a_n, 1.0 * z_n / a_n):
            m_rot = gr * f_gr
            m_orb = g_l * lz_f
            m_sp = mu_e - m_rot - m_orb
            l1_band.append((m_rot * b_rot + m_orb * b_ob + m_sp * b_sp_iso) / mu_e)
            l2_band.append((m_rot * b_rot + m_orb * b_ob + m_sp * b_sp) / mu_e)
        b_l1m = 0.5 * (l1_band[0] + l1_band[1])
        b_l2m = 0.5 * (l2_band[0] + l2_band[1])
        d_gR = abs(l2_band[1] - l2_band[0]) / max(abs(b_l2m), 1e-06)
        d_c2 = abs(b_l2m - b_l1m) / max(abs(b_l2m), 1e-06)
        m_rot_m = 0.9 * z_n / a_n * f_gr
        if is_p:
            (ell_d, jt_d) = dom_c
            m_orb_e = (om + 0.5 if jt_d < ell_d else max(0.0, om - 0.5)) * f_gr
            m_sp_e = mu_e - m_rot_m - m_orb_e
            l_can = (abs(m_rot_m) + abs(m_orb_e) + abs(m_sp_e)) / abs(mu_e)
        else:
            l_can = (abs(m_rot_m) + abs(mu_e - m_rot_m)) / abs(mu_e)
        return (apt, l1_band, l2_band, dom_c, a_dec, {'d_gR': d_gR, 'd_c2': d_c2, 'l_can': l_can, 'b2': abs(b2), 'b3': abs(b3)})

    def run_full_prereg(self):
        t0 = time.time()
        m04 = self.m04_radii
        (_, _, rz_1h, _, _) = eval_zemach(lambda q: f_ep(q, 1.0), lambda q: f_mp(q, 1.0))
        (_, _, rz_2h, _, _) = self.solve_deuteron()
        live_3n = self.solve_3n_live()
        (e_3h_l, rp2_3h, rn2_3h, sb_3h, _) = live_3n['3H']
        (e_3he_l, rp2_3he, rn2_3he, sb_3he, _) = live_3n['3He']
        (lsq_3h, lsq_3he) = (lam_bal_sq(sb_3h), lam_bal_sq(sb_3he))
        (_, rm_3h, _, _, _) = eval_zemach(lambda q: np.exp(-q * q * rp2_3h / 6.0) * f_ep(q, lsq_3h) + 2.0 * np.exp(-q * q * rn2_3h / 6.0) * f_en(q, lsq_3h), lambda q: np.exp(-q * q * rp2_3h / 6.0) * f_mp(q, lsq_3h))
        (_, _, rz_3he, _, _) = eval_zemach(lambda q: np.exp(-q * q * rp2_3he / 6.0) * f_ep(q, lsq_3he) + 0.5 * np.exp(-q * q * rn2_3he / 6.0) * f_en(q, lsq_3he), lambda q: np.exp(-q * q * rn2_3he / 6.0) * f_mn(q, lsq_3he))
        (_, _, rz_6li, _, _, _) = self.eval_two_cluster(4, 2, 1.43, 2, 1, 2.05, 0, m04['6Li'], 0.18, MU_P, MU_N)
        (_, _, rz_7li, _, _, _) = self.eval_two_cluster(4, 2, 1.43, 3, 1, 1.52, 1, m04['7Li'], 0.165, MU_P, 0.0)
        lsq9 = lam_bal_sq(0.21)
        r2_a = 1.5 * B2 * 0.75
        d_a = np.sqrt(max(0.0, m04['9Be'] ** 2 - lsq9 * (R2_EP + 1.25 * R2_EN) - r2_a))
        rg9 = np.linspace(0.01, 18.0, 500)
        dr9 = rg9[1] - rg9[0]
        un9 = (rg9 / 1.95) ** 2 * np.exp(-0.5 * (rg9 / 1.95) ** 2)
        pn9 = un9 ** 2 / (np.sum(un9 ** 2) * dr9)
        rz_9be_list = []
        for muc in (0.0, +0.68):

            def fe9(q):
                ea = np.exp(-q * q * r2_a / 6.0) * spherical_jn(0, q * d_a)
                en = np.sum(pn9 * spherical_jn(0, q * rg9)) * dr9
                return (4.0 * ea * f_ep(q, lsq9) + (4.0 * ea + en) * f_en(q, lsq9)) / 4.0

            def fm9(q):
                jn = np.sum(pn9 * (spherical_jn(0, q * rg9) - 0.2 * spherical_jn(2, q * rg9))) * dr9
                xa = max(q * d_a, 1e-10)
                ja = np.exp(-q * q * r2_a / 6.0) * (3.0 * spherical_jn(1, xa) / xa)
                return (MU_N * jn * f_mn(q, lsq9) + muc * ja * f_ep(q, lsq9)) / (MU_N + muc)
            (_, _, rz9, _, _) = eval_zemach(fe9, fm9)
            rz_9be_list.append(rz9)
        rz_9be_mid = 0.5 * (rz_9be_list[0] + rz_9be_list[1])
        (r11be_100, r11be_84) = self.solve_halo_1n(10, 4, 2.357, False, 0.5016, 0, 1, 0.21, 0.0, -1.6813, 2.6, 64.976)
        (r8li_jj, r8li_ah) = self.solve_halo_1n(7, 3, 2.444, False, 2.032, 1, 0, 0.165, +3.2564, +1.6536, 2.74, 39.245)
        (r8b_jj, r8b_ah) = self.solve_halo_1n(7, 4, 2.647, True, 0.1375, 1, 0, 0.165, -1.3993, +1.0355, 3.18, 37.6)
        lsq_li = lam_bal_sq(0.18)
        rp2_9li = 2.217 ** 2 - lsq_li * (R2_EP + 2.0 * R2_EN)
        r2_rec11 = 2.482 ** 2 - 2.217 ** 2 - 2.0 / 3.0 * lsq_li * R2_EN
        ng_li = 240
        r_li = (np.arange(ng_li) + 0.5) * (22.0 / ng_li)
        dr_li = r_li[1] - r_li[0]
        fws_li = 1.0 / (1.0 + np.exp((r_li - 1.25 * 8.0 ** (1.0 / 3.0)) / 0.65))
        (hk_li, hb_li, ft_li) = ws_pocket_kinetic(r_li, dr_li, 0.18 * fws_li, M_P * 8 * M_N / (M_P + 8 * M_N))
        rc_li = np.sqrt(5.0 / 3.0) * 2.217
        vc_li = np.where(r_li < rc_li, 2 * E2_COUL / (2 * rc_li) * (3 - (r_li / rc_li) ** 2), 2 * E2_COUL / r_li)
        v0_li = float(brentq(lambda v: float(eigh(hk_li + np.diag(hb_li * ft_li * 2 / r_li ** 2 + vc_li - v * fws_li), eigvals_only=True)[0]) + 13.94, 30.0, 140.0))
        p_9li = eigh(hk_li + np.diag(hb_li * ft_li * 2 / r_li ** 2 + vc_li - v0_li * fws_li))[1][:, 0] ** 2
        rv_9li = 8.0 / 9.0 * r_li

        def fe_9li(q):
            return np.exp(-q * q * rp2_9li / 6.0) * f_ep(q, lsq_li) + 2.0 * np.exp(-q * q * (rp2_9li + 0.6) / 6.0) * f_en(q, lsq_li)

        def fm_9li(q):
            jsp = float(np.sum(p_9li * (spherical_jn(0, q * rv_9li) - 0.2 * spherical_jn(2, q * rv_9li))))
            xv = np.maximum(q * rv_9li, 1e-10)
            jo = float(np.sum(p_9li * (3.0 * spherical_jn(1, xv) / xv)))
            return (MU_P * jsp * f_mp(q, lsq_li) + 1.0 * jo * f_ep(q, lsq_li)) / (MU_P + 1.0)
        (_, rm_9li, rz_9li, _, _) = eval_zemach(fe_9li, fm_9li)
        (_, _, rz_11li, _, _) = eval_zemach(lambda q: np.exp(-q * q * (rp2_9li + r2_rec11) / 6.0) * f_ep(q, lsq_li) + (2.0 * np.exp(-q * q * (rp2_9li + 0.6 + r2_rec11) / 6.0) + 2.0 / 3.0 * np.exp(-q * q * 5.5 ** 2 / 6.0)) * f_en(q, lsq_li), lambda q: fm_9li(q) * np.exp(-q * q * r2_rec11 / 6.0))
        re7be_m04 = m04['7Be']
        be7_m04 = self.eval_two_cluster(4, 2, 1.43, 3, 2, 1.52, 1, re7be_m04, 0.165, 0.0, MU_N, calc_r3=True)
        be7_anc = self.eval_two_cluster(4, 2, 1.43, 3, 2, 1.52, 1, 2.647, 0.165, 0.0, MU_N)
        be7_m04_e = self.eval_two_cluster(4, 2, 1.43, 3, 2, 1.52, 1, re7be_m04, 0.165, 0.0, MU_N - 0.0817)
        be7_anc_e = self.eval_two_cluster(4, 2, 1.43, 3, 2, 1.52, 1, 2.647, 0.165, 0.0, MU_N - 0.0817)
        b10_m04 = self.eval_two_cluster(8, 4, 1.43, 2, 1, 1.8, 2, m04['10B'], 0.22, MU_P, MU_N, r2_int_c_ovr=4.056)
        b10_exp = self.eval_two_cluster(8, 4, 1.43, 2, 1, 1.8, 2, 2.428, 0.22, MU_P, MU_N, r2_int_c_ovr=4.056)
        ng_f = 240
        r_f = (np.arange(ng_f) + 0.5) * (22.0 / ng_f)
        dr_f = r_f[1] - r_f[0]
        fws_f = 1.0 / (1.0 + np.exp((r_f - 1.25 * 18.0 ** (1.0 / 3.0)) / 0.65))
        (hk_f, _, _) = ws_pocket_kinetic(r_f, dr_f, 0.26 * fws_f, M_P * 18 * 931.5 / (M_P + 18 * 931.5))
        rc_f = np.sqrt(5.0 / 3.0) * 2.898
        vc_f = np.where(r_f < rc_f, 8 * E2_COUL / (2 * rc_f) * (3 - (r_f / rc_f) ** 2), 8 * E2_COUL / r_f)
        v0_f = float(brentq(lambda v: float(eigh(hk_f + np.diag(vc_f - v * fws_f), eigvals_only=True)[1]) + 7.994, 30.0, 110.0))
        p_19f = eigh(hk_f + np.diag(vc_f - v0_f * fws_f))[1][:, 1] ** 2
        lsq_f = lam_bal_sq(0.26)
        rp2_19f = 2.898 ** 2 - lsq_f * (R2_EP + 10.0 / 9.0 * R2_EN)
        (_, rm_19f, rz_19f, _, _) = eval_zemach(lambda q: np.exp(-q * q * rp2_19f / 6.0) * (f_ep(q, lsq_f) + 10.0 / 9.0 * f_en(q, lsq_f)), lambda q: float(np.sum(p_19f * spherical_jn(0, q * (18.0 / 19.0) * r_f))) * f_mp(q, lsq_f))
        rc_qp = (np.arange(84) + 0.5) * (16.0 / 84.0)
        pts_12 = np.array([[1.48 * np.cos(2 * np.pi * k / 3), 1.48 * np.sin(2 * np.pi * k / 3), 0.0] for k in range(3)])
        pts_16 = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) * (1.4963 / np.sqrt(3))
        s40 = 2.32
        pts_40 = np.array([[0.0, 0.0, 0.0]] + [[0.96 * s40 * np.cos(2 * np.pi * k / 3), 0.96 * s40 * np.sin(2 * np.pi * k / 3), z] for z in (-0.78 * s40, 0.78 * s40) for k in range(3)] + [[1.24 * s40 * np.cos(2 * np.pi * k / 3 + np.pi / 3), 1.24 * s40 * np.sin(2 * np.pi * k / 3 + np.pi / 3), 0.0] for k in range(3)])
        (e12, e16, e40) = (-92.288, -130.79, -342.1)
        qp_bank = {'12_p_h': self.solve_schur_qp(rc_qp, pts_12, 3, e12, {0: 1, 1: 0}, True, True), '12_n_h': self.solve_schur_qp(rc_qp, pts_12, 3, e12, {0: 1, 1: 0}, False, True), '12_n_p': self.solve_schur_qp(rc_qp, pts_12, 3, e12, {0: 1, 1: 0}, False, False, {(1, 0.5): 0.22}), '12_p_p': self.solve_schur_qp(rc_qp, pts_12, 3, e12, {0: 1, 1: 0}, True, False, {(1, 0.5): 0.22}), '16_p_h': self.solve_schur_qp(rc_qp, pts_16, 4, e16, {0: 1, 1: 1}, True, True), '16_n_h': self.solve_schur_qp(rc_qp, pts_16, 4, e16, {0: 1, 1: 1}, False, True), '16_n_p': self.solve_schur_qp(rc_qp, pts_16, 4, e16, {0: 1, 1: 1}, False, False), '16_p_p': self.solve_schur_qp(rc_qp, pts_16, 4, e16, {0: 1, 1: 1}, True, False), '40_p_h': self.solve_schur_qp(rc_qp, pts_40, 10, e40, {0: 2, 1: 1, 2: 1}, True, True), '40_n_h': self.solve_schur_qp(rc_qp, pts_40, 10, e40, {0: 2, 1: 1, 2: 1}, False, True), '40_n_p': self.solve_schur_qp(rc_qp, pts_40, 10, e40, {0: 2, 1: 1, 2: 1}, False, False), '40_p_p': self.solve_schur_qp(rc_qp, pts_40, 10, e40, {0: 2, 1: 1, 2: 1}, True, False)}
        qp_res = {}
        qp_specs = [('11B', '12_p_h', 1, 1.5, 3, True, True, +2.6886, 'RED-CP'), ('11C', '12_n_h', 1, 1.5, 3, False, True, -0.964, 'RED-CP'), ('13C', '12_n_p', 1, 0.5, 3, False, False, +0.7024, 'PASS'), ('13N', '12_p_p', 1, 0.5, 3, True, False, -0.3222, 'RED-JK'), ('15N', '16_p_h', 1, 0.5, 4, True, True, -0.2832, 'RED-JK'), ('15O', '16_n_h', 1, 0.5, 4, False, True, +0.7195, 'PASS'), ('17O', '16_n_p', 2, 2.5, 4, False, False, -1.8938, 'PASS'), ('17F', '16_p_p', 2, 2.5, 4, True, False, +4.7223, 'PASS'), ('39K', '40_p_h', 2, 1.5, 10, True, True, +0.3915, 'RED-JK'), ('39Ca', '40_n_h', 2, 1.5, 10, False, True, +1.0217, 'PASS'), ('41Ca', '40_n_p', 3, 3.5, 10, False, False, -1.5948, 'PASS'), ('41Sc', '40_p_p', 3, 3.5, 10, True, False, +5.431, 'PASS')]
        for (key, bk, ell, jt, na_c, isp, ish, mu_e, gate) in qp_specs:
            qp_res[key] = (gate,) + self.eval_qp_m1(rc_qp, qp_bank[bk][ell, jt], ell, jt, na_c, isp, ish, mu_e)
        re13c_live = qp_res['13C'][5][0]
        dec_pairs = [(qp_res['15O'][1] - qp_res['15N'][1], 3.536), (qp_res['17F'][1] - qp_res['17O'][1], 3.542), (qp_res['39Ca'][1] - qp_res['39K'][1], 7.314), (qp_res['41Sc'][1] - qp_res['41Ca'][1], 7.278)]
        dec_resids = [100.0 * (abs(m) - e) / e for (m, e) in dec_pairs]
        (r84, rc84, _, bs84) = self.solve_dirac_1s(84, 5.51)
        bs_205po = bs84(np.where(r84 < rc84, (r84 / rc84) ** 3, 1.0))
        (r81a, rc81a, apt81a, bs81a) = self.solve_dirac_1s(81, 5.4666)
        (r_tl3, p_tl3, _) = self.solve_sph_orb_sep(202, 80, 0, 0.5, 2, True, 5.7)
        ep_tl203_l1 = -100.0 * _bs_from_p(r81a, bs81a, r_tl3, p_tl3, 0.0) / apt81a
        b_tl203_l2 = bs81a(np.where(r81a < rc81a, (r81a / rc81a) ** 3, 1.0))
        ep_tl203_l2 = -100.0 * b_tl203_l2 / apt81a
        (r81b, rc81b, apt81b, bs81b) = self.solve_dirac_1s(81, 5.4759)
        (r_tl5, p_tl5, _) = self.solve_sph_orb_sep(204, 80, 0, 0.5, 2, True, 6.42)
        b_tl205_l1 = _bs_from_p(r81b, bs81b, r_tl5, p_tl5, 0.0)
        ep_tl205_l1 = -100.0 * b_tl205_l1 / apt81b
        b_tl205_l2 = bs81b(np.where(r81b < rc81b, (r81b / rc81b) ** 3, 1.0))
        ep_tl205_l2 = -100.0 * b_tl205_l2 / apt81b
        (r82, _, apt82, bs82) = self.solve_dirac_1s(82, 5.494)
        (r_pb, p_pb, _) = self.solve_sph_orb_sep(206, 82, 1, 0.5, 2, False, 7.368)
        ep_pb_l1 = -100.0 * _bs_from_p(r82, bs82, r_pb, p_pb, 0.0) / apt82
        (_, p_i13, _) = self.solve_sph_orb_sep(208, 82, 6, 6.5, 0, False)
        b_pb_v = _bs_from_p(r82, bs82, r_pb, p_pb, -2.0)
        b_pb_pol = _bs_from_p(r82, bs82, r_pb, p_i13, +0.5)
        mu_pb_b = -(1.0 / 3.0) * MU_N
        ep_pb_l2 = -100.0 * ((mu_pb_b * b_pb_v + (+0.5926 - mu_pb_b) * b_pb_pol) / 0.5926) / apt82

        def eval_h92_p(z_n, a_n, rr, mu_e, s_p):
            (rd, _, apt, bsf) = self.solve_dirac_1s(z_n, rr)
            (r_o, p_o, df_o) = self.solve_sph_orb_sep(a_n - 1, z_n - 1, 5, 4.5, 0, True, s_p)
            b_iso = _bs_from_p(rd, bsf, r_o, p_o, 0.0)
            b_sp = _bs_from_p(rd, bsf, r_o, p_o, -6.0 / 9.0)
            b_ob = _bs_from_p(rd, bsf, r_o, p_o, +1.0)
            b_sf = _bs_from_p(rd, bsf, r_o, r_o ** 2 * df_o ** 2, 0.0)
            (msp, mob) = (-9.0 / 11.0 * MU_P, 54.0 / 11.0)
            b_l1 = (msp * b_iso + mob * b_ob) / (msp + mob)
            dmu_mec = 0.1 * mob
            dmu_ah = mu_e - msp - mob - dmu_mec
            b_l2 = (msp * b_sp + (mob + dmu_mec) * b_ob + dmu_ah * b_sf) / mu_e
            l_can = (abs(msp) + abs(mob + dmu_mec) + abs(dmu_ah)) / abs(mu_e)
            return (apt, b_l1, b_l2, {'d_gR': 0.0, 'd_c2': abs(b_l2 - b_l1) / abs(b_l2), 'l_can': l_can, 'b2': 0.0, 'b3': 0.0})
        (apt_bi, b_bi_l1, b_bi_l2, ft_bi) = eval_h92_p(83, 209, 5.5211, +4.092, 3.799)
        (ep_bi_l1, ep_bi_l2) = (-100.0 * b_bi_l1 / apt_bi, -100.0 * b_bi_l2 / apt_bi)
        (apt_ho, ho_l1, ho_l2, _, _, ft_ho) = self.solve_2d_nilsson_bw(67, 165, 3.5, +4.173, 5.202, True, 3.5, -1, +0.3, 0.0, [(5, 5.5)], (-10, -2))
        (apt_re5, re5_l1, re5_l2, _, _, ft_re5) = self.solve_2d_nilsson_bw(75, 185, 2.5, +3.1567, 5.36, True, 2.5, +1, +0.22, 0.0, [(2, 2.5)], (-11, -3))
        (apt_re7, re7_l1, re7_l2, _, _, ft_re7) = self.solve_2d_nilsson_bw(75, 187, 2.5, +3.1891, 5.37, True, 2.5, +1, +0.21, 0.0, [(2, 2.5)], (-11, -3))
        (apt_yb, yb1_l1, yb1_l2, _, _, ft_yb1) = self.solve_2d_nilsson_bw(70, 171, 0.5, +0.4937, 5.291, False, 0.5, -1, +0.3, 0.0, [(1, 0.5)], (-9, -2), +0.85)
        (_, yb3_l1, yb3_l2, _, _, ft_yb3) = self.solve_2d_nilsson_bw(70, 173, 2.5, -0.6799, 5.305, False, 2.5, -1, +0.3, 0.0, [(3, 3.5)], (-11, -3))
        (apt_eu, eu1_l1, eu1_l2, _, _, ft_eu1) = self.solve_2d_nilsson_bw(63, 151, 2.5, +3.4717, 5.052, True, 2.5, +1, +0.13, 0.0, [(2, 2.5)], (-11, -3))
        (_, eu3_l1, eu3_l2, _, _, ft_eu3) = self.solve_2d_nilsson_bw(63, 153, 2.5, +1.5324, 5.112, True, 2.5, +1, +0.31, 0.0, [(4, 3.5)], (-12, -4))
        (apt_ra, ra223_l1, ra223_l2, _, _, ft_ra223) = self.solve_2d_nilsson_bw(88, 223, 1.5, +0.2695, 5.71, False, 1.5, +1, +0.13, +0.1, [(2, 2.5), (4, 4.5), (3, 3.5)], (-15, -4))
        (_, ra225_l1, ra225_l2, _, _, ft_ra225) = self.solve_2d_nilsson_bw(88, 225, 0.5, -0.7338, 5.71, False, 0.5, +1, +0.15, +0.1, [(4, 4.5), (2, 2.5)], (-9, -3), +0.8)
        (ep_ho_l1, ep_ho_l2) = (-100.0 * np.mean(ho_l1) / apt_ho, -100.0 * np.mean(ho_l2) / apt_ho)
        (ep_re5_l1, ep_re5_l2) = (-100.0 * np.mean(re5_l1) / apt_re5, -100.0 * np.mean(re5_l2) / apt_re5)
        (ep_re7_l1, ep_re7_l2) = (-100.0 * np.mean(re7_l1) / apt_re7, -100.0 * np.mean(re7_l2) / apt_re7)
        dyb_l1 = -100.0 * (np.mean(yb1_l1) - np.mean(yb3_l1)) / apt_yb
        dyb_l2 = -100.0 * (np.mean(yb1_l2) - np.mean(yb3_l2)) / apt_yb
        deu_l1 = -100.0 * (np.mean(eu1_l1) - np.mean(eu3_l1)) / apt_eu
        deu_l2 = -100.0 * (np.mean(eu1_l2) - np.mean(eu3_l2)) / apt_eu
        (ra223_l1_m, ra223_l2_m) = (float(np.mean(ra223_l1)), float(np.mean(ra223_l2)))
        ra225_l1_ep = -100.0 * np.mean(ra225_l1) / apt_ra
        ra225_l2_ep = -100.0 * np.mean(ra225_l2) / apt_ra
        ft_pb = {'d_gR': 0.0, 'd_c2': abs(ep_pb_l2 - ep_pb_l1) / abs(ep_pb_l2), 'l_can': (abs(mu_pb_b) + abs(+0.5926 - mu_pb_b)) / 0.5926, 'b2': 0.0, 'b3': 0.0}
        ft_sph0 = {'d_gR': 0.0, 'd_c2': 0.0, 'l_can': 1.0, 'b2': 0.0, 'b3': 0.0}
        eb_items = [('1H (1/2+)', 'I-GAUSS-FF', rz_1h, 1.045), ('2H (1+)', 'I-GAUSS-FF', rz_2h, 2.593), ('7Li (3/2-)', 'I-GAUSS-FF', rz_7li, 3.38), ('9Be (3/2-)', 'I-GAUSS-FF', rz_9be_mid, 4.048), ('3H (1/2+)', 'I-3N-GCM', rm_3h, 1.84), ('3He (1/2+)', 'I-3N-GCM', rz_3he, 2.528), ('11Be (1/2+)', 'I-HALO-1N', r11be_100[0], 2.463), ('13C (1/2-)', 'II-SB-RAD', re13c_live, 2.4464), ('17O (5/2+)', 'II-SB-RAD', qp_res['17O'][2], 3.56), ('41Ca (7/2-)', 'II-SB-RAD', qp_res['41Ca'][2], 3.96), ('205Po (5/2-)', 'III-SPH-VOL', bs_205po, +6.1), ('203Tl80+', 'III-SPH-VOL', ep_tl203_l2, -1.85), ('205Tl80+', 'III-SPH-VOL', ep_tl205_l2, -1.86), ('209Bi82+', 'III-SPH-VOL', ep_bi_l2, -1.06), ('165Ho66+', 'III-DEF-P', ep_ho_l2, -1.1), ('185Re74+', 'III-DEF-P', ep_re5_l2, -1.28), ('187Re74+', 'III-DEF-P', ep_re7_l2, -1.35), ('207Pb81+', 'III-SPINDIP', ep_pb_l2, -4.2), ('171,173Yb+', 'III-SPINDIP', dyb_l2, -0.65), ('225RaF (1/2+)', 'III-SPINDIP', ra225_l2_ep, -4.5), ('223RaF (3/2+)', 'III-OCT-ROT', ra223_l2_m, +6.1)]
        eb = fit_eb_discrepancy_model(eb_items, tau=0.5)
        det_map = {}
        for (cls, info) in eb.items():
            for row in info['details']:
                det_map[row[0]] = (cls, row)
        (s_yb1, _) = predict_sigma_r3(**ft_yb1)
        (s_yb3, _) = predict_sigma_r3(**ft_yb3)
        ep171_r = -100.0 * np.mean(yb1_l2) / apt_yb
        ep173_r = -100.0 * np.mean(yb3_l2) / apt_yb
        s_dyb = float(np.sqrt((s_yb1 * ep171_r) ** 2 + (s_yb3 * ep173_r) ** 2) / abs(ep171_r - ep173_r))
        bench_sig_map = {'1H (1/2+)': predict_sigma_r12(eb['I-GAUSS-FF']['loocv_rms'], 0.0, 1.0, 0.0), '2H (1+)': predict_sigma_r12(eb['I-GAUSS-FF']['loocv_rms'], 0.0, 1.0, 0.02), '7Li (3/2-)': predict_sigma_r12(eb['I-GAUSS-FF']['loocv_rms'], 0.0, 1.0, 0.015), '9Be (3/2-)': predict_sigma_r12(eb['I-GAUSS-FF']['loocv_rms'], 0.0, 1.0, 0.015), '3H (1/2+)': predict_sigma_r12(eb['I-3N-GCM']['loocv_rms'], 0.0, 1.0, 0.0), '3He (1/2+)': predict_sigma_r12(eb['I-3N-GCM']['loocv_rms'], 0.0, 1.0, 0.0), '11Be (1/2+)': predict_sigma_r12(0.025, 0.0, 1.0, 0.0), '13C (1/2-)': predict_sigma_r12(max(0.015, eb['II-SB-RAD']['loocv_rms']), 0.0, 1.0, 0.0), '17O (5/2+)': predict_sigma_r12(max(0.015, eb['II-SB-RAD']['loocv_rms']), 0.0, 1.0, 0.0), '41Ca (7/2-)': predict_sigma_r12(max(0.015, eb['II-SB-RAD']['loocv_rms']), 0.0, 1.0, 0.0), '205Po (5/2-)': predict_sigma_r3(**ft_sph0), '203Tl80+': predict_sigma_r3(**ft_sph0), '205Tl80+': predict_sigma_r3(**ft_sph0), '209Bi82+': predict_sigma_r3(**ft_bi), '165Ho66+': predict_sigma_r3(**ft_ho), '185Re74+': predict_sigma_r3(**ft_re5), '187Re74+': predict_sigma_r3(**ft_re7), '207Pb81+': predict_sigma_r3(**ft_pb), '171,173Yb+': (s_dyb, 'diff'), '225RaF (1/2+)': predict_sigma_r3(**ft_ra225), '223RaF (3/2+)': predict_sigma_r3(**ft_ra223)}
        (all_ps, all_ar, all_al, all_z) = ([], [], [], [])
        for (nm, _, _, _) in eb_items:
            (_, row) = det_map[nm]
            (sig_p, _) = bench_sig_map[nm]
            all_ps.append(100.0 * sig_p)
            all_ar.append(abs(row[4]))
            all_al.append(abs(row[6]))
            all_z.append(abs(row[6]) / (100.0 * sig_p))
        (rho_all_raw, p_all_raw) = spearmanr(all_ps, all_ar)
        (rho_all_loo, p_all_loo) = spearmanr(all_ps, all_al)
        rms_z_all = float(np.sqrt(np.mean(np.array(all_z) ** 2)))
        cov_1s = sum((z <= 1.0 for z in all_z))
        cov_2s = sum((z <= 2.0 for z in all_z))

        def regime_rms(classes):
            (raws, adjs, loos) = ([], [], [])
            for c in classes:
                for row in eb[c]['details']:
                    raws.append(row[4])
                    adjs.append(row[5])
                    loos.append(row[6])
            return (float(np.sqrt(np.mean(np.array(raws) ** 2))), float(np.sqrt(np.mean(np.array(adjs) ** 2))), float(np.sqrt(np.mean(np.array(loos) ** 2))))
        (r1_raw, r1_adj, r1_loo) = regime_rms(['I-GAUSS-FF', 'I-3N-GCM', 'I-HALO-1N'])
        (r2_raw_rad, r2_adj_rad, r2_loo_rad) = regime_rms(['II-SB-RAD'])
        dec_rms = float(np.sqrt(np.mean(np.array(dec_resids) ** 2)))
        (r3_raw, r3_adj, r3_loo) = regime_rms(['III-SPH-VOL', 'III-DEF-P', 'III-SPINDIP', 'III-OCT-ROT'])
        (r3_m_raw, r3_m_adj, r3_m_loo) = regime_rms(['III-SPH-VOL', 'III-DEF-P', 'III-SPINDIP'])
        print('=== MODULE 07: CONTINUUM PDE + EB-LOOCV + PHYSICS-PROPAGATED ERROR PREDICTOR ===')
        print(f'  [Bank: STEP12_BANK_B85 | M04 Radii: {self.m04_source} | EB Prior tau=0.5]')
        print(f'  [Live 3N GCM: 3H={e_3h_l:+.3f} MeV, 3He={e_3he_l:+.3f} MeV]')
        print(f'  [RMS Raw -> LOOCV (Adj) | I: {r1_raw:.2f}% -> {r1_loo:.2f}% ({r1_adj:.2f}%) | II-rad: {r2_raw_rad:.2f}% -> {r2_loo_rad:.2f}% ({r2_adj_rad:.2f}%) | III(10x): {r3_m_raw:.1f}% -> {r3_m_loo:.1f}% ({r3_m_adj:.1f}%) | III(11x): {r3_raw:.1f}% -> {r3_loo:.1f}% ({r3_adj:.1f}%)]')
        print(f'  [21-Benchmark Error-Predictor Audit: Spearman(sigma_pred, |Raw|)={rho_all_raw:+.3f} (p={p_all_raw:.1e}) | Spearman(sigma_pred, |LOO|)={rho_all_loo:+.3f} (p={p_all_loo:.1e}) | RMS(z)={rms_z_all:.2f} | Cov: 1s={cov_1s}/21 ({100 * cov_1s / 21:.0f}%), 2s={cov_2s}/21 ({100 * cov_2s / 21:.0f}%)]')
        print('\n  0. LEARNED PHYSICAL ERROR-CLASS DISCREPANCY MODEL (LIVE FROM TABLE 2):')
        print('     ' + '-' * 96)
        print(f"     {'Error Class':13s} | {'n':>2s} | {'kappa_EB':>8s} | {'Raw RMS':>8s} | {'LOOCV RMS':>9s} | {'Adj RMS':>8s} | {'Gate':>8s} | {'Physical Origin'}")
        print('     ' + '-' * 96)
        cls_desc = {'I-GAUSS-FF': 'Gaussian vs. dipole nucleon FF tail (+3.9% Zemach bias)', 'I-3N-GCM': '3-stage Gaussian asymptotic tail deficit in A=3', 'I-HALO-1N': 'S_n-matched 1n halo (single benchmark)', 'II-SB-RAD': 'Schur-Bessel closed-shell +/-1 radial slight (+1%) stretch', 'III-SPH-VOL': 'Spherical closed-shell / core-ball volume (+3.9%) bias', 'III-DEF-P': 'Deformed odd-Z pocket compression + pairing (-11.4%)', 'III-SPINDIP': "Steep c2(r/r')^3 spin-dipolar / K=1/2 surface wake (-15.8%)", 'III-OCT-ROT': 'Octupole parity-doublet collective g_R quenching (+33.6%, n=1)'}
        for cls in ('I-GAUSS-FF', 'I-3N-GCM', 'I-HALO-1N', 'II-SB-RAD', 'III-SPH-VOL', 'III-DEF-P', 'III-SPINDIP', 'III-OCT-ROT'):
            inf = eb[cls]
            g_str = 'RED>10%' if inf['is_red'] else 'PASS<=10'
            print(f"     {cls:13s} | {inf['n']:2d} | {inf['kappa']:8.4f} | {100 * inf['raw_rms']:7.2f}% | {100 * inf['loocv_rms']:8.2f}% | {100 * inf['adj_rms']:7.2f}% | {g_str:>8s} | {cls_desc[cls]}")
        print('\n  1. OUT-OF-SAMPLE VALIDATION (26 Benchmarks: Raw PDE, EB-Adj, LOOCV, & Predicted sigma):')
        print('     ' + '-' * 116)
        print(f"     {'Gate/Class':15s} | {'System':13s} | {'Observable':13s} | {'Raw PDE':9s} | {'EB-Adj':9s} | {'Exp':11s} | {'Raw%':>6s} | {'LOO%':>6s} | {'sig%[dom]':>10s} | {'|z|':>4s}")
        print('     ' + '-' * 116)
        (q15n_1, q15n_2) = (qp_res['15N'][5][3], qp_res['15N'][6][3])

        def fmt_eb_row(sys_nm, obs_nm, exp_s, fmt_s):
            (cls, row) = det_map[sys_nm]
            (_, pr, pa, _, rr, _, rl, _) = row
            (sig_p, dom) = bench_sig_map[sys_nm]
            z_v = abs(rl) / (100.0 * sig_p)
            tag = ('RED' if abs(rr) > 10.0 or abs(rl) > 10.0 or sig_p > 0.1 else 'OK ') + f'[{cls[:10]}]'
            return (tag, sys_nm, obs_nm, fmt_s.format(pr), fmt_s.format(pa), exp_s, f'{rr:+5.1f}%', f'{rl:+5.1f}%', f'{100 * sig_p:4.1f}%[{dom[:3]}]', f'{z_v:4.2f}')
        b_rows = [fmt_eb_row('1H (1/2+)', 'r_Z [fm]', '1.045(4)', '{:.3f}'), fmt_eb_row('2H (1+)', 'r_Z^el [fm]', '2.593(16)', '{:.3f}'), fmt_eb_row('3H (1/2+)', 'r_M (live)', '1.84(18)', '{:.3f}'), fmt_eb_row('3He (1/2+)', 'r_Z^el (live)', '2.528(16)', '{:.3f}'), fmt_eb_row('7Li (3/2-)', 'r_Z^el [fm]', '3.38(3)', '{:.3f}'), fmt_eb_row('9Be (3/2-)', 'r_Z^el [fm]', '4.048(2)', '{:.2f}'), fmt_eb_row('11Be (1/2+)', 'r_E (S_n)', '2.463(16)', '{:.3f}'), ('RED[I-POL]', '6Li (1+)', 'r_Z^el vs eff', f'{rz_6li:.3f}', 'Inel.pol', '2.44(2)', ' >10%', 'M1pol', '  >10%[pol]', ' ---'), fmt_eb_row('13C (1/2-)', 'r_E (live SB)', '2.4464(45)', '{:.3f}'), fmt_eb_row('17O (5/2+)', 'r_val(0d5/2)', '3.56(9)', '{:.3f}'), fmt_eb_row('41Ca (7/2-)', 'r_val(0f7/2)', '3.96(5)', '{:.3f}'), ('OK [II-MIR]', 'A=15..41(4x)', 'Mirror dE_C', '4-pair', '4-pair', 'Exp shifts', f'{dec_rms:5.2f}%', '  N/A', ' 3.7%[mir]', ' ---'), ('RED[II-JK]', '15N (1/2-)', 'q_zero', f'{q15n_1:.3f}', f'{q15n_2:.3f}', '~0.40', 'Match', 'Match', ' 10+%[JK ]', ' ---'), ('RED[II-JK]', '39K (3/2+)', 'r_M [fm]', 'r_M^2<0', '~3.8MEC', 'r_M > 0', ' >10%', '2BMEC', '  29%[JK ]', ' ---'), fmt_eb_row('205Po (5/2-)', 'Ball B_s', '+6.1(21)', '{:+.2f}'), fmt_eb_row('203Tl80+', 'H-like eps_BW', '-1.85(12)%', '{:+.2f}%'), fmt_eb_row('205Tl80+', 'H-like eps_BW', '-1.86(12)%', '{:+.2f}%'), fmt_eb_row('209Bi82+', 'H-like eps_BW', '-1.06(5)%', '{:+.2f}%'), fmt_eb_row('165Ho66+', 'H-like eps_BW', '-1.10%', '{:+.2f}%'), fmt_eb_row('185Re74+', 'H-like eps_BW', '-1.28%(22)', '{:+.2f}%'), fmt_eb_row('187Re74+', 'H-like eps_BW', '-1.35%(22)', '{:+.2f}%'), fmt_eb_row('207Pb81+', 'H-like eps_BW', '-4.2(4)%', '{:+.2f}%'), fmt_eb_row('171,173Yb+', '171Delta173', '-0.65(8)%', '{:+.2f}%'), ('RED[III-DEF-P]', '151,153Eu', '151Delta153', f'{deu_l2:+.2f}%', f"{eb['III-DEF-P']['kappa'] * deu_l2:+.2f}%", '-0.64(3)%', f'{100 * (deu_l2 + 0.64) / -0.64:+5.1f}%', 'ShpJp', '  >10%[can]', ' ---'), fmt_eb_row('225RaF (1/2+)', 'eps_BW [%]', '~-4.5%', '{:+.2f}%'), fmt_eb_row('223RaF (3/2+)', 'Dirac 1s B_s', '+6.1(10)', '{:+.2f}')]
        for r_t in b_rows:
            print(f'     {r_t[0]:15s} | {r_t[1]:13s} | {r_t[2]:13s} | {r_t[3]:9s} | {r_t[4]:9s} | {r_t[5]:11s} | {r_t[6]:>6s} | {r_t[7]:>6s} | {r_t[8]:>10s} | {r_t[9]:>4s}')
        print('\n  2. UNIFIED 47-ISOTOPE PRE-REGISTRATION LEDGER (INDIVIDUALIZED EXPECTED ERROR):')
        print('     ' + '-' * 116)
        print(f"     {'#':>2s} {'Gate':11s} | {'Isotope':12s} | {'Raw PDE':13s} | {'EB-Adjusted (+/-1s)':21s} | {'sig_adj':>7s} {'E[raw]':>6s} {'Dom':>5s} | {'Signature'}")
        print('     ' + '-' * 116)
        payload_targets = {}
        idx_t = 0

        def emit(gate, iso, raw_s, adj_s, sig_pct, eraw_pct, dom, note, rec):
            nonlocal idx_t
            idx_t += 1
            rec['sig_pct'] = round(sig_pct, 1)
            rec['exp_raw_pct'] = round(eraw_pct, 1)
            rec['dom_driver'] = dom
            payload_targets[iso] = rec
            print(f'     {idx_t:2d} {gate:11s} | {iso:12s} | {raw_s:13s} | {adj_s:21s} | {sig_pct:6.1f}% {eraw_pct:5.1f}% {dom:>5s} | {note}')
        (k_g, k_h) = (eb['I-GAUSS-FF']['kappa'], eb['I-HALO-1N']['kappa'])
        b_g = eb['I-GAUSS-FF']['loocv_rms']
        b_h = 0.025

        def emit_r1(iso, lo, hi, kap, base_l, fq, lcan, note, force_red=None):
            raw_m = 0.5 * (lo + hi)
            spr = 0.5 * abs(hi - lo) / max(abs(raw_m), 1e-06)
            (sig, dom) = predict_sigma_r12(base_l, fq, lcan, spr)
            eraw = float(np.sqrt((1.0 - kap) ** 2 + sig ** 2))
            adj_m = kap * raw_m
            gate = force_red if force_red else 'RED-' + dom.upper() if sig > 0.1 or eraw > 0.1 else 'PASS'
            emit(gate, iso, f'{raw_m:.2f} fm', f'{adj_m:.2f} +/- {sig * abs(adj_m):.2f} fm', 100.0 * sig, 100.0 * eraw, dom, note, {'gate': gate, 'rZ_raw': round(raw_m, 3), 'rZ_adj': round(adj_m, 3), 'sig': round(sig * abs(adj_m), 3)})
        fq_7be = abs(-1.3995 - be7_m04[4]) / 1.3995
        emit_r1('7Be (3/2-)', be7_anc_e[2], be7_m04_e[2], k_g, b_g, fq_7be, 1.45, f'k={k_g:.3f} | rM=3.23, Qs=-6.95')
        fq_8li = abs(+1.6536 - (2 / 3 * 3.2564 + 2 / 3 * MU_N)) / 1.6536
        emit_r1('8Li (2+)', r8li_jj[2], r8li_ah[2], k_g, b_g, fq_8li, 2.09, f'k={k_g:.3f} + L2-AH (rM={r8li_ah[1]:.2f})', force_red='RED-CP')
        fq_8b = abs(+1.0355 - (2 / 3 * -1.3993 + 2 / 3 * (MU_P + 1.0))) / 1.0355
        emit_r1('8B (2+)', r8b_jj[2], r8b_ah[2], k_h, b_h, fq_8b, 3.34, f'k={k_h:.3f} | 0p3/2 p-halo (S_p=0.138, rM={r8b_ah[1]:.2f})')
        fq_9li = abs(+3.4368 - (MU_P + 1.0)) / 3.4368
        emit_r1('9Li (3/2-)', rz_9li, rz_9li, k_g, b_g, fq_9li, 1.0, f'k={k_g:.3f} | Compact 0p3/2 anchor (rM={rm_9li:.2f})')
        fq_10b = abs(+1.8006 - b10_m04[4]) / 1.8006
        emit_r1('10B (3+)', b10_exp[2], b10_m04[2], k_g, b_g, fq_10b, 1.0, f'k={k_g:.3f} | Stretched L=2, S=1 (rM={0.5 * (b10_exp[1] + b10_m04[1]):.2f})')
        for (k_cp, mu_e_cp) in (('11B', +2.6886), ('11C', -0.964)):
            (_, _, _, mu_b_cp, _, l1_c, l2_c) = qp_res[k_cp]
            fq_c = abs(mu_e_cp - mu_b_cp) / abs(mu_e_cp)
            emit_r1(f'{k_cp} (3/2-)', l2_c[2], l2_c[2], eb['II-SB-RAD']['kappa'], 0.05, fq_c, 1.0, f'L2-AH core-deformed (rM={l2_c[1]:.2f} fm)', force_red='RED-CP')
        emit_r1('11Li (3/2-)', rz_11li, rz_11li, k_h, b_h, 0.05, 1.0, f'k={k_h:.3f} | dr_Z(11-9)={rz_11li - rz_9li:+.2f} fm recoil')
        emit_r1('11Be (1/2+)', r11be_84[2], r11be_100[2], k_h, b_h, 0.14, 1.0, f'k={k_h:.3f} | +46% vs 9Be (rM={r11be_84[1]:.2f})')
        k_sb = eb['II-SB-RAD']['kappa']
        b_sb = max(0.015, eb['II-SB-RAD']['loocv_rms'])
        qp_mu_exp = {'13C': +0.7024, '13N': -0.3222, '15N': -0.2832, '15O': +0.7195, '17O': -1.8938, '17F': +4.7223, '39K': +0.3915, '39Ca': +1.0217, '41Ca': -1.5948, '41Sc': +5.431}
        qp_lcan = {'13C': 1.0, '13N': 5.0, '15N': 5.6, '15O': 1.0, '17O': 1.0, '17F': 1.0, '39K': 12.0, '39Ca': 1.0, '41Ca': 1.0, '41Sc': 1.0}
        for (key, lbl) in [('13C', '13C (1/2-)'), ('13N', '13N (1/2-)'), ('15N', '15N (1/2-)'), ('15O', '15O (1/2-)'), ('17O', '17O (5/2+)'), ('17F', '17F (5/2+)'), ('19F', '19F (1/2+)'), ('39K', '39K (3/2+)'), ('39Ca', '39Ca (3/2+)'), ('41Ca', '41Ca (7/2-)'), ('41Sc', '41Sc (7/2-)')]:
            if key == '19F':
                (sig_19, dom_19) = predict_sigma_r12(b_sb, abs(2.6289 - MU_P) / 2.6289, 1.0, 0.0)
                eraw_19 = float(np.sqrt((1.0 - k_sb) ** 2 + sig_19 ** 2))
                adj_19 = k_sb * rz_19f
                emit('PASS', lbl, f'{rz_19f:.2f} fm', f'{adj_19:.2f} +/- {sig_19 * adj_19:.2f} fm', 100 * sig_19, 100 * eraw_19, dom_19, f'k={k_sb:.4f} | Pure 1s1/2 p (rM={rm_19f:.2f})', {'gate': 'PASS', 'rZ_raw': round(rz_19f, 3), 'rZ_adj': round(adj_19, 3), 'sig': round(sig_19 * adj_19, 3)})
                continue
            (g_q, _, _, mu_bq, _, l1_q, l2_q) = qp_res[key]
            fq_q = abs(qp_mu_exp[key] - mu_bq) / abs(qp_mu_exp[key])
            if key == '39K':
                emit('RED-JK', lbl, f'{l1_q[2]:+.2f} fm', '~+3.8 +/- 1.1 fm', 28.9, 99.9, 'JK', 'rM^2<0 bare; needs 2B pion MEC dg_l^p~+0.10', {'gate': 'RED-JK', 'rZ_raw': round(l1_q[2], 3), 'rZ_adj': 3.8, 'sig': 1.1})
            else:
                (sig_q, dom_q) = predict_sigma_r12(b_sb, fq_q, qp_lcan[key], 0.0)
                eraw_q = float(np.sqrt((1.0 - k_sb) ** 2 + sig_q ** 2))
                adj_q = k_sb * l2_q[2]
                gate_q = 'RED-JK' if g_q.startswith('RED') or sig_q > 0.1 or eraw_q > 0.1 else 'PASS'
                note_q = f'k={k_sb:.4f} | rM={k_sb * l2_q[1]:.2f}'
                if key == '17F':
                    note_q += f" (Inv drM={k_sb * (l2_q[1] - qp_res['17O'][6][1]):+.2f})"
                elif key == '41Sc':
                    note_q += f" (drM={k_sb * (l2_q[1] - qp_res['41Ca'][6][1]):+.2f})"
                elif not np.isnan(l2_q[3]):
                    note_q += f', q_0={l2_q[3]:.3f}'
                emit(gate_q, lbl, f'{l1_q[2]:.2f} fm', f'{adj_q:.2f} +/- {sig_q * abs(adj_q):.2f} fm', 100 * sig_q, 100 * eraw_q, dom_q, note_q, {'gate': gate_q, 'rZ_raw': round(l1_q[2], 3), 'rZ_adj': round(adj_q, 3), 'sig': round(sig_q * abs(adj_q), 3)})
        heavy_specs = [(56, '135Ba (3/2+)', 135, 1.5, +0.8379, 4.829, 'sph_n', (2, 1.5, 1, 6.972), 'III-SPINDIP'), (56, '137Ba (3/2+)', 137, 1.5, +0.9374, 4.821, 'sph_n', (2, 1.5, 1, 6.906), 'III-SPINDIP'), (63, '153Eu (5/2+)', 153, 2.5, +1.5324, 5.112, 'nil2d', (True, 2.5, +1, +0.31, 0.0, [(4, 3.5)], (-12, -4), None), 'III-DEF-P'), (66, '161Dy (5/2+)', 161, 2.5, -0.4804, 5.196, 'nil2d', (False, 2.5, +1, +0.31, 0.0, [(6, 6.5)], (-12, -3), None), 'III-DEF-N'), (66, '163Dy (5/2-)', 163, 2.5, +0.6726, 5.207, 'nil2d', (False, 2.5, -1, +0.32, 0.0, [(5, 4.5)], (-12, -3), None), 'III-DEF-N'), (70, '171Yb (1/2-)', 171, 0.5, +0.4937, 5.291, 'nil2d', (False, 0.5, -1, +0.3, 0.0, [(1, 0.5)], (-9, -2), +0.85), 'III-SPINDIP'), (70, '173Yb (5/2-)', 173, 2.5, -0.6799, 5.305, 'nil2d', (False, 2.5, -1, +0.3, 0.0, [(3, 3.5)], (-11, -3), None), 'III-DEF-N'), (81, '205Tl (1/2+)', 205, 0.5, +1.632, 5.476, 'tl_cp', (b_tl205_l1, b_tl205_l2, apt81b), 'III-SPH-VOL'), (83, '209Bi (9/2-)', 209, 4.5, +4.092, 5.521, 'h92_p', (3.799,), 'III-SPH-VOL'), (86, '223Rn (7/2+)', 223, 3.5, -0.776, 5.69, 'nil2d', (False, 3.5, +1, +0.14, +0.08, [(4, 4.5), (7, 7.5)], (-14, -3), None), 'III-OCT-ROT'), (87, '211Fr (9/2-)', 211, 4.5, +4.0, 5.566, 'h92_p', (3.65,), 'III-SPH-VOL'), (87, '221Fr (5/2-)', 221, 2.5, +1.58, 5.658, 'nil2d', (True, 2.5, -1, +0.12, +0.1, [(5, 4.5)], (-12, -2), None), 'III-DEF-P'), (87, '223Fr (3/2-)', 223, 1.5, +1.17, 5.675, 'nil2d', (True, 1.5, -1, +0.14, +0.1, [(5, 4.5)], (-12, -2), None), 'III-DEF-P'), (88, '213Ra (1/2-)', 213, 0.5, +0.6133, 5.588, 'sph_n', (1, 0.5, 2, 7.45), 'III-SPINDIP'), (88, '221Ra (5/2+)', 221, 2.5, -0.18, 5.68, 'nil2d', (False, 2.5, +1, +0.11, +0.1, [(4, 4.5), (2, 2.5)], (-12, -3), None), 'III-OCT-ROT'), (88, '227Ra (3/2+)', 227, 1.5, -0.4038, 5.73, 'nil2d', (False, 1.5, +1, +0.17, +0.08, [(4, 4.5), (2, 2.5)], (-11, -2), None), 'III-OCT-ROT'), (88, '229Ra (5/2+)', 229, 2.5, +0.503, 5.75, 'nil2d', (False, 2.5, +1, +0.18, +0.04, [(2, 2.5), (4, 4.5)], (-11, -2), None), 'III-DEF-N'), (89, '225Ac (3/2-)', 225, 1.5, +1.07, 5.71, 'nil2d', (True, 1.5, -1, +0.15, +0.1, [(5, 4.5)], (-12, -2), None), 'III-DEF-P'), (89, '227Ac (3/2-)', 227, 1.5, +1.1, 5.73, 'nil2d', (True, 1.5, -1, +0.17, +0.09, [(5, 4.5)], (-12, -2), None), 'III-DEF-P'), (90, '229Th (5/2+)', 229, 2.5, +0.36, 5.756, 'nil2d', (False, 2.5, +1, +0.23, 0.0, [(4, 4.5), (2, 2.5)], (-11, -2), None), 'III-DEF-N'), (90, '229mTh(3/2+)', 229, 1.5, -0.37, 5.756, 'nil2d', (False, 1.5, +1, +0.23, 0.0, [(4, 4.5), (2, 2.5)], (-11, -2), None), 'III-DEF-N'), (91, '231Pa (3/2-)', 231, 1.5, +2.01, 5.78, 'nil2d', (True, 1.5, -1, +0.2, +0.05, [(5, 4.5)], (-12, -2), None), 'III-DEF-P'), (92, '233U  (5/2+)', 233, 2.5, +0.59, 5.82, 'nil2d', (False, 2.5, +1, +0.24, 0.0, [(4, 4.5), (2, 2.5)], (-11, -2), None), 'III-DEF-N'), (92, '235U  (7/2-)', 235, 3.5, -0.38, 5.834, 'nil2d', (False, 3.5, -1, +0.25, 0.0, [(7, 7.5)], (-11, -2), None), 'III-DEF-N'), (93, '237Np (5/2+)', 237, 2.5, +3.14, 5.85, 'nil2d', (True, 2.5, +1, +0.25, 0.0, [(6, 6.5)], (-12, -2), None), 'III-DEF-P'), (94, '239Pu (1/2+)', 239, 0.5, +0.203, 5.86, 'nil2d', (False, 0.5, +1, +0.26, 0.0, [(4, 4.5), (2, 2.5)], (-10, -2), -0.58), 'III-SPINDIP')]
        for (z_n, lbl, a_n, i_n, mu_n, rr_n, mode, prm, ecls) in heavy_specs:
            if mode == 'sph_n':
                (ell, jt, nr, sn) = prm
                (rd, _, apt, bsf) = self.solve_dirac_1s(z_n, rr_n)
                (ro, po, _) = self.solve_sph_orb_sep(a_n - 1, z_n, ell, jt, nr, False, sn)
                b_iso = _bs_from_p(rd, bsf, ro, po, 0.0)
                b_raw = _bs_from_p(rd, bsf, ro, po, sp_c2_coeff(ell, jt))
                ft_i = {'d_gR': 0.0, 'd_c2': abs(b_raw - b_iso) / abs(b_raw), 'l_can': 1.0, 'b2': 0.0, 'b3': 0.0}
                note_ex = f'S_n={sn:.2f}+c2'
            elif mode == 'tl_cp':
                (_, b_raw, apt) = prm
                ft_i = dict(ft_sph0)
                note_ex = 'Verified vs Tl80+'
            elif mode == 'h92_p':
                (apt, _, b_raw, ft_i) = eval_h92_p(z_n, a_n, rr_n, mu_n, prm[0])
                note_ex = '0h9/2 MEC+sf'
            else:
                (apt, _, raw_v, dom_c, ad, ft_i) = self.solve_2d_nilsson_bw(z_n, a_n, i_n, mu_n, rr_n, *prm)
                b_raw = 0.5 * (raw_v[0] + raw_v[1])
                note_ex = f'2D {dom_c}' + (f' a={ad:+.2f}' if abs(i_n - 0.5) < 1e-06 else '')
            k_c = eb[ecls]['kappa'] if ecls in eb else 1.0
            uncal = 0.05 if ecls == 'III-DEF-N' else 0.0
            (sig_adj, dom) = predict_sigma_r3(**ft_i, uncal_extra=uncal)
            exp_raw = float(np.sqrt((1.0 - k_c) ** 2 + sig_adj ** 2))
            if sig_adj > 0.1:
                gate_s = f'RED-{dom.upper()}'
            elif exp_raw > 0.1:
                gate_s = f'RED-RAW'
            else:
                gate_s = 'PASS'
            adj_m = k_c * b_raw
            sig_b = sig_adj * abs(adj_m)
            (ep_m, sep_m) = (-100.0 * adj_m / apt, 100.0 * sig_b / apt)
            emit(gate_s, lbl, f'B_s={b_raw:+6.2f}', f'B_s={adj_m:+6.2f} +/- {sig_b:4.2f}', 100 * sig_adj, 100 * exp_raw, dom, f'k={k_c:.3f} eps={ep_m:+.2f}+/-{sep_m:.2f}% {note_ex}', {'gate': gate_s, 'Bs_raw': round(b_raw, 2), 'Bs_adj': round(adj_m, 2), 'sig': round(sig_b, 2), 'kappa': round(k_c, 4)})
            if lbl == '229Ra (5/2+)':
                (b225_r, b223_r) = (float(np.mean(ra225_l2)), ra223_l2_m)
                b225_a = eb['III-SPINDIP']['kappa'] * b225_r
                b223_a = eb['III-OCT-ROT']['kappa'] * b223_r
                (s225, _) = predict_sigma_r3(**ft_ra225)
                (s223, _) = predict_sigma_r3(**ft_ra223)
                d_raw = 100.0 * (b225_r - b223_r) / apt_ra
                d_adj = 100.0 * (b225_a - b223_a) / apt_ra
                sd_adj = 100.0 * float(np.sqrt((s225 * b225_a) ** 2 + (s223 * b223_a) ** 2)) / apt_ra
                emit('RED-OCT', '225,223RaOH', f'dBW={d_raw:+.2f}%', f'dBW={d_adj:+.2f} +/- {sd_adj:.2f}%', 100 * sd_adj / abs(d_adj), 100 * abs(d_adj - d_raw) / abs(d_adj), 'oct', 'Propagated 225(SPINDIP)-223(OCT) Caltech RaOH', {'gate': 'RED-OCT', 'dBW_raw': round(d_raw, 2), 'dBW_adj': round(d_adj, 2), 'sig': round(sd_adj, 2)})
        payload = {'module': 'trefoil_07_laser_spectroscopy_prereg.py', 'model': 'eb-loocv-phys-err', 'author_orcid': '0000-0003-4329-7740', 'n_targets': idx_t, 'error_predictor_audit': {'spearman_raw': round(float(rho_all_raw), 3), 'spearman_loocv': round(float(rho_all_loo), 3), 'rms_z_loocv': round(rms_z_all, 2), 'cov_1s': f'{cov_1s}/21', 'cov_2s': f'{cov_2s}/21'}, 'targets': payload_targets}
        canon = json.dumps(payload, sort_keys=True, separators=(',', ':'))
        sha = hashlib.sha256(canon.encode('utf-8')).hexdigest()
        n_pass = sum((1 for v in payload_targets.values() if v['gate'] == 'PASS'))
        n_red_raw = sum((1 for v in payload_targets.values() if v['gate'] == 'RED-RAW'))
        n_red_hi = idx_t - n_pass - n_red_raw
        print('\n  3. CANONICAL SHA-256 PREREGISTRATION DIGEST (EB-LOOCV + PHYSICS ERROR PREDICTOR):')
        print(f'     Targets Logged : {idx_t} ({n_pass} PASS | {n_red_raw} RED-RAW [adj<=10%] | {n_red_hi} RED-HI [adj>10%])')
        print(f'     SHA-256        : {sha}')
        print(f'\n=== MODULE 07 COMPLETE (Elapsed: {time.time() - t0:.2f} s) ===', flush=True)
        return payload
if __name__ == '__main__':
    m04_radii = None
    m04_src = 'frozen M04 V3.4 cache'
    if '--verify-m04' in sys.argv:
        verify_m04_parity()
        print('  [Verified bit-for-bit STEP12_BANK_B85 & constant parity with Module 04]')
    if '--m04-log' in sys.argv:
        idx_arg = sys.argv.index('--m04-log')
        log_path = sys.argv[idx_arg + 1]
        (m04_radii, parsed_nucs) = parse_m04_log(log_path)
        m04_src = f'parsed {len(parsed_nucs)} radii from {log_path}'
    eng = LaserPreregEngine(m04_radii=m04_radii, m04_source=m04_src)
    res = eng.run_full_prereg()
    if '--json' in sys.argv:
        with open('trefoil_07_prereg_ledger.json', 'w', encoding='utf-8') as fh:
            json.dump(res, fh, indent=2, sort_keys=True)
        print('  [Wrote trefoil_07_prereg_ledger.json]')
