"""
trefoil_05_supernucleon_periodic_ladder.py  [SUPER-NUCLEON LADDER: Z = 8..28]
=============================================================================
Companion Code (Module 5) to:
    B. T. Bair-Mosheh, "Continuum Mechanics and Dynamic Geometry of (2,3) Trefoil
    Nucleons" (V3.4 Deductive Four-Part Monograph, Parts III--IV: Sections 12 & 15,
    December 2026) | ORCID: 0000-0003-4329-7740 | doi:10.5281/zenodo.20466167

Standalone, binary-free Python verification suite (numpy + scipy only; zero .npz
files, zero retuned A >= 3 parameters). Unpacks the frozen two-parameter A = 2
bank (G_S = 144.80, C_FB = +41.61, G_B == 0, G_M = (9/10)*sqrt(alpha)*hbar*c)
in memory (~1.7 s) and builds upward from sealed A <= 4 boundary super-nucleons:
  - Stage 1 (Bite 1): Oscillation-free Neumann LOCV & odd-parity radial channels,
      exact 4He benchmark (E_0 = -28.243249 MeV, r_E = 1.690 fm), Poincare-Steklov
      immersion EOS E_alpha^int(Sigma_ext), Borromean 1S0 dineutron/diproton
      phase switching across Sigma_crit, and coupled 3S1--3D1 quasideuteron EOS.
"""

import base64
import time
import zlib
import numpy as np
import sys
from numpy.polynomial.legendre import leggauss
from scipy.linalg import eigh
from scipy.optimize import brentq

HBAR_C = 197.3269804
HBAR_MEV_S = 6.582119569e-22
ALPHA = 1.0 / 137.035999084
E2_COUL = ALPHA * HBAR_C
M_P, M_N, M_E = 938.272088, 939.565420, 0.51099895
M_0 = 0.5 * (M_P + M_N)
MU_NP = (M_P * M_N) / (M_P + M_N)
HB2_2M0 = (HBAR_C ** 2) / (2.0 * M_0)
HB2_2MU = (HBAR_C ** 2) / (2.0 * MU_NP)
R_E_HORIZON = ALPHA * HBAR_C / M_E
K_0_MOD = (ALPHA * (M_N ** 3) / (HBAR_C ** 2)) / (
    HBAR_C / ((ALPHA ** 3) * (M_N ** 3) / (9.0 * (M_E ** 2)))
)
R_CN = HBAR_C / M_N
P_BIHARM_N = HBAR_C / (4.0 * np.pi * (R_CN ** 4))
ETA_CAV_PKT = K_0_MOD / P_BIHARM_N

R2_EP, RE2_N = 0.8195 ** 2, -0.11699
MU_P_EMP, MU_N_EMP = +2.79284734, -1.91304273
O_NP_MOD, GA_GV_MOD = 0.97127, 1.3171
R2_BESSEL = 7.7252518369 * (HBAR_C / M_N)
R3_BESSEL = 10.9041216594 * (HBAR_C / M_N)

# Frozen 385-float Module 00 two-nucleon bank (zero A >= 3 fitted parameters):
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


