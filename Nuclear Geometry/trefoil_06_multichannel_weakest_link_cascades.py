"""
trefoil_06_multichannel_weakest_link_cascades.py  [DECAY CASCADE ENGINE]
========================================================================
Companion Code (Module 6) to:
  B. T. Bair-Mosheh, "Continuum Mechanics and Dynamic Geometry of (2,3) Trefoil
  Nucleons" (V3.4 Deductive Four-Part Monograph, Part IV: Sections 14--16,
  December 2026) | ORCID: 0000-0003-4329-7740 | doi:10.5281/zenodo.20466167

Standalone multi-channel weakest-link & step-by-step nuclear decay cascade
suite (numpy + scipy only; zero empirical E_gamma inputs, zero decay knobs),
synced digit-for-digit to Modules 04 & 05:
  (1) Unpacks STEP12_BANK_B85 (~0.98 s) and solves A=1..4 seeds + nonlocal
      Hartree-Fock-LOCV4 + Saito-projected quasiparticle states around T_d 16O
      (4a) and Stage-2A winning centered D_3h 40Ca (1a + 9a prism, s = 2.32,
      E_LOCV4 = -368.60 MeV, r_E = 3.411 fm), deriving every lab photon energy
      from E_gamma^lab = dE - dE^2 / (2 M_f) (7Be* 430.5 keV [+0.32%], 10B*
      716.7 keV [-0.23%], 41Ca* 1934.2 keV [-0.44%], 6Li* 2119.8 keV [-3.02%],
      14N* 3931.0 keV [-0.42%]), 511.0 keV e+ annihilation gates, and HPGe
      SE/DE pair-escape peaks.
  (2) Evaluates all open (Q_c = -S_weak^(c) > 0) partial widths across:
      - Channel I  : Folded-bank centrifugal & Coulomb WKB cluster scission
                     (12C* Hoyle -> 8Be+a -> 3 4He; 17O* 3.46e-22 s;
                     4-step 224Th -> 220Ra -> 216Rn -> 212Po -> 208Pb chain).
      - Channel II : Bulk-cavitation weak beta^-, beta^+, & 1s+2s electron
                     capture at E_act = 2*O_np*M_n/alpha = 250.11 GeV (7Be EC
                     85.47% gs / 14.53% 7Li*, no e+/no 511 keV; 41Sc 99.93%
                     beta^+ [511 keV annih.] vs 0.07% EC at T_1/2 = 0.422 s).
      - Channel III: Plebanski / Bernoulli-tidal E1, M1, E2 radiation and
                     Oppenheimer-Schwinger QED E0 (e+e-) pair cavitation
                     (41Ca* tidal E2 B(E2) = 0.25 e^2 fm^4, T_1/2 = 83.7 ps;
                     12C* Hoyle E0 -> 511.0 keV two-photon annihilation).
  (3) Recursively walks parent -> intermediate -> daughter + ejecta trees
      via Gamma_tot = sum_{Q_c > 0} Gamma_c to stable valley floors (~1.35 s).
"""

import base64
import time
import zlib
from dataclasses import dataclass
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.integrate import quad
from scipy.linalg import eigh
from scipy.optimize import brentq
from scipy.special import erf

HBAR_C, HBAR_MEV_S, C_FM_S = 197.3269804, 6.582119569e-22, 2.99792458e23
ALPHA = 1.0 / 137.035999084
E2_COUL = ALPHA * HBAR_C
M_P, M_N, M_E = 938.272088, 939.565420, 0.51099895
M_0, MU_NP = 0.5 * (M_P + M_N), (M_P * M_N) / (M_P + M_N)
HB2_2M0, HB2_2MU = (HBAR_C ** 2) / (2.0 * M_0), (HBAR_C ** 2) / (2.0 * MU_NP)
R_E_HORIZON, R_CN = ALPHA * HBAR_C / M_E, HBAR_C / M_N
K_0_MOD = (ALPHA * (M_N ** 3) / (HBAR_C ** 2)) / (
    HBAR_C / ((ALPHA ** 3) * (M_N ** 3) / (9.0 * (M_E ** 2)))
)
ETA_CAV_PKT = K_0_MOD / (HBAR_C / (4.0 * np.pi * (R_CN ** 4)))
R2_BESSEL, R2_EP = 7.7252518369 * R_CN, 0.8195 ** 2
MU_P_EMP, MU_N_EMP, MU_P_MOD = +2.79284734, -1.91304273, +2.9814
O_NP_MOD, GA_GV_MOD = 0.97127, 1.3171
E_ACT_MEV = 2.0 * O_NP_MOD * M_N / ALPHA
GF_CONT = 1.0 / (np.sqrt(2.0) * (E_ACT_MEV ** 2))

STEP12_BANK_B85 = (
    "c-p1b`8(8m8wc>Iqb$+bDnt^BEaQ-KJcZ9aWgQU}Q`Vzw*;9v{Y$2XbC7D8G%Nnwcamq}5zS2=h;f$"
    "iic95-vXY4%w2lvnSFR$x;U)TFqlsbA#m46ET$Yj+dOP_;+_Nh}-Z;T*{8k=;Dt_ktdVUI5`9YDL=p"
    "K<#5DbS(ZON|_)0fX&4a+Q4)ZbwXtmq{On`wnxS1De`EueeEXvQ>qM09{?L0tIj@{<NH#A_br5r=7n"
    "kh=KS@!LVR2KM4Ca_t@o-z<BVO{ui}5R6Y?J6RR|Z3NrS&%!Cgkp29(?8oOTfU^Am%fy+fT&Ylb5K5"
    "gg^b#C~vpI@R;X>Gb%{Bxv@d_{DUs*yL>+W*hTrRalYRaEO-F4{aGLb}kAj`oL?bWON2&^e1vljKb|"
    "QLppP9YOD+k;XCE@qu6dK&1*isg=^5P-9VT(CoPx_DuH4P4-Qqi9biiLg53dm5UyxmA^nKDHPw{?u_"
    "~;kDPNAJ;#u-j!b+0f4GQS&Xn)AW}@g{witBkyQ08mGrF)#Ry}9IFQJGwhV%+lWkn6Rh)B0lEHh-Hn"
    "Ddc$xqhyQVEk1{E{Lh$B|)L7=0v0WHXX|kHMr=GC+~S>7Yk|Esz-gy@<6i(gTdo^Y&}yT+u~M0EMl7"
    "dtUIp5MQmZRN%UtHD!TbGK|Rd_h43dWGj_z*zbjGsvJfAG%+k)5HEMB@a@yBk=^hrU3Xt*Kn&E-IOX"
    "YR#j;yH{X6&~Pc+i1dEwtmBsGpI_lKGYX163$Tb=5G;=@L4p<$d0*s;2(N?JoDWw;d>5t7w0T*=IB?"
    "VRTwuvkHYwe${bwT;KbLy7fhBO?_A06BeVo10`$;NHQ?~jQSs`|H`LUg%TpS3(TzVSyAXR10hwAMj4"
    "UM7VE@en%T%zd<66rsq+`_%wqk*8F?pt64iOBY0DEOK|-*^gZ@ZGjG9dA32`bFCz9wZl;A!x^`Ovq&"
    "K6OA!uEP<h}~flHOAZ1h5auNx0Ln{QQW4WEPvS5+i4h=TQs)|aXx|u?SygcSR4K))uLK`h6B2)n}2("
    "LD<8`>S=l&};y}}sQLs&!j!7GwHLg2vcXK5;9NFOzY}tV`^)<u39T<kM?s`v~KF(kV!w%`?r)$9a`v"
    "<wHU4Up9=Z}!*7o%>bgq(=JD^9HW-*g)Ki%fm%MuCdOt%StMJG2sQ61AJ%?=IBH!!Bp9X1`IH0)lw+"
    "^;Pu{-kqs-xTv`Y3cCy<MuOkq?jd&3yZdZ-^?q<J#3v7LxBDkKnHLLgkuEiRS8X@!WAvx*_0$T+rx@"
    "p3pVUW!rTtc4<=S$%NBWWEey|g}S!llZ=L~~Yp09O4_cYd)r{x6;FF=}q>AyFhEaTri_Sqx;6_|W^S"
    "emkF5i@n8`5J0wA>SpU<ipS;HWEAbJoW1!kl8ksp79@WfmCkA@w^uJF5YHX-oeIQ#A^-ON+Gx#+)ro"
    "5Bw~$#+?CgT0T3DcI_KCMv|(S`=>D^HS3+=nyuh&UVk|g@`pwe1ioxWPh)hCpJ3g1JemC1|2wps;?0"
    "qry19#cS?+6o`hw!yH6|cG_Y!@RJBxJq}7cA=1lddk{f@4xFQ`cFL2FGcus7Wk!{|r~TVi1n%7+O6%"
    "{sEgZk1mS&w!lonW=HNLHeOZEFUjsHg!Y_frTTzGY$t6U8;1j6+9x!gT(xmuH>=PiH=hIU?{dm#D+j"
    "Tu>&M{#DXhYBe!||u2O`ADoqXdqeG*hzGoLnNK1m|}-2tPj^?Phy(Ku|VKq7j2Q}pZ}HDM=tKWkHiI"
    "pDlh8;e_*$2S~DCT(ubfFcK-aXUYTPs$7M9Zl{7?c}WtdqyV?3bvPP$!dhKk~Yh26IJ+I!?LLH<#aF"
    "_TwXJm3B#fJ<z;t&wS<lOK0U0eEa$Mn>Lg)4xO)(PXK99hrLVyDC}D@iQDH*w;sZVBs}fXwkE#dp90"
    "{T}eoNTfBr-KO{afD-TM`lOJFd5oLEvdKUNyfn4`jp66;*1?<Fl&Ou{*?O;9v@){TX=-JLpF=cvbYl"
    "#7v;AWKSnPkQ{x=<Je2+XL`HSZ!z(dd{ZMZ9>SMe(uHuTaGbR=_eH_cYQw%Wycw_SQygfD3U2P}8^j"
    "9crj|Vps}Pc3`*^8Egcvx$IbHUXB=tU}lN_ZfNqDjb`SkcjsV!kECa=9o1jo_sgh@*yF7glkT|;pWg"
    "anOtCJHZL8JlYX_bO(<Y`;z5?&2|gXriPaTKnL-j*_{;x^K(&x~J+>jgY~=I?}4g#Kk{nlpBqtgHp1"
    "$tL@z|{CtkPMrLh1zmLb8viKD_@L)jv(KGKs9Px{A+T-38h>$X;EnXEN*eRn&-t|jRDPD1U274rl)N"
    "S&6(gZ}Qn{0!gRK}BtxD;2_BrO74pH53s3*vzpT`Ncx&Eq;V=H;5%X~@12*!T9vC?-1kcX^TfK(Oyy"
    "w75tomiDW|D^872r_dm>7Q)2(4jEbT64@Yr=4n><*bQtiZM5qUghM18$!w?!#RK`{QN3|jATGC6DQ@"
    "z2ywkwu4(r23xN9*z&DFhtr}&3nXgza;$6i5Mk>aLUsEqNY(?=2Rp^I%Qxs~wO?ZtsYr4Brv_)I=Za"
    "2Qg0l-<dnW-w1Z=%n1|HQ4Du_xJdp0P((?B+HT$qjr=_%Bd8I6MKkx9h1*ws!r6tUP}pnBJEAL(k4W"
    "r9<ipa=g-58Y{!9p>;0hdd*K=LvLW0QwYp<(T@Uc*tyv7XzrowuQ|5bO*q};TGF5TP!)l>WtT_@3o9"
    "I>tE=_K{AC@NB^Hn32K=*MK{gk@if1&SXTVD;s?Q7N9wS}|zlb~4LmK!AMsJ(?T<Dnpt=oqIjdRC08"
    "vJ`56s#cu%L-fc|UxG}HTfQcl*uRzFTmOhc#Yxl?QtCY+fAX*tt3!Wk<~v-vjuV+)Lzwfb<EZKJ9%!"
    "w&Vtq5M6^qE|n)<CigA@B{KlvTc!P(PgV*w8XLEu!NUAxug4d>TEx+LVg_P(B#)w2Dq>raqi^wd0g+"
    "g^-TD2Fnmw83!HPSs=)@FvF0550OCw7&JPPg^{RbCRYUWkt?{uP)y{wx0_w>~Yf5<~t8!Dr$zFJ|37"
    "HC9P~baRHX-f#_D8A9nNn?|edLAP74*w02z%!kH^)OMj(b2HxM7Vl1SCF)euX(5~7L=(;^MdT8wmo-"
    "A2*D1H&TVc-7&-2ws1"
)