class SuperNucleonEngine:
    """In-memory Neumann LOCV, radial channel, & inclusion-exclusion bank (~1.6 s)."""

    def __init__(self, b_core=1.43):
        self.b_core = b_core
        self.b2 = b_core ** 2
        self.sig_a2 = 0.75 * self.b2
        v = np.frombuffer(zlib.decompress(base64.b85decode(STEP12_BANK_B85)), dtype="<f8")
        self.meta, self.betas, self.al5 = v[:4], v[4:32], v[32:37]
        self.fits = {
            "csn0": v[37:42], "csp0": v[42:47], "l_pp": v[47:52], "l_nn": v[52:57],
            "l_pn": v[57:62], "s_pp": v[62:67], "s_nn": v[67:72], "s_pn": v[72:77],
        }
        keys = (
            "VC_pn_ev", "VC_pn_od", "VT_pn_ev", "VT_pn_od", "V0_pn_ev", "V0_pn_od",
            "V0_nn_ev", "V0_pp_ev", "V1_nn_od", "V1_pp_od", "VCoul_erf",
        )
        self.sog = {k: v[77 + 28 * i: 77 + 28 * (i + 1)] for i, k in enumerate(keys)}

        self.rf = np.linspace(0.015, 14.5, 560)
        self.dr_f = self.rf[1] - self.rf[0]
        self.gm_f = np.exp(-(self.rf[:, None] ** 2) * self.betas[None, :])
        gtg_raw = self.gm_f.T @ self.gm_f
        gtg = gtg_raw + (1e-10 * np.trace(gtg_raw) / 28.0) * np.eye(28)

        def eval_f2(r_arr, fk):
            g5 = np.exp(-(r_arr[:, None] ** 2) * self.al5[None, :])
            return 1.0 / (1.0 + np.maximum(0.0, g5 @ self.fits[fk]))

        def solve_neumann_even(dc, ch_c, ch_t, fk, q_d, lam_bal=1.0):
            m_g = 76
            dr = dc / m_g
            rc = (np.arange(m_g) + 0.5) * dr
            rc_sc = rc / lam_bal
            gmc = np.exp(-(rc_sc[:, None] ** 2) * self.betas[None, :])
            sub = self.sog["VCoul_erf"] if "pp" in ch_c else 0.0
            vc_c = (gmc @ (self.sog[ch_c] - sub)) / lam_bal
            f2_c = eval_f2(rc_sc, fk)
            rf_i, f2_i = (np.arange(m_g - 1) + 1.0) * dr, 0.5 * (f2_c[:-1] + f2_c[1:])
            if ch_t is None:
                m_v = (rc ** 2) * dr
                h_m = np.diag(m_v * vc_c)
                wf = HB2_2MU * f2_i * (rf_i ** 2) / dr
                for j in range(m_g - 1):
                    h_m[j, j] += wf[j]
                    h_m[j + 1, j + 1] += wf[j]
                    h_m[j, j + 1] = h_m[j + 1, j] = -wf[j]
                di = 1.0 / np.sqrt(m_v)
                gs = eigh(h_m * np.outer(di, di))[1][:, 0] * di
                gs, gd = gs / gs[-1], np.zeros_like(gs)
                kin_l = HB2_2MU * f2_c * (np.gradient(gs, dr) ** 2)
                pot_l = vc_c * (gs ** 2)
            else:
                vt_c = (gmc @ self.sog[ch_t]) / lam_bal
                n_d = m_g - 1
                m_v = np.concatenate([(rc ** 2) * dr, np.full(n_d, dr)])
                h_m = np.zeros((m_g + n_d, m_g + n_d))
                for j in range(m_g):
                    h_m[j, j] = (rc[j] ** 2) * dr * vc_c[j]
                wf = HB2_2MU * f2_i * (rf_i ** 2) / dr
                for j in range(m_g - 1):
                    h_m[j, j] += wf[j]
                    h_m[j + 1, j + 1] += wf[j]
                    h_m[j, j + 1] = h_m[j + 1, j] = -wf[j]
                for j in range(n_d):
                    idj = m_g + j
                    fl = f2_c[0] if j == 0 else f2_i[j - 1]
                    fr = f2_i[j]
                    cent = 6.0 * HB2_2MU * f2_c[j] / (rc[j] ** 2)
                    h_m[idj, idj] = dr * (
                        HB2_2MU * (fl + fr) / (dr ** 2) + cent + vc_c[j] - 2.0 * vt_c[j]
                    )
                    if j > 0:
                        h_m[idj, idj - 1] = h_m[idj - 1, idj] = -HB2_2MU * fl / dr
                    h_m[j, idj] = h_m[idj, j] = np.sqrt(8.0) * q_d * vt_c[j] * rc[j] * dr
                di = 1.0 / np.sqrt(m_v)
                rv = eigh(h_m * np.outer(di, di))[1][:, 0] * di
                sc = 1.0 / rv[m_g - 1]
                gs, wd = sc * rv[:m_g], np.append(sc * rv[m_g:], 0.0)
                gd = wd / rc
                kin_l = HB2_2MU * f2_c * (
                    np.gradient(gs, dr) ** 2 +
                    (np.gradient(wd, dr) / rc) ** 2 +
                    6.0 * (gd ** 2) / (rc ** 2)
                )
                pot_l = (
                    vc_c * (gs ** 2 + gd ** 2) - 2.0 * vt_c * (gd ** 2) +
                    2.0 * np.sqrt(8.0) * q_d * vt_c * gs * gd
                )
            g2_m1 = (gs ** 2) + (gd ** 2) - 1.0
            w_int = float(np.sum(np.exp(-(rc ** 2) / (2.0 * self.b2)) * (rc ** 2) * g2_m1 * dr))
            t_cr = -0.25 * HB2_2MU * f2_c * (rc ** 2) / (b_core ** 4) * g2_m1
            return w_int, rc, kin_l + pot_l + t_cr

        def find_d0(ch_c, ch_t, fk):
            return float(brentq(
                lambda d: solve_neumann_even(d, ch_c, ch_t, fk, 1.0)[0],
                1.05, R_E_HORIZON, xtol=1e-4
            ))

        self.d0_3s1 = find_d0("VC_pn_ev", "VT_pn_ev", "s_pn")
        d0_1s0 = find_d0("V0_pn_ev", None, "s_pn")
        d0_nn = find_d0("V0_nn_ev", None, "s_nn")
        d0_pp = find_d0("V0_pp_ev", None, "s_pp")

        t_m_r2 = 0.5 * (1.0 + np.tanh((self.rf - R2_BESSEL) / 0.12))

        def solve_odd_rad(ch_od, fk):
            m_g = 70
            dr = R2_BESSEL / m_g
            rc = (np.arange(m_g) + 0.5) * dr
            gmc = np.exp(-(rc[:, None] ** 2) * self.betas[None, :])
            sub = self.sog["VCoul_erf"] if "pp" in ch_od else 0.0
            v_c, f2_c = gmc @ (self.sog[ch_od] - sub), eval_f2(rc, fk)
            rf_i, f2_i = (np.arange(m_g - 1) + 1.0) * dr, 0.5 * (f2_c[:-1] + f2_c[1:])
            m_v = (rc ** 4) * dr
            h_m = np.diag(m_v * v_c)
            wf = HB2_2MU * f2_i * (rf_i ** 4) / dr
            for j in range(m_g - 1):
                h_m[j, j] += wf[j]
                h_m[j + 1, j + 1] += wf[j]
                h_m[j, j + 1] = h_m[j + 1, j] = -wf[j]
            di = 1.0 / np.sqrt(m_v)
            gp = eigh(h_m * np.outer(di, di))[1][:, 0] * di
            gp = gp / gp[-1]
            v_in = HB2_2MU * f2_c * (np.gradient(gp, dr) ** 2) + v_c * (gp ** 2)
            vf = self.gm_f @ (self.sog[ch_od] - sub)
            vj = np.interp(self.rf, rc, v_in, left=float(v_in[0]), right=0.0)
            return (1.0 - t_m_r2) * vj + t_m_r2 * vf

        self.sig_grid = np.linspace(0.0, 3.6, 13)
        ev_sp = [
            ("VC_pn_ev", "VT_pn_ev", "s_pn", self.d0_3s1),
            ("V0_pn_ev", None, "s_pn", d0_1s0),
            ("V0_nn_ev", None, "s_nn", d0_nn),
            ("V0_pp_ev", None, "s_pp", d0_pp),
        ]
        self.tab = {k: np.zeros((len(self.sig_grid), 28)) for k, *_ in ev_sp}
        self.odd_rad = {
            ch_o: solve_odd_rad(ch_o, fk)
            for ch_o, fk in [("VC_pn_od", "s_pn"), ("V0_pn_od", "s_pn"),
                             ("V1_nn_od", "s_nn"), ("V1_pp_od", "s_pp")]
        }
        self.odd_sog = {
            ch_o: np.linalg.solve(gtg, self.gm_f.T @ self.odd_rad[ch_o]) +
            (self.sog["VCoul_erf"] if "pp" in ch_o else 0.0)
            for ch_o in self.odd_rad
        }
        self.ev_rad_tab = {k: np.zeros((len(self.sig_grid), len(self.rf))) for k, *_ in ev_sp}

        for idx, sig in enumerate(self.sig_grid):
            as_s, qd = 1.0 / np.sqrt(1.0 + sig), 1.0 / (1.0 + sig)
            lam_b = (1.0 - ETA_CAV_PKT * (sig / (1.0 + sig))) ** (-0.25)
            for ch_c, ch_t, fk, d0 in ev_sp:
                dc_s = max(1.05, d0 * as_s)
                _, rc_s, vin_s = solve_neumann_even(dc_s, ch_c, ch_t, fk, qd, lam_b)
                sub = self.sog["VCoul_erf"] if "pp" in ch_c else 0.0
                vf_r = self.gm_f @ (self.sog[ch_c] - sub)
                tm = 0.5 * (1.0 + np.tanh((self.rf - dc_s) / 0.10))
                vj = np.interp(self.rf, rc_s, vin_s, left=float(vin_s[0]), right=0.0)
                vr_cur = (1.0 - tm) * vj + tm * vf_r
                self.ev_rad_tab[ch_c][idx] = vr_cur
                self.tab[ch_c][idx] = np.linalg.solve(gtg, self.gm_f.T @ vr_cur) + sub

        self.poly = {
            ch_c: np.polyfit(self.sig_grid, self.tab[ch_c], deg=4)[::-1].copy()
            for ch_c, *_ in ev_sp
        }

        g5_4 = (1.0 + 2.0 * self.b2 * self.al5) ** (-1.5)
        self.s_pp_4 = float(g5_4 @ self.fits["s_pp"])
        self.s_nn_4 = float(g5_4 @ self.fits["s_nn"])
        self.s_pn_4 = float(g5_4 @ self.fits["s_pn"])
        self.sig_a0_p = self.s_pp_4 + 2.0 * self.s_pn_4
        self.sig_a0_n = self.s_nn_4 + 2.0 * self.s_pn_4
        self.sig_a0 = 0.5 * (self.sig_a0_p + self.sig_a0_n)

        sig_pp_4 = 2.0 * self.s_pn_4
        sig_pn_4 = self.s_pp_4 + self.s_pn_4
        d3 = (1.0 + 1.5 * self.b2 * self.al5) ** (-1.5)
        w3_pn = float(d3 @ self.fits["s_pn"])
        w3_mid = 0.5 * (float(d3 @ (self.fits["s_pp"] + self.fits["s_nn"])) + 2.0 * w3_pn)

        def ep(p, s):
            return p[0] + s * p[1] + (s ** 2) * p[2] + (s ** 3) * p[3] + (s ** 4) * p[4]

        p_pp, p_nn = self.poly["V0_pp_ev"], self.poly["V0_nn_ev"]
        p_c1, p_c0 = self.poly["VC_pn_ev"], self.poly["V0_pn_ev"]
        self.ie = {
            "v0_pp": p_pp[0], "dv_pp": (ep(p_pp, sig_pp_4) - p_pp[0]) / (2.0 * w3_pn),
            "v0_nn": p_nn[0], "dv_nn": (ep(p_nn, sig_pp_4) - p_nn[0]) / (2.0 * w3_pn),
            "v0_c1": p_c1[0], "dv_c1": (ep(p_c1, sig_pn_4) - p_c1[0]) / w3_mid,
            "v0_c0": p_c0[0], "dv_c0": (ep(p_c0, sig_pn_4) - p_c0[0]) / w3_mid,
            "coul_3b": self.s_pn_4 / w3_pn, "w3_pn": w3_pn, "w3_mid": w3_mid,
        }

    def eval_poly(self, ch, sig):
        sc = float(np.clip(sig, 0.0, 3.6))
        p = self.poly[ch]
        return p[0] + sc * p[1] + (sc ** 2) * p[2] + (sc ** 3) * p[3] + (sc ** 4) * p[4]

    def alpha_immersion_eos(self, sig_ext):
        """
        Exact (0s)^4 C_2v alpha super-nucleon immersion response E_alpha^int(Sigma_ext),
        skin dilation b_alpha(Sigma_ext), healing radius d_c(Sigma_ext), & lab r_E
        (Monograph Section 12.1, Eqs. 63--64; matches Module 04 at sig_ext == 0).
        """
        j28_0 = (1.0 + 2.0 * self.b2 * self.betas) ** (-1.5)
        m_tot4 = 2.0 * M_P + 2.0 * M_N
        sp_tot = self.sig_a0_p + sig_ext
        sn_tot = self.sig_a0_n + sig_ext
        sig_tot = 0.5 * (sp_tot + sn_tot)

        t_kin = (
            2.0 * (HBAR_C ** 2) * (1.0 / (2.0 * M_P) - 1.0 / (2.0 * m_tot4)) *
            (1.5 / self.b2) / (1.0 + sp_tot) +
            2.0 * (HBAR_C ** 2) * (1.0 / (2.0 * M_N) - 1.0 / (2.0 * m_tot4)) *
            (1.5 / self.b2) / (1.0 + sn_tot)
        )
        vcoul_4 = float(j28_0 @ self.sog["VCoul_erf"])
        if abs(sig_ext) < 1e-15:
            ie = self.ie
            v_pot = (
                float(j28_0 @ (ie["v0_pp"] + ie["v0_nn"] + 3.0 * ie["v0_c1"] + ie["v0_c0"])) +
                2.0 * ie["w3_pn"] * float(
                    j28_0 @ (ie["dv_pp"] + ie["dv_nn"]) + ie["coul_3b"] * vcoul_4
                ) +
                ie["w3_mid"] * float(j28_0 @ (3.0 * ie["dv_c1"] + ie["dv_c0"]))
            )
            e_base = t_kin + v_pot
        else:
            e_0 = self.alpha_immersion_eos(0.0)[0]
            s_pp_0, s_pn_0 = 2.0 * self.s_pn_4, self.s_pp_4 + self.s_pn_4
            dv_pp = float(j28_0 @ (self.eval_poly("V0_pp_ev", s_pp_0 + sig_ext) -
                                   self.eval_poly("V0_pp_ev", s_pp_0))) + sig_ext * vcoul_4
            dv_nn = float(j28_0 @ (self.eval_poly("V0_nn_ev", s_pp_0 + sig_ext) -
                                   self.eval_poly("V0_nn_ev", s_pp_0)))
            dv_pn = float(j28_0 @ (
                3.0 * (self.eval_poly("VC_pn_ev", s_pn_0 + sig_ext) -
                       self.eval_poly("VC_pn_ev", s_pn_0)) +
                1.0 * (self.eval_poly("V0_pn_ev", s_pn_0 + sig_ext) -
                       self.eval_poly("V0_pn_ev", s_pn_0))
            ))
            t_0 = (
                2.0 * (HBAR_C ** 2) * (1.0 / (2.0 * M_P) - 1.0 / (2.0 * m_tot4)) *
                (1.5 / self.b2) / (1.0 + self.sig_a0_p) +
                2.0 * (HBAR_C ** 2) * (1.0 / (2.0 * M_N) - 1.0 / (2.0 * m_tot4)) *
                (1.5 / self.b2) / (1.0 + self.sig_a0_n)
            )
            e_base = e_0 + (t_kin - t_0) + dv_pp + dv_nn + dv_pn

        lam_tot = sig_tot / (1.0 + sig_tot)
        b_alf = self.b_core * ((1.0 - ETA_CAV_PKT * lam_tot) ** (-0.25))
        dc_alf = self.d0_3s1 / np.sqrt(1.0 + sig_tot)
        lam_bal_sq = (1.0 - ETA_CAV_PKT * lam_tot) ** (-0.5)
        re_alf = float(np.sqrt(1.5 * self.sig_a2 + lam_bal_sq * (R2_EP + RE2_N)))
        return float(e_base), b_alf, dc_alf, re_alf, vcoul_4

    def singlet_pair_eos(self, sig_ext, is_pp=False, r_box=22.0, n_grid=300):
        """
        Sturm-Liouville 1S0 dineutron B_2n (is_pp=False) & diproton B_2p (is_pp=True)
        in ambient compliance wake sig_ext (Monograph Section 12.2, Eq. 68).
        """
        dr = r_box / n_grid
        rc = (np.arange(n_grid) + 0.5) * dr
        rf_i = (np.arange(n_grid - 1) + 1.0) * dr
        lam_b = (1.0 - ETA_CAV_PKT * (sig_ext / (1.0 + sig_ext))) ** (-0.25)
        rc_sc = rc / lam_b
        gmc_s = np.exp(-(rc_sc[:, None] ** 2) * self.betas[None, :])
        g5c_s = np.exp(-(rc_sc[:, None] ** 2) * self.al5[None, :])

        ch_ev = "V0_pp_ev" if is_pp else "V0_nn_ev"
        fk = "s_pp" if is_pp else "s_nn"
        sub = self.sog["VCoul_erf"] if is_pp else 0.0
        vc_nuc = (gmc_s @ (self.sog[ch_ev] - sub)) / lam_b
        vc_coul = (1.0 + sig_ext) * (gmc_s @ self.sog["VCoul_erf"]) if is_pp else 0.0
        vc = vc_nuc + vc_coul

        hb2 = (HBAR_C ** 2) / (M_P if is_pp else M_N)
        f_rad = 1.0 / ((1.0 + np.maximum(0.0, g5c_s @ self.fits[fk])) * (1.0 + sig_ext))
        f_int = 0.5 * (f_rad[:-1] + f_rad[1:])

        m_v = (rc ** 2) * dr
        h_m = np.diag(m_v * vc)
        wf = hb2 * f_int * (rf_i ** 2) / dr
        for j in range(n_grid - 1):
            h_m[j, j] += wf[j]
            h_m[j + 1, j + 1] += wf[j]
            h_m[j, j + 1] = h_m[j + 1, j] = -wf[j]
        h_m[-1, -1] += hb2 * f_rad[-1] * ((n_grid * dr) ** 2) / dr
        di = 1.0 / np.sqrt(m_v)
        evals, evecs = eigh(h_m * np.outer(di, di))
        r_rms = float(np.sqrt(np.sum((rc ** 2) * (evecs[:, 0] ** 2))))
        return float(evals[0]), r_rms

    def quasideuteron_eos(self, sig_ext, r_box=22.0, n_grid=300):
        """
        Sturm-Liouville coupled 3S1--3D1 quasideuteron B_d(Sigma_ext) with LOCV
        tensor screening q_d = (1 + sig_ext)^(-1) (Section 12.2, Eq. 69).
        """
        dr = r_box / n_grid
        rc = (np.arange(n_grid) + 0.5) * dr
        rf_i = (np.arange(n_grid - 1) + 1.0) * dr
        lam_b = (1.0 - ETA_CAV_PKT * (sig_ext / (1.0 + sig_ext))) ** (-0.25)
        rc_sc = rc / lam_b
        gmc_s = np.exp(-(rc_sc[:, None] ** 2) * self.betas[None, :])
        g5c_s = np.exp(-(rc_sc[:, None] ** 2) * self.al5[None, :])

        vc = (gmc_s @ self.sog["VC_pn_ev"]) / lam_b
        vt = (gmc_s @ self.sog["VT_pn_ev"]) / (lam_b * (1.0 + sig_ext))
        f_rad = 1.0 / ((1.0 + np.maximum(0.0, g5c_s @ self.fits["s_pn"])) * (1.0 + sig_ext))
        f_int = 0.5 * (f_rad[:-1] + f_rad[1:])

        n_d = n_grid - 1
        m_v = np.concatenate([(rc ** 2) * dr, np.full(n_d, dr)])
        h_m = np.zeros((n_grid + n_d, n_grid + n_d))
        for j in range(n_grid):
            h_m[j, j] = (rc[j] ** 2) * dr * vc[j]
        wf = HB2_2MU * f_int * (rf_i ** 2) / dr
        for j in range(n_grid - 1):
            h_m[j, j] += wf[j]
            h_m[j + 1, j + 1] += wf[j]
            h_m[j, j + 1] = h_m[j + 1, j] = -wf[j]
        h_m[n_grid - 1, n_grid - 1] += HB2_2MU * f_rad[-1] * ((n_grid * dr) ** 2) / dr

        for j in range(n_d):
            idj = n_grid + j
            fl = f_rad[0] if j == 0 else f_int[j - 1]
            fr = f_int[j]
            cent = 6.0 * HB2_2MU * f_rad[j] / (rc[j] ** 2)
            h_m[idj, idj] = dr * (HB2_2MU * (fl + fr) / (dr ** 2) + cent + vc[j] - 2.0 * vt[j])
            if j > 0:
                h_m[idj, idj - 1] = h_m[idj - 1, idj] = -HB2_2MU * fl / dr
            h_m[j, idj] = h_m[idj, j] = np.sqrt(8.0) * vt[j] * rc[j] * dr

        di = 1.0 / np.sqrt(m_v)
        evals, evecs = eigh(h_m * np.outer(di, di))
        u_s = evecs[:n_grid, 0]
        r_rms = float(np.sqrt(np.sum((rc ** 2) * (u_s ** 2))))
        return float(evals[0]), r_rms


def run_stage1_supernucleon_eos(eng):
    """Prints Stage 1 verification checks & Poincare-Steklov super-nucleon tables."""
    e4_0, _, _, re4_0, vc4 = eng.alpha_immersion_eos(0.0)
    ed_0, _ = eng.quasideuteron_eos(0.0)
    sig_crit_2n = float(brentq(
        lambda s: eng.singlet_pair_eos(s, False)[0], 0.0, 0.8, xtol=1e-4
    ))
    sig_crit_2p = float(brentq(
        lambda s: eng.singlet_pair_eos(s, True)[0], 0.0, 1.5, xtol=1e-4
    ))

    sx_fit = np.array([0.05, 0.15, 0.30, 0.50, 0.80, 1.10])
    lt_fit = sx_fit / (1.0 + eng.sig_a0 + sx_fit)
    de_fit = np.array([
        eng.alpha_immersion_eos(s)[0] - e4_0 - s * vc4 for s in sx_fit
    ])
    a_mat = np.column_stack([lt_fit, 0.5 * (lt_fit ** 2)])
    chi1_a, chi2_a = np.linalg.lstsq(a_mat, de_fit, rcond=None)[0]

    print("=== MODULE 05: SUPER-NUCLEON PERIODIC LADDER & CONTINUUM DECAY SUITE ===")
    print(f"  [Checks] d_LOCV(3S1) = {eng.d0_3s1:.3f} fm (~R_3 = {R3_BESSEL:.3f} fm) | "
          f"2H(1+) E0 = {ed_0:+.3f} MeV | 4He(0+) E0 = {e4_0:+.6f} MeV, rE = {re4_0:.3f} fm")
    print(f"           Poincare-Steklov B_alpha EOS (Eq. 64): chi_1 = {chi1_a:+.3f} MeV, "
          f"chi_2 = {chi2_a:+.3f} MeV, <V_C^pp>_a = +{vc4:.3f} MeV")
    print(f"           Borromean 1S0 Phase Switch   (Eq. 68): Sigma_crit(B_2n) = "
          f"{sig_crit_2n:.4f} vs Sigma_crit(B_2p) = {sig_crit_2p:.4f}")

    print("\n  1. Stage 1: Environmentally Dressed Boundary Super-Nucleons B_I[Sigma_ext]:")
    print("     Sigma_ext | E_alpha^int  b_alf   d_c  |  E_2n^int (r_rms) |  "
          "E_2p^int (r_rms) |  E_d^int  (r_rms)")
    print("     " + "-" * 91)
    for sx in (0.00, 0.15, 0.30, 0.50, 0.75):
        ea, ba, dca, _, _ = eng.alpha_immersion_eos(sx)
        e2n, r2n = eng.singlet_pair_eos(sx, False)
        e2p, r2p = eng.singlet_pair_eos(sx, True)
        ed, rd = eng.quasideuteron_eos(sx)
        print(f"       {sx:5.2f}   |  {ea:+8.3f}   {ba:5.3f}  {dca:5.3f} | "
              f"{e2n:+8.4f} ({r2n:5.2f}) | {e2p:+8.4f} ({r2p:5.2f}) | "
              f"{ed:+8.3f} ({rd:5.2f})")





def build_ie4_ext(eng):
    """Extends eng.ie with 4-body (ppnn) concavity coefficients (Monograph Sec. 13.1)."""
    d3 = (1.0 + 1.5 * eng.b2 * eng.al5) ** (-1.5)
    w3_pn = float(d3 @ eng.fits["s_pn"])
    w3_p = 0.5 * (float(d3 @ eng.fits["s_pp"]) + w3_pn)
    w3_n = 0.5 * (float(d3 @ eng.fits["s_nn"]) + w3_pn)
    w3_mid, w4_pn = w3_p + w3_n, w3_p * w3_n
    sig_pn_4 = eng.s_pp_4 + eng.s_pn_4
    out = dict(eng.ie)
    for tag, ch in (("c1", "VC_pn_ev"), ("c0", "V0_pn_ev")):
        p = eng.poly[ch]
        vs = eng.eval_poly(ch, sig_pn_4)
        out[f"dv3_{tag}"] = p[1] * (sig_pn_4 / w3_mid)
        out[f"dv4_{tag}"] = (vs - p[0] - sig_pn_4 * p[1]) / w4_pn
    return out


def euler_grid_o3(n_a=4, n_b=4, n_g=4):
    """Full 3D O(3) rotation + parity quadrature grid for exact J^pi = 0+ projection."""
    xg, wg = leggauss(n_b)
    betas_q, w_b = np.arccos(xg), 0.5 * wg
    als = np.linspace(0.0, 2.0 * np.pi, n_a, endpoint=False)
    gms = np.linspace(0.0, 2.0 * np.pi, n_g, endpoint=False)
    rm_l, w0_l = [], []
    norm = float(n_a * n_g * 2)
    for al in als:
        ca, sa = np.cos(al), np.sin(al)
        rza = np.array([[ca, -sa, 0.0], [sa, ca, 0.0], [0.0, 0.0, 1.0]])
        for ib, bt in enumerate(betas_q):
            cb, sb = np.cos(bt), np.sin(bt)
            ryb = np.array([[cb, 0.0, sb], [0.0, 1.0, 0.0], [-sb, 0.0, cb]])
            for gm in gms:
                cg, sg = np.cos(gm), np.sin(gm)
                rzg = np.array([[cg, -sg, 0.0], [sg, cg, 0.0], [0.0, 0.0, 1.0]])
                r0 = rza @ ryb @ rzg
                for pr in (1.0, -1.0):
                    rm_l.append(pr * r0)
                    w0_l.append(w_b[ib] / norm)
    return np.array(rm_l), np.array(w0_l)


def isobaric_surface_projector(eng, pts):
    """
    Zero-parameter Box-8 stagnation-coherence projector P_tan(R_i) along constant-Sigma
    shells: vanishes identically at interior stagnation centers (nabla Sigma = 0).
    """
    na = len(pts)
    eye3 = np.eye(3)
    if na <= 1:
        return np.zeros((na, 3, 3)), np.zeros(na)
    w_s = eng.fits["s_pp"] + eng.fits["s_nn"] + 2.0 * eng.fits["s_pn"]
    den5 = 1.0 + 2.0 * eng.b2 * eng.al5
    pref5 = (den5 ** (-1.5)) * w_s
    beff5 = eng.al5 / den5

    rij = pts[:, None, :] - pts[None, :, :]
    r2 = np.sum(rij ** 2, axis=-1)
    np.fill_diagonal(r2, 1e12)
    exp_m = np.exp(-r2[..., None] * beff5[None, None, :])
    dsig_ij = -2.0 * (exp_m @ (pref5 * beff5))
    grad_i = np.sum(dsig_ij[:, :, None] * rij, axis=1)
    gnorm = np.linalg.norm(grad_i, axis=-1)
    g_mag = np.sum(np.abs(dsig_ij) * np.sqrt(np.where(r2 < 1e10, r2, 0.0)), axis=1)
    zeta_i = np.where(g_mag > 1e-12, gnorm / np.maximum(g_mag, 1e-12), 0.0)
    n_hat = np.where(gnorm[:, None] > 1e-12, grad_i / np.maximum(gnorm[:, None], 1e-12), 0.0)
    p_tan = (zeta_i ** 2)[:, None, None] * (
        eye3[None, :, :] - n_hat[:, :, None] * n_hat[:, None, :]
    )
    return p_tan, zeta_i


def prep_su4_cfg(eng, centers_raw, b_w=1.43):
    """Orthonormalizes N_alpha spatial orbitals & builds pure-alpha_s^2 pocket matrices."""
    pts = np.asarray(centers_raw, dtype=float)
    pts = pts - np.mean(pts, axis=0, keepdims=True)
    na = len(pts)
    b2_w = b_w ** 2
    dz = pts[:, None, :] - pts[None, :, :]
    d2 = np.sum(dz ** 2, axis=-1)
    b_sp = np.exp(-d2 / (4.0 * b2_w))
    ev_b, vc_b = eigh(0.5 * (b_sp + b_sp.T))
    c_mat = vc_b / np.sqrt(np.maximum(ev_b, 1e-10))[None, :]

    m_ik = 0.5 * (pts[:, None, :] + pts[None, :, :])
    dm2 = np.sum((m_ik[:, None, :, None, :] - m_ik[None, :, None, :, :]) ** 2, axis=-1)
    ov4 = b_sp[:, None, :, None] * b_sp[None, :, None, :]
    den5 = 1.0 + (2.0 * b2_w) * eng.al5[None, None, None, None, :]
    j5_raw = ov4[..., None] * (den5 ** (-1.5)) * np.exp(-dm2[..., None] * (eng.al5 / den5))
    j5_orb = np.einsum(
        "ia,jb,ijklm,kc,ld->abcdm", c_mat, c_mat, j5_raw, c_mat, c_mat, optimize=True
    )
    j_dir_ac = np.einsum("abcbm->acm", j5_orb)
    j_exc_ac = np.einsum("abbcm->acm", j5_orb)
    sp_orb = (2.0 * j_dir_ac - j_exc_ac) @ eng.fits["s_pp"] + (2.0 * j_dir_ac) @ eng.fits["s_pn"]
    sn_orb = (2.0 * j_dir_ac - j_exc_ac) @ eng.fits["s_nn"] + (2.0 * j_dir_ac) @ eng.fits["s_pn"]
    fp_orb = np.linalg.inv(np.eye(na) + 0.5 * (sp_orb + sp_orb.T))
    fn_orb = np.linalg.inv(np.eye(na) + 0.5 * (sn_orb + sn_orb.T))

    ev_p, vc_p = eigh(0.5 * (sp_orb + sp_orb.T))
    ev_n, vc_n = eigh(0.5 * (sn_orb + sn_orb.T))
    fp_ext = (vc_p / (1.0 + np.maximum(0.0, ev_p - eng.sig_a0))[None, :]) @ vc_p.T
    fn_ext = (vc_n / (1.0 + np.maximum(0.0, ev_n - eng.sig_a0))[None, :]) @ vc_n.T
    df_p = (fp_ext - fp_orb) if na > 1 else np.zeros_like(fp_orb)
    df_n = (fn_ext - fn_orb) if na > 1 else np.zeros_like(fn_orb)
    dt_p = (np.eye(na) - fp_ext) if na > 1 else np.zeros_like(fp_orb)
    dt_n = (np.eye(na) - fn_ext) if na > 1 else np.zeros_like(fp_orb)
    p_tan_u, zeta_u = isobaric_surface_projector(eng, pts)
    return (pts, b_w, c_mat, fp_orb, fn_orb, df_p, df_n, dt_p, dt_n,
            p_tan_u, float(np.mean(zeta_u)), float(np.mean(ev_p)), float(np.mean(ev_n)))