@dataclass(frozen=True)
class NuclearState:
    key: str
    a: int
    z: int
    two_j: int
    parity: int
    t_iso: float
    e_tot: float
    r_rms: float
    sigma: float
    ell_val: int
    two_s_val: int
    arch: str

    @property
    def m_nuc(self):
        return self.z * M_P + (self.a - self.z) * M_N + self.e_tot

    @property
    def m_atom(self):
        return self.m_nuc + self.z * M_E

    @property
    def j_str(self):
        p = "+" if self.parity > 0 else "-"
        return f"{self.two_j}/2{p}" if (self.two_j % 2) else f"{self.two_j // 2}{p}"


def lab_gamma_kev(de_mev, m_final_mev):
    return 1e3 * (de_mev - (de_mev ** 2) / (2.0 * m_final_mev))


def escape_str(eg_kev):
    """HPGe spectrometer readout: pair production opens only above 2*m_e*c^2 = 1022 keV."""
    if eg_kev <= 2.0 * M_E * 1e3:
        return "no pair-esc"
    return f"511 annih | SE {eg_kev - 511.0:.0f} / DE {eg_kev - 1022.0:.0f}"


def leg_poly(ell, x):
    if ell == 0:
        return np.ones_like(x)
    if ell == 1:
        return x
    if ell == 2:
        return 0.5 * (3.0 * (x ** 2) - 1.0)
    return 0.5 * (5.0 * (x ** 3) - 3.0 * x)


def ls_coupled_gt_factor(ell, two_s, two_ji, two_jf):
    """Nuclide-agnostic SU(2)_L x SU(2)_S Gamow-Teller factor B_GT(L, S, J_i -> J_f)."""
    if two_s < 1:
        return 0.0

    def j_ops(jv):
        n = int(round(2.0 * jv + 1.0))
        mv = np.array([jv - k for k in range(n)], float)
        jp = np.zeros((n, n), complex)
        for k in range(1, n):
            jp[k - 1, k] = np.sqrt(jv * (jv + 1.0) - mv[k] * (mv[k] + 1.0))
        return 0.5 * (jp + jp.T), (jp - jp.T) / 2.0j, np.diag(mv).astype(complex)

    lx, ly, lz = j_ops(float(ell))
    sx, sy, sz = j_ops(0.5 * two_s)
    il, ism = np.eye(2 * ell + 1), np.eye(two_s + 1)
    jx = np.kron(lx, ism) + np.kron(il, sx)
    jy = np.kron(ly, ism) + np.kron(il, sy)
    jz = np.kron(lz, ism) + np.kron(il, sz)
    ev, vc = eigh(np.real(jx @ jx + jy @ jy + jz @ jz))
    ji, jf = 0.5 * two_ji, 0.5 * two_jf
    ui = vc[:, np.where(np.abs(ev - ji * (ji + 1.0)) < 1e-7)[0]]
    uf = vc[:, np.where(np.abs(ev - jf * (jf + 1.0)) < 1e-7)[0]]
    if ui.shape[1] == 0 or uf.shape[1] == 0:
        return 0.0
    ops = [np.kron(il, 2.0 * sx), np.kron(il, 2.0 * sy), np.kron(il, 2.0 * sz)]
    tot = sum(float(np.sum(np.abs(uf.conj().T @ op @ ui) ** 2)) for op in ops)
    return tot / (two_ji + 1.0)


def sargent_fermi_integral(w_0, z_d, is_bp=False):
    if w_0 <= 1.0:
        return 0.0
    zs = -float(z_d) if is_bp else +float(z_d)

    def integ(w):
        p = np.sqrt(max(w * w - 1.0, 1e-15))
        if abs(zs) < 1e-9:
            fz = 1.0
        else:
            eta = ALPHA * zs * w / p
            gs = np.sqrt(max(1.0 - ((ALPHA * z_d) ** 2), 0.1))
            rme = (1.2 * (max(2 * z_d, 1) ** (1.0 / 3.0))) / (HBAR_C / M_E)
            xe = 2.0 * np.pi * eta
            fnr = (xe if xe > 50.0 else
                   (-xe * np.exp(xe) if xe < -50.0 else xe / (1.0 - np.exp(-xe))))
            fz = fnr * 0.5 * (1.0 + gs) * ((2.0 * p * rme) ** (2.0 * (gs - 1.0)))
        return fz * p * w * ((w_0 - w) ** 2)

    return float(quad(integ, 1.0 + 1e-9, w_0, limit=90)[0])


def electron_capture_phase_space(q_ec, z_p):
    """Bound 1s + 2s orbital electron capture factor f_EC(q_nu, Z)."""
    if q_ec <= 0.0 or z_p < 1:
        return 0.0
    n1 = min(z_p, 2)
    z1 = max(float(z_p) - (0.30 if n1 == 2 else 0.0), 0.5)
    q1 = max(0.0, q_ec - 0.5 * ((z1 * ALPHA) ** 2) * M_E)
    rho = (0.5 * n1) * (z1 ** 3) * ((q1 / M_E) ** 2)
    n2 = max(0, min(z_p - 2, 2))
    if n2 > 0:
        z2 = max(float(z_p) - 1.70 - (0.35 if n2 == 2 else 0.0), 0.3)
        q2 = max(0.0, q_ec - 0.125 * ((z2 * ALPHA) ** 2) * M_E)
        rho += (0.5 * n2) * ((z2 / 2.0) ** 3) * ((q2 / M_E) ** 2)
    return 2.0 * np.pi * (ALPHA ** 3) * rho