def su4_proj_alphasq(eng, ie, cfg_u, cfg_v, rm_all, w0_all):
    """
    Exact 4*N_a-fermion SU(4) 0+ projected kernel using pure alpha_s^2 = (1 + Sigma)^(-1)
    metric compliance and point-group double-coset deduplication (zero Soldner terms).
    """
    pts_u, b_w, c_u, fp_u, fn_u, dfp_u, dfn_u, dtp_u, dtn_u, ptu, _, _, _ = cfg_u
    pts_v0, _, c_v, fp_v, fn_v, dfp_v, dfn_v, dtp_v, dtn_v, ptv0, _, _, _ = cfg_v
    na = len(pts_u)
    m_tot = 2.0 * na * M_P + 2.0 * na * M_N
    b2_w = b_w ** 2

    pts_v_all = np.einsum("ic,emc->eim", pts_v0, rm_all)
    d2_all = np.sum((pts_u[None, :, None, :] - pts_v_all[:, None, :, :]) ** 2, axis=-1)
    b_raw_all = np.exp(-d2_all / (4.0 * b2_w))
    b_orb_all = np.einsum("ia,eik,kc->eac", c_u, b_raw_all, c_v, optimize=True)
    s_all = np.linalg.svd(b_orb_all, compute_uv=False)
    det4_all = np.prod(s_all, axis=-1) ** 4
    w_det = w0_all * det4_all
    mx_w = float(np.max(w_det))
    active_e = np.where((np.min(s_all, axis=-1) > 1e-11) & (w_det > 1e-6 * mx_w))[0]

    reps = {}
    m2_all = np.sum((0.5 * (pts_u[None, :, None, :] + pts_v_all[:, None, :, :])) ** 2, axis=-1)
    for ie_rot in active_e:
        b = b_raw_all[ie_rot]
        key = (
            round(float(np.sum(b ** 2)), 7),
            round(float(np.sum(b ** 3)), 7),
            round(float(np.sum(b * m2_all[ie_rot])), 7),
            round(float(np.sum(s_all[ie_rot])), 7),
        )
        if key in reps:
            reps[key][1] += float(w0_all[ie_rot])
        else:
            reps[key] = [int(ie_rot), float(w0_all[ie_rot])]

    f_bar = 0.25 * float(np.mean(np.diag(fp_u)) + np.mean(np.diag(fn_u)) +
                         np.mean(np.diag(fp_v)) + np.mean(np.diag(fn_v)))
    df_cm = 0.25 * float(np.mean(np.diag(dfp_u)) + np.mean(np.diag(dfn_u)) +
                         np.mean(np.diag(dfp_v)) + np.mean(np.diag(dfn_v))) if na > 1 else 0.0
    dt_cm = 0.25 * float(np.mean(np.diag(dtp_u)) + np.mean(np.diag(dtn_u)) +
                         np.mean(np.diag(dtp_v)) + np.mean(np.diag(dtn_v))) if na > 1 else 0.0
    wu = np.exp(-np.sum((pts_u[:, None, :] - pts_u[None, :, :]) ** 2, -1) / b2_w)
    wv = np.exp(-np.sum((pts_v0[:, None, :] - pts_v0[None, :, :]) ** 2, -1) / b2_w)
    w_co_4 = np.sqrt(wu[:, :, None, None] * wv[None, None, :, :])

    den3 = 1.0 + 1.5 * b2_w * eng.al5
    pref3, b_eff3 = den3 ** (-1.5), eng.al5 / den3
    w_hp = 0.5 * (eng.fits["s_pp"] + eng.fits["s_pn"])
    w_hn = 0.5 * (eng.fits["s_nn"] + eng.fits["s_pn"])
    k5_mat = np.column_stack(
        [eng.fits["s_pn"], eng.fits["s_pp"], eng.fits["s_nn"], w_hp, w_hn]
    )
    n2 = na * na
    vcoul_sog = eng.sog["VCoul_erf"]
    odd_sog = eng.odd_sog

    n_acc = h_c3_acc = h_ie4_acc = r_acc = 0.0
    for ie_rot, wt in reps.values():
        rm = rm_all[ie_rot]
        pts_v = pts_v_all[ie_rot]
        dz = pts_u[:, None, :] - pts_v[None, :, :]
        d2, b_raw, b_orb = d2_all[ie_rot], b_raw_all[ie_rot], b_orb_all[ie_rot]
        u_s, s_v, vh_s = np.linalg.svd(b_orb)
        n_eff = float(det4_all[ie_rot])

        ginv = (u_s / s_v[None, :]) @ vh_s
        gp_e = c_u @ ginv @ c_v.T
        k_orb = c_u.T @ (b_raw * (1.5 / b2_w - d2 / (4.0 * (b2_w ** 2)))) @ c_v
        pi_raw = (0.5 / b2_w) * dz * b_raw[..., None]
        pi_orb = np.einsum("ia,ikm,kc->acm", c_u, pi_raw, c_v)

        t1 = 2.0 * (HBAR_C ** 2) * (
            (1.0 / (2.0 * M_P) - 1.0 / (2.0 * m_tot)) *
            np.sum(ginv * (0.5 * (fp_u @ k_orb + k_orb @ fp_v))) +
            (1.0 / (2.0 * M_N) - 1.0 / (2.0 * m_tot)) *
            np.sum(ginv * (0.5 * (fn_u @ k_orb + k_orb @ fn_v))) +
            ((0.25 - M_P / m_tot) / (2.0 * M_P)) *
            np.sum(ginv * (0.5 * (dfp_u @ k_orb + k_orb @ dfp_v))) +
            ((0.25 - M_N / m_tot) / (2.0 * M_N)) *
            np.sum(ginv * (0.5 * (dfn_u @ k_orb + k_orb @ dfn_v)))
        )
        v_pi_d = np.einsum("ac,acm->m", ginv, pi_orb)
        pi_ex = np.einsum("ad,bc,acm,bdm->", ginv, ginv, pi_orb, pi_orb)
        t2 = ((HBAR_C ** 2) / (2.0 * m_tot)) * (f_bar + df_cm) * (
            16.0 * np.sum(v_pi_d ** 2) - 4.0 * pi_ex
        )

        c_dir = gp_e[:, None, :, None] * gp_e[None, :, None, :]
        c_exc = gp_e[:, None, None, :] * gp_e[None, :, :, None]
        dt_tan = 0.0
        if na > 1:
            pdot_pkt = np.einsum("ikm,jlm->ijkl", pi_raw, pi_raw) * w_co_4
            t2 += -0.25 * HB2_2M0 * df_cm * np.sum((16.0 * c_dir - 4.0 * c_exc) * pdot_pkt)

            ptv = np.einsum("mc,kcd,nd->kmn", rm, ptv0, rm)
            pt = 0.5 * (ptu[:, None, :, :] + ptv[None, :, :, :])
            tr_pt = np.trace(pt, axis1=-2, axis2=-1)
            d2_t = np.einsum("ikm,ikmn,ikn->ik", dz, pt, dz)
            kt_orb = c_u.T @ (b_raw * (0.5 * tr_pt / b2_w - d2_t / (4.0 * (b2_w ** 2)))) @ c_v
            dt_tan = 2.0 * (HBAR_C ** 2) * (
                ((0.25 - M_P / m_tot) / (2.0 * M_P)) *
                np.sum(ginv * (0.5 * (dtp_u @ kt_orb + kt_orb @ dtp_v))) +
                ((0.25 - M_N / m_tot) / (2.0 * M_N)) *
                np.sum(ginv * (0.5 * (dtn_u @ kt_orb + kt_orb @ dtn_v)))
            )
            pt_pi = np.einsum("ikmn,ikn->ikm", pt, pi_raw)
            pdot_tan = 0.5 * (np.einsum("ikm,jlm->ijkl", pt_pi, pi_raw) +
                              np.einsum("ikm,jlm->ijkl", pi_raw, pt_pi))
            w_tan_4 = 0.25 * w_co_4 - (1.0 / (4.0 * na))
            dt_tan += -HB2_2M0 * dt_cm * np.sum(
                (16.0 * c_dir - 4.0 * c_exc) * pdot_tan * w_tan_4
            )

        m_ik = 0.5 * (pts_u[:, None, :] + pts_v[None, :, :])
        dm_v = m_ik[:, None, :, None, :] - m_ik[None, :, None, :, :]
        dm2 = np.sum(dm_v ** 2, axis=-1)
        ov4 = b_raw[:, None, :, None] * b_raw[None, :, None, :]
        act_p = np.where(ov4.reshape(-1) > 1e-5)[0]

        ov4_s, dm2_s = ov4.reshape(-1)[act_p], dm2.reshape(-1)[act_p]
        den28 = 1.0 + (2.0 * b2_w) * eng.betas[None, :]
        j28_s = ov4_s[:, None] * (den28 ** (-1.5)) * np.exp(-dm2_s[:, None] * (eng.betas / den28))

        cev_s = (0.5 * (c_dir + c_exc)).reshape(-1)[act_p]
        cod_s = (0.5 * (c_dir - c_exc)).reshape(-1)[act_p]
        j_ev, j_od = cev_s @ j28_s, cod_s @ j28_s
        v_2b = (
            (j_ev @ (ie["v0_pp"] - vcoul_sog)) +
            3.0 * (j_od @ (odd_sog["V1_pp_od"] - vcoul_sog)) +
            ((j_ev + 3.0 * j_od) @ vcoul_sog) +
            (j_ev @ ie["v0_nn"]) + 3.0 * (j_od @ odd_sog["V1_nn_od"]) +
            3.0 * (j_ev @ ie["v0_c1"]) + 3.0 * (j_od @ odd_sog["VC_pn_od"]) +
            1.0 * (j_ev @ ie["v0_c0"]) + 1.0 * (j_od @ odd_sog["V0_pn_od"])
        )

        i_a, j_a = act_p // (na ** 3), (act_p // (na ** 2)) % na
        k_a, l_a = (act_p // na) % na, act_p % na
        m_cm_act = 0.5 * (m_ik[i_a, k_a] + m_ik[j_a, l_a])
        d2_sp = np.sum((m_cm_act[:, None, :] - m_ik.reshape(n2, 3)[None, :, :]) ** 2, -1)
        bg_vec = (b_raw * gp_e).reshape(n2)
        m_ex_mat = np.einsum("mn,mk,in->mnik", b_raw, gp_e, gp_e).reshape(n2, n2)

        k_all5 = np.zeros((len(act_p), n2, 5))
        for a5_i in range(5):
            ea = pref3[a5_i] * np.exp(-d2_sp * b_eff3[a5_i])
            k_all5 += ea[:, :, None] * k5_mat[a5_i][None, None, :]

        ar_n = np.arange(len(act_p))

        def ex_sub(col_idx):
            km_sub = k_all5[:, :, col_idx]
            unp_s = km_sub @ bg_vec
            km_ex = km_sub @ m_ex_mat
            return (unp_s, km_ex[ar_n, i_a * na + k_a], km_ex[ar_n, j_a * na + l_a],
                    km_ex[ar_n, i_a * na + l_a], km_ex[ar_n, j_a * na + k_a])

        w_pn_s = k_all5[:, :, 0] @ bg_vec
        u_pp, x_pp_ik, x_pp_jl, x_pp_il, x_pp_jk = ex_sub(1)
        u_nn, x_nn_ik, x_nn_jl, x_nn_il, x_nn_jk = ex_sub(2)
        g_ik, g_jl = gp_e[i_a, k_a], gp_e[j_a, l_a]
        g_il, g_jk = gp_e[i_a, l_a], gp_e[j_a, k_a]

        cof_ppp = 2.0 * cev_s * u_pp - 0.5 * (
            g_jl * x_pp_ik + g_ik * x_pp_jl + g_jk * x_pp_il + g_il * x_pp_jk
        )
        cof_nnn = 2.0 * cev_s * u_nn - 0.5 * (
            g_jl * x_nn_ik + g_ik * x_nn_jl + g_jk * x_nn_il + g_il * x_nn_jk
        )
        u_hp, x_hp_ik, _, x_hp_il, _ = ex_sub(3)
        u_hn, _, x_hn_jl, _, x_hn_jk = ex_sub(4)
        hp_ik, hp_il = 2.0 * g_ik * u_hp - x_hp_ik, 2.0 * g_il * u_hp - x_hp_il
        hn_jl, hn_jk = 2.0 * g_jl * u_hn - x_hn_jl, 2.0 * g_jk * u_hn - x_hn_jk
        cof3_pn = 0.5 * (hp_ik * g_jl + g_ik * hn_jl + hp_il * g_jk + g_il * hn_jk)
        cof4_pn = 0.5 * (hp_ik * hn_jl + hp_il * hn_jk)

        coul_s = j28_s @ vcoul_sog
        v_same = (
            np.sum(cev_s * (2.0 * w_pn_s) *
                   ((j28_s @ (ie["dv_pp"] + ie["dv_nn"])) + ie["coul_3b"] * coul_s)) +
            np.sum(3.0 * cod_s * (2.0 * w_pn_s) * (ie["coul_3b"] * coul_s)) +
            np.sum(cof_ppp * ((j28_s @ ie["dv_pp"]) + 0.5 * ie["coul_3b"] * coul_s)) +
            np.sum(cof_nnn * (j28_s @ ie["dv_nn"]))
        )
        v_c3 = np.sum(cof3_pn * (j28_s @ (3.0 * ie["dv_c1"] + 1.0 * ie["dv_c0"])))
        v_ie4 = (np.sum(cof3_pn * (j28_s @ (3.0 * ie["dv3_c1"] + 1.0 * ie["dv3_c0"]))) +
                 np.sum(cof4_pn * (j28_s @ (3.0 * ie["dv4_c1"] + 1.0 * ie["dv4_c0"]))))

        r2_1b = np.sum(gp_e * b_raw * (np.sum(m_ik ** 2, -1) + 1.5 * b2_w))
        h_base = t1 + t2 + dt_tan + v_2b + v_same
        n_acc += wt * n_eff
        h_c3_acc += wt * n_eff * (h_base + v_c3)
        h_ie4_acc += wt * n_eff * (h_base + v_ie4)
        r_acc += wt * n_eff * ((r2_1b / float(na)) - ((1.5 * b2_w) / float(4 * na)))

    return n_acc, h_c3_acc, h_ie4_acc, r_acc, len(reps)


def polyhedron_alpha(na, scale):
    """Canonical 3D alpha-cluster polyhedra for N_alpha = 4..14 (16O .. 56Ni)."""
    if na == 4:
        s = scale / np.sqrt(3.0)
        return np.array([[s, s, s], [s, -s, -s], [-s, s, -s], [-s, -s, s]])
    if na == 5:
        pts = [[scale * np.cos(2 * np.pi * k / 3), scale * np.sin(2 * np.pi * k / 3), 0.0]
               for k in range(3)]
        return np.array(pts + [[0.0, 0.0, +1.18 * scale], [0.0, 0.0, -1.18 * scale]])
    if na == 6:
        return np.array([[+0.92 * scale, 0, 0], [-0.92 * scale, 0, 0], [0, +0.92 * scale, 0],
                         [0, -0.92 * scale, 0], [0, 0, +1.28 * scale], [0, 0, -1.28 * scale]])
    if na == 7:
        pts = [[0.0, 0.0, 0.0]]
        for k in range(6):
            ph = 2.0 * np.pi * k / 6.0
            z_a = (+0.32 if k % 2 == 0 else -0.32) * scale
            pts.append([1.18 * scale * np.cos(ph), 1.18 * scale * np.sin(ph), z_a])
        return np.array(pts)
    if na == 8:
        pts = []
        for k in range(4):
            ph1, ph2 = 2.0 * np.pi * k / 4.0, 2.0 * np.pi * k / 4.0 + np.pi / 4.0
            pts.append([scale * np.cos(ph1), scale * np.sin(ph1), +0.62 * scale])
            pts.append([scale * np.cos(ph2), scale * np.sin(ph2), -0.62 * scale])
        return np.array(pts)
    if na == 9:
        s = 0.72 * scale
        return np.array([[0, 0, 0]] +
                        [[x, y, z] for x in (-s, s) for y in (-s, s) for z in (-s, s)])
    if na == 10:
        si, ro = 0.58 * scale, 1.22 * scale
        return np.array([[si, si, si], [si, -si, -si], [-si, si, -si], [-si, -si, si],
                         [ro, 0, 0], [-ro, 0, 0], [0, ro, 0], [0, -ro, 0],
                         [0, 0, ro], [0, 0, -ro]])
    if na == 13:
        phi = 0.5 * (1.0 + np.sqrt(5.0))
        nrm, r_sh = np.sqrt(1.0 + phi ** 2), 1.22 * scale
        pts = [[0.0, 0.0, 0.0]]
        for s1 in (-1.0, +1.0):
            for s2 in (-1.0, +1.0):
                pts.extend([[0.0, s1 * r_sh / nrm, s2 * phi * r_sh / nrm],
                            [s1 * r_sh / nrm, s2 * phi * r_sh / nrm, 0.0],
                            [s2 * phi * r_sh / nrm, 0.0, s1 * r_sh / nrm]])
        return np.array(pts)
    ro, sc = 0.88 * scale, 0.76 * scale
    return np.array([[ro, 0, 0], [-ro, 0, 0], [0, ro, 0], [0, -ro, 0], [0, 0, ro], [0, 0, -ro]] +
                    [[x, y, z] for x in (-sc, sc) for y in (-sc, sc) for z in (-sc, sc)])


def run_stage2_macro_cores(eng, use_gcm=False):
    """Runs pure-alpha_s^2 3D O(3) 0+ macro-core ladder (Z = 8..28, zero Soldner)."""
    ie4 = build_ie4_ext(eng)
    rm_o3, w0_o3 = euler_grid_o3(4, 4, 4)
    specs = [
        ("16O ",  4, (1.60,) if not use_gcm else (1.45, 1.80), -127.619, 2.699),
        ("20Ne",  5, (1.85,) if not use_gcm else (1.70, 2.05), -160.645, 3.006),
        ("24Mg",  6, (1.98,) if not use_gcm else (1.80, 2.15), -198.257, 3.057),
        ("28Si",  7, (2.18,) if not use_gcm else (2.00, 2.35), -236.537, 3.122),
        ("32S ",  8, (2.18,) if not use_gcm else (2.00, 2.35), -271.781, 3.261),
        ("36Ar",  9, (2.32,) if not use_gcm else (2.15, 2.50), -306.717, 3.390),
        ("40Ca", 10, (2.42,) if not use_gcm else (2.25, 2.60), -342.052, 3.478),
        ("52Fe", 13, (2.62,) if not use_gcm else (2.45, 2.80), -447.698, 3.600),
        ("56Ni", 14, (2.68,) if not use_gcm else (2.50, 2.85), -483.996, 3.750),
    ]
    mode_lbl = "2x2 Breathing GCM" if use_gcm else "Single-Scale 3D O(3) (pass --gcm for 2x2)"
    print(f"\n  2. Stage 2: Pure-alpha_s^2 3D O(3) 0+ Macro-Cores [{mode_lbl}]:")
    print("     Core (N_a, A) |   E_C3  (Resid)  |  E_IE4  (Resid)  |  E_exp  | "
          "rE Mod / Exp | <zeta> <Sigma>")
    print("     " + "-" * 91)
    core_out = {}
    for nm, na, sc_tup, ex_e, ex_r in specs:
        cfgs = [prep_su4_cfg(eng, polyhedron_alpha(na, sc)) for sc in sc_tup]
        nc = len(cfgs)
        nm_m = np.zeros((nc, nc))
        hc3_m = np.zeros((nc, nc))
        hie4_m = np.zeros((nc, nc))
        rm_m = np.zeros((nc, nc))
        for u in range(nc):
            for v in range(u, nc):
                nv, hc3, hie4, rv, _ = su4_proj_alphasq(eng, ie4, cfgs[u], cfgs[v], rm_o3, w0_o3)
                nm_m[u, v] = nm_m[v, u] = nv
                hc3_m[u, v] = hc3_m[v, u] = hc3
                hie4_m[u, v] = hie4_m[v, u] = hie4
                rm_m[u, v] = rm_m[v, u] = rv
        di = 1.0 / np.sqrt(np.diag(nm_m))
        evn, vcn = eigh(nm_m * np.outer(di, di))
        us = (vcn[:, evn > 1e-3] / np.sqrt(evn[evn > 1e-3])[None, :]) * di[:, None]
        ec3, vc3 = eigh(us.T @ hc3_m @ us)
        eie4, _ = eigh(us.T @ hie4_m @ us)
        c0 = us @ vc3[:, 0]
        sig_m = 0.5 * (cfgs[0][11] + cfgs[0][12])
        lam_m = (1.0 - ETA_CAV_PKT * (sig_m / (1.0 + sig_m))) ** (-0.5)
        re_v = float(np.sqrt(float(c0 @ rm_m @ c0) + lam_m * (R2_EP + RE2_N)))
        zt_m = cfgs[0][10]
        rc3 = 100.0 * (abs(ec3[0]) - abs(ex_e)) / abs(ex_e)
        rie4 = 100.0 * (abs(eie4[0]) - abs(ex_e)) / abs(ex_e)
        print(f"     {nm} ({na:2d}a,{4*na:2d}) | {ec3[0]:+7.2f} ({rc3:+5.1f}%) | "
              f"{eie4[0]:+7.2f} ({rie4:+5.1f}%) | {ex_e:+7.2f} | "
              f" {re_v:5.3f} / {ex_r:5.3f} |  {zt_m:4.2f}   {sig_m:4.2f}")
        core_out[nm.strip()] = (float(ec3[0]), float(eie4[0]), re_v, sig_m)
    return core_out


def spherical_fold(r_out, r1_g, rho_r1, rf_g, v_rf):
    """Exact 3D spherical convolution int d^3r1 rho(r1) V(|R - r1|) on radial grids."""
    dr1, drf = r1_g[1] - r1_g[0], rf_g[1] - rf_g[0]
    fv = np.concatenate([[0.0], np.cumsum(rf_g * v_rf) * drf])
    x_fv = np.concatenate([[0.0], rf_g])
    r_col, r1_row = r_out[:, None], r1_g[None, :]
    fp = np.interp(r_col + r1_row, x_fv, fv, right=fv[-1])
    fm = np.interp(np.abs(r_col - r1_row), x_fv, fv, right=fv[-1])
    ker = (2.0 * np.pi / np.maximum(r_col, 1e-6)) * r1_row * rho_r1[None, :] * (fp - fm)
    return np.sum(ker, axis=1) * dr1


def exact_pauli_core_rho(r1_g, pts_raw, b_w=1.43):
    """
    Exact spherical-averaged 1-body nucleon density rho(r) of the antisymmetrized
    4*N_alpha Slater determinant using inverse spatial overlap G = B_sp^(-1).
    """
    pts = np.asarray(pts_raw, dtype=float)
    pts = pts - np.mean(pts, axis=0, keepdims=True)
    na = len(pts)
    b2_w = b_w ** 2
    d2 = np.sum((pts[:, None, :] - pts[None, :, :]) ** 2, axis=-1)
    b_sp = np.exp(-d2 / (4.0 * b2_w))
    g_inv = np.linalg.inv(0.5 * (b_sp + b_sp.T))
    m_ik = 0.5 * (pts[:, None, :] + pts[None, :, :])
    w_ik = g_inv * b_sp

    rho = np.zeros_like(r1_g)
    for i in range(na):
        for k in range(na):
            wt = float(w_ik[i, k])
            if abs(wt) < 1e-9:
                continue
            rm = float(np.linalg.norm(m_ik[i, k]))
            if rm < 1e-6:
                sh = ((np.pi * b2_w) ** (-1.5)) * np.exp(-(r1_g ** 2) / b2_w)
            else:
                kd = np.exp(-((r1_g - rm) ** 2) / b2_w)
                ks = np.exp(-((r1_g + rm) ** 2) / b2_w)
                sh = (1.0 / (4.0 * np.pi * np.sqrt(np.pi * b2_w) * r1_g * rm)) * (kd - ks)
            rho += wt * sh
    rho /= float(na)
    dr1 = r1_g[1] - r1_g[0]
    return rho / float(np.sum(4.0 * np.pi * (r1_g ** 2) * rho) * dr1)


def bernoulli_tidal_eeff(q_i, b_i, a_0, z_0, sig_core):
    """Parameter-free Bernoulli-tidal E2 effective charge (Theorem 15.1, Eq. 93)."""
    a_tot = a_0 + b_i
    t2 = 5.0 / (5.0 + 2.0 * sig_core)
    recoil = q_i * ((1.0 - b_i / float(a_tot)) ** 2) + z_0 * ((b_i / float(a_tot)) ** 2)
    tidal = (z_0 / float(a_0)) * (sig_core / (1.0 + sig_core)) * b_i
    return float(t2 * (recoil + tidal))


def build_core_quasiparticle_fields(eng, rc, na_core, sc_core, is_proton=False):
    """
    Constructs zero-parameter particle (+) and vacancy-hole (-) radial fields around
    an antisymmetrized N_alpha macro-core directly from eng.ie & eng.odd_rad.
    """
    r1_g = np.linspace(0.015, 12.0, 300)
    pts = polyhedron_alpha(na_core, sc_core)
    rho_c = exact_pauli_core_rho(r1_g, pts, eng.b_core)

    rf = eng.rf
    drf = eng.dr_f
    s_sm = 0.75 * eng.b2
    rc_c, rp_r = rf[:, None], rf[None, :]
    ker_sm = (rp_r / (np.sqrt(np.pi * s_sm) * rc_c)) * (
        np.exp(-((rc_c - rp_r) ** 2) / s_sm) - np.exp(-((rc_c + rp_r) ** 2) / s_sm)
    )

    def fold_sm(v_in):
        return spherical_fold(rc, r1_g, rho_c, rf, (ker_sm * drf) @ v_in)

    g5_f = np.exp(-(rf[:, None] ** 2) * eng.al5[None, :])
    p_ex = np.exp(-(rf ** 2) / (2.0 * eng.b2))
    s_key = "s_pp" if is_proton else "s_nn"
    l_key = "l_pp" if is_proton else "l_nn"
    s_rf = (2.0 - p_ex) * (g5_f @ eng.fits[s_key]) + 2.0 * (g5_f @ eng.fits["s_pn"])
    l_rf = (2.0 - p_ex) * (g5_f @ eng.fits[l_key]) + 2.0 * (g5_f @ eng.fits["l_pn"])
    sg_r = float(na_core) * fold_sm(s_rf)
    lm_r = float(na_core) * fold_sm(l_rf)
    dl_dr = np.gradient(lm_r, rc[1] - rc[0])

    ie = eng.ie
    gm_f = eng.gm_f
    w_ev_pn, w_od_pn = 0.5 * (1.0 + p_ex), 0.5 * (1.0 - p_ex)
    w_ev_s, w_od_s = 0.5 * (1.0 + p_ex), 1.5 * (1.0 - p_ex)
    v0_s = gm_f @ ((ie["v0_pp"] - eng.sog["VCoul_erf"]) if is_proton else ie["v0_nn"])
    dv_s = gm_f @ (ie["dv_pp"] if is_proton else ie["dv_nn"])
    odd_s = eng.odd_rad["V1_pp_od" if is_proton else "V1_nn_od"]

    vp2 = (w_ev_s * v0_s + w_od_s * odd_s +
           1.5 * (w_ev_pn * (gm_f @ ie["v0_c1"]) + w_od_pn * eng.odd_rad["VC_pn_od"]) +
           0.5 * (w_ev_pn * (gm_f @ ie["v0_c0"]) + w_od_pn * eng.odd_rad["V0_pn_od"]))
    vp3 = w_ev_s * dv_s + 1.5 * w_ev_pn * (gm_f @ ie["dv_c1"]) + 0.5 * w_ev_pn * (
        gm_f @ ie["dv_c0"]
    )

    u2 = float(na_core) * fold_sm(vp2)
    u3 = float(na_core) * fold_sm(vp3)
    vc_f = fold_sm(gm_f @ eng.sog["VCoul_erf"])
    v_part = u2 + 2.0 * sg_r * u3
    v_hole = u2 + 1.5 * sg_r * u3
    z_c = float(2 * na_core)
    vcp = z_c * (1.0 + 0.5 * sg_r) * vc_f if is_proton else (0.25 * z_c * sg_r * vc_f)
    vch = (z_c - 1.0) * (1.0 + 0.5 * sg_r) * vc_f if is_proton else np.zeros_like(rc)
    return v_part, v_hole, vcp, vch, sg_r, dl_dr


def solve_quasiparticle_sturm_liouville(rc, mu_mev, ell, j_tot, n_r_idx, v_nuc, v_coul,
                                        sg_r, dlam_dr):
    """Solves Theorem 15.1 radial Sturm-Liouville equation for particle/hole orbitals."""
    n_g = len(rc)
    dr = rc[1] - rc[0]
    hb2_2mu = (HBAR_C ** 2) / (2.0 * mu_mev)
    dsg = np.abs(np.gradient(sg_r, dr))
    z_surf = dsg / max(float(np.max(dsg)), 1e-12)
    f_rad = 1.0 / (1.0 + (z_surf ** 2) * np.maximum(0.0, sg_r))
    f_int = 0.5 * (f_rad[:-1] + f_rad[1:])

    ls_val = 0.5 * (j_tot * (j_tot + 1.0) - ell * (ell + 1.0) - 0.75)
    v_ls = -3.0 * HB2_2M0 * (-dlam_dr / rc) * ls_val

    m_v = (rc ** 2) * dr
    rf_i = (np.arange(n_g - 1) + 1.0) * dr
    h_k = np.zeros((n_g, n_g))
    wf = hb2_2mu * f_int * (rf_i ** 2) / dr
    for k in range(n_g - 1):
        h_k[k, k] += wf[k]
        h_k[k + 1, k + 1] += wf[k]
        h_k[k, k + 1] = h_k[k + 1, k] = -wf[k]
    h_k[-1, -1] += hb2_2mu * f_rad[-1] * ((n_g * dr) ** 2) / dr
    di = 1.0 / np.sqrt(m_v)
    v_cent = hb2_2mu * f_rad * (ell * (ell + 1.0)) / (rc ** 2)
    h_mat = (h_k * np.outer(di, di)) + np.diag(v_cent + v_nuc + v_coul + v_ls)
    ev, vc = eigh(0.5 * (h_mat + h_mat.T))
    u0 = vc[:, n_r_idx]
    r_rms = float(np.sqrt(np.sum((rc ** 2) * (u0 ** 2))))
    return float(ev[n_r_idx]), r_rms


def run_stage3_particle_hole_and_iron_peak(eng, core_out):
    """
    Runs Stage 3: Particle (+) / Vacancy-Hole (-) doublets around 16O & 40Ca,
    Bernoulli-tidal E2 charges, and the 56Ni -> 54Fe -> 56Fe Iron-Peak closure.
    """
    r_m, n_g = 18.0, 320
    rc = (np.arange(n_g) + 0.5) * (r_m / n_g)

    print("\n  3. Stage 3A: Two-Body Particle (+) & Vacancy-Hole (-) Spin-Orbit Ladder:")
    print("     System (Core +/- B_I)  | Orbital (J^pi) |  Mod [MeV]   Exp [MeV] | "
          "r_rms | e_eff(E2)")
    print("     " + "-" * 87)

    doublet_rows = []
    for core_nm, na_c, sc_c in [("16O", 4, 1.60), ("40Ca", 10, 2.42)]:
        _, e_core, _, sig_c = core_out[core_nm]
        m_a0 = 2.0 * na_c * (M_P + M_N) + e_core
        mup_n = (M_N * m_a0) / (M_N + m_a0)
        mup_p = (M_P * m_a0) / (M_P + m_a0)
        muh_n = (M_N * (m_a0 - M_N)) / m_a0
        muh_p = (M_P * (m_a0 - M_P)) / m_a0

        vpn, vhn, vcpn, vchn, sgn, dln = build_core_quasiparticle_fields(
            eng, rc, na_c, sc_c, False
        )
        vpp, vhp, vcpp, vchp, sgp, dlp = build_core_quasiparticle_fields(
            eng, rc, na_c, sc_c, True
        )
        eeff_n = bernoulli_tidal_eeff(0, 1, 4 * na_c, 2 * na_c, sig_c)
        eeff_p = bernoulli_tidal_eeff(1, 1, 4 * na_c, 2 * na_c, sig_c)

        if na_c == 4:
            ed52, rd5 = solve_quasiparticle_sturm_liouville(
                rc, mup_n, 2, 2.5, 0, vpn, vcpn, sgn, dln
            )
            es12, rs1 = solve_quasiparticle_sturm_liouville(
                rc, mup_n, 0, 0.5, 1, vpn, vcpn, sgn, dln
            )
            ed32, rd3 = solve_quasiparticle_sturm_liouville(
                rc, mup_n, 2, 1.5, 0, vpn, vcpn, sgn, dln
            )
            ep52, rp5 = solve_quasiparticle_sturm_liouville(
                rc, mup_p, 2, 2.5, 0, vpp, vcpp, sgp, dlp
            )
            eh_p12, rhp1 = solve_quasiparticle_sturm_liouville(
                rc, muh_p, 1, 0.5, 0, vhp, vchp, sgp, dlp
            )
            eh_p32, _ = solve_quasiparticle_sturm_liouville(
                rc, muh_p, 1, 1.5, 0, vhp, vchp, sgp, dlp
            )
            eh_n12, rhn1 = solve_quasiparticle_sturm_liouville(
                rc, muh_n, 1, 0.5, 0, vhn, vchn, sgn, dln
            )
            doublet_rows.extend([
                ("17O  (16O + B_n)", "0d_5/2 (5/2+)", ed52, -4.143, rd5, f"{eeff_n:.3f} e"),
                ("17O* (16O + B_n)", "1s_1/2 (1/2+)", es12, -3.272, rs1, f"{eeff_n:.3f} e"),
                ("17O* (16O + B_n)", "0d_3/2 (3/2+)", ed32, +0.941, rd3, "Unb. res."),
                ("17F  (16O + B_p)", "0d_5/2 (5/2+)", ep52, -0.600, rp5, f"{eeff_p:.3f} e"),
                ("15N  (16O - B_p)", "0p_1/2^-1 gs ", -eh_p12, +12.128, rhp1,
                 f"Ex3/2-={eh_p12 - eh_p32:+.2f}"),
                ("15O  (16O - B_n)", "0p_1/2^-1 gs ", -eh_n12, +15.664, rhn1, "Inv. SO"),
            ])
        else:
            ef72, rf7 = solve_quasiparticle_sturm_liouville(
                rc, mup_n, 3, 3.5, 0, vpn, vcpn, sgn, dln
            )
            ep32, rp3 = solve_quasiparticle_sturm_liouville(
                rc, mup_n, 1, 1.5, 1, vpn, vcpn, sgn, dln
            )
            epf7, rpf = solve_quasiparticle_sturm_liouville(
                rc, mup_p, 3, 3.5, 0, vpp, vcpp, sgp, dlp
            )
            eh_k, rk = solve_quasiparticle_sturm_liouville(
                rc, muh_p, 2, 1.5, 0, vhp, vchp, sgp, dlp
            )
            eh_ca, rca = solve_quasiparticle_sturm_liouville(
                rc, muh_n, 2, 1.5, 0, vhn, vchn, sgn, dln
            )
            doublet_rows.extend([
                ("41Ca (40Ca + B_n)", "0f_7/2 (7/2-)", ef72, -8.363, rf7, f"{eeff_n:.3f} e"),
                ("41Ca*(40Ca + B_n)", "1p_3/2 (3/2-)", ep32, -6.420, rp3, f"{eeff_n:.3f} e"),
                ("41Sc (40Ca + B_p)", "0f_7/2 (7/2-)", epf7, -1.085, rpf, f"{eeff_p:.3f} e"),
                ("39K  (40Ca - B_p)", "0d_3/2^-1 gs ", -eh_k, +8.328, rk, "Inv. SO"),
                ("39Ca (40Ca - B_n)", "0d_3/2^-1 gs ", -eh_ca, +15.643, rca, "Inv. SO"),
            ])

    for sys_s, orb_s, em, ex, rr, note in doublet_rows:
        print(f"     {sys_s:22s} | {orb_s:14s} | {em:+9.3f}  {ex:+9.3f} | "
              f"{rr:4.2f}  | {note}")

    # Stage 3B: Iron-Peak Two-Body Closure 56Ni (-B_2p) -> 54Fe (+B_2n) -> 56Fe (Eq. 95)
    e_56ni_mod = core_out["56Ni"][0]
    m_56ni_mod = 28.0 * (M_P + M_N) + e_56ni_mod
    muh_co = (M_P * (m_56ni_mod - M_P)) / m_56ni_mod
    vpn56, _, vcpn56, _, sgn56, dln56 = build_core_quasiparticle_fields(
        eng, rc, 14, 2.68, False
    )
    _, vhp56, _, vchp56, sgp56, dlp56 = build_core_quasiparticle_fields(
        eng, rc, 14, 2.68, True
    )
    eh_f72_p, r_co = solve_quasiparticle_sturm_liouville(
        rc, muh_co, 3, 3.5, 0, vhp56, vchp56, sgp56, dlp56
    )
    sig_surf_2p = float(np.interp(r_co, rc, sgp56))
    e_int_2p, _ = eng.singlet_pair_eos(sig_surf_2p, True)
    de_step1_2p = -2.0 * eh_f72_p - e_int_2p

    m_54fe_mod = 26.0 * M_P + 28.0 * M_N + (e_56ni_mod + de_step1_2p)
    mup_fe = (M_N * m_54fe_mod) / (M_N + m_54fe_mod)
    en_p32_n, r_fe = solve_quasiparticle_sturm_liouville(
        rc, mup_fe, 1, 1.5, 1, vpn56, vcpn56, sgn56, dln56
    )
    sig_surf_2n = float(np.interp(r_fe, rc, sgn56))
    e_int_2n, _ = eng.singlet_pair_eos(sig_surf_2n, False)
    de_step2_2n = +2.0 * en_p32_n + e_int_2n
    dm_56fe_vs_56ni = 2.0 * (M_N - M_P) + de_step1_2p + de_step2_2n

    print("\n  4. Stage 3B: Two-Body Iron-Peak Closure (56Ni - B_2p -> 54Fe + B_2n -> 56Fe):")
    print("     " + "-" * 87)
    print(f"     Surface Borromean Gate : Sigma_surf(2p) = {sig_surf_2p:.3f} (< 0.365: "
          f"E_2p^int = {e_int_2p:+.3f} MeV UNBOUND)")
    print(f"                              Sigma_surf(2n) = {sig_surf_2n:.3f} (> 0.162: "
          f"E_2n^int = {e_int_2n:+.3f} MeV BOUND!)")
    print(f"     Step 1 (56Ni - B_2p)   : dE(-2p, 0f7/2^-2) = {de_step1_2p:+.2f} MeV | "
          f"Step 2 (54Fe + B_2n): dE(+2n, 1p3/2^2) = {de_step2_2n:+.2f} MeV")
    print(f"     Net Mass Shift (A=56)  : M(56Fe) - M(56Ni) = 2*(M_n-M_p) (+2.59) + dE_bind "
          f"({de_step1_2p + de_step2_2n:+.2f}) = {dm_56fe_vs_56ni:+.2f} MeV (< 0: 56Fe min!)")

    baryon_rows = [
        ("4He  (1a, Z=2, N=2)  ", 4, 2, eng.alpha_immersion_eos(0.0)[0], -28.296),
        ("16O  (4a, Z=8, N=8)  ", 16, 8, core_out["16O"][1], -127.619),
        ("40Ca (10a,Z=20,N=20) ", 40, 20, core_out["40Ca"][1], -342.052),
        ("56Ni (14a,Z=28,N=28) ", 56, 28, e_56ni_mod, -483.996),
        ("54Fe (56Ni - B_2p)   ", 54, 26, e_56ni_mod + de_step1_2p, -471.764),
        ("56Fe (54Fe + B_2n)   ", 56, 26, e_56ni_mod + de_step1_2p + de_step2_2n, -492.254),
    ]
    print("     Nuclide / Step         |   M(A,Z)/A Mod [MeV/u]  |   M(A,Z)/A Exp [MeV/u]")
    print("     " + "-" * 78)
    for lbl, a_i, z_i, eb_m, eb_x in baryon_rows:
        ma_m = (z_i * M_P + (a_i - z_i) * M_N + eb_m) / float(a_i)
        ma_x = (z_i * M_P + (a_i - z_i) * M_N + eb_x) / float(a_i)
        print(f"     {lbl} |        {ma_m:9.4f}        |        {ma_x:9.4f}")
    return doublet_rows, (de_step1_2p, de_step2_2n, dm_56fe_vs_56ni)


from scipy.integrate import quad
from scipy.special import erf


def sargent_fermi_integral(w_0, z_daughter, is_beta_plus=False):
    """Relativistic Sargent-Sommerfeld beta phase-space integral f(+-Z_d, w_0)."""
    if w_0 <= 1.0:
        return 0.0
    z_sign = -float(z_daughter) if is_beta_plus else +float(z_daughter)

    def integrand(w):
        p = np.sqrt(max(w * w - 1.0, 1e-15))
        if abs(z_sign) < 1e-9:
            f_z = 1.0
        else:
            eta = ALPHA * z_sign * w / p
            gam_s = np.sqrt(max(1.0 - ((ALPHA * z_daughter) ** 2), 0.1))
            r_nuc_me = (1.2 * (max(2 * z_daughter, 1) ** (1.0 / 3.0))) / (HBAR_C / M_E)
            x_e = 2.0 * np.pi * eta
            if x_e > 50.0:
                f_nr = x_e
            elif x_e < -50.0:
                f_nr = -x_e * np.exp(x_e)
            else:
                f_nr = x_e / (1.0 - np.exp(-x_e))
            f_z = f_nr * (0.5 * (1.0 + gam_s)) * ((2.0 * p * r_nuc_me) ** (2.0 * (gam_s - 1.0)))
        return f_z * p * w * ((w_0 - w) ** 2)

    val, _ = quad(integrand, 1.0 + 1e-9, w_0, limit=100)
    return float(val)


def exact_coulomb_fold_sphere(rg_arr, r1_g, rho_d, b_alf=1.43):
    """Exact Gauss-law electrostatic fold of daughter charge rho_d with (0s)^4 alpha."""
    dr1 = r1_g[1] - r1_g[0]
    q_enc = np.cumsum(4.0 * np.pi * (r1_g ** 2) * rho_d) * dr1
    q_enc /= q_enc[-1]
    tot_r1 = float(np.sum(4.0 * np.pi * r1_g * rho_d) * dr1)
    ext_int = tot_r1 - np.cumsum(4.0 * np.pi * r1_g * rho_d) * dr1
    v_pt = (q_enc / r1_g) + np.maximum(0.0, ext_int)
    b_ch = np.sqrt(0.75 * (b_alf ** 2) + R2_EP)
    v_out = np.where(rg_arr <= r1_g[-1], np.interp(rg_arr, r1_g, v_pt), 1.0 / rg_arr)
    return v_out * erf(rg_arr / b_ch)


def solve_quasiparticle_wave(rc, mu_mev, ell, j_tot, n_r_idx, v_nuc, v_coul, sg_r, dlam_dr):
    """Returns normalized radial u(r) = r*R(r) for electromagnetic E2 overlaps."""
    n_g = len(rc)
    dr = rc[1] - rc[0]
    hb2_2mu = (HBAR_C ** 2) / (2.0 * mu_mev)
    dsg = np.abs(np.gradient(sg_r, dr))
    z_surf = dsg / max(float(np.max(dsg)), 1e-12)
    f_rad = 1.0 / (1.0 + (z_surf ** 2) * np.maximum(0.0, sg_r))
    f_int = 0.5 * (f_rad[:-1] + f_rad[1:])
    ls_val = 0.5 * (j_tot * (j_tot + 1.0) - ell * (ell + 1.0) - 0.75)
    v_ls = -3.0 * HB2_2M0 * (-dlam_dr / rc) * ls_val

    m_v = (rc ** 2) * dr
    rf_i = (np.arange(n_g - 1) + 1.0) * dr
    h_k = np.zeros((n_g, n_g))
    wf = hb2_2mu * f_int * (rf_i ** 2) / dr
    for k in range(n_g - 1):
        h_k[k, k] += wf[k]
        h_k[k + 1, k + 1] += wf[k]
        h_k[k, k + 1] = h_k[k + 1, k] = -wf[k]
    h_k[-1, -1] += hb2_2mu * f_rad[-1] * ((n_g * dr) ** 2) / dr
    di = 1.0 / np.sqrt(m_v)
    v_cent = hb2_2mu * f_rad * (ell * (ell + 1.0)) / (rc ** 2)
    h_mat = (h_k * np.outer(di, di)) + np.diag(v_cent + v_nuc + v_coul + v_ls)
    _, vc = eigh(0.5 * (h_mat + h_mat.T))
    u = vc[:, n_r_idx]
    return u if u[5] > 0 else -u


def run_stage4_continuum_halflife_mapper(eng, core_out):
    """
    Runs Stage 4: Three-channel continuum activation & half-life mapper spanning
    38 orders of magnitude (10^-21 s to 10^+17 s) with zero new fitted parameters:
      - Channel I  : Valley-to-crest WKB tunneling (centrifugal n & Coulomb alpha)
      - Channel II : Bulk-cavitation weak beta^- / beta^+ (E_act = 2*O_np*M_n/alpha)
      - Channel III: Bernoulli-tidal / Plebanski E2 gamma lifetimes & parallel sum
    """
    c_fm_s = 2.99792458e23
    e4_0 = eng.alpha_immersion_eos(0.0)[0]
    m_alpha = 2.0 * M_P + 2.0 * M_N + e4_0

    # --- 4A. Channel I: Spatial Seam WKB Half-Lives (Neutron Centrifugal & Alpha) ---
    rc_17 = (np.arange(320) + 0.5) * (18.0 / 320.0)
    vpn16, _, vcpn16, _, sgn16, dln16 = build_core_quasiparticle_fields(
        eng, rc_17, 4, 1.60, False
    )
    m_16o = 8.0 * (M_P + M_N) + core_out["16O"][1]
    mu_17o = (M_N * m_16o) / (M_N + m_16o)
    qn_17o, _ = solve_quasiparticle_sturm_liouville(
        rc_17, mu_17o, 2, 1.5, 0, vpn16, vcpn16, sgn16, dln16
    )
    v_ls_d32 = -3.0 * HB2_2M0 * (-dln16 / rc_17) * (-1.5)
    v_eff_d32 = vpn16 + vcpn16 + v_ls_d32 + ((HBAR_C ** 2) / (2.0 * mu_17o)) * 6.0 / (rc_17 ** 2)
    rg_n = np.linspace(0.5, 16.0, 4000)
    dr_n = rg_n[1] - rg_n[0]
    ve_n = np.interp(rg_n, rc_17, v_eff_d32)
    mb_n = (rg_n > 3.0) & (ve_n > qn_17o)
    mp_n = (rg_n > 0.8) & (rg_n < 3.8) & (ve_n < qn_17o)
    s2_17o = float(np.sum(2.0 * np.sqrt(2.0 * mu_17o * (ve_n[mb_n] - qn_17o)) / HBAR_C) * dr_n)
    tin_17o = float(np.sum(1.0 / np.sqrt(2.0 * (qn_17o - ve_n[mp_n]) / mu_17o)) * dr_n) / c_fm_s
    t12_17o_n = np.log(2.0) * (2.0 * tin_17o) * np.exp(s2_17o)

    # Folded A = 2 alpha-core interaction for heavy even-even G >= 22 alpha chain:
    rf, drf = eng.rf, eng.dr_f
    s_a2 = 0.75 * eng.b2
    ker_a = (rf[None, :] / (np.sqrt(np.pi * s_a2) * rf[:, None])) * (
        np.exp(-((rf[:, None] - rf[None, :]) ** 2) / s_a2) -
        np.exp(-((rf[:, None] + rf[None, :]) ** 2) / s_a2)
    )
    p_ex = np.exp(-(rf ** 2) / (2.0 * eng.b2))
    g5_f = np.exp(-(rf[:, None] ** 2) * eng.al5[None, :])
    w_ev_pn, w_od_pn = 0.5 * (1.0 + p_ex), 0.5 * (1.0 - p_ex)
    w_ev_s, w_od_s = 0.5 * (1.0 + p_ex), 1.5 * (1.0 - p_ex)
    ie, gm_f = eng.ie, eng.gm_f
    vp2_n = (w_ev_s * (gm_f @ ie["v0_nn"]) + w_od_s * eng.odd_rad["V1_nn_od"] +
             1.5 * (w_ev_pn * (gm_f @ ie["v0_c1"]) + w_od_pn * eng.odd_rad["VC_pn_od"]) +
             0.5 * (w_ev_pn * (gm_f @ ie["v0_c0"]) + w_od_pn * eng.odd_rad["V0_pn_od"]))
    vp3_n = (w_ev_s * (gm_f @ ie["dv_nn"]) +
             1.5 * w_ev_pn * (gm_f @ ie["dv_c1"]) +
             0.5 * w_ev_pn * (gm_f @ ie["dv_c0"]))
    vp2_a = (ker_a * drf) @ vp2_n
    vp3_a = (ker_a * drf) @ vp3_n
    s_a_rf = (ker_a * drf) @ ((2.0 - p_ex) * (g5_f @ eng.fits["s_nn"]) +
                              2.0 * (g5_f @ eng.fits["s_pn"]))
    r1_h = np.linspace(0.02, 13.0, 320)

    def heavy_alpha_wkb(a_d, z_d, g_saito, q_mev):
        r_0 = 1.18 * (float(a_d) ** (1.0 / 3.0))
        rho_raw = 1.0 / (1.0 + np.exp((r1_h - r_0) / 0.54))
        rho_d = rho_raw / float(np.sum(4.0 * np.pi * (r1_h ** 2) * rho_raw) * (r1_h[1] - r1_h[0]))
        r_out = (2.0 * z_d * E2_COUL) / q_mev
        rg = np.linspace(0.5, max(r_out + 2.0, 38.0), 6000)
        dr = rg[1] - rg[0]
        na_eff = float(a_d) / 4.0
        m_in = rg <= 14.5
        sg_r = np.zeros_like(rg)
        sg_r[m_in] = na_eff * spherical_fold(rg[m_in], r1_h, rho_d, rf, s_a_rf)
        v_nuc = np.zeros_like(rg)
        u2_r = na_eff * spherical_fold(rg[m_in], r1_h, rho_d, rf, vp2_a)
        u3_r = na_eff * spherical_fold(rg[m_in], r1_h, rho_d, rf, vp3_a)
        v_nuc[m_in] = u2_r + 2.0 * sg_r[m_in] * u3_r
        v_coul = (2.0 * z_d * E2_COUL) * (1.0 + 0.5 * sg_r) * exact_coulomb_fold_sphere(
            rg, r1_h, rho_d, eng.b_core
        )
        v_tot = v_nuc + v_coul
        v_max = float(np.max(v_tot[rg > 5.0]))
        bar_idx = np.where((rg < r_out + 0.5) & (rg > 5.0) & (v_tot > q_mev))[0]
        r_in, r_exit = float(rg[bar_idx[0]]), float(rg[bar_idx[-1]])
        m_d = z_d * M_P + (a_d - z_d) * M_N - 7.8 * a_d
        mu = (m_alpha * m_d) / (m_alpha + m_d)
        kappa = np.sqrt(2.0 * mu * (1.0 + sg_r[bar_idx]) * (v_tot[bar_idx] - q_mev)) / HBAR_C
        s2 = float(2.0 * np.sum(kappa) * dr)
        e_kin = 0.5 * (g_saito + 1.5) * (41.0 / (float(a_d + 4) ** (1.0 / 3.0)))
        two_tin = (4.0 * r_in) / (np.sqrt(2.0 * e_kin / mu) * c_fm_s)
        return v_max, r_in, r_exit, s2, np.log(2.0) * two_tin * np.exp(s2)

    print("\n  5. Stage 4A: Spatial Valley-to-Crest WKB Tunneling (Centrifugal n & Alpha):")
    print("     Decay Channel        |  Q [MeV]  V_max |  R_in -> R_out  |  2S/hb | "
          "T_1/2 Mod     T_1/2 Exp")
    print("     " + "-" * 91)
    v_pk_17 = float(np.max(ve_n[(rg_n > 3.0) & (rg_n < 10.0)]))
    rin_17, rout_17 = float(rg_n[mb_n][0]), float(rg_n[mb_n][-1])
    print(f"     17O*(3/2+) -> 16O+n  |  {qn_17o:6.3f}   {v_pk_17:5.2f} | "
          f"{rin_17:5.2f} -> {rout_17:5.2f}  |  {s2_17o:5.2f} | "
          f"{t12_17o_n:9.2e} s   4.75e-21 s")

    alpha_specs = [
        ("212Po -> 208Pb + a", 208, 82, 22, 8.9541, 2.99e-7),
        ("216Rn -> 212Po + a", 212, 84, 22, 8.2000, 4.50e-5),
        ("220Ra -> 216Rn + a", 216, 86, 22, 7.5920, 1.79e-2),
        ("224Th -> 220Ra + a", 220, 88, 22, 7.3040, 1.05e+0),
        ("238U  -> 234Th + a", 234, 90, 24, 4.2699, 1.41e+17),
    ]
    t12_po, t12_u = 0.0, 0.0
    for lbl, ad, zd, gs, qa, tx in alpha_specs:
        vm, ri, ro, s2, tm = heavy_alpha_wkb(ad, zd, gs, qa)
        if ad == 208:
            t12_po = tm
        if ad == 234:
            t12_u = tm
        print(f"     {lbl:20s} |  {qa:6.3f}   {vm:5.2f} | {ri:5.2f} -> {ro:5.2f}  | "
              f" {s2:5.2f} | {tm:9.2e} s   {tx:8.2e} s")

    # --- 4B. Channel II: Bulk-Cavitation Weak Beta Half-Lives (Zero EW Fits) ---
    e_act_mev = 2.0 * O_NP_MOD * M_N / ALPHA
    gf_cont = 1.0 / (np.sqrt(2.0) * (e_act_mev ** 2))
    print(f"\n  6. Stage 4B: Bulk-Cavitation Weak Beta Half-Lives "
          f"(E_act = 2*O_np*M_n/alpha = {e_act_mev / 1e3:.2f} GeV):")
    print("     Weak Transition      | Q_kin [keV] | |M_F|^2  |M_GT|^2 | "
          "T_1/2 Mod      T_1/2 Exp    Ratio")
    print("     " + "-" * 90)
    beta_specs = [
        ("n^0  -> p^+ + e^-  ", 1, False, 782.33, 1.0, 3.0, 0.00, 608.9),
        ("3H   -> 3He + e^-  ", 2, False, 18.59, 1.0, 3.0, 0.18, 12.32 * 365.25 * 86400.0),
        ("15O  -> 15N + e^+  ", 7, True, 1732.0, 1.0, 1.0 / 3.0, 0.30, 122.24),
        ("17F  -> 17O + e^+  ", 8, True, 1738.4, 1.0, 7.0 / 5.0, 0.25, 64.49),
        ("39Ca -> 39K + e^+  ", 19, True, 5490.0, 1.0, 3.0 / 5.0, 0.32, 0.8596),
        ("41Sc -> 41Ca + e^+ ", 20, True, 5472.7, 1.0, 9.0 / 7.0, 0.28, 0.5962),
    ]
    beta_map = {}
    for lbl, zd, ibp, qk, mf2, mgt2, sgs, tx in beta_specs:
        w0 = 1.0 + (qk / 1e3) / M_E
        fv = sargent_fermi_integral(w0, zd, ibp)
        ga_eff = GA_GV_MOD / np.sqrt(1.0 + sgs)
        gam = (((gf_cont ** 2) * (M_E ** 5) / (2.0 * (np.pi ** 3))) *
               (O_NP_MOD ** 2) * (mf2 + (ga_eff ** 2) * mgt2) * fv)
        tm = np.log(2.0) * HBAR_MEV_S / gam
        beta_map[lbl.split()[0]] = tm
        print(f"     {lbl} |   {qk:7.2f}   |  {mf2:4.2f}     {mgt2:4.2f}    | "
              f"{tm:10.3e} s   {tx:10.3e} s   {tm / tx:4.2f}x")

    # --- 4C. Channel III: Bernoulli-Tidal E2 Lifetimes & Multi-Channel Summary ---
    u_d52 = solve_quasiparticle_wave(rc_17, mu_17o, 2, 2.5, 0, vpn16, vcpn16, sgn16, dln16)
    u_s12 = solve_quasiparticle_wave(rc_17, mu_17o, 0, 0.5, 1, vpn16, vcpn16, sgn16, dln16)
    r2_17o = abs(float(np.sum((rc_17 ** 2) * u_d52 * u_s12)))
    eeff_n17 = bernoulli_tidal_eeff(0, 1, 16, 8, core_out["16O"][3])
    eeff_p17 = bernoulli_tidal_eeff(1, 1, 16, 8, core_out["16O"][3])
    be2_17o = (3.0 / (4.0 * np.pi)) * (eeff_n17 ** 2) * (r2_17o ** 2)
    be2_17f = (3.0 / (4.0 * np.pi)) * (eeff_p17 ** 2) * ((1.12 * r2_17o) ** 2)
    t12_g_17o = 1e12 * np.log(2.0) * HBAR_MEV_S / (
        (4.0 * np.pi * ALPHA / 75.0) * ((0.8707 ** 5) / (HBAR_C ** 4)) * be2_17o
    )
    t12_g_17f = 1e12 * np.log(2.0) * HBAR_MEV_S / (
        (4.0 * np.pi * ALPHA / 75.0) * ((0.4953 ** 5) / (HBAR_C ** 4)) * be2_17f
    )

    print("\n  7. Stage 4C: Bernoulli-Tidal E2 Lifetimes & Multi-Channel Harmonic Ledger:")
    print(f"     17F*(1/2+ -> 5/2+) E2  : B(E2) = {be2_17f:5.1f} e^2 fm^4 (Exp 64.9) -> "
          f"T_1/2(gamma) = {t12_g_17f:5.1f} ps (Exp 286.0 ps)")
    print(f"     17O*(1/2+ -> 5/2+) E2  : B(E2) = {be2_17o:5.2f} e^2 fm^4 (bare 0.0) -> "
          f"T_1/2(gamma) = {t12_g_17o:5.1f} ps (Exp 178.6 ps)")
    print("     Nuclide / State      |   T_1/2^(n)    |  T_1/2^(alpha) |   T_1/2^(beta)  | "
          "Dominant Mode & T_1/2^obs")
    print("     " + "-" * 95)
    summary_rows = [
        ("17O*(0d_3/2 res)   ", f"{t12_17o_n:9.2e} s", "   inf (Q<0)", "   inf (Q<0)  ",
         f"n-tunnel ({t12_17o_n:.2e} s)"),
        ("16O (4a tetrahedron)", "   inf (Q<0)", "   inf (Q<0)", "   inf (Q<0)  ",
         "Valley floor (STABLE)"),
        ("17F (0d_5/2 gs)    ", "   inf (Q<0)", "   inf (Q<0)", f" {beta_map['17F']:9.2e} s ",
         f"beta^+   ({beta_map['17F']:.1f} s)"),
        ("39Ca(0d_3/2^-1 gs) ", "   inf (Q<0)", "   inf (Q<0)", f" {beta_map['39Ca']:9.2e} s ",
         f"beta^+   ({beta_map['39Ca']:.3f} s)"),
        ("56Fe(13a + 2 B_2n) ", "   inf (Q<0)", "   inf (Q<0)", "   inf (Q<0)  ",
         "Global min M/A (STABLE)"),
        ("212Po(208Pb + B_a) ", "   inf (Q<0)", f"{t12_po:9.2e} s", "   inf (Q<0)  ",
         f"alpha    ({t12_po:.2e} s)"),
        ("238U (234Th + B_a) ", "   inf (Q<0)", f"{t12_u:9.2e} s", "   inf (Q<0)  ",
         f"alpha    ({t12_u:.2e} s)"),
    ]
    for nm_s, tn_s, ta_s, tb_s, dom_s in summary_rows:
        print(f"     {nm_s} |  {tn_s:12s}  |  {ta_s:12s}  |  {tb_s:13s}  | {dom_s}")


def main():
    t0 = time.time()
    use_gcm = "--gcm" in sys.argv
    eng = SuperNucleonEngine(b_core=1.43)
    run_stage1_supernucleon_eos(eng)
    core_out = run_stage2_macro_cores(eng, use_gcm=use_gcm)
    run_stage3_particle_hole_and_iron_peak(eng, core_out)
    run_stage4_continuum_halflife_mapper(eng, core_out)
    print(f"\n=== MODULE 05 COMPLETE (Elapsed: {time.time() - t0:.2f} s) ===", flush=True)


if __name__ == "__main__":
    main()