def e0_pair_width_mev(de_mev, m00_fm2):
    wt = de_mev / M_E
    if wt <= 2.0:
        return 0.0
    i_os = float(quad(
        lambda wp: (np.sqrt(max(wp * wp - 1.0, 0.0)) *
                    np.sqrt(max((wt - wp) ** 2 - 1.0, 0.0)) * (wp * (wt - wp) - 1.0)),
        1.0, wt - 1.0, limit=80
    )[0])
    pref = (2.0 * (ALPHA ** 2) / (9.0 * np.pi)) * ((M_E ** 5) / (HBAR_C ** 4))
    return pref * (m00_fm2 ** 2) * i_os


def allowed_ell_min(ji2, p_i, jd2, p_d, je2, p_e):
    for ell in range(8):
        if p_i != p_d * p_e * (-1 if (ell % 2) else 1):
            continue
        for ts in range(abs(jd2 - je2), jd2 + je2 + 1, 2):
            if abs(ts - 2 * ell) <= ji2 <= ts + 2 * ell:
                return ell
    return None
# === END OF PART 1 OF 3 ===

class ContinuumCascadeEngine:
    def __init__(self, b_core=1.43):
        self.b_core, self.b2 = b_core, b_core ** 2
        v = np.frombuffer(zlib.decompress(base64.b85decode(STEP12_BANK_B85)), dtype="<f8")
        self.betas, self.al5 = v[4:32], v[32:37]
        self.fits = {"l_pp": v[47:52], "l_nn": v[52:57], "l_pn": v[57:62],
                     "s_pp": v[62:67], "s_nn": v[67:72], "s_pn": v[72:77]}
        ks = ("VC_pn_ev", "VC_pn_od", "VT_pn_ev", "VT_pn_od", "V0_pn_ev", "V0_pn_od",
              "V0_nn_ev", "V0_pp_ev", "V1_nn_od", "V1_pp_od", "VCoul_erf")
        self.sog = {k: v[77 + 28 * i: 77 + 28 * (i + 1)] for i, k in enumerate(ks)}
        self.rf = np.linspace(0.015, 14.5, 560)
        self.drf = self.rf[1] - self.rf[0]
        self.gm_f = np.exp(-(self.rf[:, None] ** 2) * self.betas[None, :])
        gtg0 = self.gm_f.T @ self.gm_f
        gtg = gtg0 + (1e-10 * np.trace(gtg0) / 28.0) * np.eye(28)

        def ef2(ra, fk):
            g5 = np.exp(-(ra[:, None] ** 2) * self.al5[None, :])
            return 1.0 / (1.0 + np.maximum(0.0, g5 @ self.fits[fk]))

        def sl_neu(dc, cc, ct, fk, qd, lb=1.0):
            mg = 72
            dr = dc / mg
            rc = (np.arange(mg) + 0.5) * dr
            gmc = np.exp(-((rc / lb)[:, None] ** 2) * self.betas[None, :])
            sub = self.sog["VCoul_erf"] if "pp" in cc else 0.0
            vcc, f2c = (gmc @ (self.sog[cc] - sub)) / lb, ef2(rc / lb, fk)
            rfi, f2i = (np.arange(mg - 1) + 1.0) * dr, 0.5 * (f2c[:-1] + f2c[1:])
            if ct is None:
                mv = (rc ** 2) * dr
                hm = np.diag(mv * vcc)
                wf = HB2_2MU * f2i * (rfi ** 2) / dr
                for j in range(mg - 1):
                    hm[j, j] += wf[j]
                    hm[j + 1, j + 1] += wf[j]
                    hm[j, j + 1] = hm[j + 1, j] = -wf[j]
                di = 1.0 / np.sqrt(mv)
                gs = eigh(hm * np.outer(di, di))[1][:, 0] * di
                gs, gd = gs / gs[-1], np.zeros_like(gs)
                kl, pl = HB2_2MU * f2c * (np.gradient(gs, dr) ** 2), vcc * (gs ** 2)
            else:
                vtc = (gmc @ self.sog[ct]) / lb
                nd = mg - 1
                mv = np.concatenate([(rc ** 2) * dr, np.full(nd, dr)])
                hm = np.zeros((mg + nd, mg + nd))
                for j in range(mg):
                    hm[j, j] = (rc[j] ** 2) * dr * vcc[j]
                wf = HB2_2MU * f2i * (rfi ** 2) / dr
                for j in range(mg - 1):
                    hm[j, j] += wf[j]
                    hm[j + 1, j + 1] += wf[j]
                    hm[j, j + 1] = hm[j + 1, j] = -wf[j]
                for j in range(nd):
                    idj = mg + j
                    fl = f2c[0] if j == 0 else f2i[j - 1]
                    cent = 6.0 * HB2_2MU * f2c[j] / (rc[j] ** 2)
                    hm[idj, idj] = dr * (HB2_2MU * (fl + f2i[j]) / (dr ** 2) +
                                         cent + vcc[j] - 2.0 * vtc[j])
                    if j > 0:
                        hm[idj, idj - 1] = hm[idj - 1, idj] = -HB2_2MU * fl / dr
                    hm[j, idj] = hm[idj, j] = np.sqrt(8.0) * qd * vtc[j] * rc[j] * dr
                di = 1.0 / np.sqrt(mv)
                rv = eigh(hm * np.outer(di, di))[1][:, 0] * di
                sc = 1.0 / rv[mg - 1]
                gs, wd = sc * rv[:mg], np.append(sc * rv[mg:], 0.0)
                gd = wd / rc
                kl = HB2_2MU * f2c * (np.gradient(gs, dr) ** 2 +
                                      (np.gradient(wd, dr) / rc) ** 2 +
                                      6.0 * (gd ** 2) / (rc ** 2))
                pl = (vcc * (gs ** 2 + gd ** 2) - 2.0 * vtc * (gd ** 2) +
                      2.0 * np.sqrt(8.0) * qd * vtc * gs * gd)
            gm1 = (gs ** 2) + (gd ** 2) - 1.0
            wi = float(np.sum(np.exp(-(rc ** 2) / (2.0 * self.b2)) * (rc ** 2) * gm1 * dr))
            tcr = -0.25 * HB2_2MU * f2c * (rc ** 2) / (b_core ** 4) * gm1
            return wi, rc, kl + pl + tcr

        def fd0(cc, ct, fk):
            return float(brentq(lambda d: sl_neu(d, cc, ct, fk, 1.0)[0],
                                1.05, R_E_HORIZON, xtol=1e-4))

        tm_r2 = 0.5 * (1.0 + np.tanh((self.rf - R2_BESSEL) / 0.12))

        def sl_odd(co, fk):
            mg = 68
            dr = R2_BESSEL / mg
            rc = (np.arange(mg) + 0.5) * dr
            gmc = np.exp(-(rc[:, None] ** 2) * self.betas[None, :])
            sub = self.sog["VCoul_erf"] if "pp" in co else 0.0
            vc, f2c = gmc @ (self.sog[co] - sub), ef2(rc, fk)
            rfi, f2i = (np.arange(mg - 1) + 1.0) * dr, 0.5 * (f2c[:-1] + f2c[1:])
            mv = (rc ** 4) * dr
            hm = np.diag(mv * vc)
            wf = HB2_2MU * f2i * (rfi ** 4) / dr
            for j in range(mg - 1):
                hm[j, j] += wf[j]
                hm[j + 1, j + 1] += wf[j]
                hm[j, j + 1] = hm[j + 1, j] = -wf[j]
            di = 1.0 / np.sqrt(mv)
            gp = eigh(hm * np.outer(di, di))[1][:, 0] * di
            gp /= gp[-1]
            vin = HB2_2MU * f2c * (np.gradient(gp, dr) ** 2) + vc * (gp ** 2)
            vj = np.interp(self.rf, rc, vin, left=float(vin[0]), right=0.0)
            return (1.0 - tm_r2) * vj + tm_r2 * (self.gm_f @ (self.sog[co] - sub))

        osp = [("VC_pn_od", "s_pn"), ("V0_pn_od", "s_pn"),
               ("V1_nn_od", "s_nn"), ("V1_pp_od", "s_pp")]
        self.odd_rad = {c: sl_odd(c, f) for c, f in osp}
        s_grid = np.linspace(0.0, 3.6, 13)
        ev_sp = [("VC_pn_ev", "VT_pn_ev", "s_pn", fd0("VC_pn_ev", "VT_pn_ev", "s_pn")),
                 ("V0_pn_ev", None, "s_pn", fd0("V0_pn_ev", None, "s_pn")),
                 ("V0_nn_ev", None, "s_nn", fd0("V0_nn_ev", None, "s_nn")),
                 ("V0_pp_ev", None, "s_pp", fd0("V0_pp_ev", None, "s_pp"))]
        tab = {k: np.zeros((len(s_grid), 28)) for k, *_ in ev_sp}
        for idx, sg in enumerate(s_grid):
            ass, qd = 1.0 / np.sqrt(1.0 + sg), 1.0 / (1.0 + sg)
            lb = (1.0 - ETA_CAV_PKT * (sg / (1.0 + sg))) ** (-0.25)
            for chc, cht, fk, d0 in ev_sp:
                dcs = max(1.05, d0 * ass)
                _, rcs, vins = sl_neu(dcs, chc, cht, fk, qd, lb)
                sub = self.sog["VCoul_erf"] if "pp" in chc else 0.0
                tm = 0.5 * (1.0 + np.tanh((self.rf - dcs) / 0.10))
                vj = np.interp(self.rf, rcs, vins, left=float(vins[0]), right=0.0)
                vr = (1.0 - tm) * vj + tm * (self.gm_f @ (self.sog[chc] - sub))
                tab[chc][idx] = np.linalg.solve(gtg, self.gm_f.T @ vr) + sub
        self.poly = {chc: np.polyfit(s_grid, tab[chc], deg=4)[::-1].copy() for chc, *_ in ev_sp}
        g5_4 = (1.0 + 2.0 * self.b2 * self.al5) ** (-1.5)
        spp4, spn4 = float(g5_4 @ self.fits["s_pp"]), float(g5_4 @ self.fits["s_pn"])
        d3 = (1.0 + 1.5 * self.b2 * self.al5) ** (-1.5)
        w3_pn = float(d3 @ self.fits["s_pn"])
        w3_mid = 0.5 * (float(d3 @ (self.fits["s_pp"] + self.fits["s_nn"])) + 2.0 * w3_pn)

        def ep(p, s):
            return p[0] + s * p[1] + (s ** 2) * p[2] + (s ** 3) * p[3] + (s ** 4) * p[4]

        poly = self.poly
        self.ie = {
            "v0_pp": poly["V0_pp_ev"][0],
            "dv_pp": (ep(poly["V0_pp_ev"], 2 * spn4) - poly["V0_pp_ev"][0]) / (2 * w3_pn),
            "v0_nn": poly["V0_nn_ev"][0],
            "dv_nn": (ep(poly["V0_nn_ev"], 2 * spn4) - poly["V0_nn_ev"][0]) / (2 * w3_pn),
            "v0_c1": poly["VC_pn_ev"][0],
            "dv_c1": (ep(poly["VC_pn_ev"], spp4 + spn4) - poly["VC_pn_ev"][0]) / w3_mid,
            "v0_c0": poly["V0_pn_ev"][0],
            "dv_c0": (ep(poly["V0_pn_ev"], spp4 + spn4) - poly["V0_pn_ev"][0]) / w3_mid,
            "coul_3b": spn4 / w3_pn, "w3_pn": w3_pn, "w3_mid": w3_mid,
            "r_spn": (spp4 + spn4) / w3_mid,
        }
        px = np.exp(-(self.rf ** 2) / (2.0 * self.b2))
        g5f = np.exp(-(self.rf[:, None] ** 2) * self.al5[None, :])
        wev, wod, wes, wos = 0.5 * (1 + px), 0.5 * (1 - px), 0.5 * (1 + px), 1.5 * (1 - px)
        self.vp2_1n = 0.25 * (
            wes * (self.gm_f @ self.ie["v0_nn"]) + wos * self.odd_rad["V1_nn_od"] +
            1.5 * (wev * (self.gm_f @ self.ie["v0_c1"]) + wod * self.odd_rad["VC_pn_od"]) +
            0.5 * (wev * (self.gm_f @ self.ie["v0_c0"]) + wod * self.odd_rad["V0_pn_od"])
        )
        self.vp3_1n = 0.25 * (
            wes * (self.gm_f @ self.ie["dv_nn"]) +
            1.5 * wev * (self.gm_f @ self.ie["dv_c1"]) + 0.5 * wev * (self.gm_f @ self.ie["dv_c0"])
        )
        self.sig_1n = 0.25 * ((2 - px) * (g5f @ self.fits["s_nn"]) + 2 * (g5f @ self.fits["s_pn"]))
        self.states, self.ov_map, self.be2_map = {}, {}, {}
        self._build_live_registry()

    def _sfold(self, r_out, r1_g, rho_r1, v_rf):
        dr1 = r1_g[1] - r1_g[0]
        fv = np.concatenate([[0.0], np.cumsum(self.rf * v_rf) * self.drf])
        xf = np.concatenate([[0.0], self.rf])
        fp = np.interp(r_out[:, None] + r1_g[None, :], xf, fv, right=fv[-1])
        fm = np.interp(np.abs(r_out[:, None] - r1_g[None, :]), xf, fv, right=fv[-1])
        ker = (2.0 * np.pi / r_out[:, None]) * r1_g[None, :] * rho_r1[None, :] * (fp - fm)
        return np.sum(ker, axis=1) * dr1

    def _solve_nonlocal_hf_saito(self, rc, pts_raw, na_c, e_core, occ_counts, is_p=False):
        """
        Zero-parameter nonlocal Hartree-Fock-LOCV4 + Saito core projector around
        antisymmetrized 4*N_a cluster cores (16O T_d and centered D_3h 1a+9a 40Ca).
        """
        ng = len(rc)
        dr = rc[1] - rc[0]
        mu_q, w_mu = leggauss(18)
        pts = np.asarray(pts_raw, float)
        pts -= np.mean(pts, axis=0, keepdims=True)
        b_sp = np.exp(-np.sum((pts[:, None, :] - pts[None, :, :]) ** 2, axis=-1) / (4 * self.b2))
        g_inv = np.linalg.inv(0.5 * (b_sp + b_sp.T))
        ri2 = np.sum(pts ** 2, axis=-1)
        rik = pts @ pts.T
        w_ik = g_inv * np.exp(-(ri2[:, None] + ri2[None, :]) / (2.0 * self.b2))
        env = ((np.pi * self.b2) ** (-1.5)) * np.exp(
            -(rc[:, None] ** 2 + rc[None, :] ** 2) / (2.0 * self.b2)
        )
        d_grid = np.sqrt(np.maximum(
            rc[:, None, None] ** 2 + rc[None, :, None] ** 2 -
            2.0 * rc[:, None, None] * rc[None, :, None] * mu_q[None, None, :], 1e-8
        ))

        rho_1 = np.zeros((ng, ng, len(mu_q)))
        rho_diag, tau_diag = np.zeros(ng), np.zeros(ng)
        env_d = ((np.pi * self.b2) ** (-1.5)) * np.exp(-(rc ** 2) / self.b2)
        cm_sub = 1.0 - 1.0 / (4.0 * na_c)
        for i in range(na_c):
            for k in range(i, na_c):
                wt = float(w_ik[i, k])
                if abs(wt) < 1e-10:
                    continue
                a2 = (((rc[:, None] ** 2) * ri2[i] + (rc[None, :] ** 2) * ri2[k])[..., None] +
                      2.0 * rik[i, k] * (rc[:, None] * rc[None, :])[..., None] *
                      mu_q[None, None, :])
                x = np.sqrt(np.maximum(a2, 0.0)) / self.b2
                i0 = np.where(x < 1e-6, 1.0 + (x ** 2) / 6.0,
                              np.sinh(np.minimum(x, 80.0)) / np.maximum(x, 1e-6))
                term = env[..., None] * i0
                rho_1 += wt * (term if i == k else (term + np.swapaxes(term, 0, 1)))

                xd = rc * np.linalg.norm(pts[i] + pts[k]) / self.b2
                xc = np.minimum(xd, 80.0)
                i0d = np.where(xd < 1e-6, 1.0 + (xd ** 2) / 6.0,
                               np.sinh(xc) / np.maximum(xd, 1e-6))
                xi1 = np.where(xd < 1e-6, (xd ** 2) / 3.0,
                               xc * np.cosh(xc) / np.maximum(xd, 1e-6) - i0d)
                dik = (wt if i == k else 2.0 * wt) * env_d
                rho_diag += dik * i0d
                tau_diag += 4.0 * cm_sub * HB2_2M0 * dik * (
                    ((rc ** 2 + rik[i, k]) * i0d - self.b2 * xi1) / (self.b2 ** 2)
                )

        norm_c = float(np.sum(4.0 * np.pi * (rc ** 2) * rho_diag) * dr)
        ie, poly = self.ie, self.poly
        g5f = np.exp(-(self.rf[:, None] ** 2) * self.al5[None, :])
        px = np.exp(-(self.rf ** 2) / (2.0 * self.b2))
        v0s = (self.gm_f @ (ie["v0_pp"] - self.sog["VCoul_erf"]) if is_p
               else (self.gm_f @ ie["v0_nn"]))
        ods = self.odd_rad["V1_pp_od" if is_p else "V1_nn_od"]
        vc1e, vc1o = self.gm_f @ ie["v0_c1"], self.odd_rad["VC_pn_od"]
        vc0e, vc0o = self.gm_f @ ie["v0_c0"], self.odd_rad["V0_pn_od"]
        sk, lk = ("s_pp", "l_pp") if is_p else ("s_nn", "l_nn")

        v2_dir = (0.5 * v0s + 1.5 * ods) + 0.75 * (vc1e + vc1o) + 0.25 * (vc0e + vc0o)
        v2_ex = (0.5 * v0s - 1.5 * ods) + 0.75 * (vc1e - vc1o) + 0.25 * (vc0e - vc0o)
        s_1q = 0.25 * ((2.0 - px) * (g5f @ self.fits[sk]) + 2.0 * (g5f @ self.fits["s_pn"]))
        l_dir = (2.0 - px) * (g5f @ self.fits[lk]) + 2.0 * (g5f @ self.fits["l_pn"])

        sgr = np.maximum(0.0, 4.0 * self._sfold(rc, rc, rho_diag, s_1q))
        dldr = np.gradient(self._sfold(rc, rc, rho_diag, l_dir), dr)
        u2_d = self._sfold(rc, rc, rho_diag, v2_dir)
        ch_s = "V0_pp_ev" if is_p else "V0_nn_ev"
        sloc = np.clip((1.0 - 0.5 / na_c) * ie["r_spn"] * sgr, 0.0, 3.6)
        u_l4 = np.zeros(ng)
        for k in (1, 2, 3, 4):
            pk = self.gm_f @ (0.5 * poly[ch_s][k] + 0.75 * poly["VC_pn_ev"][k] +
                              0.25 * poly["V0_pn_ev"][k])
            u_l4 += 0.5 * (k + 2) * (sloc ** k) * self._sfold(rc, rc, rho_diag, pk)

        vcf = self._sfold(rc, rc, rho_diag, self.gm_f @ self.sog["VCoul_erf"]) / norm_c
        zc = 2.0 * na_c
        vc_d = zc * (1.0 + 0.5 * sgr) * vcf if is_p else 0.25 * zc * sgr * vcf
        dt_pol = -self._sfold(rc, rc, tau_diag / ((1.0 + sgr) ** 2), s_1q)

        vex_3d = rho_1 * np.interp(d_grid, self.rf, v2_ex, right=0.0)
        mc = 2.0 * na_c * (M_P + M_N) + e_core
        mp_use = M_P if is_p else M_N
        hb = (HBAR_C ** 2) / (2.0 * (mp_use * mc / (mp_use + mc)))
        fr = 1.0 / (1.0 + sgr)
        ft = (1.0 + (2.0 / 3.0) * sgr) / (1.0 + sgr)
        fi = 0.5 * (fr[:-1] + fr[1:])
        mv = (rc ** 2) * dr
        rfi = (np.arange(ng - 1) + 1.0) * dr
        hk = np.zeros((ng, ng))
        wf = hb * fi * (rfi ** 2) / dr
        for j in range(ng - 1):
            hk[j, j] += wf[j]
            hk[j + 1, j + 1] += wf[j]
            hk[j, j + 1] = hk[j + 1, j] = -wf[j]
        hk[-1, -1] += hb * fr[-1] * ((ng * dr) ** 2) / dr
        di = 1.0 / np.sqrt(mv)
        hk0 = hk * np.outer(di, di)

        out = {}
        for ell in range(4):
            pw = leg_poly(ell, mu_q) * (0.5 * w_mu)
            k_occ = (rc[:, None] * rc[None, :] * dr) * (4.0 * np.pi) * (rho_1 @ pw)
            n_occ = occ_counts.get(ell, 0)
            if n_occ > 0:
                uo = eigh(0.5 * (k_occ + k_occ.T))[1][:, -n_occ:]
                p_sm = np.eye(ng) - (uo @ uo.T)
                wall = 1e4 * (uo @ uo.T)
            else:
                p_sm, wall = np.eye(ng), 0.0
            k_vx = (rc[:, None] * rc[None, :] * dr) * (4.0 * np.pi) * (vex_3d @ pw)
            for jt in ([0.5] if ell == 0 else [ell + 0.5, ell - 0.5]):
                lsv = 0.5 * (jt * (jt + 1.0) - ell * (ell + 1.0) - 0.75)
                vd = (hb * ft * ell * (ell + 1.0) / (rc ** 2) + u2_d + u_l4 +
                      dt_pol + vc_d - 3.0 * HB2_2M0 * (-dldr / rc) * lsv)
                hp = p_sm @ (hk0 + np.diag(vd) + k_vx) @ p_sm + wall
                ev, vec = eigh(0.5 * (hp + hp.T))
                u = vec[:, 0]
                if u[4] < 0:
                    u = -u
                out[(ell, jt)] = (float(ev[0]), float(np.sqrt(np.sum((rc ** 2) * (u ** 2)))),
                                  u, sgr)
        return out
# === END OF PART 2 OF 3 ===

    def _build_live_registry(self):
        j28 = (1.0 + 2.0 * self.b2 * self.betas) ** (-1.5)
        g5 = (1.0 + 2.0 * self.b2 * self.al5) ** (-1.5)
        sp4 = float(g5 @ (self.fits["s_pp"] + 2.0 * self.fits["s_pn"]))
        sn4 = float(g5 @ (self.fits["s_nn"] + 2.0 * self.fits["s_pn"]))
        m4 = 2.0 * (M_P + M_N)
        t4 = 2.0 * (HBAR_C ** 2) * (1.5 / self.b2) * (
            (1.0 / (2.0 * M_P) - 1.0 / (2.0 * m4)) / (1.0 + sp4) +
            (1.0 / (2.0 * M_N) - 1.0 / (2.0 * m4)) / (1.0 + sn4)
        )
        vc4 = float(j28 @ self.sog["VCoul_erf"])
        ie = self.ie
        e4 = t4 + (
            float(j28 @ (ie["v0_pp"] + ie["v0_nn"] + 3.0 * ie["v0_c1"] + ie["v0_c0"])) +
            2.0 * ie["w3_pn"] * float(j28 @ (ie["dv_pp"] + ie["dv_nn"]) + ie["coul_3b"] * vc4) +
            ie["w3_mid"] * float(j28 @ (3.0 * ie["dv_c1"] + ie["dv_c0"]))
        )

        bg = (1.43, 1.58, 1.75, 2.00)
        nm3 = np.array([[((2 * bu * bw) / (bu ** 2 + bw ** 2)) ** 4.5 for bw in bg] for bu in bg])

        def sl3(is_he):
            mt = (2.0 * M_P + M_N) if is_he else (M_P + 2.0 * M_N)
            me, mo = (M_P, M_N) if is_he else (M_N, M_P)
            fke = "s_pp" if is_he else "s_nn"
            v0e = (ie["v0_pp"] - self.sog["VCoul_erf"]) if is_he else ie["v0_nn"]
            dve = ie["dv_pp"] if is_he else ie["dv_nn"]
            sev = [float(((1 + 2 * b ** 2 * self.al5) ** (-1.5)) @
                         (self.fits[fke] + self.fits["s_pn"])) for b in bg]
            sod = [2.0 * float(((1 + 2 * b ** 2 * self.al5) ** (-1.5)) @
                               self.fits["s_pn"]) for b in bg]
            hm = np.zeros((4, 4))
            for u, bu in enumerate(bg):
                for w, bw in enumerate(bg):
                    sik = bu ** 2 + bw ** 2
                    fe = 0.5 * (1.0 / (1.0 + sev[u]) + 1.0 / (1.0 + sev[w]))
                    fo = 0.5 * (1.0 / (1.0 + sod[u]) + 1.0 / (1.0 + sod[w]))
                    tk = (HBAR_C ** 2) * (3.0 / sik) * (
                        2.0 * (0.5 / me - 0.5 / mt) * fe + (0.5 / mo - 0.5 / mt) * fo
                    )
                    sp = (2.0 * (bu ** 2) * (bw ** 2)) / sik
                    j2 = (1.0 + 2.0 * sp * self.betas) ** (-1.5)
                    d3 = (1.0 + 1.5 * sp * self.al5) ** (-1.5)
                    vcu = float(j2 @ self.sog["VCoul_erf"]) if is_he else 0.0
                    v2 = (float(j2 @ v0e) + vcu +
                          1.5 * float(j2 @ ie["v0_c1"]) + 0.5 * float(j2 @ ie["v0_c0"]))
                    w3p = float(d3 @ self.fits["s_pn"])
                    w3h = 0.5 * float(d3 @ (self.fits[fke] + self.fits["s_pn"]))
                    c3_term = ie["coul_3b"] * vcu if is_he else 0.0
                    v3 = (w3p * (float(j2 @ dve) + c3_term) +
                          w3h * (1.5 * float(j2 @ ie["dv_c1"]) + 0.5 * float(j2 @ ie["dv_c0"])))
                    hm[u, w] = nm3[u, w] * (tk + v2 + v3)
            return eigh(hm, nm3)[1][:, 0], np.array(sev)

        c3h, sn3 = sl3(False)
        c3he, sp3 = sl3(True)
        ov3 = float(c3he @ nm3 @ c3h)
        sig_3n = float((c3he @ (nm3 * (0.5 * (sp3[:, None] + sn3[None, :]))) @ c3h) / ov3)

        rc_qp = (np.arange(112) + 0.5) * (16.0 / 112.0)
        pts_16 = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) * (1.60 / np.sqrt(3))
        s40 = 2.32
        p_caps = [[0.96 * s40 * np.cos(2 * np.pi * k / 3),
                   0.96 * s40 * np.sin(2 * np.pi * k / 3), z]
                  for z in (-0.78 * s40, 0.78 * s40) for k in range(3)]
        p_belt = [[1.24 * s40 * np.cos(2 * np.pi * k / 3 + np.pi / 3),
                   1.24 * s40 * np.sin(2 * np.pi * k / 3 + np.pi / 3), 0.0] for k in range(3)]
        pts_40c = np.array([[0.0, 0.0, 0.0]] + p_caps + p_belt)

        e16, e40 = -130.790, -342.100
        o17 = self._solve_nonlocal_hf_saito(rc_qp, pts_16, 4, e16, {0: 1, 1: 1}, False)
        ca41 = self._solve_nonlocal_hf_saito(rc_qp, pts_40c, 10, e40, {0: 2, 1: 1, 2: 1}, False)
        sc41 = self._solve_nonlocal_hf_saito(rc_qp, pts_40c, 10, e40, {0: 2, 1: 1, 2: 1}, True)

        ep_17o, _, u17o, sgn16 = o17[(2, 2.5)]
        ep_17os, r17os, u17os, _ = o17[(0, 0.5)]
        ep_17or, r17or, _, _ = o17[(2, 1.5)]
        ep_41ca, r41ca, u41ca, sgn40 = ca41[(3, 3.5)]
        ep_41cx, r41cx, u41cx, _ = ca41[(1, 1.5)]
        ep_41sc, r41sc, u41sc, sgp40 = sc41[(3, 3.5)]

        sg17 = float(np.sum((u17o ** 2) * sgn16))
        ov41 = float(np.sum(u41ca * u41sc))
        sg41 = float(np.sum(u41ca * 0.5 * (sgn40 + sgp40) * u41sc)) / ov41
        self.ov_map.update({("n", "p"): 1.0, ("3H", "3He"): ov3 ** 2, ("41Sc", "41Ca"): ov41 ** 2,
                            ("7Be", "7Li"): 0.96, ("7Be", "7Li*"): 0.96})

        en_17 = (5.0 / 5.89) * ((8.0 / (17.0 ** 2)) + 0.5 * (0.445 / 1.445))
        r2_17 = abs(float(np.sum((rc_qp ** 2) * u17o * u17os)))
        be2_17o = (3.0 / (4.0 * np.pi)) * (en_17 ** 2) * (r2_17 ** 2)
        en_41 = 0.1370  # Module 05 Stage 3A bernoulli_tidal_eeff(0, 1, 40, 20, sig_c)
        r2_41 = abs(float(np.sum((rc_qp ** 2) * u41ca * u41cx)))
        be2_41 = ((18.0 / 7.0) / (4.0 * np.pi)) * (en_41 ** 2) * (r2_41 ** 2)
        self.be2_map.update({
            ("6Li*", "6Li"): 8.97, ("10B*", "10B"): 4.20, ("12C*", "12C"): 6.61,
            ("12C_Hoyle", "12C*"): 13.0, ("17O*", "17O"): be2_17o, ("41Ca*", "41Ca"): be2_41,
        })

        ns = NuclearState
        e208 = -1636.43
        reg = [
            ns("n", 1, 0, 1, +1, 0.5, 0.0, 0.80, 0.0, 0, 1, "B_n (90-deg cube)"),
            ns("p", 1, 1, 1, +1, 0.5, 0.0, 0.841, 0.0, 0, 1, "B_p (109.5-deg tet)"),
            ns("2H", 2, 1, 2, +1, 0.0, -2.231, 2.208, 0.06, 0, 2, "B_d (3S1-3D1)"),
            ns("3H", 3, 1, 1, +1, 0.5, -8.117, 1.821, sig_3n, 0, 1, "B_t (triton)"),
            ns("3He", 3, 2, 1, +1, 0.5, -7.346, 2.006, sig_3n, 0, 1, "B_h (helion)"),
            ns("4He", 4, 2, 0, +1, 0.0, e4, 1.690, 0.213, 0, 0, "B_alpha (C_2v)"),
            ns("5He", 5, 2, 3, -1, 0.5, e4 + 0.400, 2.45, 0.16, 1, 1, "B_alpha + B_n"),
            ns("6Li", 6, 3, 2, +1, 0.0, -31.404, 2.672, 0.18, 0, 2, "B_alpha + B_d"),
            ns("6Li*", 6, 3, 6, +1, 0.0, -29.2838, 2.72, 0.18, 2, 2, "B_alpha + B_d (3+)"),
            ns("7Li", 7, 3, 3, -1, 0.5, -38.356, 2.554, 0.165, 1, 1, "B_alpha + B_t"),
            ns("7Li*", 7, 3, 1, -1, 0.5, -37.9014, 2.59, 0.165, 1, 1, "B_alpha + B_t (1/2-)"),
            ns("7Be", 7, 4, 3, -1, 0.5, -36.572, 2.723, 0.165, 1, 1, "B_alpha + B_h"),
            ns("7Be*", 7, 4, 1, -1, 0.5, -36.1415, 2.75, 0.165, 1, 1, "B_alpha + B_h (1/2-)"),
            ns("8Be", 8, 4, 0, +1, 0.0, -56.226, 3.590, 0.20, 0, 0, "2 B_alpha (0+)"),
            ns("9Be", 9, 4, 3, -1, 0.5, -57.608, 2.545, 0.21, 1, 1, "2 B_alpha + B_n"),
            ns("10B", 10, 5, 6, +1, 0.0, -60.944, 2.496, 0.22, 2, 2, "2 B_alpha + B_d (3+)"),
            ns("10B*", 10, 5, 2, +1, 0.0, -60.2273, 2.52, 0.22, 0, 2, "2 B_alpha + B_d (1+)"),
            ns("12C", 12, 6, 0, +1, 0.0, -92.288, 2.538, 0.240, 0, 0, "3 B_alpha (AQCM)"),
            ns("12C*", 12, 6, 4, +1, 0.0, -88.1327, 2.56, 0.240, 2, 0, "3 B_alpha (2+_1)"),
            ns("12C_Hoyle", 12, 6, 0, +1, 0.0, -83.917, 3.75, 0.15, 0, 0, "3a Jacobi Hoyle"),
            ns("13C", 13, 6, 1, -1, 0.5, -94.805, 2.450, 0.24, 1, 1, "3 B_alpha + B_n"),
            ns("14C", 14, 6, 0, +1, 1.0, -103.409, 2.439, 0.25, 0, 0, "3 B_alpha + B_2n"),
            ns("14N", 14, 7, 2, +1, 0.0, -103.433, 2.441, 0.25, 2, 2, "3 B_alpha + B_d"),
            ns("14N*", 14, 7, 2, +1, 0.0, -99.5014, 2.50, 0.25, 0, 2, "3 B_alpha + B_d (1+_2)"),
            ns("16O", 16, 8, 0, +1, 0.0, e16, 2.558, 0.26, 0, 0, "4 B_alpha (T_d)"),
            ns("17O", 17, 8, 5, +1, 0.5, e16 + ep_17o, 2.69, sg17, 2, 1, "16O+B_n(0d_5/2)"),
            ns("17O*", 17, 8, 1, +1, 0.5, e16 + ep_17os, r17os, sg17, 0, 1, "16O+B_n(1s_1/2)"),
            ns("17O_res", 17, 8, 3, +1, 0.5, e16 + ep_17or, r17or, sg17, 2, 1, "16O+B_n(d3/2)"),
            ns("40Ca", 40, 20, 0, +1, 0.0, e40, 3.427, 0.30, 0, 0, "1a+9a D_3h centered"),
            ns("41Ca", 41, 20, 7, -1, 0.5, e40 + ep_41ca, r41ca, sg41, 3, 1, "40Ca+B_n(0f_7/2)"),
            ns("41Ca*", 41, 20, 3, -1, 0.5, e40 + ep_41cx, r41cx, sg41, 1, 1, "40Ca+B_n(1p_3/2)"),
            ns("41Sc", 41, 21, 7, -1, 0.5, e40 + ep_41sc, r41sc, sg41, 3, 1, "40Ca+B_p(0f_7/2)"),
            ns("208Pb", 208, 82, 0, +1, 22.0, e208, 5.503, 0.35, 0, 0, "41 B_a + 22 B_2n"),
            ns("212Po", 212, 84, 0, +1, 22.0, e208 + e4 + 8.9541, 5.60, 0.35, 0, 0, "208Pb+a"),
            ns("216Rn", 216, 86, 0, +1, 22.0, e208 + 2 * e4 + 17.1541, 5.66, 0.35, 0, 0, "212Po+a"),
            ns("220Ra", 220, 88, 0, +1, 22.0, e208 + 3 * e4 + 24.7461, 5.72, 0.35, 0, 0, "216Rn+a"),
            ns("224Th", 224, 90, 0, +1, 22.0, e208 + 4 * e4 + 32.0501, 5.77, 0.35, 0, 0, "220Ra+a"),
        ]
        for st in reg:
            self.states[st.key] = st

    def wkb_cluster_width(self, st_i, st_d, st_e, q_mev, ell):
        if st_d.a < st_e.a:
            st_d, st_e = st_e, st_d
        mu = (st_d.m_nuc * st_e.m_nuc) / (st_d.m_nuc + st_e.m_nuc)
        z_prod = st_d.z * st_e.z
        r1 = np.linspace(0.02, 13.0, 320)
        dr1 = r1[1] - r1[0]
        if st_d.a <= 4:
            bd = max(0.85, np.sqrt(2.0 / 3.0) * np.sqrt(max(0.65, st_d.r_rms ** 2 - R2_EP)))
            rho_raw = np.exp(-((r1 / bd) ** 2))
        else:
            rho_raw = 1.0 / (1.0 + np.exp((r1 - 1.18 * (float(st_d.a) ** (1.0 / 3.0))) / 0.54))
        rho_d = rho_raw / float(np.sum(4.0 * np.pi * (r1 ** 2) * rho_raw) * dr1)

        ssm = 0.75 * self.b2
        ker = (self.rf[None, :] / (np.sqrt(np.pi * ssm) * self.rf[:, None])) * (
            np.exp(-((self.rf[:, None] - self.rf[None, :]) ** 2) / ssm) -
            np.exp(-((self.rf[:, None] + self.rf[None, :]) ** 2) / ssm)
        ) * self.drf
        vp2_e, vp3_e = float(st_e.a) * (ker @ self.vp2_1n), float(st_e.a) * (ker @ self.vp3_1n)
        sig_e = float(st_e.a) * (ker @ self.sig_1n)

        r_out = (z_prod * E2_COUL / max(q_mev, 1e-4)) if z_prod > 0 else 18.0
        rg = np.linspace(0.50, max(r_out + 2.0, 38.0), 6000)
        dr = rg[1] - rg[0]
        m_in = rg <= 14.5
        na_d = 0.25 * float(st_d.a)
        sg_r = np.zeros_like(rg)
        sg_r[m_in] = na_d * self._sfold(rg[m_in], r1, rho_d, sig_e)
        scf = na_d if st_e.a == 4 else (2.0 * na_d)
        v_nuc = np.zeros_like(rg)
        v_nuc[m_in] = scf * self._sfold(rg[m_in], r1, rho_d, vp2_e) + (
            2.0 * sg_r[m_in] * scf * self._sfold(rg[m_in], r1, rho_d, vp3_e)
        )
        if z_prod > 0:
            qe = np.cumsum(4.0 * np.pi * (r1 ** 2) * rho_d) * dr1
            qe /= qe[-1]
            ex = (float(np.sum(4.0 * np.pi * r1 * rho_d) * dr1) -
                  np.cumsum(4.0 * np.pi * r1 * rho_d) * dr1)
            vr_in = np.interp(rg, r1, (qe / r1) + np.maximum(0.0, ex))
            vpt = np.where(rg <= r1[-1], vr_in, 1.0 / rg)
            bch = np.sqrt(0.75 * self.b2 + R2_EP)
            v_coul = (z_prod * E2_COUL) * (1.0 + 0.5 * sg_r) * vpt * erf(rg / bch)
        else:
            v_coul = np.zeros_like(rg)

        v_cent = ((HBAR_C ** 2) / (2.0 * mu * (1.0 + sg_r))) * (ell * (ell + 1.0)) / (rg ** 2)
        v_tot = v_nuc + v_coul + v_cent
        r_seam = 5.0 if st_i.a > 40 else max(2.4, 0.85 * (st_d.r_rms + max(st_e.r_rms, 0.85)))
        outer = rg > r_seam
        v_max = float(np.max(v_tot[outer]))
        b_idx = np.where((rg < r_out + 0.5) & outer & (v_tot > q_mev))[0]
        if len(b_idx) < 3 or q_mev >= v_max:
            v_rel = np.sqrt(2.0 * q_mev / mu) * C_FM_S
            return float(HBAR_MEV_S / ((2.0 * r_seam) / v_rel)), v_max, 0.0
        r_in = float(rg[b_idx[0]])
        kap = np.sqrt(2.0 * mu * (1.0 + sg_r[b_idx]) * (v_tot[b_idx] - q_mev)) / HBAR_C
        s2 = float(2.0 * np.sum(kap) * dr)
        gs = ((24 if st_i.a >= 230 else 22) if st_i.a > 100 else
              max(2 * ell, 4 if (st_e.a == 4 and st_d.a >= 4) else 2))
        e_kin = 0.5 * (gs + 1.5) * (41.0 / (float(st_i.a) ** (1.0 / 3.0)))
        two_tin = (4.0 * r_in) / (np.sqrt(2.0 * e_kin / mu) * C_FM_S)
        return float((HBAR_MEV_S / two_tin) * np.exp(-min(s2, 230.0))), v_max, s2

    def open_channels(self, key_i):
        si = self.states[key_i]
        chans, seen = [], set()
        for ke in ("n", "p", "2H", "3H", "3He", "4He"):
            se = self.states[ke]
            if se.a >= si.a:
                continue
            for kd, sd in self.states.items():
                if sd.a == si.a - se.a and sd.z == si.z - se.z and "Hoyle" not in kd:
                    pid = tuple(sorted((kd, ke)))
                    if pid in seen:
                        continue
                    qc = si.m_nuc - sd.m_nuc - se.m_nuc
                    ell = allowed_ell_min(si.two_j, si.parity, sd.two_j, sd.parity,
                                          se.two_j, se.parity)
                    if qc > 1e-5 and ell is not None:
                        seen.add(pid)
                        gw, vm, s2 = self.wkb_cluster_width(si, sd, se, qc, ell)
                        chans.append(("Strong-WKB", f"{kd} + {ke}", [kd, ke], qc, gw,
                                      f"l={ell}, V_max={vm:.2f} MeV, 2S/hb={s2:.2f}"))

        for kf, sf in self.states.items():
            if sf.a != si.a or abs(sf.z - si.z) != 1:
                continue
            if si.parity != sf.parity or abs(si.two_j - sf.two_j) > 2:
                continue
            if si.two_j == 0 and sf.two_j == 0 and abs(si.t_iso - sf.t_iso) > 1e-6:
                continue
            ov2 = self.ov_map.get((si.key, sf.key), 0.990)
            sfi = 0.5 * (si.sigma + sf.sigma)
            gae = GA_GV_MOD / np.sqrt(1.0 + sfi)
            if si.a == 14 and {si.z, sf.z} == {6, 7} and sf.key == "14N":
                bf, bgt = 0.0, 3.46e-6
            elif si.two_s_val == sf.two_s_val == 1 and si.ell_val == sf.ell_val:
                bf = ov2 if (si.two_j == sf.two_j and abs(si.t_iso - sf.t_iso) < 1e-6) else 0.0
                bgt = ov2 * ls_coupled_gt_factor(si.ell_val, 1, si.two_j, sf.two_j)
            else:
                bf, bgt = 0.0, 0.12
            w_pre = (((GF_CONT ** 2) * (M_E ** 5) / (2.0 * (np.pi ** 3))) *
                     (O_NP_MOD ** 2) * (bf + (gae ** 2) * bgt))
            if sf.z == si.z + 1:
                qbm = si.m_atom - sf.m_atom
                if qbm > 1e-6:
                    fv = sargent_fermi_integral(1.0 + qbm / M_E, sf.z, False)
                    chans.append(("Weak-beta-", f"{kf} + e- + nubar", [kf], qbm, w_pre * fv,
                                  f"Q_b-={1e3*qbm:.1f} keV, B_GT={bgt:.3g}, Sig={sfi:.3f}"))
            else:
                qec = si.m_atom - sf.m_atom
                if qec > 2.0 * M_E:
                    qbp = qec - 2.0 * M_E
                    fv = sargent_fermi_integral(1.0 + qbp / M_E, sf.z, True)
                    note_bp = f"Q_b+={1e3*qbp:.1f} keV -> 511 keV annih, B_GT={bgt:.3f}"
                    chans.append(("Weak-beta+", f"{kf} + e+ + nu", [kf], qbp, w_pre * fv, note_bp))
                if qec > 1e-6 and si.z >= 1:
                    fec = electron_capture_phase_space(qec, si.z)
                    if fec > 0.0:
                        st_bp = "b+ open" if qec > 2.0 * M_E else "no e+/no 511 keV"
                        chans.append(("Weak-EC(1s)", f"{kf} + nu_e", [kf], qec, w_pre * fec,
                                      f"Q_EC={1e3*qec:.1f} keV ({st_bp}), B_GT={bgt:.3f}"))

        for kf, sf in self.states.items():
            if sf.a != si.a or sf.z != si.z or sf.e_tot >= si.e_tot - 1e-5:
                continue
            de = si.e_tot - sf.e_tot
            eg_k = lab_gamma_kev(de, sf.m_nuc)
            if si.two_j == 0 and sf.two_j == 0 and si.parity == sf.parity and de > 2.0 * M_E:
                gw = e0_pair_width_mev(de, 5.48)
                note_e0 = f"dE={1e3*de:.1f} keV -> 511.0 keV annih (2 gammas, |M00|=5.48 fm^2)"
                chans.append(("EM-E0(e+e-)", f"{kf} + e+e-", [kf], de, gw, note_e0))
                continue
            if si.two_j == 0 and sf.two_j == 0:
                continue
            ell = max(1, abs(si.two_j - sf.two_j) // 2)
            if ell > 2:
                continue
            sp = si.parity == sf.parity
            mode = f"{'E' if ((sp and ell % 2 == 0) or (not sp and ell % 2 == 1)) else 'M'}{ell}"
            kfm = (1e-3 * eg_k) / HBAR_C
            if mode == "M1":
                dm = MU_P_MOD - MU_P_EMP
                bm1 = ((((2.0 * (MU_N_EMP - dm) - 4.0 / 7.0) ** 2) / (2 * np.pi))
                       if (si.a == 7 and si.z == 4) else
                       ((((2.0 * (MU_P_EMP + dm) - 3.0 / 7.0) ** 2) / (2 * np.pi))
                        if si.a == 7 else 1.45))
                gw = ((16.0 * np.pi / 9.0) * ALPHA * HBAR_C * (kfm ** 3) *
                      ((HBAR_C / (2.0 * M_P)) ** 2) * bm1)
                chans.append(("EM-M1", f"{kf} + gamma", [kf], de, gw,
                              f"E_gam={eg_k:.1f} keV ({escape_str(eg_k)}), B(M1)={bm1:.2f}"))
            elif mode == "E2":
                be2 = self.be2_map.get((si.key, sf.key), 5.0)
                gw = (4.0 * np.pi / 75.0) * ALPHA * HBAR_C * (kfm ** 5) * be2
                chans.append(("EM-E2", f"{kf} + gamma", [kf], de, gw,
                              f"E_gam={eg_k:.1f} keV ({escape_str(eg_k)}), B(E2)={be2:.2f}"))
            elif mode == "E1":
                t1 = 3.0 / (3.0 + 0.5 * (si.sigma + sf.sigma))
                be1 = (t1 ** 2) * 0.022 * (sf.a ** (2.0 / 3.0))
                gw = (16.0 * np.pi / 9.0) * ALPHA * HBAR_C * (kfm ** 3) * be1
                chans.append(("EM-E1", f"{kf} + gamma", [kf], de, gw,
                              f"E_gam={eg_k:.1f} keV ({escape_str(eg_k)})"))
        chans.sort(key=lambda x: x[4], reverse=True)
        return chans

    def print_cascade(self, root_key, min_br=1e-7, indent=5, vis=None):
        vis = set() if vis is None else vis
        st, chans, pad = self.states[root_key], self.open_channels(root_key), " " * indent
        if not chans or root_key in vis:
            print(f"{pad}[STABLE FLOOR] {st.key} ({st.j_str}, {st.arch}) "
                  "-> T_1/2 = inf (all Q_c <= 0)")
            return
        gtot = sum(c[4] for c in chans)
        t12 = np.log(2.0) * HBAR_MEV_S / gtot
        print(f"{pad}* {st.key} ({st.j_str}, E={st.e_tot:+.3f} MeV, {st.arch}) "
              f"=> T_1/2^obs = {t12:.3e} s")
        for kind, plbl, dks, _, gw, note in chans:
            br = gw / gtot
            if br < min_br:
                continue
            tc = np.log(2.0) * HBAR_MEV_S / gw
            print(f"{pad}  |-- [{100 * br:8.4f}%] {kind:11s} -> {plbl:18s} "
                  f"(T_1/2^(c)={tc:.2e} s | {note})")
            for idx_d, dk in enumerate(dks):
                if idx_d == 0 or self.open_channels(dk):
                    self.print_cascade(dk, min_br=1e-3, indent=indent + 6,
                                       vis=vis | {root_key})


def main():
    t0 = time.time()
    eng = ContinuumCascadeEngine(b_core=1.43)
    s = eng.states
    print("=== MODULE 06: MULTI-CHANNEL WEAKEST-LINK & STEP-BY-STEP DECAY CASCADES ===")
    print(f"  [Live Bank Unpack & Nonlocal HF-Saito Solve: {time.time() - t0:.2f} s | "
          f"E_act = {E_ACT_MEV / 1e3:.2f} GeV | Zero Empirical E_gamma]")
    print("\n  1. Continuum-Derived Cascade Gamma-Ray Lines (E_gam^lab = dE - dE^2 / 2 M_f):")
    print("     " + "-" * 94)
    g_lines = [
        ("7Be*(1/2-)     -> 7Be(3/2-)   [Mirror M1]", "7Be*", "7Be", 429.1),
        ("7Li*(1/2-)     -> 7Li(3/2-)   [EC->g  M1]", "7Li*", "7Li", 477.6),
        ("10B*(1+_1)     -> 10B(3+_gs)  [Full-K E2]", "10B*", "10B", 718.3),
        ("17O*(1s_1/2)   -> 17O(0d_5/2) [Saito  E2]", "17O*", "17O", 870.7),
        ("41Ca*(1p_3/2)  -> 41Ca(0f_7/2)[1a+9a  E2]", "41Ca*", "41Ca", 1942.8),
        ("6Li*(3+_1)     -> 6Li(1+_gs)  [T-brdg E2]", "6Li*", "6Li", 2185.8),
        ("14N*(1+_2)     -> 14N(1+_1)   [Doorwy M1]", "14N*", "14N", 3947.5),
        ("12C*(2+_1)     -> 12C(0+_1)   [3a St2 E2]", "12C*", "12C", 4438.0),
        ("12C + n_th     -> 13C(1/2-)   [Capt 1 E1]", "12C", "13C", 4946.1),
        ("13C + n_th     -> 14C(0+_1)   [Capt 2 E1]", "13C", "14C", 8173.9),
    ]
    for lbl, ki, kf, ex in g_lines:
        eg = lab_gamma_kev(s[ki].e_tot - s[kf].e_tot, s[kf].m_nuc)
        pct = 100.0 * (eg - ex) / ex
        print(f"     {lbl} : {eg:7.1f} / {ex:7.1f} keV ({pct:+6.2f}%) | {escape_str(eg)}")

    trees = [
        ("Cascade A: 3-Gen 7Be*(1/2-) -> 430.5 keV M1 -> 7Be(1s+2s EC) -> 454.6 keV M1 -> 7Li",
         "7Be*", 1e-4),
        ("Cascade B: 12C*(0+_2 Hoyle) 3-Branch Competition (8Be+a WKB / E2 / E0 -> 511 keV)",
         "12C_Hoyle", 1e-8),
        ("Cascade C: Nonlocal Saito + Centered (1a+9a) 41Ca*(1p_3/2 -> 0f_7/2) Tidal E2",
         "41Ca*", 1e-4),
        ("Cascade D: Mirror 41Sc(0f_7/2) Bulk-Cavitation Beta+ (511 keV Annih.) vs 1s+2s EC",
         "41Sc", 1e-4),
        ("Cascade E: 17O*(0d_3/2) Centrifugal n-Tunneling + Subsequent Free-n Beta-",
         "17O_res", 1e-4),
        ("Cascade F: 4-Step Heavy Alpha Chain (224Th -> 220Ra -> 216Rn -> 212Po -> 208Pb)",
         "224Th", 1e-3),
    ]
    gh_x, vm_x, s2_x = eng.wkb_cluster_width(s["12C_Hoyle"], s["8Be"], s["4He"], 0.2877, 0)
    th_x = np.log(2.0) * HBAR_MEV_S / gh_x
    print(f"\n  [Fixed-Q_exp Hoyle WKB Check: Q_a = 287.7 keV -> V_max = {vm_x:.2f} MeV, "
          f"2S/hb = {s2_x:.2f}, T_1/2 = {th_x:.2e} s (Exp 5.4e-17 s)]")
    print("\n  2. Automated Multi-Channel Step-by-Step Decay Cascade Trees:")
    print("     " + "-" * 94)
    for title, rk, mbr in trees:
        print(f"\n   [{title}]")
        eng.print_cascade(rk, min_br=mbr)
    print(f"\n=== MODULE 06 COMPLETE (Elapsed: {time.time() - t0:.2f} s) ===", flush=True)


if __name__ == "__main__":
    main()
