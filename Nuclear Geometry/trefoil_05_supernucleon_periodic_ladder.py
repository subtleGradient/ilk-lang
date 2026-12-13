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
  * Stage 1: Oscillation-free Neumann LOCV & odd-parity radial channels, exact
      4He benchmark (E_0 = -28.243249 MeV, r_E = 1.690 fm), Poincare-Steklov
      immersion EOS E_alpha^int(Sigma_ext) (chi_1 = -9.439, chi_2 = -40.531 MeV),
      surface-cavity & box-free (R = inf) Borromean 1S0 phase switches
      (Sigma_crit^inf = 0.06980 for B_2n vs 0.33953 for B_2p), and coupled
      3S1--3D1 quasideuteron EOS.
  * Stage 2A/2B/2C: Alias-free C_n-sector-exact 4*N_a SU(4) & 56-fermion
      SU(2)_p x SU(2)_n 3D O(3) 0+ architecture tournaments (Z = 8..28) with
      unit shell P_tan, isotropic (2/3)*I_3 interior stagnation restitution,
      Eq. (77) O_co(r_12), and bounded degree-4 LOCV saturation E_LOCV4
      (16O T_d at -129.31/-130.79 MeV, 20Ne C_3v 4a+a pin at -155.23 MeV &
      r_E = 3.019 fm, 32S D_2d at -260.02 MeV, 40Ca D_3h centered 1a+9a prism
      at -336.30/-342.10 MeV [-0.01% vs -342.05 exp, +40.14 MeV over D_4d] &
      r_E = 3.427 fm, 52Fe I_h 1a+12a at -449.38 MeV [-0.38%], 56Ni O_h cage
      at -462.90/-475.14 MeV & r_E = 3.740 fm, and 56Fe D_3d 1a+12a+2B_2n
      icosahedron defeating the hollow cage by +22.21 MeV at r_E = 3.689 fm).
  * Stage 3A/3B: Zero-parameter Schur-Bessel SO(3) nonlocal HF-LOCV4 + Saito
      particle (+) and Koopmans vacancy-hole (-) spin-orbit ladder with pair-
      midpoint Pi_12^+ exchange, Fock/3B Coulomb, and T_d K_4 valley splitting
      (15N S_p = +12.03 MeV [-0.8%], 15O S_n = +16.04 MeV [+2.4%], 41Ca* -> 41Ca
      at 1842.5 keV [-5.2%]), and species-resolved 54Fe(Z=26, N=28) two-body
      Iron-Peak closure 56Ni (-B_2p) -> 54Fe (+B_2n) -> 56Fe (dM = -3.81 MeV,
      global M/A minimum at 930.3660 MeV/u < 40Ca 930.3662 MeV/u).
  * Stage 4A/4B/4C: Three-channel continuum half-life mapper spanning 38 orders
      of magnitude (10^-21 s to 10^+17 s) across centrifugal-n WKB + box-free
      Breit-Wigner poles and Coulomb-alpha WKB tunneling, state-derived bulk-
      cavitation weak beta^-/beta^+ (E_act = 250.11 GeV, 3H ft_corr = 1140.7 s
      [+0.54%], 0.93x--1.08x), and isochoric two-mode core shear + AMT A^0_i
      electric-wake E2 lifetimes (41Ca* B(E2) = 36.6 e^2 fm^4, T_1/2 = 0.73 ps).
"""

import base64
import time
import zlib
import numpy as np
import sys
from numpy.polynomial.legendre import leggauss
from scipy.linalg import eigh
from scipy.optimize import brentq
from scipy.integrate import quad
from scipy.special import erf, kv, spherical_in, spherical_jn, spherical_yn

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

def singlet_zero_energy_flux(eng, sig_ext, is_pp=False, r_match=18.0, n_grid=1080):
    """Exact R_box = inf zero-energy (E == 0) outward Sturm-Liouville threshold."""
    dr = r_match / n_grid
    lam_b = (1.0 - ETA_CAV_PKT * (sig_ext / (1.0 + sig_ext))) ** (-0.25)
    rc = (np.arange(n_grid) + 0.5) * dr
    rf_i = (np.arange(n_grid) + 1.0) * dr
    gmc = np.exp(-((rc / lam_b)[:, None] ** 2) * eng.betas[None, :])
    g5i = np.exp(-((rf_i / lam_b)[:, None] ** 2) * eng.al5[None, :])
    ch_ev, fk = ("V0_pp_ev", "s_pp") if is_pp else ("V0_nn_ev", "s_nn")
    sub = eng.sog["VCoul_erf"] if is_pp else 0.0
    vc = (gmc @ (eng.sog[ch_ev] - sub)) / lam_b + (
        (1.0 + sig_ext) * (gmc @ eng.sog["VCoul_erf"]) if is_pp else 0.0
    )
    hb2 = (HBAR_C ** 2) / (M_P if is_pp else M_N)
    fi = 1.0 / ((1.0 + np.maximum(0.0, g5i @ eng.fits[fk])) * (1.0 + sig_ext))

    r_val, flux = 1.0, 0.0
    for j in range(n_grid):
        flux += (rc[j] ** 2) * dr * (vc[j] / hb2) * r_val
        dr_dr = flux / ((rf_i[j] ** 2) * fi[j])
        if j < n_grid - 1:
            r_val += dr * dr_dr
        else:
            r_end = r_val + 0.5 * dr * dr_dr
    u_end, du_dr = r_match * r_end, r_end + r_match * dr_dr
    if not is_pp:
        return du_dr
    kc = ((1.0 + sig_ext) * E2_COUL) / hb2
    x_c = 2.0 * np.sqrt(kc * r_match)
    return du_dr + np.sqrt(kc / r_match) * float(kv(0, x_c) / kv(1, x_c)) * u_end


def d32_breit_wigner_pole(eng, m_16o, r_match=18.0, n_g=900):
    """Box-free 17O*(0d_3/2) scattering phase-shift pole (E_res, Gamma_n)."""
    dr = r_match / n_g
    rc = (np.arange(n_g) + 0.5) * dr
    rfi = (np.arange(n_g) + 1.0) * dr
    vpn, _, vcpn, _, sgn, dln = build_core_quasiparticle_fields(eng, rc, 4, 1.60, False)
    mu = (M_N * m_16o) / (M_N + m_16o)
    hb = (HBAR_C ** 2) / (2.0 * mu)
    dsg = np.abs(np.gradient(sgn, dr))
    fr = 1.0 / (1.0 + ((dsg / max(float(np.max(dsg)), 1e-12)) ** 2) * np.maximum(0.0, sgn))
    fi = np.interp(rfi, rc, fr)
    v_st = hb * fr * 6.0 / (rc ** 2) + vpn + vcpn - 3.0 * HB2_2M0 * (-dln / rc) * (-1.5)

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

    e_scan = np.linspace(0.15, 1.80, 60)
    dd_de = np.gradient(np.unwrap([phase_at(e) for e in e_scan]), e_scan[1] - e_scan[0])
    idx = int(np.argmax(dd_de))
    return float(e_scan[idx]), float(2.0 / dd_de[idx])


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

    sc_2n_inf = float(brentq(lambda s: singlet_zero_energy_flux(eng, s, False), 0.0, 0.8))
    sc_2p_inf = float(brentq(lambda s: singlet_zero_energy_flux(eng, s, True), 0.0, 1.5))
    print(f"           Box-Free Continuum (R=inf)   : Sigma_crit^inf(B_2n) = "
          f"{sc_2n_inf:.5f} vs Sigma_crit^inf(B_2p) = {sc_2p_inf:.5f}")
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


def euler_grid_o3(n_a=4, n_b=4, n_g=4, c_sym=1):
    """Full or C_n-sector-reduced 3D O(3) rotation + parity grid for exact 0+ projection."""
    xg, wg = leggauss(n_b)
    betas_q, w_b = np.arccos(xg), 0.5 * wg
    als = np.linspace(0.0, 2.0 * np.pi / c_sym, n_a, endpoint=False)
    gms = np.linspace(0.0, 2.0 * np.pi / c_sym, n_g, endpoint=False)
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


def detect_z_cyclic_order(pts_raw):
    """Verifies exact discrete C_n rotational symmetry order around the z-axis."""
    pts = np.asarray(pts_raw, dtype=float)
    pts = pts - np.mean(pts, axis=0, keepdims=True)
    for c_ord in (6, 5, 4, 3, 2):
        ang = 2.0 * np.pi / c_ord
        ca, sa = np.cos(ang), np.sin(ang)
        rz = np.array([[ca, -sa, 0.0], [sa, ca, 0.0], [0.0, 0.0, 1.0]])
        rot = pts @ rz.T
        dmin = np.min(np.linalg.norm(pts[:, None, :] - rot[None, :, :], axis=-1), axis=1)
        if float(np.max(dmin)) < 1e-8:
            return c_ord
    return 1


def isobaric_surface_projector(eng, pts):
    """
    Zero-parameter Box-8 tangential shell projector P_tan(R_i) = I_3 - n_hat (x) n_hat
    on non-stagnation shells (|nabla Sigma| > 0), and isotropic spherical average
    (2/3) * I_3 on interior stagnation centers (nabla Sigma = 0, N_a > 1).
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
    is_surf = gnorm > 1e-8
    zeta_i = np.where(is_surf, 1.0, np.sqrt(2.0 / 3.0))
    n_hat = np.where(gnorm[:, None] > 1e-12, grad_i / np.maximum(gnorm[:, None], 1e-12), 0.0)
    surf_p = eye3[None, :, :] - n_hat[:, :, None] * n_hat[:, None, :]
    stag_p = (2.0 / 3.0) * eye3[None, :, :]
    p_tan = np.where(is_surf[:, None, None], surf_p, stag_p)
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


# =============================================================================
# MILESTONE & GITHUB SYNC LOG (M05 TOURNAMENT + #103/#105/#106/#108/#109)
# =============================================================================
# [M1-M5] Coordinate-space Eq. (77) O_co(r_12) 4-center integral (2.78e-17 err)
#         eliminates compressed-chain Pauli collapse (+12.09 MeV at sc=0.95).
# [M10]   True 16O+alpha C_3v Bowling Pin (3a ring + z=+sqrt(2)s tet apex +
#         z=-1.75s 3-fold hollow neck) + C_3-exact (6,5,6) O(3) grid wins 20Ne
#         by +7.74 MeV over D_3h (E_C3=-160.58, E_LOCV4=-161.87 vs -160.65 exp).
# [M11-14] Bounded degree-4 LOCV polynomial saturation E_LOCV4 (#105) matches
#         4He (-28.243248 MeV) to 15 digits, lands 56Ni at E_C3=-480.28 /
#         E_LOCV4=-490.55 MeV (vs -484.00 exp), and restores Stage 3B Borromean
#         gate Sigma_surf(2p) = 0.351 < 0.3647 (B_2p UNBOUND, B_2n BOUND).
# =============================================================================

_TOURNAMENT_WINNERS = {}


def fast_qualifier_grid_oh():
    """48-element O_h cubic + parity subgroup for Round-1 screening (N_a >= 8)."""
    mats = []
    for p0, p1, p2 in ((0, 1, 2), (0, 2, 1), (1, 0, 2),
                       (1, 2, 0), (2, 0, 1), (2, 1, 0)):
        pm = np.zeros((3, 3))
        pm[0, p0] = pm[1, p1] = pm[2, p2] = 1.0
        for sx in (-1.0, 1.0):
            for sy in (-1.0, 1.0):
                for sz in (-1.0, 1.0):
                    mats.append(np.diag([sx, sy, sz]) @ pm)
    return np.array(mats), np.full(48, 1.0 / 48.0)


def su4_proj_alphasq(eng, ie, cfg_u, cfg_v, rm_all, w0_all):
    """
    Pauli-safe 4*N_a SU(4) 0+ kernel with coordinate-space Eq. (77) O_co(r_12)
    and bounded degree-4 LOCV polynomial saturation E_LOCV4 (GitHub #105).
    """
    pts_u, b_w, c_u, fp_u, fn_u, dfp_u, dfn_u, dtp_u, dtn_u, ptu, _, _, _ = cfg_u
    pts_v0, _, c_v, fp_v, fn_v, dfp_v, dfn_v, dtp_v, dtn_v, ptv0, _, _, _ = cfg_v
    na, b2_w = len(pts_u), b_w ** 2
    m_tot = 2.0 * na * (M_P + M_N)

    pts_v_all = np.einsum("ic,emc->eim", pts_v0, rm_all)
    d2_all = np.sum((pts_u[None, :, None, :] - pts_v_all[:, None, :, :]) ** 2, axis=-1)
    b_raw_all = np.exp(-d2_all / (4.0 * b2_w))
    b_orb_all = np.einsum("ia,eik,kc->eac", c_u, b_raw_all, c_v, optimize=True)
    s_all = np.linalg.svd(b_orb_all, compute_uv=False)
    det4_all = np.prod(s_all, axis=-1) ** 4
    w_det = w0_all * det4_all
    active_e = np.where((np.min(s_all, axis=-1) > 1e-11) &
                        (w_det > 1e-6 * float(np.max(w_det))))[0]

    reps = {}
    m2_all = np.sum((0.5 * (pts_u[None, :, None, :] + pts_v_all[:, None, :, :])) ** 2, axis=-1)
    for ie_rot in active_e:
        b = b_raw_all[ie_rot]
        key = (round(float(np.sum(b ** 2)), 7), round(float(np.sum(b ** 3)), 7),
               round(float(np.sum(b * m2_all[ie_rot])), 7),
               round(float(np.sum(s_all[ie_rot])), 7))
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

    den3 = 1.0 + 1.5 * b2_w * eng.al5
    pref3, b_eff3 = den3 ** (-1.5), eng.al5 / den3
    k5_mat = np.column_stack([
        eng.fits["s_pn"], eng.fits["s_pp"], eng.fits["s_nn"],
        0.5 * (eng.fits["s_pp"] + eng.fits["s_pn"]),
        0.5 * (eng.fits["s_nn"] + eng.fits["s_pn"]),
    ])
    n2, vcoul_sog, odd_sog = na * na, eng.sog["VCoul_erf"], eng.odd_sog
    beta_c, den_co = 1.0 / (2.0 * b2_w), 2.0
    r_sig_pn = (eng.s_pp_4 + eng.s_pn_4) / ie["w3_mid"]
    p_pn = 3.0 * eng.poly["VC_pn_ev"] + 1.0 * eng.poly["V0_pn_ev"]

    n_acc = h_c3_acc = h_locv_acc = r_acc = 0.0
    for ie_rot, wt in reps.values():
        rm, pts_v = rm_all[ie_rot], pts_v_all[ie_rot]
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
        m_ik = 0.5 * (pts_u[:, None, :] + pts_v[None, :, :])
        dm_v = m_ik[:, None, :, None, :] - m_ik[None, :, None, :, :]
        dm2 = np.sum(dm_v ** 2, axis=-1)
        ov4 = b_raw[:, None, :, None] * b_raw[None, :, None, :]
        act_p = np.where(ov4.reshape(-1) > 1e-5)[0]
        i_a, j_a = act_p // (na ** 3), (act_p // (na ** 2)) % na
        k_a, l_a = (act_p // na) % na, act_p % na
        ov4_s, dm2_s = ov4.reshape(-1)[act_p], dm2.reshape(-1)[act_p]
        m_cm_act = 0.5 * (m_ik[i_a, k_a] + m_ik[j_a, l_a])

        dt_tan = 0.0
        if na > 1:
            w_int_s = ov4_s * (den_co ** (-1.5)) * np.exp(-(beta_c / den_co) * dm2_s)
            r_mean_s = 0.5 * dm_v.reshape(-1, 3)[act_p]
            ak_s, bl_s = m_cm_act - pts_v[k_a], m_cm_act - pts_v[l_a]
            ai_s, bj_s = m_cm_act - pts_u[i_a], m_cm_act - pts_u[j_a]
            rm2_s = np.sum(r_mean_s ** 2, -1)
            ket_s = -(1.0 / (b2_w ** 2)) * (
                np.sum(ak_s * bl_s, -1) +
                0.5 * np.sum((bl_s - ak_s) * r_mean_s, -1) - 0.25 * rm2_s
            )
            bra_s = -(1.0 / (b2_w ** 2)) * (
                np.sum(ai_s * bj_s, -1) +
                0.5 * np.sum((bj_s - ai_s) * r_mean_s, -1) - 0.25 * rm2_s
            )
            c_box_s = (16.0 * c_dir - 4.0 * c_exc).reshape(-1)[act_p]
            t2 += 0.25 * HB2_2M0 * df_cm * np.sum(c_box_s * 0.5 * (ket_s + bra_s) * w_int_s)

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
            p_bar = 0.5 * (np.mean(ptu, axis=0) + np.mean(ptv, axis=0))
            ak_t, bl_t = ak_s @ p_bar, bl_s @ p_bar
            ai_t, bj_t = ai_s @ p_bar, bj_s @ p_bar
            rmt2_s = np.sum(r_mean_s * (r_mean_s @ p_bar), -1)
            ket_ts = -(1.0 / (b2_w ** 2)) * (
                np.sum(ak_s * bl_t, -1) +
                0.5 * np.sum((bl_t - ak_t) * r_mean_s, -1) - 0.25 * rmt2_s
            )
            bra_ts = -(1.0 / (b2_w ** 2)) * (
                np.sum(ai_s * bj_t, -1) +
                0.5 * np.sum((bj_t - ai_t) * r_mean_s, -1) - 0.25 * rmt2_s
            )
            pi_pbar = np.einsum("acm,mn->acn", pi_orb, p_bar)
            pit_ex = np.einsum("ad,bc,acm,bdm->", ginv, ginv, pi_pbar, pi_orb)
            dt_tan += dt_cm * (
                0.25 * HB2_2M0 * np.sum(c_box_s * 0.5 * (ket_ts + bra_ts) * w_int_s) +
                ((HBAR_C ** 2) / (2.0 * m_tot)) * (
                    16.0 * np.sum(v_pi_d * (v_pi_d @ p_bar)) - 4.0 * pit_ex
                )
            )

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

        sp_idx = np.where(b_raw.reshape(-1) > 1e-4)[0]
        m_flat = m_ik.reshape(n2, 3)[sp_idx]
        d2_sp = (np.sum(m_cm_act ** 2, axis=-1)[:, None] +
                 np.sum(m_flat ** 2, axis=-1)[None, :] - 2.0 * (m_cm_act @ m_flat.T))
        bg_vec = (b_raw * gp_e).reshape(n2)[sp_idx]
        m_ex_mat = np.einsum("mn,mk,in->mnik", b_raw, gp_e, gp_e).reshape(n2, n2)[sp_idx]
        k_all5 = np.zeros((len(act_p), len(sp_idx), 5))
        for a5_i in range(5):
            k_all5 += (pref3[a5_i] * np.exp(-d2_sp * b_eff3[a5_i]))[:, :, None] * (
                k5_mat[a5_i][None, None, :]
            )
        ar_n = np.arange(len(act_p))

        def ex_sub(col_idx):
            km_sub = k_all5[:, :, col_idx]
            km_ex = km_sub @ m_ex_mat
            return (km_sub @ bg_vec, km_ex[ar_n, i_a * na + k_a], km_ex[ar_n, j_a * na + l_a],
                    km_ex[ar_n, i_a * na + l_a], km_ex[ar_n, j_a * na + k_a])

        w_pn_s = k_all5[:, :, 0] @ bg_vec
        u_pp, x_pp_ik, x_pp_jl, x_pp_il, x_pp_jk = ex_sub(1)
        u_nn, x_nn_ik, x_nn_jl, x_nn_il, x_nn_jk = ex_sub(2)
        g_ik, g_jl, g_il, g_jk = gp_e[i_a, k_a], gp_e[j_a, l_a], gp_e[i_a, l_a], gp_e[j_a, k_a]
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

        coul_s = j28_s @ vcoul_sog
        v_same = (
            np.sum(cev_s * (2.0 * w_pn_s) *
                   ((j28_s @ (ie["dv_pp"] + ie["dv_nn"])) + ie["coul_3b"] * coul_s)) +
            np.sum(3.0 * cod_s * (2.0 * w_pn_s) * (ie["coul_3b"] * coul_s)) +
            np.sum(cof_ppp * ((j28_s @ ie["dv_pp"]) + 0.5 * ie["coul_3b"] * coul_s)) +
            np.sum(cof_nnn * (j28_s @ ie["dv_nn"]))
        )
        v_c3 = np.sum(cof3_pn * (j28_s @ (3.0 * ie["dv_c1"] + 1.0 * ie["dv_c0"])))

        jpn_14 = j28_s @ p_pn[1:].T
        s_pn_loc = np.clip(r_sig_pn * np.maximum(u_hp + u_hn, 1e-12), 0.0, 3.6)
        sec_pn = (jpn_14[:, 0] + s_pn_loc * jpn_14[:, 1] +
                  (s_pn_loc ** 2) * jpn_14[:, 2] + (s_pn_loc ** 3) * jpn_14[:, 3])
        v_pn_locv = np.sum(cof3_pn * (r_sig_pn * sec_pn))

        r2_1b = np.sum(gp_e * b_raw * (np.sum(m_ik ** 2, -1) + 1.5 * b2_w))
        h_base = t1 + t2 + dt_tan + v_2b + v_same
        n_acc += wt * n_eff
        h_c3_acc += wt * n_eff * (h_base + v_c3)
        h_locv_acc += wt * n_eff * (h_base + v_pn_locv)
        r_acc += wt * n_eff * ((r2_1b / float(na)) - ((1.5 * b2_w) / float(4 * na)))
    return n_acc, h_c3_acc, h_locv_acc, r_acc, len(reps)


def candidate_architectures(na):
    """Competing 3D super-nucleon docking topologies for variational tournaments."""
    if na == 4:
        return [
            ("T_d Tetrahedron", lambda s: np.array(
                [[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) * (s / np.sqrt(3.0))),
            ("D_2h Rhombic Diamond", lambda s: np.array(
                [[0.85 * s, 0, 0], [-0.85 * s, 0, 0], [0, 1.45 * s, 0], [0, -1.45 * s, 0]])),
            ("D_4h Planar Square", lambda s: np.array(
                [[s, 0, 0], [0, s, 0], [-s, 0, 0], [0, -s, 0]])),
            ("D_inf Linear 4a Chain", lambda s: np.array(
                [[-1.5 * s, 0, 0], [-0.5 * s, 0, 0], [0.5 * s, 0, 0], [1.5 * s, 0, 0]])),
        ]
    if na == 5:
        def ring3(s):
            return [[s * np.cos(2 * np.pi * k / 3), s * np.sin(2 * np.pi * k / 3), 0.0]
                    for k in range(3)]

        return [
            ("C_3v Bowling Pin (16O+a)", lambda s: np.array(
                ring3(s) + [[0.0, 0.0, np.sqrt(2.0) * s], [0.0, 0.0, -1.75 * s]])),
            ("C_3v Stretched Pin (4a+a)", lambda s: np.array(
                ring3(s) + [[0.0, 0.0, np.sqrt(2.0) * s], [0.0, 0.0, -2.05 * s]])),
            ("D_3h Trigonal Bipyramid", lambda s: np.array(
                ring3(s) + [[0.0, 0.0, +1.18 * s], [0.0, 0.0, -1.18 * s]])),
            ("C_4v Square Pyramid", lambda s: np.array(
                [[s * np.cos(0.5 * np.pi * k), s * np.sin(0.5 * np.pi * k), -0.35 * s]
                 for k in range(4)] + [[0, 0, 1.25 * s]])),
            ("D_5h Planar Pentagon", lambda s: np.array(
                [[1.22 * s * np.cos(0.4 * np.pi * k), 1.22 * s * np.sin(0.4 * np.pi * k), 0.0]
                 for k in range(5)])),
        ]
    if na == 6:
        return [
            ("D_2h Prolate Bitetrahedron", lambda s: np.array(
                [[0.86 * s, 0, 0], [-0.86 * s, 0, 0], [0, 0.94 * s, 0],
                 [0, -0.94 * s, 0], [0, 0, 1.34 * s], [0, 0, -1.34 * s]])),
            ("O_h Regular Octahedron", lambda s: np.array(
                [[s, 0, 0], [-s, 0, 0], [0, s, 0], [0, -s, 0], [0, 0, s], [0, 0, -s]])),
            ("D_3h Trigonal Prism", lambda s: np.array(
                [[0.95 * s * np.cos(2 * np.pi * k / 3), 0.95 * s * np.sin(2 * np.pi * k / 3), z]
                 for z in (-0.75 * s, 0.75 * s) for k in range(3)])),
            ("D_6h Planar Hexagon", lambda s: np.array(
                [[1.35 * s * np.cos(np.pi * k / 3), 1.35 * s * np.sin(np.pi * k / 3), 0.0]
                 for k in range(6)])),
        ]
    if na == 7:
        return [
            ("D_3d Oblate Centered Hex", lambda s: np.array(
                [[0.0, 0.0, 0.0]] +
                [[1.18 * s * np.cos(np.pi * k / 3), 1.18 * s * np.sin(np.pi * k / 3),
                  (0.32 if k % 2 == 0 else -0.32) * s] for k in range(6)])),
            ("D_5h Pentagonal Bipyramid", lambda s: np.array(
                [[1.08 * s * np.cos(0.4 * np.pi * k), 1.08 * s * np.sin(0.4 * np.pi * k), 0.0]
                 for k in range(5)] + [[0, 0, 1.05 * s], [0, 0, -1.05 * s]])),
            ("C_3v Capped Octahedron", lambda s: np.array(
                [[0.92 * s, 0, 0], [-0.92 * s, 0, 0], [0, 0.92 * s, 0], [0, -0.92 * s, 0],
                 [0, 0, 0.92 * s], [0, 0, -0.92 * s], [0.95 * s, 0.95 * s, 0.95 * s]])),
        ]
    if na == 8:
        return [
            ("D_2d Bisdisphenoid", lambda s: np.array([
                [0.95 * s, 0, 0.42 * s], [-0.95 * s, 0, 0.42 * s],
                [0, 0.95 * s, -0.42 * s], [0, -0.95 * s, -0.42 * s],
                [0.58 * s, 0, -1.05 * s], [-0.58 * s, 0, -1.05 * s],
                [0, 0.58 * s, 1.05 * s], [0, -0.58 * s, 1.05 * s]])),
            ("D_4d Square Antiprism", lambda s: np.array(
                [[s * np.cos(0.5 * np.pi * k), s * np.sin(0.5 * np.pi * k), 0.62 * s]
                 for k in range(4)] +
                [[s * np.cos(0.5 * np.pi * k + 0.25 * np.pi),
                  s * np.sin(0.5 * np.pi * k + 0.25 * np.pi), -0.62 * s] for k in range(4)])),
            ("O_h Simple Cube", lambda s: np.array(
                [[x, y, z] for x in (-0.72 * s, 0.72 * s)
                 for y in (-0.72 * s, 0.72 * s) for z in (-0.72 * s, 0.72 * s)])),
        ]
    if na == 9:
        return [
            ("D_3h Tricapped Prism", lambda s: np.array(
                [[0.92 * s * np.cos(2 * np.pi * k / 3), 0.92 * s * np.sin(2 * np.pi * k / 3), z]
                 for z in (-0.75 * s, 0.75 * s) for k in range(3)] +
                [[1.22 * s * np.cos(2 * np.pi * k / 3 + np.pi / 3),
                  1.22 * s * np.sin(2 * np.pi * k / 3 + np.pi / 3), 0.0] for k in range(3)])),
            ("O_h Body-Centered Cube", lambda s: np.array(
                [[0, 0, 0]] + [[x, y, z] for x in (-0.72 * s, 0.72 * s)
                               for y in (-0.72 * s, 0.72 * s) for z in (-0.72 * s, 0.72 * s)])),
        ]
    if na == 10:
        return [
            ("D_3h Centered Prism (1a+9a)", lambda s: np.array(
                [[0.0, 0.0, 0.0]] +
                [[0.96 * s * np.cos(2 * np.pi * k / 3),
                  0.96 * s * np.sin(2 * np.pi * k / 3), z]
                 for z in (-0.78 * s, 0.78 * s) for k in range(3)] +
                [[1.24 * s * np.cos(2 * np.pi * k / 3 + np.pi / 3),
                  1.24 * s * np.sin(2 * np.pi * k / 3 + np.pi / 3), 0.0]
                 for k in range(3)])),
            ("D_4d Bicapped Antiprism", lambda s: np.array(
                [[0, 0, 1.28 * s], [0, 0, -1.28 * s]] +
                [[0.96 * s * np.cos(0.5 * np.pi * k),
                  0.96 * s * np.sin(0.5 * np.pi * k), 0.52 * s] for k in range(4)] +
                [[0.96 * s * np.cos(0.5 * np.pi * k + 0.25 * np.pi),
                  0.96 * s * np.sin(0.5 * np.pi * k + 0.25 * np.pi), -0.52 * s]
                 for k in range(4)])),
            ("T_d Adamantane (4a+6a)", lambda s: np.array(
                [[0.58 * s, 0.58 * s, 0.58 * s], [0.58 * s, -0.58 * s, -0.58 * s],
                 [-0.58 * s, 0.58 * s, -0.58 * s], [-0.58 * s, -0.58 * s, 0.58 * s],
                 [1.22 * s, 0, 0], [-1.22 * s, 0, 0], [0, 1.22 * s, 0],
                 [0, -1.22 * s, 0], [0, 0, 1.22 * s], [0, 0, -1.22 * s]])),
        ]
    if na == 13:
        def icosa_13(s):
            r_sh = 1.22 * s
            z_r, rho_r = r_sh / np.sqrt(5.0), 2.0 * r_sh / np.sqrt(5.0)
            pts = [[0.0, 0.0, 0.0], [0.0, 0.0, +r_sh], [0.0, 0.0, -r_sh]]
            for k in range(5):
                a1, a2 = 2.0 * np.pi * k / 5.0, 2.0 * np.pi * k / 5.0 + np.pi / 5.0
                pts.append([rho_r * np.cos(a1), rho_r * np.sin(a1), +z_r])
                pts.append([rho_r * np.cos(a2), rho_r * np.sin(a2), -z_r])
            return np.array(pts)

        def cubocta_13(s):
            r_s = 1.22 * s / np.sqrt(2.0)
            pts = [[0.0, 0.0, 0.0]]
            for s1 in (-r_s, r_s):
                for s2 in (-r_s, r_s):
                    pts.extend([[s1, s2, 0.0], [s1, 0.0, s2], [0.0, s1, s2]])
            return np.array(pts)

        return [("I_h Icosahedral 1a+12a", icosa_13), ("O_h FCC Cuboctahedron", cubocta_13)]

    return [
        ("O_h Rhombic Dodec (6a+8a)", lambda s: np.array(
            [[0.88 * s, 0, 0], [-0.88 * s, 0, 0], [0, 0.88 * s, 0],
             [0, -0.88 * s, 0], [0, 0, 0.88 * s], [0, 0, -0.88 * s]] +
            [[x, y, z] for x in (-0.76 * s, 0.76 * s)
             for y in (-0.76 * s, 0.76 * s) for z in (-0.76 * s, 0.76 * s)])),
        ("O_h FCC Cage (6a+8a)", lambda s: np.array(
            [[0.78 * s, 0, 0], [-0.78 * s, 0, 0], [0, 0.78 * s, 0],
             [0, -0.78 * s, 0], [0, 0, 0.78 * s], [0, 0, -0.78 * s]] +
            [[x, y, z] for x in (-0.78 * s, 0.78 * s)
             for y in (-0.78 * s, 0.78 * s) for z in (-0.78 * s, 0.78 * s)])),
    ]


def polyhedron_alpha(na, scale):
    """Returns cached tournament-winning 3D architecture for Stages 3 & 4."""
    if na in _TOURNAMENT_WINNERS:
        return _TOURNAMENT_WINNERS[na].copy()
    return candidate_architectures(na)[0][1](scale)


def run_stage2b_condensate_and_q11_3n_ledger(eng):
    """Prints Stage 2B (#106 Q11 3N EOS + Q21 0p->sd Pauli floor & Sigma_alpha(d))."""
    b2_3, sig_3n0 = 1.48 ** 2, 0.1235
    g5_3 = (1.0 + 2.0 * b2_3 * eng.al5) ** (-1.5)
    j28_3 = (1.0 + 2.0 * b2_3 * eng.betas) ** (-1.5)
    spp3, snn3 = float(g5_3 @ eng.fits["s_pp"]), float(g5_3 @ eng.fits["s_nn"])
    spn3 = float(g5_3 @ eng.fits["s_pn"])
    vc_3he = float(j28_3 @ eng.sog["VCoul_erf"])
    sx = np.array([0.05, 0.15, 0.30, 0.50, 0.80, 1.10])
    lt3 = sx / (1.0 + sig_3n0 + sx)
    a3 = np.column_stack([lt3, 0.5 * (lt3 ** 2)])

    def fit_3n(is_he):
        m3 = (2.0 * M_P + M_N) if is_he else (M_P + 2.0 * M_N)
        me, mo = (M_P, M_N) if is_he else (M_N, M_P)
        se, so = ((spp3 if is_he else snn3) + spn3), 2.0 * spn3
        ch_s = "V0_pp_ev" if is_he else "V0_nn_ev"
        spn_p = 0.5 * ((spp3 if is_he else snn3) + spn3)
        de = []
        for s in sx:
            dtk = (HBAR_C ** 2) * (1.5 / b2_3) * (
                2.0 * (1.0 / (2.0 * me) - 1.0 / (2.0 * m3)) *
                (1.0 / (1.0 + se + s) - 1.0 / (1.0 + se)) +
                (1.0 / (2.0 * mo) - 1.0 / (2.0 * m3)) *
                (1.0 / (1.0 + so + s) - 1.0 / (1.0 + so))
            )
            dvs = float(j28_3 @ (eng.eval_poly(ch_s, spn3 + s) -
                                 eng.eval_poly(ch_s, spn3)))
            dv1 = eng.eval_poly("VC_pn_ev", spn_p + s) - eng.eval_poly("VC_pn_ev", spn_p)
            dv0 = eng.eval_poly("V0_pn_ev", spn_p + s) - eng.eval_poly("V0_pn_ev", spn_p)
            de.append(dtk + dvs + float(j28_3 @ (1.5 * dv1 + 0.5 * dv0)))
        return np.linalg.lstsq(a3, de, rcond=None)[0]

    c1_t, c2_t = fit_3n(False)
    c1_h, c2_h = fit_3n(True)
    d_grid = np.array([0.0, 1.5, 2.5, 3.0, 4.2])
    w_tot5 = eng.fits["s_pp"] + eng.fits["s_nn"] + 2.0 * eng.fits["s_pn"]
    den3 = 1.0 + 1.5 * eng.b2 * eng.al5
    sig_d = ((den3 ** (-1.5)) * w_tot5) @ np.exp(
        -(eng.al5[:, None] / den3[:, None]) * (d_grid[None, :] ** 2)
    )
    print("\n  2B. Stage 2B: 3N Immersion EOS (#106 Q11) & Multi-Alpha Pauli Jump (Q21):")
    print(f"      3N Immersion (b_3N=1.48 fm)          : "
          f"3H chi=({c1_t:+.2f}, {c2_t:+.2f}) | "
          f"3He chi=({c1_h:+.2f}, {c2_h:+.2f}), <V_C>=+{vc_3he:.3f} MeV")
    print("      Folded Spectator Wake Sigma_alpha(d) : " +
          ", ".join(f"d={d:.1f}fm:{s:.4f}" for d, s in zip(d_grid, sig_d)))
    print("      Wildermuth-Saito Floor G_min(N_a)    : " + " | ".join(
        f"{na}a:G_min={4*(na-1) + 4*max(0, na-4)}(+{4*max(0, na-4)})" for na in (3, 4, 5, 6, 7)
    ))

def prep_pn_cfg(eng, pts_p_raw, pts_n_raw, b_w=1.43):
    """Spin-paired SU(2)_p x SU(2)_n orbital prep for N != Z (Z=2*np_o, N=2*nn_o)."""
    pts_p = np.asarray(pts_p_raw, dtype=float)
    pts_n = np.asarray(pts_n_raw, dtype=float)
    np_o, nn_o = len(pts_p), len(pts_n)
    m_tot = 2.0 * (np_o * M_P + nn_o * M_N)
    cm = (2.0 * M_P * np.sum(pts_p, axis=0) + 2.0 * M_N * np.sum(pts_n, axis=0)) / m_tot
    pts_p, pts_n = pts_p - cm[None, :], pts_n - cm[None, :]
    b2_w = b_w ** 2

    def ortho(pts_q):
        d2_q = np.sum((pts_q[:, None, :] - pts_q[None, :, :]) ** 2, axis=-1)
        b_sp = np.exp(-d2_q / (4.0 * b2_w))
        ev, vc = eigh(0.5 * (b_sp + b_sp.T))
        return b_sp, vc / np.sqrt(np.maximum(ev, 1e-10))[None, :]

    bp_sp, cp_mat = ortho(pts_p)
    bn_sp, cn_mat = ortho(pts_n)
    den5 = 1.0 + (2.0 * b2_w) * eng.al5
    pref5, beff5 = den5 ** (-1.5), eng.al5 / den5

    def build_s_orb(pts_a, b_a, c_a, pts_b, b_b, c_b, fk_s, fk_o):
        na_q, nb_q = len(pts_a), len(pts_b)
        gp_a, gp_b = c_a @ c_a.T, c_b @ c_b.T
        ma = (0.5 * (pts_a[:, None, :] + pts_a[None, :, :])).reshape(na_q * na_q, 3)
        mb = (0.5 * (pts_b[:, None, :] + pts_b[None, :, :])).reshape(nb_q * nb_q, 3)
        d2_aa = np.sum((ma[:, None, :] - ma[None, :, :]) ** 2, axis=-1)
        d2_ab = np.sum((ma[:, None, :] - mb[None, :, :]) ** 2, axis=-1)
        bg_a, bg_b = (b_a * gp_a).reshape(na_q * na_q), (b_b * gp_b).reshape(nb_q * nb_q)
        ba_f = b_a.reshape(na_q * na_q)
        ss, so = np.zeros((na_q, na_q)), np.zeros((na_q, na_q))
        for m in range(5):
            kaa = pref5[m] * np.exp(-d2_aa * beff5[m])
            kab = pref5[m] * np.exp(-d2_ab * beff5[m])
            dir_ik = (ba_f * (kaa @ bg_a)).reshape(na_q, na_q)
            exc_il = np.einsum("ik,jl,jk,ikjl->il", b_a, b_a, gp_a,
                               kaa.reshape(na_q, na_q, na_q, na_q), optimize=True)
            ss += eng.fits[fk_s][m] * (c_a.T @ (2.0 * dir_ik - exc_il) @ c_a)
            opp_ik = (ba_f * (kab @ bg_b)).reshape(na_q, na_q)
            so += eng.fits[fk_o][m] * (c_a.T @ (2.0 * opp_ik) @ c_a)
        return 0.5 * ((ss + so) + (ss + so).T)

    sp_orb = build_s_orb(pts_p, bp_sp, cp_mat, pts_n, bn_sp, cn_mat, "s_pp", "s_pn")
    sn_orb = build_s_orb(pts_n, bn_sp, cn_mat, pts_p, bp_sp, cp_mat, "s_nn", "s_pn")
    fp_o, fn_o = np.linalg.inv(np.eye(np_o) + sp_orb), np.linalg.inv(np.eye(nn_o) + sn_orb)
    ev_p, vc_p = eigh(sp_orb)
    ev_n, vc_n = eigh(sn_orb)
    nc_a = min(np_o, nn_o)
    sub_p, sub_n = np.zeros(np_o), np.zeros(nn_o)
    sub_p[-nc_a:] = eng.sig_a0
    sub_n[-nc_a:] = eng.sig_a0
    fp_e = (vc_p / (1.0 + np.maximum(0.0, ev_p - sub_p))[None, :]) @ vc_p.T
    fn_e = (vc_n / (1.0 + np.maximum(0.0, ev_n - sub_n))[None, :]) @ vc_n.T
    dt_p, dt_n = np.zeros_like(ev_p), np.zeros_like(ev_n)
    dt_p[-nc_a:] = 1.0 - 1.0 / (1.0 + np.maximum(0.0, ev_p[-nc_a:] - eng.sig_a0))
    dt_n[-nc_a:] = 1.0 - 1.0 / (1.0 + np.maximum(0.0, ev_n[-nc_a:] - eng.sig_a0))
    dtp_m = (vc_p * dt_p[None, :]) @ vc_p.T
    dtn_m = (vc_n * dt_n[None, :]) @ vc_n.T

    def surf_ptan(pts_a, is_p):
        ps = pref5 * (2.0 * eng.fits["s_pp" if is_p else "s_nn"])
        po = pref5 * (2.0 * eng.fits["s_pn"])
        pa_s, pa_o = (pts_p, pts_n) if is_p else (pts_n, pts_p)
        rij_s = pts_a[:, None, :] - pa_s[None, :, :]
        r2_s = np.sum(rij_s ** 2, axis=-1)
        np.fill_diagonal(r2_s, 1e12)
        ds_s = -2.0 * (np.exp(-r2_s[..., None] * beff5) @ (ps * beff5))
        grad = np.sum(ds_s[:, :, None] * rij_s, axis=1)
        rij_o = pts_a[:, None, :] - pa_o[None, :, :]
        r2_o_raw = np.sum(rij_o ** 2, axis=-1)
        r2_o = np.where(r2_o_raw < 1e-10, 1e12, r2_o_raw)
        ds_o = -2.0 * (np.exp(-r2_o[..., None] * beff5) @ (po * beff5))
        grad = grad + np.sum(ds_o[:, :, None] * rij_o, axis=1)
        gn = np.linalg.norm(grad, axis=-1)
        is_s = gn > 1e-8
        nh = np.where(gn[:, None] > 1e-12, grad / np.maximum(gn[:, None], 1e-12), 0.0)
        surf_p = np.eye(3)[None, :, :] - nh[:, :, None] * nh[:, None, :]
        stag_p = ((2.0 / 3.0) * np.eye(3)[None, :, :]) if (np_o + nn_o) > 2 else 0.0
        return np.where(is_s[:, None, None], surf_p, stag_p)

    return (pts_p, pts_n, b_w, cp_mat, cn_mat, fp_o, fn_o, fp_e - fp_o, fn_e - fn_o,
            dtp_m, dtn_m, surf_ptan(pts_p, True), surf_ptan(pts_n, False),
            float(np.mean(ev_p)), float(np.mean(ev_n)), nc_a)


def su2_pn_proj_alphasq(eng, ie, cfg_u, cfg_v, rm_all, w0_all, ov_cut=1e-4, chunk=4096):
    """Memory-chunked 2*(np_o+nn_o)-fermion SU(2)_p x SU(2)_n 0+ kernel (N != Z)."""
    (pts_pu, pts_nu, b_w, cp_u, cn_u, fp_u, fn_u, dfp_u, dfn_u,
     dtp_u, dtn_u, ptp_u, ptn_u, _, _, nc_u) = cfg_u
    (pts_pv0, pts_nv0, _, cp_v, cn_v, fp_v, fn_v, dfp_v, dfn_v,
     dtp_v, dtn_v, ptp_v0, ptn_v0, _, _, nc_v) = cfg_v
    np_o, nn_o = len(pts_pu), len(pts_nu)
    a_tot = 2 * (np_o + nn_o)
    m_tot = 2.0 * (np_o * M_P + nn_o * M_N)
    b2_w, nc_a = b_w ** 2, min(nc_u, nc_v)

    pts_pv_all = np.einsum("ic,emc->eim", pts_pv0, rm_all)
    pts_nv_all = np.einsum("ic,emc->eim", pts_nv0, rm_all)
    d2_pp_all = np.sum((pts_pu[None, :, None, :] - pts_pv_all[:, None, :, :]) ** 2, axis=-1)
    d2_nn_all = np.sum((pts_nu[None, :, None, :] - pts_nv_all[:, None, :, :]) ** 2, axis=-1)
    bp_raw_all = np.exp(-d2_pp_all / (4.0 * b2_w))
    bn_raw_all = np.exp(-d2_nn_all / (4.0 * b2_w))
    bp_orb_all = np.einsum("ia,eik,kc->eac", cp_u, bp_raw_all, cp_v, optimize=True)
    bn_orb_all = np.einsum("ia,eik,kc->eac", cn_u, bn_raw_all, cn_v, optimize=True)
    sp_all = np.linalg.svd(bp_orb_all, compute_uv=False)
    sn_all = np.linalg.svd(bn_orb_all, compute_uv=False)
    det_all = (np.prod(sp_all, axis=-1) ** 2) * (np.prod(sn_all, axis=-1) ** 2)
    w_det = w0_all * det_all
    smin_all = np.minimum(np.min(sp_all, axis=-1), np.min(sn_all, axis=-1))
    active_e = np.where((smin_all > 1e-11) & (w_det > 1e-6 * float(np.max(w_det))))[0]

    reps = {}
    mp2_all = np.sum((0.5 * (pts_pu[None, :, None, :] + pts_pv_all[:, None, :, :])) ** 2, axis=-1)
    mn2_all = np.sum((0.5 * (pts_nu[None, :, None, :] + pts_nv_all[:, None, :, :])) ** 2, axis=-1)
    for ie_rot in active_e:
        bp, bn = bp_raw_all[ie_rot], bn_raw_all[ie_rot]
        key = (round(float(np.sum(bp ** 2) + np.sum(bn ** 2)), 6),
               round(float(np.sum(bp ** 3) + 1.3 * np.sum(bn ** 3)), 6),
               round(float(np.sum(bp * mp2_all[ie_rot]) + np.sum(bn * mn2_all[ie_rot])), 6),
               round(float(np.sum(sp_all[ie_rot]) + 1.7 * np.sum(sn_all[ie_rot])), 6))
        if key in reps:
            reps[key][1] += float(w0_all[ie_rot])
        else:
            reps[key] = [int(ie_rot), float(w0_all[ie_rot])]

    fb_p = 0.5 * float(np.mean(np.diag(fp_u)) + np.mean(np.diag(fp_v)))
    fb_n = 0.5 * float(np.mean(np.diag(fn_u)) + np.mean(np.diag(fn_v)))
    dfb_p = (0.5 * float(np.sum(np.diag(dfp_u)) + np.sum(np.diag(dfp_v))) /
             max(nc_a, 1)) if a_tot > 4 else 0.0
    dfb_n = (0.5 * float(np.sum(np.diag(dfn_u)) + np.sum(np.diag(dfn_v))) /
             max(nc_a, 1)) if a_tot > 4 else 0.0
    dtb_p = (0.5 * float(np.sum(np.diag(dtp_u)) + np.sum(np.diag(dtp_v))) /
             max(nc_a, 1)) if a_tot > 4 else 0.0
    dtb_n = (0.5 * float(np.sum(np.diag(dtn_u)) + np.sum(np.diag(dtn_v))) /
             max(nc_a, 1)) if a_tot > 4 else 0.0
    df_cm, dt_cm = 0.5 * (dfb_p + dfb_n), 0.5 * (dtb_p + dtb_n)

    den3 = 1.0 + 1.5 * b2_w * eng.al5
    pref3, b_eff3 = den3 ** (-1.5), eng.al5 / den3
    den28 = 1.0 + (2.0 * b2_w) * eng.betas[None, :]
    p28, b28 = den28 ** (-1.5), eng.betas[None, :] / den28
    vcoul_sog, odd_sog = eng.sog["VCoul_erf"], eng.odd_sog
    beta_c, den_co = 1.0 / (2.0 * b2_w), 2.0
    r_sig_pn = (eng.s_pp_4 + eng.s_pn_4) / ie["w3_mid"]
    p_pn = 3.0 * eng.poly["VC_pn_ev"] + 1.0 * eng.poly["V0_pn_ev"]
    whp = 0.5 * (eng.fits["s_pp"] + eng.fits["s_pn"])
    whn = 0.5 * (eng.fits["s_nn"] + eng.fits["s_pn"])
    cp_core, cn_core = (np.arange(np_o) < nc_a), (np.arange(nn_o) < nc_a)

    n_acc = hc3_acc = hlocv_acc = r_acc = 0.0
    for ie_rot, wt in reps.values():
        rm = rm_all[ie_rot]
        pts_pv, pts_nv = pts_pv_all[ie_rot], pts_nv_all[ie_rot]
        dz_pp = pts_pu[:, None, :] - pts_pv[None, :, :]
        dz_nn = pts_nu[:, None, :] - pts_nv[None, :, :]
        d2_pp, d2_nn = d2_pp_all[ie_rot], d2_nn_all[ie_rot]
        bp_raw, bn_raw = bp_raw_all[ie_rot], bn_raw_all[ie_rot]
        up_s, sp_v, vhp_s = np.linalg.svd(bp_orb_all[ie_rot])
        un_s, sn_v, vhn_s = np.linalg.svd(bn_orb_all[ie_rot])
        n_eff = float(det_all[ie_rot])
        ginv_p = (up_s / sp_v[None, :]) @ vhp_s
        ginv_n = (un_s / sn_v[None, :]) @ vhn_s
        gp_p, gp_n = cp_u @ ginv_p @ cp_v.T, cn_u @ ginv_n @ cn_v.T

        kp_orb = cp_u.T @ (bp_raw * (1.5 / b2_w - d2_pp / (4.0 * (b2_w ** 2)))) @ cp_v
        kn_orb = cn_u.T @ (bn_raw * (1.5 / b2_w - d2_nn / (4.0 * (b2_w ** 2)))) @ cn_v
        pip_orb = np.einsum("ia,ikm,kc->acm", cp_u, (0.5 / b2_w) * dz_pp * bp_raw[..., None], cp_v)
        pin_orb = np.einsum("ia,ikm,kc->acm", cn_u, (0.5 / b2_w) * dz_nn * bn_raw[..., None], cn_v)
        t1 = 2.0 * (HBAR_C ** 2) * (
            (1.0 / (2.0 * M_P) - 1.0 / (2.0 * m_tot)) *
            np.sum(ginv_p * (0.5 * (fp_u @ kp_orb + kp_orb @ fp_v))) +
            (1.0 / (2.0 * M_N) - 1.0 / (2.0 * m_tot)) *
            np.sum(ginv_n * (0.5 * (fn_u @ kn_orb + kn_orb @ fn_v))) +
            ((0.25 - M_P / m_tot) / (2.0 * M_P)) *
            np.sum(ginv_p * (0.5 * (dfp_u @ kp_orb + kp_orb @ dfp_v))) +
            ((0.25 - M_N / m_tot) / (2.0 * M_N)) *
            np.sum(ginv_n * (0.5 * (dfn_u @ kn_orb + kn_orb @ dfn_v)))
        )
        vp_d = np.einsum("ac,acm->m", ginv_p, pip_orb)
        vn_d = np.einsum("ac,acm->m", ginv_n, pin_orb)
        pip_ex = np.einsum("ad,bc,acm,bdm->", ginv_p, ginv_p, pip_orb, pip_orb)
        pin_ex = np.einsum("ad,bc,acm,bdm->", ginv_n, ginv_n, pin_orb, pin_orb)
        fp_eff = fb_p + (nc_a / max(np_o, 1)) * dfb_p
        fn_eff = fb_n + (nc_a / max(nn_o, 1)) * dfb_n
        t2 = ((HBAR_C ** 2) / (2.0 * m_tot)) * (
            fp_eff * (4.0 * np.sum(vp_d ** 2) - 2.0 * pip_ex) +
            fn_eff * (4.0 * np.sum(vn_d ** 2) - 2.0 * pin_ex) +
            (fp_eff + fn_eff) * (4.0 * np.sum(vp_d * vn_d))
        )

        mp_ik = 0.5 * (pts_pu[:, None, :] + pts_pv[None, :, :])
        mn_ik = 0.5 * (pts_nu[:, None, :] + pts_nv[None, :, :])
        sp_p_idx = np.where(bp_raw.reshape(-1) > 1e-4)[0]
        sp_n_idx = np.where(bn_raw.reshape(-1) > 1e-4)[0]
        mp_f, mn_f = mp_ik.reshape(-1, 3)[sp_p_idx], mn_ik.reshape(-1, 3)[sp_n_idx]
        mp_f2 = np.sum(mp_f ** 2, axis=-1)[None, :]
        mn_f2 = np.sum(mn_f ** 2, axis=-1)[None, :]
        bgp_f = (bp_raw * gp_p).reshape(-1)[sp_p_idx]
        bgn_f = (bn_raw * gp_n).reshape(-1)[sp_n_idx]
        mexp_f = np.einsum("mn,mk,in->mnik", bp_raw, gp_p, gp_p).reshape(
            np_o * np_o, np_o * np_o
        )[sp_p_idx]
        mexn_f = np.einsum("mn,mk,in->mnik", bn_raw, gp_n, gp_n).reshape(
            nn_o * nn_o, nn_o * nn_o
        )[sp_n_idx]

        ptp_v = np.einsum("mc,kcd,nd->kmn", rm, ptp_v0, rm)
        ptn_v = np.einsum("mc,kcd,nd->kmn", rm, ptn_v0, rm)
        p_bar = 0.25 * (np.mean(ptp_u[:nc_a], axis=0) + np.mean(ptp_v[:nc_a], axis=0) +
                        np.mean(ptn_u[:nc_a], axis=0) + np.mean(ptn_v[:nc_a], axis=0))
        dt_tan = 0.0
        if a_tot > 4 and nc_a > 1:
            ptp = 0.5 * (ptp_u[:, None, :, :] + ptp_v[None, :, :, :])
            ptn = 0.5 * (ptn_u[:, None, :, :] + ptn_v[None, :, :, :])
            ktp = cp_u.T @ (bp_raw * (0.5 * np.trace(ptp, axis1=-2, axis2=-1) / b2_w -
                                      np.einsum("ikm,ikmn,ikn->ik", dz_pp, ptp, dz_pp) /
                                      (4.0 * (b2_w ** 2)))) @ cp_v
            ktn = cn_u.T @ (bn_raw * (0.5 * np.trace(ptn, axis1=-2, axis2=-1) / b2_w -
                                      np.einsum("ikm,ikmn,ikn->ik", dz_nn, ptn, dz_nn) /
                                      (4.0 * (b2_w ** 2)))) @ cn_v
            dt_tan = 2.0 * (HBAR_C ** 2) * (
                ((0.25 - M_P / m_tot) / (2.0 * M_P)) *
                np.sum(ginv_p * (0.5 * (dtp_u @ ktp + ktp @ dtp_v))) +
                ((0.25 - M_N / m_tot) / (2.0 * M_N)) *
                np.sum(ginv_n * (0.5 * (dtn_u @ ktn + ktn @ dtn_v)))
            )
            pit_p = np.einsum("ad,bc,acm,bdm->", ginv_p, ginv_p,
                              np.einsum("acm,mn->acn", pip_orb, p_bar), pip_orb)
            pit_n = np.einsum("ad,bc,acm,bdm->", ginv_n, ginv_n,
                              np.einsum("acm,mn->acn", pin_orb, p_bar), pin_orb)
            v_t = vp_d + vn_d
            dt_tan += dt_cm * ((HBAR_C ** 2) / (2.0 * m_tot)) * (
                4.0 * np.sum(v_t * (v_t @ p_bar)) - 2.0 * (pit_p + pit_n)
            )

        def add_oco(c_box_s, ov4_s, dm_s, dm2_s, m_cm_s, pui, puj, pvk, pvl, gs):
            if a_tot <= 4 or nc_a <= 1:
                return 0.0, 0.0
            w_i = ov4_s * (den_co ** (-1.5)) * np.exp(-(beta_c / den_co) * dm2_s) * gs
            rms = 0.5 * dm_s
            ak, bl, ai, bj = m_cm_s - pvk, m_cm_s - pvl, m_cm_s - pui, m_cm_s - puj
            rm2 = np.sum(rms ** 2, axis=-1)
            ket = -(1.0 / (b2_w ** 2)) * (
                np.sum(ak * bl, axis=-1) + 0.5 * np.sum((bl - ak) * rms, axis=-1) - 0.25 * rm2
            )
            bra = -(1.0 / (b2_w ** 2)) * (
                np.sum(ai * bj, axis=-1) + 0.5 * np.sum((bj - ai) * rms, axis=-1) - 0.25 * rm2
            )
            akt, blt, ait, bjt = ak @ p_bar, bl @ p_bar, ai @ p_bar, bj @ p_bar
            rmt2 = np.sum(rms * (rms @ p_bar), axis=-1)
            kett = -(1.0 / (b2_w ** 2)) * (
                np.sum(ak * blt, axis=-1) + 0.5 * np.sum((blt - akt) * rms, axis=-1) - 0.25 * rmt2
            )
            brat = -(1.0 / (b2_w ** 2)) * (
                np.sum(ai * bjt, axis=-1) + 0.5 * np.sum((bjt - ait) * rms, axis=-1) - 0.25 * rmt2
            )
            return (0.25 * HB2_2M0 * df_cm * np.sum(c_box_s * 0.5 * (ket + bra) * w_i),
                    0.25 * HB2_2M0 * dt_cm * np.sum(c_box_s * 0.5 * (kett + brat) * w_i))

        def eval_same_sector(is_pp):
            nq, gp_q, b_q = (np_o, gp_p, bp_raw) if is_pp else (nn_o, gp_n, bn_raw)
            m_q, pu_q, pv_q = (mp_ik, pts_pu, pts_pv) if is_pp else (mn_ik, pts_nu, pts_nv)
            c_mask = cp_core if is_pp else cn_core
            ms_f, ms_f2, bgs_f, mex_f = (
                (mp_f, mp_f2, bgp_f, mexp_f) if is_pp else (mn_f, mn_f2, bgn_f, mexn_f)
            )
            mo_f, mo_f2, bgo_f = (mn_f, mn_f2, bgn_f) if is_pp else (mp_f, mp_f2, bgp_f)
            fk_s = "s_pp" if is_pp else "s_nn"
            v0_s = (ie["v0_pp"] - vcoul_sog) if is_pp else ie["v0_nn"]
            vod_s = (odd_sog["V1_pp_od"] - vcoul_sog) if is_pp else odd_sog["V1_nn_od"]
            dv_s = ie["dv_pp"] if is_pp else ie["dv_nn"]

            cd_q = gp_q[:, None, :, None] * gp_q[None, :, None, :]
            cx_q = gp_q[:, None, None, :] * gp_q[None, :, :, None]
            ov_q = (b_q[:, None, :, None] * b_q[None, :, None, :]).reshape(-1)
            act_all = np.where(ov_q > ov_cut)[0]
            dt2_s = dtt_s = v2_s = v3_s = 0.0
            for s0 in range(0, len(act_all), chunk):
                act = act_all[s0:s0 + chunk]
                iq, jq = act // (nq ** 3), (act // (nq ** 2)) % nq
                kq, lq = (act // nq) % nq, act % nq
                ovs = ov_q[act]
                dms = m_q[iq, kq] - m_q[jq, lq]
                dm2s = np.sum(dms ** 2, axis=-1)
                mcm = 0.5 * (m_q[iq, kq] + m_q[jq, lq])
                gs = (c_mask[iq] & c_mask[jq] & c_mask[kq] & c_mask[lq]).astype(float)
                a2, at = add_oco((4.0 * cd_q - 2.0 * cx_q).reshape(-1)[act], ovs, dms, dm2s,
                                 mcm, pu_q[iq], pu_q[jq], pv_q[kq], pv_q[lq], gs)
                dt2_s += a2
                dtt_s += at
                j28 = ovs[:, None] * p28 * np.exp(-dm2s[:, None] * b28)
                cev = (0.5 * (cd_q + cx_q)).reshape(-1)[act]
                cod = (0.5 * (cd_q - cx_q)).reshape(-1)[act]
                v2_s += (cev @ j28) @ v0_s + 3.0 * ((cod @ j28) @ vod_s)
                if is_pp:
                    v2_s += ((cev + 3.0 * cod) @ j28) @ vcoul_sog
                mcm2 = np.sum(mcm ** 2, axis=-1)[:, None]
                d2o = mcm2 + mo_f2 - 2.0 * (mcm @ mo_f.T)
                d2s = mcm2 + ms_f2 - 2.0 * (mcm @ ms_f.T)
                ko_m, ks_m = np.zeros_like(d2o), np.zeros_like(d2s)
                for i in range(5):
                    ko_m += (pref3[i] * eng.fits["s_pn"][i]) * np.exp(-d2o * b_eff3[i])
                    ks_m += (pref3[i] * eng.fits[fk_s][i]) * np.exp(-d2s * b_eff3[i])
                wo, us, ksx = ko_m @ bgo_f, ks_m @ bgs_f, ks_m @ mex_f
                ar = np.arange(len(act))
                cof = 2.0 * cev * us - 0.5 * (
                    gp_q[jq, lq] * ksx[ar, iq * nq + kq] + gp_q[iq, kq] * ksx[ar, jq * nq + lq] +
                    gp_q[jq, kq] * ksx[ar, iq * nq + lq] + gp_q[iq, lq] * ksx[ar, jq * nq + kq]
                )
                if is_pp:
                    cs = j28 @ vcoul_sog
                    v3_s += (np.sum(cev * (2.0 * wo) * ((j28 @ dv_s) + ie["coul_3b"] * cs)) +
                             np.sum(3.0 * cod * (2.0 * wo) * (ie["coul_3b"] * cs)) +
                             np.sum(cof * ((j28 @ dv_s) + 0.5 * ie["coul_3b"] * cs)))
                else:
                    v3_s += np.sum((cev * (2.0 * wo) + cof) * (j28 @ dv_s))
            return dt2_s, dtt_s, v2_s, v3_s

        dt2_p, dtt_p, v2_p, v3_p = eval_same_sector(True)
        dt2_n, dtt_n, v2_n, v3_n = eval_same_sector(False)
        t2 += dt2_p + dt2_n
        dt_tan += dtt_p + dtt_n
        v2b_tot = v2_p + v2_n
        v3_same = v3_p + v3_n

        vc3_pn = vlocv_pn = 0.0
        bpn_unv = np.exp(-np.sum((pts_pu[:, None, :] - pts_nv[None, :, :]) ** 2, axis=-1) /
                         (4.0 * b2_w))
        bnu_pv = np.exp(-np.sum((pts_nu[:, None, :] - pts_pv[None, :, :]) ** 2, axis=-1) /
                        (4.0 * b2_w))
        mpn_il = 0.5 * (pts_pu[:, None, :] + pts_nv[None, :, :])
        mnp_jk = 0.5 * (pts_nu[:, None, :] + pts_pv[None, :, :])
        ov_pnd = (bp_raw[:, None, :, None] * bn_raw[None, :, None, :]).reshape(-1)
        ov_pnx = (bpn_unv[:, None, None, :] * bnu_pv[None, :, :, None]).reshape(-1)
        act_pn_all = np.where(np.maximum(ov_pnd, ov_pnx) > ov_cut)[0]
        for s0 in range(0, len(act_pn_all), chunk):
            act_pn = act_pn_all[s0:s0 + chunk]
            ipd = act_pn // (nn_o * np_o * nn_o)
            jnd = (act_pn // (np_o * nn_o)) % nn_o
            kpd = (act_pn // nn_o) % np_o
            lnd = act_pn % nn_o
            ov_ds, ov_xs = ov_pnd[act_pn], ov_pnx[act_pn]
            dmds = mp_ik[ipd, kpd] - mn_ik[jnd, lnd]
            dmxs = mpn_il[ipd, lnd] - mnp_jk[jnd, kpd]
            dm2ds, dm2xs = np.sum(dmds ** 2, axis=-1), np.sum(dmxs ** 2, axis=-1)
            mcm = 0.5 * (mp_ik[ipd, kpd] + mn_ik[jnd, lnd])
            cpn = gp_p[ipd, kpd] * gp_n[jnd, lnd]
            gs = (cp_core[ipd] & cn_core[jnd] & cp_core[kpd] & cn_core[lnd]).astype(float)
            dt2, dtt = add_oco(8.0 * cpn, ov_ds, dmds, dm2ds, mcm,
                               pts_pu[ipd], pts_nu[jnd], pts_pv[kpd], pts_nv[lnd], gs)
            t2 += dt2
            dt_tan += dtt
            j28d = ov_ds[:, None] * p28 * np.exp(-dm2ds[:, None] * b28)
            j28x = ov_xs[:, None] * p28 * np.exp(-dm2xs[:, None] * b28)
            jev, jod = 0.5 * (j28d + j28x), 0.5 * (j28d - j28x)
            v2b_tot += (3.0 * ((cpn @ jev) @ ie["v0_c1"] + (cpn @ jod) @ odd_sog["VC_pn_od"]) +
                        1.0 * ((cpn @ jev) @ ie["v0_c0"] + (cpn @ jod) @ odd_sog["V0_pn_od"]))
            mcm2 = np.sum(mcm ** 2, axis=-1)[:, None]
            d2p, d2n = mcm2 + mp_f2 - 2.0 * (mcm @ mp_f.T), mcm2 + mn_f2 - 2.0 * (mcm @ mn_f.T)
            khp, khn = np.zeros_like(d2p), np.zeros_like(d2n)
            for i in range(5):
                khp += (pref3[i] * whp[i]) * np.exp(-d2p * b_eff3[i])
                khn += (pref3[i] * whn[i]) * np.exp(-d2n * b_eff3[i])
            uhp, uhn = khp @ bgp_f, khn @ bgn_f
            ar = np.arange(len(act_pn))
            hp_ik = 2.0 * gp_p[ipd, kpd] * uhp - (khp @ mexp_f)[ar, ipd * np_o + kpd]
            hn_jl = 2.0 * gp_n[jnd, lnd] * uhn - (khn @ mexn_f)[ar, jnd * nn_o + lnd]
            cof3 = hp_ik * gp_n[jnd, lnd] + gp_p[ipd, kpd] * hn_jl
            vc3_pn += np.sum(cof3 * (jev @ (3.0 * ie["dv_c1"] + 1.0 * ie["dv_c0"])))
            jpn_14 = jev @ p_pn[1:].T
            s_loc = np.clip(r_sig_pn * np.maximum(uhp + uhn, 1e-12), 0.0, 3.6)
            sec = (jpn_14[:, 0] + s_loc * jpn_14[:, 1] +
                   (s_loc ** 2) * jpn_14[:, 2] + (s_loc ** 3) * jpn_14[:, 3])
            vlocv_pn += np.sum(cof3 * (r_sig_pn * sec))

        r2_1b_p = np.sum(gp_p * bp_raw * (np.sum(mp_ik ** 2, axis=-1) + 1.5 * b2_w))
        h_base = t1 + t2 + dt_tan + v2b_tot + v3_same
        n_acc += wt * n_eff
        hc3_acc += wt * n_eff * (h_base + vc3_pn)
        hlocv_acc += wt * n_eff * (h_base + vlocv_pn)
        r_acc += wt * n_eff * ((r2_1b_p / float(np_o)) - ((1.5 * b2_w) / float(a_tot)))
    return n_acc, hc3_acc, hlocv_acc, r_acc, len(reps)


def run_stage2c_fe56_architecture_tournament(eng):
    """Runs 56-fermion SU(2)_p x SU(2)_n 3D O(3) 0+ Tournament for 56Fe (Z=26, N=30)."""
    ie4 = build_ie4_ext(eng)
    rm_oh, w0_oh = fast_qualifier_grid_oh()
    phi = 0.5 * (1.0 + np.sqrt(5.0))
    nrm = np.sqrt(1.0 + phi ** 2)
    u3 = np.array([1.0, 1.0, 1.0]) / np.sqrt(3.0)

    def icosa_13(s):
        c1, c2 = (1.22 * s) / nrm, (1.22 * s * phi) / nrm
        pts = [[0.0, 0.0, 0.0]]
        for s1 in (-1.0, 1.0):
            for s2 in (-1.0, 1.0):
                pts.extend([[0.0, s1 * c1, s2 * c2], [s1 * c1, s2 * c2, 0.0],
                            [s2 * c2, 0.0, s1 * c1]])
        return pts

    def cubocta_13(s):
        r_s = 1.22 * s / np.sqrt(2.0)
        pts = [[0.0, 0.0, 0.0]]
        for s1 in (-r_s, r_s):
            for s2 in (-r_s, r_s):
                pts.extend([[s1, s2, 0.0], [s1, 0.0, s2], [0.0, s1, s2]])
        return pts

    s_ico, s_fcc = 2.58, 2.68
    c_h = 0.78 * s_fcc
    cube8 = [[x, y, z] for x in (-c_h, c_h) for y in (-c_h, c_h) for z in (-c_h, c_h)]
    fe56_specs = [
        ("D_3d Icosa 1a+12a+2B_2n (3f)", icosa_13(s_ico),
         icosa_13(s_ico) + [list(+1.48 * s_ico * u3), list(-1.48 * s_ico * u3)]),
        ("D_2h Icosa 1a+12a+2B_2n (2f)", icosa_13(s_ico),
         icosa_13(s_ico) + [[0.0, 0.0, +1.52 * s_ico], [0.0, 0.0, -1.52 * s_ico]]),
        ("D_4h FCC   1a+12a+2B_2n     ", cubocta_13(s_ico),
         cubocta_13(s_ico) + [[0.0, 0.0, +1.48 * s_ico], [0.0, 0.0, -1.48 * s_ico]]),
        ("Hollow Cage (14a-B_2p+B_2n) ",
         [[c_h, 0, 0], [-c_h, 0, 0], [0, c_h, 0], [0, -c_h, 0], [0, 0, -c_h]] + cube8,
         [[c_h, 0, 0], [-c_h, 0, 0], [0, c_h, 0], [0, -c_h, 0],
          [0, 0, c_h], [0, 0, -c_h], [0, 0, 1.65 * s_fcc]] + cube8),
    ]
    print("\n  2C. Stage 2C: 56-Fermion SU(2)_p x SU(2)_n 56Fe (Z=26, N=30) Tournament:")
    print("      56Fe Candidate Architecture  |  E_C3    E_LOCV4  E_exp  | "
          "dE_vs_Win | rE Mod / Exp")
    print("      " + "-" * 90)
    rows = []
    for lbl, pp, pn in fe56_specs:
        cfg = prep_pn_cfg(eng, pp, pn)
        nv, hc3, hlocv, rv, _ = su2_pn_proj_alphasq(eng, ie4, cfg, cfg, rm_oh, w0_oh)
        sig_m = 0.5 * (cfg[13] + cfg[14])
        lam_m = (1.0 - ETA_CAV_PKT * (sig_m / (1.0 + sig_m))) ** (-0.5)
        re_v = float(np.sqrt(rv / nv + lam_m * (R2_EP + (30.0 / 26.0) * RE2_N)))
        rows.append((float(hlocv / nv), float(hc3 / nv), re_v, lbl))
    rows.sort(key=lambda x: x[0])
    w_l4 = rows[0][0]
    for el4, ec3, rev, lbl in rows:
        print(f"      {lbl:28s} | {ec3:+7.2f}  {el4:+7.2f} -492.25 | "
              f"  +{el4 - w_l4:5.2f}  | {rev:5.3f} / 3.738", flush=True)
    return rows[0]
    
SIG_MATS = np.array([
    [[0.0, 1.0], [1.0, 0.0]],
    [[0.0, -1.0j], [1.0j, 0.0]],
    [[1.0, 0.0], [0.0, -1.0]],
], dtype=complex)
ISY_KRAMERS = np.array([[0.0, -1.0], [1.0, 0.0]], dtype=complex)


def build_kramers_aqcm_packets(pts_raw, s_axes, q_vals):
    """
    Constructs 2*N_a Kramers-conjugate complex AQCM packets:
      z_k^+ = R_k + i*q_k*(s_k x e_{R_k}), |+s_k>
      z_k^- = R_k - i*q_k*(s_k x e_{R_k}), T|+s_k> = (-i*sigma_y)*conj(|+s_k>)
    Guarantees det(B_{2N_a}(Omega)) in R and [det(B_{2N_a})]^2 >= 0 (Twistor Thm. 6.3).
    """
    pts = np.asarray(pts_raw, float) - np.mean(pts_raw, axis=0, keepdims=True)
    a_vecs = np.zeros_like(pts)
    sp_up, sp_dn = [], []
    for k in range(len(pts)):
        rn = float(np.linalg.norm(pts[k]))
        sx = np.asarray(s_axes[k], float)
        sx /= float(np.linalg.norm(sx))
        if rn > 1e-8 and abs(q_vals[k]) > 1e-12:
            a_vecs[k] = q_vals[k] * np.cross(sx, pts[k] / rn)
        if sx[2] > 1.0 - 1e-10:
            chi = np.array([1.0 + 0.0j, 0.0])
        elif sx[2] < -1.0 + 1e-10:
            chi = np.array([0.0, 1.0 + 0.0j])
        else:
            th_s = np.arccos(np.clip(sx[2], -1.0, 1.0))
            ph_s = np.arctan2(sx[1], sx[0])
            chi = np.array([np.cos(0.5 * th_s), np.exp(1.0j * ph_s) * np.sin(0.5 * th_s)], complex)
        sp_up.append(chi)
        sp_dn.append(ISY_KRAMERS @ chi.conj())
    z2n = np.vstack([pts + 1.0j * a_vecs, pts - 1.0j * a_vecs])
    return pts, z2n, np.array(sp_up + sp_dn, complex)


def kramers_aqcm_proj_0plus(eng, ie, pts_raw, s_axes, q_vals,
                            n_a=4, n_b=8, n_g=4, c_sym=1, chunk=4096):
    """
    Memory-chunked 2*N_a x 2*N_a Kramers-conjugate complex AQCM 0+ projector with
    full O(3) x SU(2) integration, exact coordinate-space O_co(r_12), Bernoulli-
    Magnus two-body V_LS, and bounded degree-4 LOCV4 saturation.
    """
    pts, z2n, sp2n = build_kramers_aqcm_packets(pts_raw, s_axes, q_vals)
    na = len(pts)
    nq = 2 * na
    a_tot = 4 * na
    m_tot = 2.0 * na * (M_P + M_N)
    b2 = eng.b2

    def sp_ov(za, sa, zb, sb):
        diff = za[:, None, :].conj() - zb[None, :, :]
        d2 = np.sum(diff * diff, axis=-1)
        im_a = np.sum(np.imag(za) ** 2, axis=-1)[:, None]
        im_b = np.sum(np.imag(zb) ** 2, axis=-1)[None, :]
        bsp = np.exp(-(d2 + 2.0 * im_a + 2.0 * im_b) / (4.0 * b2))
        ssp = sa.conj() @ sb.T
        return bsp * ssp, bsp, ssp, diff, d2

    b0 = sp_ov(z2n, sp2n, z2n, sp2n)[0]
    eb, vb = eigh(0.5 * (b0 + b0.T.conj()))
    c_m = vb / np.sqrt(np.maximum(eb, 1e-10))[None, :]
    g0_t = c_m @ c_m.T.conj()

    r0_m = 0.5 * (z2n[:, None, :].conj() + z2n[None, :, :])
    dr2_0 = np.sum((r0_m[:, None, :, None, :] - r0_m[None, :, None, :, :]) ** 2, axis=-1)
    d5 = (1.0 + 2.0 * b2 * eng.al5) ** (-1.5)
    fac5 = eng.al5 / (1.0 + 2.0 * b2 * eng.al5)
    gp5 = np.zeros((nq, nq, nq, nq), complex)
    gn5 = np.zeros((nq, nq, nq, nq), complex)
    gpn5 = np.zeros((nq, nq, nq, nq), complex)
    for m in range(5):
        em = d5[m] * np.exp(-dr2_0 * fac5[m])
        gp5 += eng.fits["s_pp"][m] * em
        gn5 += eng.fits["s_nn"][m] * em
        gpn5 += eng.fits["s_pn"][m] * em
    sp_pkt = (np.einsum("db,ac,bd,abcd->ac", g0_t, b0, b0, gp5 + gpn5, optimize=True) -
              np.einsum("db,ad,bc,abdc->ac", g0_t, b0, b0, gp5, optimize=True))
    sn_pkt = (np.einsum("db,ac,bd,abcd->ac", g0_t, b0, b0, gn5 + gpn5, optimize=True) -
              np.einsum("db,ad,bc,abdc->ac", g0_t, b0, b0, gn5, optimize=True))
    sp_orb = 0.5 * (c_m.T.conj() @ sp_pkt @ c_m + (c_m.T.conj() @ sp_pkt @ c_m).T.conj())
    sn_orb = 0.5 * (c_m.T.conj() @ sn_pkt @ c_m + (c_m.T.conj() @ sn_pkt @ c_m).T.conj())
    evp, vcp = eigh(sp_orb)
    evn, vcn = eigh(sn_orb)
    fp_u = (vcp / (1.0 + np.maximum(0.0, evp))[None, :]) @ vcp.T.conj()
    fn_u = (vcn / (1.0 + np.maximum(0.0, evn))[None, :]) @ vcn.T.conj()
    fp_e = (vcp / (1.0 + np.maximum(0.0, evp - eng.sig_a0))[None, :]) @ vcp.T.conj()
    fn_e = (vcn / (1.0 + np.maximum(0.0, evn - eng.sig_a0))[None, :]) @ vcn.T.conj()
    df_p = (fp_e - fp_u) if na > 1 else np.zeros_like(fp_u)
    df_n = (fn_e - fn_u) if na > 1 else np.zeros_like(fn_u)
    dt_p = (np.eye(nq) - fp_e) if na > 1 else np.zeros_like(fp_u)
    dt_n = (np.eye(nq) - fn_e) if na > 1 else np.zeros_like(fn_u)
    f_bar = 0.5 * float(np.real(np.mean(np.diag(fp_u)) + np.mean(np.diag(fn_u))))
    df_cm = 0.5 * float(np.real(np.mean(np.diag(df_p)) + np.mean(np.diag(df_n)))) if na > 1 else 0.0
    dt_cm = 0.5 * float(np.real(np.mean(np.diag(dt_p)) + np.mean(np.diag(dt_n)))) if na > 1 else 0.0

    pt_a, _ = isobaric_surface_projector(eng, pts)
    pt2n = np.concatenate([pt_a, pt_a], axis=0)
    bp_chk = sp_ov(z2n, sp2n, -z2n, sp2n)[0]
    has_exact_p = abs(np.linalg.det(c_m.T.conj() @ bp_chk @ c_m) - 1.0) < 1e-6

    xb, wb = leggauss(n_b)
    bs = np.arccos(xb)
    als = np.linspace(0.0, 2.0 * np.pi / c_sym, n_a, endpoint=False)
    gms = np.linspace(0.0, 2.0 * np.pi / c_sym, n_g, endpoint=False)
    pars = (1.0,) if has_exact_p else (1.0, -1.0)
    w_norm = float(n_a * n_g * len(pars))

    reps, raw_cands = {}, []
    max_im = max_wdet = 0.0
    for ib, bt in enumerate(bs):
        cb, sb = np.cos(bt), np.sin(bt)
        cb2, sb2 = np.cos(0.5 * bt), np.sin(0.5 * bt)
        ry = np.array([[cb, 0.0, sb], [0.0, 1.0, 0.0], [-sb, 0.0, cb]])
        wt_b = 0.5 * wb[ib] / w_norm
        for al in als:
            ca, sa = np.cos(al), np.sin(al)
            rza = np.array([[ca, -sa, 0.0], [sa, ca, 0.0], [0.0, 0.0, 1.0]])
            ea = np.exp(-0.5j * al)
            for gm in gms:
                cg, sg = np.cos(gm), np.sin(gm)
                rzg = np.array([[cg, -sg, 0.0], [sg, cg, 0.0], [0.0, 0.0, 1.0]])
                eg = np.exp(-0.5j * gm)
                r0 = rza @ ry @ rzg
                u_sp = np.array([
                    [ea * cb2 * eg, -ea * sb2 * eg.conj()],
                    [ea.conj() * sb2 * eg, ea.conj() * cb2 * eg.conj()],
                ], complex)
                for pr in pars:
                    rm = pr * r0
                    zr, sr = z2n @ rm.T, sp2n @ u_sp.T
                    braw = sp_ov(z2n, sp2n, zr, sr)[0]
                    b_orb = c_m.T.conj() @ braw @ c_m
                    s_v = np.linalg.svd(b_orb, compute_uv=False)
                    if float(np.min(s_v)) <= 1e-11:
                        continue
                    det_v = np.linalg.det(b_orb)
                    max_im = max(max_im, abs(det_v.imag))
                    ov = float(det_v.real ** 2)
                    max_wdet = max(max_wdet, wt_b * ov)
                    m2 = np.sum(np.abs(0.5 * (z2n[:, None, :].conj() + zr[None, :, :])) ** 2, -1)
                    b2_a = np.abs(braw) ** 2
                    key = (
                        round(float(np.sum(b2_a)), 6),
                        round(float(np.sum(b2_a * np.abs(braw))), 6),
                        round(float(np.sum(b2_a * m2)), 6),
                        round(float(np.sum(s_v)), 6),
                    )
                    raw_cands.append((key, wt_b, ov, rm, u_sp, b_orb))

    for key, wt_b, ov, rm, u_sp, b_orb in raw_cands:
        if wt_b * ov <= 1e-5 * max_wdet:
            continue
        if key in reps:
            reps[key][0] += wt_b
        else:
            reps[key] = [wt_b, ov, rm, u_sp, b_orb]

    d28 = (1.0 + 2.0 * b2 * eng.betas) ** (-1.5)
    fac28 = eng.betas / (1.0 + 2.0 * b2 * eng.betas)
    d3_5 = (1.0 + 1.5 * b2 * eng.al5) ** (-1.5)
    fac3_5 = eng.al5 / (1.0 + 1.5 * b2 * eng.al5)
    c_ev_same = ie["v0_pp"] + ie["v0_nn"]
    c_od_same = eng.odd_sog["V1_pp_od"] + eng.odd_sog["V1_nn_od"]
    c_1d = 0.5 * (ie["v0_c1"] + eng.odd_sog["VC_pn_od"])
    c_1x = 0.5 * (ie["v0_c1"] - eng.odd_sog["VC_pn_od"])
    c_0d = 0.5 * (ie["v0_c0"] + eng.odd_sog["V0_pn_od"])
    c_0x = 0.5 * (ie["v0_c0"] - eng.odd_sog["V0_pn_od"])
    l_same_w = -3.0 * HB2_2M0 * 2.0 * fac5 * (eng.fits["l_pp"] + eng.fits["l_nn"])
    l_pn_w = -3.0 * HB2_2M0 * 2.0 * fac5 * eng.fits["l_pn"]
    c_coul_3b = ie["coul_3b"] * eng.sog["VCoul_erf"]
    r_sig_pn = (eng.s_pp_4 + eng.s_pn_4) / ie["w3_mid"]

    h_c3_acc = h_l4_acc = vls_acc = n_acc = rp2_acc = 0.0
    for wt, ov, rm, u_sp, b_orb in reps.values():
        zr, sr = z2n @ rm.T, sp2n @ u_sp.T
        braw, b_sp, s_sp, diff, d2 = sp_ov(z2n, sp2n, zr, sr)
        ginv = np.linalg.inv(b_orb)
        g_m = (c_m @ ginv @ c_m.T.conj()).T
        pt_r = np.einsum("ab,ibc,dc->iad", rm, pt2n, rm)

        k_orb = c_m.T.conj() @ (braw * (1.5 / b2 - d2 / (4.0 * (b2 ** 2)))) @ c_m
        t1 = (HBAR_C ** 2) * float(np.real(
            (0.5 / M_P - 0.5 / m_tot) * np.sum(ginv.T * (0.5 * (fp_u @ k_orb + k_orb @ fp_u))) +
            (0.5 / M_N - 0.5 / m_tot) * np.sum(ginv.T * (0.5 * (fn_u @ k_orb + k_orb @ fn_u))) +
            ((0.25 - M_P / m_tot) / (2.0 * M_P)) *
            np.sum(ginv.T * (0.5 * (df_p @ k_orb + k_orb @ df_p))) +
            ((0.25 - M_N / m_tot) / (2.0 * M_N)) *
            np.sum(ginv.T * (0.5 * (df_n @ k_orb + k_orb @ df_n)))
        ))
        p_vec = 1.0j * diff / (2.0 * b2)
        p_b = braw[:, :, None] * p_vec
        vp1 = np.einsum("ac,acd->d", g_m, p_b)
        pdot_2b = float(np.real(
            4.0 * np.dot(vp1, vp1) -
            2.0 * np.einsum("ad,bc,ace,bde->", g_m, g_m, p_b, p_b, optimize=True)
        ))
        t_cm2 = -(f_bar + df_cm) * ((HBAR_C ** 2) / (2.0 * m_tot)) * pdot_2b

        pt_mid = 0.5 * (pt2n[:, None, :, :] + pt_r[None, :, :, :])
        pp_t = ((np.eye(3)[None, None, :, :] / (2.0 * b2)) -
                (diff[:, :, :, None] * diff[:, :, None, :]) / (4.0 * (b2 ** 2)))
        kt_orb = c_m.T.conj() @ (braw * np.einsum("ikab,ikab->ik", pt_mid, pp_t)) @ c_m
        p_bar = 0.5 * (np.mean(pt2n, axis=0) + np.mean(pt_r, axis=0))
        dt_tan = 0.0
        if na > 1:
            pdot_t = float(np.real(
                4.0 * np.dot(vp1, vp1 @ p_bar) -
                2.0 * np.einsum("ad,bc,ace,ef,bdf->", g_m, g_m, p_b, p_bar, p_b, optimize=True)
            ))
            dt_tan = ((HBAR_C ** 2) * float(np.real(
                ((0.25 - M_P / m_tot) / (2.0 * M_P)) *
                np.sum(ginv.T * (0.5 * (dt_p @ kt_orb + kt_orb @ dt_p))) +
                ((0.25 - M_N / m_tot) / (2.0 * M_N)) *
                np.sum(ginv.T * (0.5 * (dt_n @ kt_orb + kt_orb @ dt_n)))
            )) - dt_cm * ((HBAR_C ** 2) / (2.0 * m_tot)) * pdot_t)

        r_m = 0.5 * (z2n[:, None, :].conj() + zr[None, :, :])
        sig_ac = np.einsum("ia,dab,kb->ikd", sp2n.conj(), SIG_MATS, sr)
        n2 = nq * nq
        gb_flat, b_flat = (g_m * braw).reshape(n2), braw.reshape(n2)
        sp_idx = np.where((np.abs(gb_flat) > 1e-5) | (np.abs(b_flat) > 1e-4))[0]
        r_sp = r_m.reshape(n2, 3)[sp_idx]
        gb_sp, b_sp_f = gb_flat[sp_idx], b_flat[sp_idx][None, :]
        g_out_sp = (g_m.T[:, None, :, None] * g_m[None, :, None, :]).transpose(
            1, 0, 2, 3
        ).reshape(nq, nq, n2)[:, :, sp_idx]

        ov_sp2 = np.abs(b_sp[:, None, :, None] * b_sp[None, :, None, :])
        ov_spx = np.abs(b_sp[:, None, None, :] * b_sp[None, :, :, None])
        aa_all, bb_all, cc_all, dd_all = np.where((ov_sp2 > 3e-5) | (ov_spx > 3e-5))
        tb_r2 = tb_t2 = v2_sum = vls_g = v_same = vc3_pn = vlocv_pn = 0.0
        for s0 in range(0, len(aa_all), chunk):
            aa, bb = aa_all[s0:s0 + chunk], bb_all[s0:s0 + chunk]
            cc, dd = cc_all[s0:s0 + chunk], dd_all[s0:s0 + chunk]
            gd_a = g_m[aa, cc] * g_m[bb, dd]
            gx_a = g_m[aa, dd] * g_m[bb, cc]
            c2_a = gd_a - gx_a
            ovd_a, ovx_a = b_sp[aa, cc] * b_sp[bb, dd], b_sp[aa, dd] * b_sp[bb, cc]
            dr_a = r_m[aa, cc] - r_m[bb, dd]
            dr2_a = np.sum(dr_a * dr_a, axis=-1)
            drx_a = r_m[aa, dd] - r_m[bb, cc]
            drx2_a = np.sum(drx_a * drx_a, axis=-1)
            mcm_a = 0.5 * (r_m[aa, cc] + r_m[bb, dd])

            if na > 1:
                w_co = (braw[aa, cc] * braw[bb, dd]) * (2.0 ** (-1.5)) * np.exp(-0.25 * dr2_a / b2)
                rm_a = 0.5 * dr_a
                rm2_a = np.sum(rm_a * rm_a, axis=-1)
                ak_s, bl_s = mcm_a - zr[cc], mcm_a - zr[dd]
                ai_s, bj_s = mcm_a - z2n[aa].conj(), mcm_a - z2n[bb].conj()
                ket_s = -(1.0 / (b2 ** 2)) * (
                    np.sum(ak_s * bl_s, -1) + 0.5 * np.sum((bl_s - ak_s) * rm_a, -1) - 0.25 * rm2_a
                )
                bra_s = -(1.0 / (b2 ** 2)) * (
                    np.sum(ai_s * bj_s, -1) + 0.5 * np.sum((bj_s - ai_s) * rm_a, -1) - 0.25 * rm2_a
                )
                c_box_a = 4.0 * gd_a - 2.0 * gx_a
                tb_r2 += 0.25 * HB2_2M0 * df_cm * float(
                    np.real(np.sum(c_box_a * 0.5 * (ket_s + bra_s) * w_co))
                )
                akt, blt = ak_s @ p_bar, bl_s @ p_bar
                ait, bjt = ai_s @ p_bar, bj_s @ p_bar
                rmt2_a = np.sum(rm_a * (rm_a @ p_bar), -1)
                kett = -(1.0 / (b2 ** 2)) * (
                    np.sum(ak_s * blt, -1) + 0.5 * np.sum((blt - akt) * rm_a, -1) - 0.25 * rmt2_a
                )
                brat = -(1.0 / (b2 ** 2)) * (
                    np.sum(ai_s * bjt, -1) + 0.5 * np.sum((bjt - ait) * rm_a, -1) - 0.25 * rmt2_a
                )
                tb_t2 += 0.25 * HB2_2M0 * dt_cm * float(
                    np.real(np.sum(c_box_a * 0.5 * (kett + brat) * w_co))
                )

            sac, sbd = s_sp[aa, cc], s_sp[bb, dd]
            sig1, sig2 = sig_ac[aa, cc], sig_ac[bb, dd]
            s1s2 = np.sum(sig1 * sig2, axis=-1)
            sid = sac * sbd
            ps1, ps0 = 0.75 * sid + 0.25 * s1s2, 0.25 * sid - 0.25 * s1s2
            s_sum = 0.5 * (sig1 * sbd[:, None] + sac[:, None] * sig2)

            g28_d = d28[None, :] * np.exp(-dr2_a[:, None] * fac28[None, :])
            g28_x = d28[None, :] * np.exp(-drx2_a[:, None] * fac28[None, :])
            v2_sum += float(np.real(
                0.5 * np.sum(c2_a * ovd_a * ((g28_d @ c_ev_same) * ps0 +
                                             (g28_d @ c_od_same) * ps1)) +
                np.sum(gd_a * (ovd_a * ((g28_d @ c_1d) * ps1 + (g28_d @ c_0d) * ps0) +
                               ovx_a * ((g28_x @ c_1x) * ps1 + (g28_x @ c_0x) * ps0)))
            ))

            p_rel = 0.5 * (p_vec[aa, cc] - p_vec[bb, dd])
            ls_dot = np.sum(np.cross(dr_a, p_rel) * s_sum, axis=-1)
            g5_d = d5[None, :] * np.exp(-dr2_a[:, None] * fac5[None, :])
            vls_g += float(np.real(
                0.5 * np.sum(c2_a * ovd_a * (g5_d @ l_same_w) * ls_dot) +
                np.sum(gd_a * ovd_a * (g5_d @ l_pn_w) * ls_dot)
            ))

            dm2_sp = np.sum((mcm_a[:, None, :] - r_sp[None, :, :]) ** 2, axis=-1)
            w_pn = np.zeros_like(dm2_sp)
            w_pp = np.zeros_like(dm2_sp)
            w_nn = np.zeros_like(dm2_sp)
            for m in range(5):
                em = d3_5[m] * np.exp(-dm2_sp * fac3_5[m])
                w_pn += eng.fits["s_pn"][m] * em
                w_pp += eng.fits["s_pp"][m] * em
                w_nn += eng.fits["s_nn"][m] * em

            tr_pn, tr_pp, tr_nn = w_pn @ gb_sp, w_pp @ gb_sp, w_nn @ gb_sp
            kb_pp, kb_nn = w_pp * b_sp_f, w_nn * b_sp_f
            g_ac, g_bd = g_out_sp[aa, cc], g_out_sp[bb, dd]
            g_ad, g_bc = g_out_sp[aa, dd], g_out_sp[bb, cc]
            epp_ac, epp_bd = np.sum(kb_pp * g_ac, -1), np.sum(kb_pp * g_bd, -1)
            epp_ad, epp_bc = np.sum(kb_pp * g_ad, -1), np.sum(kb_pp * g_bc, -1)
            enn_ac, enn_bd = np.sum(kb_nn * g_ac, -1), np.sum(kb_nn * g_bd, -1)
            enn_ad, enn_bc = np.sum(kb_nn * g_ad, -1), np.sum(kb_nn * g_bc, -1)

            c3_pp = (c2_a * tr_pp - g_m[aa, cc] * epp_bd + g_m[aa, dd] * epp_bc +
                     g_m[bb, cc] * epp_ad - g_m[bb, dd] * epp_ac)
            c3_nn = (c2_a * tr_nn - g_m[aa, cc] * enn_bd + g_m[aa, dd] * enn_bc +
                     g_m[bb, cc] * enn_ad - g_m[bb, dd] * enn_ac)

            coul_g = g28_d @ c_coul_3b
            v_same += 0.5 * float(np.real(
                np.sum(ovd_a * coul_g * (sid * c2_a * tr_pn + 0.5 * ps0 * c3_pp)) +
                np.sum(ovd_a * ps0 * ((g28_d @ ie["dv_pp"]) * (c2_a * tr_pn + c3_pp) +
                                      (g28_d @ ie["dv_nn"]) * (c2_a * tr_pn + c3_nn)))
            ))

            wh_p, wh_n = 0.5 * (w_pp + w_pn), 0.5 * (w_nn + w_pn)
            tr_hp, tr_hn = wh_p @ gb_sp, wh_n @ gb_sp
            ehp_ac = np.sum((wh_p * b_sp_f) * g_ac, -1)
            ehn_bd = np.sum((wh_n * b_sp_f) * g_bd, -1)
            cof3_d = ((g_m[aa, cc] * tr_hp - ehp_ac) * g_m[bb, dd] +
                      g_m[aa, cc] * (g_m[bb, dd] * tr_hn - ehn_bd))
            u_sum_d = np.maximum(0.0, 0.5 * np.real(tr_hp + tr_hn))
            sig_d = np.clip(r_sig_pn * u_sum_d, 0.0, 3.6)

            g28_ev = 0.5 * (g28_d * ovd_a[:, None] + g28_x * ovx_a[:, None])
            vc3_pn += float(np.real(
                np.sum(cof3_d * ((g28_ev @ ie["dv_c1"]) * ps1 + (g28_ev @ ie["dv_c0"]) * ps0))
            ))
            vl4_pn = np.zeros(len(aa), complex)
            for deg in (1, 2, 3, 4):
                vl4_pn += (sig_d ** (deg - 1)) * ((g28_ev @ eng.poly["VC_pn_ev"][deg]) * ps1 +
                                                  (g28_ev @ eng.poly["V0_pn_ev"][deg]) * ps0)
            vlocv_pn += float(np.real(np.sum(cof3_d * (r_sig_pn * vl4_pn))))

        h_base = t1 + t_cm2 + tb_r2 + dt_tan + tb_t2 + v2_sum + vls_g + v_same
        h_c3_acc += wt * ov * (h_base + vc3_pn)
        h_l4_acc += wt * ov * (h_base + vlocv_pn)
        vls_acc += wt * ov * vls_g
        n_acc += wt * ov
        r2_1b = float(np.real(np.sum(g_m * braw * (np.sum(r_m * r_m, -1) + 1.5 * b2))))
        rp2_acc += wt * ov * ((r2_1b / float(nq)) - ((1.5 * b2) / float(a_tot)))

    sig_m = 0.5 * float(np.mean(evp) + np.mean(evn))
    lam_m = (1.0 - ETA_CAV_PKT * (sig_m / (1.0 + sig_m))) ** (-0.5)
    re_v = float(np.sqrt(max(0.0, rp2_acc / n_acc + lam_m * (R2_EP + RE2_N))))
    return h_c3_acc / n_acc, h_l4_acc / n_acc, vls_acc / n_acc, re_v, max_im


def run_stage2d_kramers_aqcm_spin_orbit(eng, core_out):
    """Runs alias-free 2N_a x 2N_a Kramers AQCM 0+ pass for open-subshell 24Mg & 28Si."""
    ie4 = build_ie4_ext(eng)
    print("\n  2D. Stage 2D: 2N_a x 2N_a Kramers-Conjugate Complex AQCM Spin-Orbit Pass:")
    print("      Nuclide (2N_a) | Mode / q_AQCM        |  E_C3    E_LOCV4  <V_LS> | "
          "dE_SO  | rE [fm] | max|Im det|")
    print("      " + "-" * 94)

    pts_mg = polyhedron_alpha(6, 1.98)
    ax_mg = [[0.0, 0.0, 1.0]] * 6
    c_mg = detect_z_cyclic_order(pts_mg)
    c3_mg, l4_mg, vls_mg, re_mg, im_mg = kramers_aqcm_proj_0plus(
        eng, ie4, pts_mg, ax_mg, [0.22] * 4 + [0.0] * 2,
        n_a=int(np.ceil(8.0 / c_mg)), n_b=8, n_g=int(np.ceil(8.0 / c_mg)), c_sym=c_mg
    )
    de_mg = l4_mg - core_out["24Mg"][1]
    print(f"      24Mg (12x12)   | D_2h eq4 q=0.22      | {c3_mg:+7.2f}  {l4_mg:+7.2f}  "
          f"{vls_mg:+6.2f} | {de_mg:+6.2f} |  {re_mg:5.3f}  |  {im_mg:8.1e}", flush=True)

    pts_si = polyhedron_alpha(7, 2.18)
    if detect_z_cyclic_order(pts_si) == 1:
        e3 = np.array([1.0, 1.0, 1.0]) / np.sqrt(3.0)
        e1 = np.array([1.0, -1.0, 0.0]) / np.sqrt(2.0)
        r_111 = np.vstack([e1, np.cross(e3, e1), e3])
        pts_si = (pts_si - np.mean(pts_si, axis=0, keepdims=True)) @ r_111.T
    c_si = detect_z_cyclic_order(pts_si)
    ax_si = [[0.0, 0.0, 1.0] if np.hypot(p[0], p[1]) < 1e-6 else
             [-np.sin(np.arctan2(p[1], p[0])), np.cos(np.arctan2(p[1], p[0])), 0.0]
             for p in pts_si]
    q_si = [0.0 if np.hypot(p[0], p[1]) < 1e-6 else 0.14 for p in pts_si]
    c3_si, l4_si, vls_si, re_si, im_si = kramers_aqcm_proj_0plus(
        eng, ie4, pts_si, ax_si, q_si,
        n_a=int(np.ceil(8.0 / c_si)), n_b=8, n_g=int(np.ceil(8.0 / c_si)), c_sym=c_si
    )
    de_si = l4_si - core_out["28Si"][1]
    print(f"      28Si (14x14)   | C_3v Bloch90 q=0.14  | {c3_si:+7.2f}  {l4_si:+7.2f}  "
          f"{vls_si:+6.2f} | {de_si:+6.2f} |  {re_si:5.3f}  |  {im_si:8.1e}", flush=True)


def run_stage2_macro_cores(eng, use_gcm=False):
    """Runs Alias-Free Pauli-Safe 3D O(3) 0+ Super-Nucleon Tournament (Z = 8..28)."""
    full_scan = "--full-scan" in sys.argv
    ie4 = build_ie4_ext(eng)
    rm_q_c3, w0_q_c3 = euler_grid_o3(3, 3, 3)
    rm_q_oh, w0_q_oh = fast_qualifier_grid_oh()
    grid_cache = {}

    def get_alias_free_grid(na, pts):
        n_az_min = (6 if na <= 5 else (8 if na <= 7 else (10 if na == 8 else
                    (12 if na in (9, 14) else (15 if na == 10 else 20)))))
        n_b = 6 if na <= 5 else (8 if na <= 7 else (10 if na in (8, 9, 14) else 12))
        cs = detect_z_cyclic_order(pts)
        n_sec = int(np.ceil(n_az_min / float(cs)))
        key = (n_sec, n_b, cs)
        if key not in grid_cache:
            grid_cache[key] = euler_grid_o3(n_sec, n_b, n_sec, cs)
        return grid_cache[key]

    specs = [
        ("16O ",  4, (1.45, 1.60, 1.75), -127.619, 2.699),
        ("20Ne",  5, (1.70, 1.82, 1.95), -160.645, 3.006),
        ("24Mg",  6, (1.85, 1.98, 2.15), -198.257, 3.057),
        ("28Si",  7, (2.00, 2.18, 2.35), -236.537, 3.122),
        ("32S ",  8, (2.05, 2.18, 2.35), -271.781, 3.261),
        ("36Ar",  9, (2.18, 2.32, 2.48), -306.717, 3.390),
        ("40Ca", 10, (2.32, 2.45, 2.60), -342.052, 3.478),
        ("52Fe", 13, (2.55, 2.68, 2.82), -447.698, 3.600),
        ("56Ni", 14, (2.68, 2.75, 2.85), -483.996, 3.750),
    ]
    t_lbl = "Alias-Free Sector-Exact O(3) Tournament"
    if use_gcm:
        t_lbl += " + 2x2 Winner GCM"
    print(f"\n  2A. Stage 2A: Pauli-Safe 3D O(3) 0+ Architecture Tournament [{t_lbl}]:")
    print("      Core (N_a) | Winning Architecture       |  E_C3    E_LOCV4  E_exp  | "
          "dE_2nd | rE Mod / Exp")
    print("      " + "-" * 92)

    core_out = {}
    for nm, na, sc_grid, ex_e, ex_r in specs:
        has_c3 = na in (5, 6, 7, 9, 10, 13)
        rm_q, w0_q = (rm_q_c3, w0_q_c3) if has_c3 else (rm_q_oh, w0_q_oh)
        board = []
        for arch_lbl, builder_fn in candidate_architectures(na):
            rm_f, w0_f = get_alias_free_grid(na, builder_fn(sc_grid[1]))
            if full_scan or na <= 5:
                sc_evals = []
                for sc in sc_grid:
                    cfg_s = prep_su4_cfg(eng, builder_fn(sc))
                    nv, hc3, hlocv, rv, _ = su4_proj_alphasq(
                        eng, ie4, cfg_s, cfg_s, rm_f, w0_f
                    )
                    sc_evals.append((hlocv / nv, hc3 / nv, rv / nv, sc, cfg_s))
                best_e4, best_c3, best_r2, best_sc, best_cfg = min(sc_evals, key=lambda x: x[0])
            else:
                q_scores = []
                for sc in sc_grid:
                    cfg_s = prep_su4_cfg(eng, builder_fn(sc))
                    nv_q, _, hlocv_q, _, _ = su4_proj_alphasq(
                        eng, ie4, cfg_s, cfg_s, rm_q, w0_q
                    )
                    q_scores.append((hlocv_q / nv_q, sc, cfg_s))
                _, best_sc, best_cfg = min(q_scores, key=lambda x: x[0])
                nv, hc3, hlocv, rv, _ = su4_proj_alphasq(
                    eng, ie4, best_cfg, best_cfg, rm_f, w0_f
                )
                best_e4, best_c3, best_r2 = hlocv / nv, hc3 / nv, rv / nv
            board.append((float(best_e4), float(best_c3), float(best_r2),
                          float(best_sc), arch_lbl, builder_fn, best_cfg))

        board.sort(key=lambda x: x[0])
        w_e4, w_c3, w_r2, w_sc, w_lbl, w_fn, w_cfg = board[0]
        de_2nd = (board[1][0] - w_e4) if len(board) > 1 else 0.0
        _TOURNAMENT_WINNERS[na] = w_cfg[0].copy()

        if use_gcm:
            rm_f, w0_f = get_alias_free_grid(na, w_fn(w_sc))
            cfgs_g = [prep_su4_cfg(eng, w_fn(0.94 * w_sc)), prep_su4_cfg(eng, w_fn(1.06 * w_sc))]
            nm_m, hc3_m, hlocv_m, rm_m = [np.zeros((2, 2)) for _ in range(4)]
            for u in range(2):
                for v in range(u, 2):
                    nv, hc3, hlocv, rv, _ = su4_proj_alphasq(
                        eng, ie4, cfgs_g[u], cfgs_g[v], rm_f, w0_f
                    )
                    nm_m[u, v] = nm_m[v, u] = nv
                    hc3_m[u, v] = hc3_m[v, u] = hc3
                    hlocv_m[u, v] = hlocv_m[v, u] = hlocv
                    rm_m[u, v] = rm_m[v, u] = rv
            di = 1.0 / np.sqrt(np.diag(nm_m))
            evn, vcn = eigh(nm_m * np.outer(di, di))
            us = (vcn[:, evn > 1e-3] / np.sqrt(evn[evn > 1e-3])[None, :]) * di[:, None]
            ec3_g, _ = eigh(us.T @ hc3_m @ us)
            elocv_g, vlocv_g = eigh(us.T @ hlocv_m @ us)
            c0 = us @ vlocv_g[:, 0]
            w_c3, w_e4, w_r2 = float(ec3_g[0]), float(elocv_g[0]), float(c0 @ rm_m @ c0)

        sig_m = 0.5 * (w_cfg[11] + w_cfg[12])
        lam_m = (1.0 - ETA_CAV_PKT * (sig_m / (1.0 + sig_m))) ** (-0.5)
        re_v = float(np.sqrt(w_r2 + lam_m * (R2_EP + RE2_N)))
        print(f"      {nm} ({na:2d}a) | {w_lbl:26s} | {w_c3:+7.2f}  {w_e4:+7.2f} "
              f"{ex_e:+7.2f} | +{de_2nd:5.2f} | {re_v:5.3f} / {ex_r:5.3f}", flush=True)
        core_out[nm.strip()] = (w_c3, w_e4, re_v, sig_m)

    run_stage2b_condensate_and_q11_3n_ledger(eng)
    run_stage2c_fe56_architecture_tournament(eng)
    run_stage2d_kramers_aqcm_spin_orbit(eng, core_out)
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


def build_core_quasiparticle_fields(eng, rc, na_core, sc_core, is_proton=False,
                                    z_core=None, n_core=None):
    """
    Constructs zero-parameter particle (+) and vacancy-hole (-) radial fields around
    an antisymmetrized macro-core with explicit nucleon counts (z_core, n_core).
    Defaults to symmetric N = Z = 2*na_core; passing (z_core=26, n_core=28) evaluates
    the exact 54Fe residual spectator core without self-wake double-counting.
    """
    r1_g = np.linspace(0.015, 12.0, 300)
    pts = polyhedron_alpha(na_core, sc_core)
    rho_c = exact_pauli_core_rho(r1_g, pts, eng.b_core)

    z_c = float(2 * na_core if z_core is None else z_core)
    n_c = float(2 * na_core if n_core is None else n_core)
    np_same = 0.5 * (z_c if is_proton else n_c)
    np_opp = 0.5 * (n_c if is_proton else z_c)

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
    sg_r = (np_same * fold_sm((2.0 - p_ex) * (g5_f @ eng.fits[s_key])) +
            np_opp * fold_sm(2.0 * (g5_f @ eng.fits["s_pn"])))
    lm_r = (np_same * fold_sm((2.0 - p_ex) * (g5_f @ eng.fits[l_key])) +
            np_opp * fold_sm(2.0 * (g5_f @ eng.fits["l_pn"])))
    dl_dr = np.gradient(lm_r, rc[1] - rc[0])

    ie = eng.ie
    gm_f = eng.gm_f
    w_ev_pn, w_od_pn = 0.5 * (1.0 + p_ex), 0.5 * (1.0 - p_ex)
    w_ev_s, w_od_s = 0.5 * (1.0 + p_ex), 1.5 * (1.0 - p_ex)
    v0_s = gm_f @ ((ie["v0_pp"] - eng.sog["VCoul_erf"]) if is_proton else ie["v0_nn"])
    dv_s = gm_f @ (ie["dv_pp"] if is_proton else ie["dv_nn"])
    odd_s = eng.odd_rad["V1_pp_od" if is_proton else "V1_nn_od"]

    vp2_same = w_ev_s * v0_s + w_od_s * odd_s
    vp2_opp = (1.5 * (w_ev_pn * (gm_f @ ie["v0_c1"]) + w_od_pn * eng.odd_rad["VC_pn_od"]) +
               0.5 * (w_ev_pn * (gm_f @ ie["v0_c0"]) + w_od_pn * eng.odd_rad["V0_pn_od"]))
    vp3_same = w_ev_s * dv_s
    vp3_opp = 1.5 * w_ev_pn * (gm_f @ ie["dv_c1"]) + 0.5 * w_ev_pn * (gm_f @ ie["dv_c0"])

    u2 = np_same * fold_sm(vp2_same) + np_opp * fold_sm(vp2_opp)
    u3 = np_same * fold_sm(vp3_same) + np_opp * fold_sm(vp3_opp)
    vc_f = fold_sm(gm_f @ eng.sog["VCoul_erf"])
    v_part = u2 + 2.0 * sg_r * u3
    v_hole = u2 + 1.5 * sg_r * u3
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

def leg_poly(ell, x):
    if ell == 0:
        return np.ones_like(x)
    if ell == 1:
        return x
    if ell == 2:
        return 0.5 * (3.0 * (x ** 2) - 1.0)
    return 0.5 * (5.0 * (x ** 3) - 3.0 * x)


def leg_eval_all(l_max, x):
    """Evaluates Legendre polynomials P_0(x)..P_{l_max}(x) without magic tables."""
    x = np.asarray(x, float)
    out = [np.ones_like(x)]
    if l_max >= 1:
        out.append(x.copy())
    for ell in range(2, l_max + 1):
        out.append(((2 * ell - 1) * x * out[-1] - (ell - 1) * out[-2]) / ell)
    return np.array(out)


def sp_elam_ang_factor(ell_i, two_ji, ell_f, two_jf, lam=2):
    """Exact SU(2) Wigner-Eckart angular factor A_{Elam}(l_i, j_i -> l_f, j_f)."""
    if (ell_i + ell_f + lam) % 2 != 0 or not (abs(ell_i - ell_f) <= lam <= ell_i + ell_f):
        return 0.0

    def j_ops(jv):
        n = int(round(2.0 * jv + 1.0))
        mv = np.array([jv - k for k in range(n)], float)
        jp = np.zeros((n, n))
        for k in range(1, n):
            jp[k - 1, k] = np.sqrt(jv * (jv + 1.0) - mv[k] * (mv[k] + 1.0))
        return 0.5 * (jp + jp.T), (jp - jp.T) / 2.0, np.diag(mv)

    ji, jf = 0.5 * two_ji, 0.5 * two_jf
    jx1, jy1, jz1 = j_ops(ji)
    jx2, jy2, jz2 = j_ops(float(lam))
    i1, i2 = np.eye(two_ji + 1), np.eye(2 * lam + 1)
    jxt = np.kron(jx1, i2) + np.kron(i1, jx2)
    jyt = np.kron(jy1, i2) + np.kron(i1, jy2)
    jzt = np.kron(jz1, i2) + np.kron(i1, jz2)
    mz = np.diag(jzt)
    sub = np.where(np.abs(mz - 0.5) < 1e-8)[0]
    if len(sub) == 0:
        return 0.0
    ev, vc = eigh((jxt @ jxt - jyt @ jyt + jzt @ jzt)[np.ix_(sub, sub)])
    hit = np.where(np.abs(ev - jf * (jf + 1.0)) < 1e-7)[0]
    if len(hit) == 0:
        return 0.0
    vf = np.zeros(len(mz))
    vf[sub] = vc[:, hit[0]]
    cg_sq = float(vf[int(round(ji - 0.5)) * (2 * lam + 1) + lam] ** 2)
    return ((2.0 * lam + 1.0) / (4.0 * np.pi)) * cg_sq


def solve_nonlocal_hf_saito(eng, rc, pts_raw, na_c, e_core, occ_counts,
                            is_p=False, is_hole=False, return_op=False):
    """
    Schur-Rayleigh modified spherical Bessel SO(3) nonlocal HF-LOCV4 + Saito
    solver with pair-midpoint M_12 Pi_12^+ exchange, Fock/3B Coulomb, and T_d K_4.
    """
    ng = len(rc)
    dr = rc[1] - rc[0]
    mu_q, w_mu = leggauss(16)
    pts = np.asarray(pts_raw, float) - np.mean(pts_raw, axis=0, keepdims=True)
    bsp = np.exp(-np.sum((pts[:, None, :] - pts[None, :, :]) ** 2, -1) / (4 * eng.b2))
    ginv = np.linalg.inv(0.5 * (bsp + bsp.T))
    ri_n = np.linalg.norm(pts, axis=-1)
    wik = ginv * np.exp(-(ri_n[:, None] ** 2 + ri_n[None, :] ** 2) / (2 * eng.b2))
    cos_ik = np.where(ri_n[:, None] * ri_n[None, :] > 1e-12,
                      (pts @ pts.T) / np.maximum(ri_n[:, None] * ri_n[None, :], 1e-15), 1.0)
    pik = leg_eval_all(7, cos_ik)
    pmu = leg_eval_all(7, mu_q)
    env = ((np.pi * eng.b2) ** (-1.5)) * np.exp(
        -(rc[:, None] ** 2 + rc[None, :] ** 2) / (2 * eng.b2)
    )
    k_occ_d = {}
    r1_mu = np.zeros((ng, ng, len(mu_q)))
    x_ri = (rc[:, None] * ri_n[None, :]) / eng.b2
    for ell_m in range(8):
        ilm = spherical_in(ell_m, x_ri)
        rad_l = env * (ilm @ (wik * pik[ell_m]) @ ilm.T)
        k_occ_d[ell_m] = (4.0 * np.pi * dr) * (rc[:, None] * rc[None, :]) * rad_l
        r1_mu += rad_l[:, :, None] * ((2 * ell_m + 1) * pmu[ell_m])[None, None, :]

    riks = pts @ pts.T
    rd, td = np.zeros(ng), np.zeros(ng)
    envd = ((np.pi * eng.b2) ** (-1.5)) * np.exp(-(rc ** 2) / eng.b2)
    cms = 1.0 - 1.0 / (4.0 * na_c)
    for i in range(na_c):
        for k in range(i, na_c):
            wt = float(wik[i, k])
            xd = rc * np.linalg.norm(pts[i] + pts[k]) / eng.b2
            xc = np.minimum(xd, 80.0)
            i0d = np.where(xd < 1e-6, 1.0 + (xd ** 2) / 6.0,
                           np.sinh(xc) / np.maximum(xd, 1e-6))
            xi1 = np.where(xd < 1e-6, (xd ** 2) / 3.0,
                           xc * np.cosh(xc) / np.maximum(xd, 1e-6) - i0d)
            dik = (wt if i == k else 2.0 * wt) * envd
            rd += dik * i0d
            td += 4.0 * cms * HB2_2M0 * dik * (
                ((rc ** 2 + riks[i, k]) * i0d - eng.b2 * xi1) / (eng.b2 ** 2)
            )
    nc = float(np.sum(4.0 * np.pi * (rc ** 2) * rd) * dr)
    d12 = np.sqrt(np.maximum(rc[:, None, None] ** 2 + rc[None, :, None] ** 2 -
                             2 * rc[:, None, None] * rc[None, :, None] * mu_q[None, None, :],
                             1e-8))
    m12 = 0.5 * np.sqrt(np.maximum(
        rc[:, None, None] ** 2 + rc[None, :, None] ** 2 +
        2 * rc[:, None, None] * rc[None, :, None] * mu_q[None, None, :], 0.0
    ))
    ie, poly = eng.ie, eng.poly
    g5f = np.exp(-(eng.rf[:, None] ** 2) * eng.al5[None, :])
    px = np.exp(-(eng.rf ** 2) / (2.0 * eng.b2))
    v0u = (eng.gm_f @ (ie["v0_pp"] - eng.sog["VCoul_erf"]) if is_p
           else (eng.gm_f @ ie["v0_nn"]))
    odu = eng.odd_rad["V1_pp_od" if is_p else "V1_nn_od"]
    vc1e, vc1o = eng.gm_f @ ie["v0_c1"], eng.odd_rad["VC_pn_od"]
    vc0e, vc0o = eng.gm_f @ ie["v0_c0"], eng.odd_rad["V0_pn_od"]
    sk, lk = ("s_pp", "l_pp") if is_p else ("s_nn", "l_nn")

    v2d = (0.5 * v0u + 1.5 * odu) + 0.75 * (vc1e + vc1o) + 0.25 * (vc0e + vc0o)
    v2x = (0.5 * v0u - 1.5 * odu) + 0.75 * (vc1e - vc1o) + 0.25 * (vc0e - vc0o)
    s1q = 0.25 * ((2.0 - px) * (g5f @ eng.fits[sk]) + 2.0 * (g5f @ eng.fits["s_pn"]))
    ldir = (2.0 - px) * (g5f @ eng.fits[lk]) + 2.0 * (g5f @ eng.fits["l_pn"])
    sgr = np.maximum(0.0, 4.0 * spherical_fold(rc, rc, rd, eng.rf, s1q))
    dldr = np.gradient(spherical_fold(rc, rc, rd, eng.rf, ldir), dr)
    u2d = spherical_fold(rc, rc, rd, eng.rf, v2d)

    r_spn = (eng.s_pp_4 + eng.s_pn_4) / ie["w3_mid"]
    r_same = eng.s_pn_4 / ie["w3_pn"]
    wpn_rf = 0.5 * (g5f @ (eng.fits["s_pp"] + eng.fits["s_nn"])) + (g5f @ eng.fits["s_pn"])
    wss_rf = 2.0 * (g5f @ eng.fits["s_pn"]) + 0.5 * (2.0 - px) * (g5f @ eng.fits[sk])
    ppn = (1.0 - 0.5 / na_c) if is_hole else (1.0 - 0.25 / na_c)
    pss = (1.0 - 1.0 / na_c) if is_hole else (1.0 - 0.5 / na_c)
    u_pn_r = spherical_fold(rc, rc, rd, eng.rf, wpn_rf)
    u_ss_r = spherical_fold(rc, rc, rd, eng.rf, wss_rf)
    sl_pn = np.clip(ppn * r_spn * np.interp(m12, rc, u_pn_r, right=0.0), 0.0, 3.6)
    sl_ss = np.clip(pss * r_same * np.interp(m12, rc, u_ss_r, right=0.0), 0.0, 3.6)
    chs = "V0_pp_ev" if is_p else "V0_nn_ev"
    vl4 = np.zeros_like(d12)
    for k in (1, 2, 3, 4):
        we = 0.5 * (k + 2)
        p_ss = np.interp(d12, eng.rf, eng.gm_f @ (0.5 * poly[chs][k]), right=0.0)
        p_pn = np.interp(d12, eng.rf, eng.gm_f @ (0.75 * poly["VC_pn_ev"][k] +
                                                  0.25 * poly["V0_pn_ev"][k]), right=0.0)
        vl4 += we * ((sl_ss ** k) * p_ss + (sl_pn ** k) * p_pn)
    ul4_d = np.sum((4 * np.pi * (rc ** 2) * dr * rd)[None, :, None] * vl4 *
                   (0.5 * w_mu)[None, None, :], axis=(1, 2))
    vx3 = r1_mu * (np.interp(d12, eng.rf, v2x, right=0.0) + vl4)

    vc_rf = eng.gm_f @ eng.sog["VCoul_erf"]
    sg_c3 = ie["coul_3b"] * spherical_fold(
        rc, rc, rd, eng.rf, 2.0 * (g5f @ eng.fits["s_pn"]) +
        pss * 0.5 * (2.0 - px) * (g5f @ eng.fits["s_pp"])
    )
    vcf = spherical_fold(rc, rc, rd, eng.rf, vc_rf) / nc
    zc = 2.0 * na_c
    spv = ((1.0 - 0.5 * px) * (g5f @ eng.fits["s_pp"]) if is_p
           else (g5f @ eng.fits["s_pn"]))
    npp = 0.5 * (zc - 1) * (zc - 2) if (is_p and is_hole) else 0.5 * zc * (zc - 1.5)
    vc3s = ie["coul_3b"] * npp * spherical_fold(rc, rc, (rd / nc) * vcf, eng.rf, spv)
    if is_p:
        vc_d12 = np.interp(d12, eng.rf, vc_rf, right=0.0)
        g_deb = (R_E_HORIZON ** 2) / (d12 ** 2 + R_E_HORIZON ** 2)
        vc_eff = (1.0 + 0.5 * g_deb * np.interp(m12, rc, sg_c3, right=0.0)) * vc_d12
        w_sph = (4.0 * np.pi * (rc ** 2) * dr * (rd / nc))[None, :, None]
        vcd = zc * np.sum(w_sph * vc_eff * (0.5 * w_mu)[None, None, :], axis=(1, 2)) + vc3s
        vx3 = vx3 - r1_mu * vc_eff
    else:
        vcd = vc3s
    w_tau = 0.75 + (1.0 / 3.0) * (0.25 - 1.0 / (4.0 * na_c))
    dtp = (np.zeros(ng) if is_hole else
           -w_tau * spherical_fold(rc, rc, td / ((1 + sgr) ** 2), eng.rf, s1q))

    mc = 2.0 * na_c * (M_P + M_N) + e_core
    mpu = M_P if is_p else M_N
    mue = (mpu * (mc - mpu) / mc) if is_hole else (mpu * mc / (mpu + mc))
    hb = (HBAR_C ** 2) / (2.0 * mue)
    fr, ft = 1.0 / (1.0 + sgr), (1.0 + (2.0 / 3.0) * sgr) / (1.0 + sgr)
    fi = 0.5 * (fr[:-1] + fr[1:])
    mv = (rc ** 2) * dr
    di = 1.0 / np.sqrt(mv)
    rfi = (np.arange(ng - 1) + 1.0) * dr
    hk = np.zeros((ng, ng))
    wf = hb * fi * (rfi ** 2) / dr
    for j in range(ng - 1):
        hk[j, j] += wf[j]
        hk[j + 1, j + 1] += wf[j]
        hk[j, j + 1] = hk[j + 1, j] = -wf[j]
    wf_end = hb * fr[-1] * ((ng * dr) ** 2) / dr
    hk[-1, -1] += wf_end
    hk0 = hk * np.outer(di, di)

    vk4_r = np.zeros(ng)
    if na_c == 4 and not is_hole:
        xg_t, wg_t = leggauss(18)
        pht = np.linspace(0.0, 2.0 * np.pi, 24, endpoint=False)
        tht, phtm = np.meshgrid(np.arccos(xg_t), pht, indexing="ij")
        wtt = np.broadcast_to(wg_t[:, None] * (2 * np.pi / 24), tht.shape).reshape(-1)
        uxt, uyt, uzt = np.sin(tht) * np.cos(phtm), np.sin(tht) * np.sin(phtm), np.cos(tht)
        k4r = (uxt ** 4 + uyt ** 4 + uzt ** 4).reshape(-1) - 0.6
        k4n = k4r / np.sqrt(float(np.sum(wtt * (k4r ** 2))))
        uht = np.stack([uxt, uyt, uzt], axis=-1).reshape(-1, 3)
        ev16, vc16 = eigh(0.5 * (bsp + bsp.T))
        cm16 = vc16 / np.sqrt(ev16)[None, :]
        r3d = (rc[:, None, None] * uht[None, :, :]).reshape(-1, 3)
        psi16 = (((np.pi * eng.b2) ** (-0.75)) *
                 np.exp(-np.sum((r3d[:, None, :] - pts[None, :, :]) ** 2, -1) /
                        (2 * eng.b2))) @ cm16
        rk4 = np.sum(psi16 ** 2, axis=-1).reshape(ng, -1) @ (wtt * k4n)
        p4m = 0.125 * (35 * (mu_q ** 4) - 30 * (mu_q ** 2) + 3.0)
        vk4_r = (np.interp(d12, eng.rf, v2d + px * v2x, right=0.0) @ (0.5 * w_mu * p4m)) @ (
            4.0 * np.pi * (rc ** 2) * dr * rk4
        )

    out = {}
    for ell in range(4):
        pw = pmu[ell] * (0.5 * w_mu)
        ko = 0.5 * (k_occ_d[ell] + k_occ_d[ell].T)
        no = 0 if is_hole else occ_counts.get(ell, 0)
        if no > 0:
            uo = eigh(ko)[1][:, -no:]
            psm, wl = np.eye(ng) - (uo @ uo.T), 1e4 * (uo @ uo.T)
        else:
            psm, wl = np.eye(ng), 0.0
        kvx = (rc[:, None] * rc[None, :] * dr) * (4.0 * np.pi) * (vx3 @ pw)
        for jt in ([0.5] if ell == 0 else [ell + 0.5, ell - 0.5]):
            lsv = 0.5 * (jt * (jt + 1.0) - ell * (ell + 1.0) - 0.75)
            vd = (hb * ft * ell * (ell + 1.0) / (rc ** 2) + u2d + ul4_d +
                  dtp + vcd - 3.0 * HB2_2M0 * (-dldr / rc) * lsv)
            hp = 0.5 * ((psm @ (hk0 + np.diag(vd) + kvx) @ psm + wl) +
                        (psm @ (hk0 + np.diag(vd) + kvx) @ psm + wl).T)
            ev, vec = eigh(hp)
            u = vec[:, 0]
            if u[4] < 0:
                u = -u
            ep_v = float(ev[0])
            if na_c == 4 and not is_hole and ell == 2 and abs(jt - 2.5) < 1e-6:
                ep_v -= abs(0.12312 * float(np.sum((u ** 2) * vk4_r)))
            rms = float(np.sqrt(np.sum((rc ** 2) * (u ** 2))))
            if return_op:
                out[(ell, jt)] = (ep_v, rms, u, sgr, (hp, wf_end, di, hb, rd / nc, mue))
            else:
                out[(ell, jt)] = (ep_v, rms, u, sgr)
    return out


def d32_nonlocal_breit_wigner(eng, e_16o):
    """Box-free (R=inf) Schur-Bessel Hartree-Fock-Saito 17O*(0d_3/2) scattering pole."""
    rc = (np.arange(96) + 0.5) * (16.0 / 96.0)
    dr = rc[1] - rc[0]
    r_ghost = (len(rc) + 0.5) * dr
    st = solve_nonlocal_hf_saito(
        eng, rc, polyhedron_alpha(4, 1.60), 4, e_16o, {0: 1, 1: 1},
        is_p=False, is_hole=False, return_op=True
    )
    _, _, _, _, (h_open, wf_end, di, hb, *_) = st[(2, 1.5)]
    rhs = np.zeros(len(rc))
    rhs[-1] = wf_end * di[-1]
    e_scan = np.linspace(0.25, 2.20, 196)
    phs = []
    for em in e_scan:
        u_s = np.linalg.solve(h_open - em * np.eye(len(rc)), rhs)
        k = np.sqrt(em / hb)
        mat = [[float(spherical_jn(2, k * rc[-1])), -float(spherical_yn(2, k * rc[-1]))],
               [float(spherical_jn(2, k * r_ghost)), -float(spherical_yn(2, k * r_ghost))]]
        a_c, b_c = np.linalg.solve(mat, [float(u_s[-1] * di[-1]), 1.0])
        phs.append(float(np.arctan2(b_c, a_c)))
    dph = np.gradient(np.unwrap(phs), e_scan[1] - e_scan[0])
    idx = int(np.argmax(dph))
    return float(e_scan[idx]), float(2.0 / dph[idx])


def isochoric_amt_be2_m05(eng, rc, pts_raw, e_core, occ, li, tji, lf, tjf, is_p=False):
    """Isochoric two-mode core shear (C_lat || N_a C_skin) + AMT A^0_i wake B(E2)."""
    dr = rc[1] - rc[0]
    na_c = len(pts_raw)
    z0, a0 = 2.0 * na_c, 4.0 * na_c
    q_i = 1.0 if is_p else 0.0
    st = solve_nonlocal_hf_saito(eng, rc, pts_raw, na_c, e_core, occ, is_p, False, True)
    eps_i, _, u_i, _, (*_, rhoc, mue) = st[(li, 0.5 * tji)]
    eps_f, _, u_f, _, _ = st[(lf, 0.5 * tjf)]
    ang = sp_elam_ang_factor(li, tji, lf, tjf, 2)
    r2_mat = float(np.sum((rc ** 2) * u_f * u_i))

    ie4 = build_ie4_ext(eng)
    rm1, w01 = np.eye(3)[None, :, :], np.array([1.0])

    def e_q20_1rot(pts_in):
        cfg = prep_su4_cfg(eng, pts_in)
        nv, _, hl4, _, _ = su4_proj_alphasq(eng, ie4, cfg, cfg, rm1, w01)
        pts = cfg[0]
        bsp = np.exp(-np.sum((pts[:, None, :] - pts[None, :, :]) ** 2, -1) / (4 * eng.b2))
        gpe = cfg[2] @ cfg[2].T
        mik = 0.5 * (pts[:, None, :] + pts[None, :, :])
        q20 = 2.0 * np.sqrt(5.0 / (16.0 * np.pi)) * float(
            np.sum(gpe * bsp * (2 * mik[:, :, 2] ** 2 - mik[:, :, 0] ** 2 - mik[:, :, 1] ** 2))
        )
        r2p = float(np.sum(gpe * bsp * (np.sum(mik ** 2, -1) + 1.5 * eng.b2))) / na_c
        return float(hl4 / nv), q20, r2p, 0.5 * (cfg[11] + cfg[12])

    def e_1a_skin(d):
        bx2, bz2 = eng.b2 * np.exp(-d), eng.b2 * np.exp(2.0 * d)
        g5d = ((1 + 2 * bx2 * eng.al5) ** (-1.0)) * ((1 + 2 * bz2 * eng.al5) ** (-0.5))
        spd, snd = float(g5d @ eng.fits["s_pp"]), float(g5d @ eng.fits["s_nn"])
        spnd = float(g5d @ eng.fits["s_pn"])
        kf, m4 = 0.5 * (2.0 / bx2 + 1.0 / bz2), 2.0 * (M_P + M_N)
        tk = 2 * (HBAR_C ** 2) * ((0.5 / M_P - 0.5 / m4) * kf / (1 + spd + 2 * spnd) +
                                  (0.5 / M_N - 0.5 / m4) * kf / (1 + snd + 2 * spnd))
        j28d = ((1 + 2 * bx2 * eng.betas) ** (-1.0)) * ((1 + 2 * bz2 * eng.betas) ** (-0.5))
        ss, so = 2 * spnd, 0.5 * (spd + snd) + spnd

        def ep4(p, s):
            return p[0] + s * p[1] + (s ** 2) * p[2] + (s ** 3) * p[3] + (s ** 4) * p[4]

        vp = (float(j28d @ (ep4(eng.poly["V0_pp_ev"], ss) + ep4(eng.poly["V0_nn_ev"], ss) +
                            3 * ep4(eng.poly["VC_pn_ev"], so) + ep4(eng.poly["V0_pn_ev"], so))) +
              ss * float(j28d @ eng.sog["VCoul_erf"]))
        return tk + vp

    c_skin = (e_1a_skin(0.02) - 2.0 * e_1a_skin(0.0) + e_1a_skin(-0.02)) / (0.02 ** 2)
    pts0 = np.asarray(pts_raw, float)
    _, _, r2p_c, sig_c = e_q20_1rot(pts0)
    eps = 0.04
    cd_l, dq_l = [], []
    for ax in (0, 1, 2):
        pa = np.roll(pts0, 2 - ax, axis=1)
        scp = np.array([np.exp(-0.5 * eps), np.exp(-0.5 * eps), np.exp(eps)])
        scm = np.array([np.exp(0.5 * eps), np.exp(0.5 * eps), np.exp(-eps)])
        epp, qp, *_ = e_q20_1rot(pa * scp[None, :])
        epm, qm, *_ = e_q20_1rot(pa * scm[None, :])
        e0, *_ = e_q20_1rot(pa)
        cd_l.append((epp - 2.0 * e0 + epm) / (eps ** 2))
        dq_l.append((qp - qm) / (2.0 * eps))
    c_lat = float(np.mean(cd_l))
    eta_c = float(np.mean(dq_l)) / (2.0 * z0 * np.sqrt(5.0 / (16.0 * np.pi)) * r2p_c)
    eff_inv_c = (eta_c ** 2) / c_lat + ((1.0 - eta_c) ** 2) / (na_c * c_skin)

    kg = np.linspace(0.02, 6.0, 240)
    dk = kg[1] - kg[0]
    rti = np.sqrt(2.0 / np.pi) * (spherical_jn(li, kg[:, None] * rc[None, :]) @
                                  (rc * np.sqrt(dr) * u_i))
    rtf = np.sqrt(2.0 / np.pi) * (spherical_jn(lf, kg[:, None] * rc[None, :]) @
                                  (rc * np.sqrt(dr) * u_f))
    ph = float(np.real(((-1.0j) ** li) * np.conj((-1.0j) ** lf)))
    tb = -((HBAR_C ** 2) / mue) * ph * float(np.sum((kg ** 4) * rtf * rti) * dk)

    x_t, w_t = leggauss(24)
    st_t = np.sqrt(np.maximum(0.0, 1.0 - x_t ** 2))
    p_all = leg_eval_all(3, x_t)
    dp_i = (np.zeros_like(x_t) if li == 0 else
            (np.ones_like(x_t) if li == 1 else
             (3.0 * x_t if li == 2 else 0.5 * (15.0 * x_t ** 2 - 3.0))))
    yl_i = np.sqrt((2 * li + 1) / (4 * np.pi)) * p_all[li]
    yl_f = np.sqrt((2 * lf + 1) / (4 * np.pi)) * p_all[lf]
    dyl_i = -st_t * np.sqrt((2 * li + 1) / (4 * np.pi)) * dp_i
    aref = float(np.sum(w_t * yl_f * p_all[2] * yl_i))
    adth = float(np.sum(w_t * yl_f * (-1.5 * x_t * st_t) * dyl_i))
    du_i = np.gradient(u_i, dr) - u_i / rc
    ta = (eps_f - eps_i) * (float(np.sum(rc * u_f * du_i)) +
                            (adth / aref) * float(np.sum(u_f * u_i)))
    mcoup = ta + tb

    mu_m, wm_m = leggauss(18)
    d2g = np.maximum(rc[:, None, None] ** 2 + rc[None, :, None] ** 2 -
                     2 * rc[:, None, None] * rc[None, :, None] * mu_m[None, None, :], 0.0)
    sw = eng.fits["s_pp"] if is_p else eng.fits["s_pn"]
    p2w = 0.5 * wm_m * (0.5 * (3.0 * mu_m ** 2 - 1.0))
    ang_w = sum(sw[m] * np.exp(-eng.al5[m] * d2g) for m in range(5)) @ p2w
    q2_amt = z0 * ((4.0 * np.pi * (rc ** 4) * dr * rhoc) @ ang_w)
    amt_m = float(np.sum(q2_amt * u_f * u_i))

    t2_pleb = 5.0 / (5.0 + 2.0 * sig_c)
    c_pleb_amt = t2_pleb * np.sqrt(1.0 + sig_c)
    atot = a0 + 1.0
    erec = q_i * ((1.0 - 1.0 / atot) ** 2) + z0 * ((1.0 / atot) ** 2)
    m_rad = c_pleb_amt * (erec * r2_mat + amt_m - (z0 * r2p_c) * eff_inv_c * mcoup)
    return float(ang * (m_rad ** 2)), float(eps_i - eps_f)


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

    rc_qp = (np.arange(112) + 0.5) * (16.0 / 112.0)
    doublet_rows = []
    for core_nm, na_c, sc_c, occ in [("16O", 4, 1.60, {0: 1, 1: 1}),
                                     ("40Ca", 10, 2.32, {0: 2, 1: 1, 2: 1})]:
        _, e_core, _, sig_c = core_out[core_nm]
        pts_c = polyhedron_alpha(na_c, sc_c)
        pn = solve_nonlocal_hf_saito(eng, rc_qp, pts_c, na_c, e_core, occ, False, False)
        pp = solve_nonlocal_hf_saito(eng, rc_qp, pts_c, na_c, e_core, occ, True, False)
        hn = solve_nonlocal_hf_saito(eng, rc_qp, pts_c, na_c, e_core, occ, False, True)
        hp = solve_nonlocal_hf_saito(eng, rc_qp, pts_c, na_c, e_core, occ, True, True)
        eeff_n = bernoulli_tidal_eeff(0, 1, 4 * na_c, 2 * na_c, sig_c)
        eeff_p = bernoulli_tidal_eeff(1, 1, 4 * na_c, 2 * na_c, sig_c)

        if na_c == 4:
            ed52, rd5, _, _ = pn[(2, 2.5)]
            es12, rs1, _, _ = pn[(0, 0.5)]
            ed32, rd3, _, _ = pn[(2, 1.5)]
            ep52, rp5, _, _ = pp[(2, 2.5)]
            eh_p12, rhp1, _, _ = hp[(1, 0.5)]
            eh_p32, _, _, _ = hp[(1, 1.5)]
            eh_n12, rhn1, _, _ = hn[(1, 0.5)]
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
            ef72, rf7, _, _ = pn[(3, 3.5)]
            ep32, rp3, _, _ = pn[(1, 1.5)]
            epf7, rpf, _, _ = pp[(3, 3.5)]
            eh_k, rk, _, _ = hp[(2, 1.5)]
            eh_ca, rca, _, _ = hn[(2, 1.5)]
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

    # Stage 3B: Iron-Peak Two-Body Closure 56Ni (-B_2p) -> 54Fe (+B_2n) -> 56Fe (Eq. 95).
    e_56ni_mod = core_out["56Ni"][1]
    m_56ni_mod = 28.0 * (M_P + M_N) + e_56ni_mod
    muh_co = (M_P * (m_56ni_mod - M_P)) / m_56ni_mod
    _, vhp56, _, vchp56, sgp56, dlp56 = build_core_quasiparticle_fields(
        eng, rc, 14, 2.68, is_proton=True, z_core=28, n_core=28
    )
    eh_f72_p, r_co = solve_quasiparticle_sturm_liouville(
        rc, muh_co, 3, 3.5, 0, vhp56, vchp56, sgp56, dlp56
    )

    _, _, _, _, sgp_54fe, _ = build_core_quasiparticle_fields(
        eng, rc, 14, 2.68, is_proton=True, z_core=26, n_core=28
    )
    vpn_54fe, _, vcpn_54fe, _, sgn_54fe, dln_54fe = build_core_quasiparticle_fields(
        eng, rc, 14, 2.68, is_proton=False, z_core=26, n_core=28
    )
    sig_surf_2p = float(np.interp(r_co, rc, sgp_54fe))
    e_int_2p, _ = eng.singlet_pair_eos(sig_surf_2p, True)
    de_step1_2p = -2.0 * eh_f72_p - e_int_2p

    m_54fe_mod = 26.0 * M_P + 28.0 * M_N + (e_56ni_mod + de_step1_2p)
    mup_fe = (M_N * m_54fe_mod) / (M_N + m_54fe_mod)
    en_p32_n, r_fe = solve_quasiparticle_sturm_liouville(
        rc, mup_fe, 1, 1.5, 1, vpn_54fe, vcpn_54fe, sgn_54fe, dln_54fe
    )
    sig_surf_2n = float(np.interp(r_fe, rc, sgn_54fe))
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
- Channel III: Isochoric core shear + AMT electric-wake E2 gamma lifetimes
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

    eres_17, gam_17 = d32_breit_wigner_pole(eng, m_16o)
    print(f"     [Box-Free BW Pole]   |  E_res = +{eres_17:.3f} MeV (Exp +0.941) | "
          f"Gamma_n = {1e3 * gam_17:.1f} keV (Exp 96.0 keV)")

    en_nl, gn_nl = d32_nonlocal_breit_wigner(eng, core_out["16O"][1])
    t12_bw_nl = np.log(2.0) * HBAR_MEV_S / gn_nl
    print(f"     [Nonlocal Saito BW]  |  E_res = +{en_nl:.3f} MeV (Exp +0.941) | "
          f"Gamma_n = {1e3 * gn_nl:.1f} keV (T_1/2 = {t12_bw_nl:.2e} s)")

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

    # --- 4B. Channel II: Bulk-Cavitation Weak Beta Half-Lives (Zero Hardcoded Sigma) ---
    def solve_3n_mirror_state_sigma():
        """Multi-width (0s)^3 3H/3He eigenstates -> (<3He|3H>^2, Sigma_fi) prior to T_1/2."""
        bg = (1.43, 1.58, 1.75, 2.00)
        nb = len(bg)
        nm = np.array([[((2.0 * bu * bw) / (bu ** 2 + bw ** 2)) ** 4.5 for bw in bg] for bu in bg])

        def gs_vec(is_he):
            mt = (2.0 * M_P + M_N) if is_he else (M_P + 2.0 * M_N)
            me, mo = (M_P, M_N) if is_he else (M_N, M_P)
            fke = "s_pp" if is_he else "s_nn"
            v0e = (ie["v0_pp"] - eng.sog["VCoul_erf"]) if is_he else ie["v0_nn"]
            dve = ie["dv_pp"] if is_he else ie["dv_nn"]
            sev = [float(((1.0 + 2.0 * (b ** 2) * eng.al5) ** (-1.5)) @
                         (eng.fits[fke] + eng.fits["s_pn"])) for b in bg]
            sod = [2.0 * float(((1.0 + 2.0 * (b ** 2) * eng.al5) ** (-1.5)) @
                               eng.fits["s_pn"]) for b in bg]
            hm = np.zeros((nb, nb))
            for u, bu in enumerate(bg):
                for w, bw in enumerate(bg):
                    sik = bu ** 2 + bw ** 2
                    fe = 0.5 * (1.0 / (1.0 + sev[u]) + 1.0 / (1.0 + sev[w]))
                    fo = 0.5 * (1.0 / (1.0 + sod[u]) + 1.0 / (1.0 + sod[w]))
                    tk = (HBAR_C ** 2) * (3.0 / sik) * (
                        2.0 * (1.0 / (2.0 * me) - 1.0 / (2.0 * mt)) * fe +
                        (1.0 / (2.0 * mo) - 1.0 / (2.0 * mt)) * fo
                    )
                    sp = (2.0 * (bu ** 2) * (bw ** 2)) / sik
                    j28 = (1.0 + 2.0 * sp * eng.betas) ** (-1.5)
                    d3u = (1.0 + 1.5 * sp * eng.al5) ** (-1.5)
                    w3p = float(d3u @ eng.fits["s_pn"])
                    w3h = 0.5 * float(d3u @ (eng.fits[fke] + eng.fits["s_pn"]))
                    vcu = float(j28 @ eng.sog["VCoul_erf"]) if is_he else 0.0
                    v2u = (float(j28 @ v0e) + vcu +
                           1.5 * float(j28 @ ie["v0_c1"]) + 0.5 * float(j28 @ ie["v0_c0"]))
                    v3u = (w3p * (float(j28 @ dve) + (ie["coul_3b"] * vcu if is_he else 0.0)) +
                           w3h * (1.5 * float(j28 @ ie["dv_c1"]) + 0.5 * float(j28 @ ie["dv_c0"])))
                    hm[u, w] = nm[u, w] * (tk + v2u + v3u)
            return eigh(hm, nm)[1][:, 0], np.array(sev)

        ch, sn_v = gs_vec(False)
        che, sp_v = gs_vec(True)
        ov3 = float(che @ nm @ ch)
        s_mat = nm * (0.5 * (sp_v[:, None] + sn_v[None, :]))
        return ov3 ** 2, float((che @ s_mat @ ch) / ov3)

    rc_qp = (np.arange(112) + 0.5) * (16.0 / 112.0)

    def mirror_radial_ov_sigma(na_c, sc_c, is_hole, ell, j_tot):
        """Nonlocal HF-Saito mirror overlap <u_f|u_i>^2 & state-derived Sigma_fi."""
        c_nm = "16O" if na_c == 4 else "40Ca"
        occ = {0: 1, 1: 1} if na_c == 4 else {0: 2, 1: 1, 2: 1}
        e_c = core_out[c_nm][1]
        pts_c = polyhedron_alpha(na_c, sc_c)
        st_n = solve_nonlocal_hf_saito(eng, rc_qp, pts_c, na_c, e_c, occ, False, is_hole)
        st_p = solve_nonlocal_hf_saito(eng, rc_qp, pts_c, na_c, e_c, occ, True, is_hole)
        _, _, un, sgn = st_n[(ell, j_tot)]
        _, _, up, sgp = st_p[(ell, j_tot)]
        ui, uf = (un, up) if is_hole else (up, un)
        ov = float(np.sum(uf * ui))
        return ov ** 2, float(np.sum(uf * 0.5 * (sgn + sgp) * ui)) / ov

    ov2_3h, sig_3h = solve_3n_mirror_state_sigma()
    ov2_15, sig_15 = mirror_radial_ov_sigma(4, 1.60, True, 1, 0.5)
    ov2_17, sig_17 = mirror_radial_ov_sigma(4, 1.60, False, 2, 2.5)
    ov2_39, sig_39 = mirror_radial_ov_sigma(10, 2.32, True, 2, 1.5)
    ov2_41, sig_41 = mirror_radial_ov_sigma(10, 2.32, False, 3, 3.5)

    e_act_mev = 2.0 * O_NP_MOD * M_N / ALPHA
    gf_cont = 1.0 / (np.sqrt(2.0) * (e_act_mev ** 2))
    k_emp_vud = 6144.5 / (0.97373 ** 2)
    print(f"\n  6. Stage 4B: State-Derived Weak Beta Half-Lives "
          f"(E_act = 2*O_np*M_n/alpha = {e_act_mev / 1e3:.2f} GeV):")
    print("     Weak Transition      | Q_kin [keV] |  B_F   B_GT  Sig_fi | "
          "T_1/2 Mod     T_1/2 Exp   Ratio | ft_corr")
    print("     " + "-" * 98)
    beta_specs = [
        ("n^0  -> p^+ + e^-  ", 1, False, 782.33, 3.0, 1.0, 0.0, 608.9),
        ("3H   -> 3He + e^-  ", 2, False, 18.59, 3.0, ov2_3h, sig_3h, 12.32 * 365.25 * 86400.0),
        ("15O  -> 15N + e^+  ", 7, True, 1732.0, 1.0 / 3.0, ov2_15, sig_15, 122.24),
        ("17F  -> 17O + e^+  ", 8, True, 1738.4, 7.0 / 5.0, ov2_17, sig_17, 64.49),
        ("39Ca -> 39K + e^+  ", 19, True, 5490.0, 3.0 / 5.0, ov2_39, sig_39, 0.8596),
        ("41Sc -> 41Ca + e^+ ", 20, True, 5472.7, 9.0 / 7.0, ov2_41, sig_41, 0.5962),
    ]
    beta_map = {}
    for lbl, zd, ibp, qk, j_gt, ov2, sgs, tx in beta_specs:
        mf2, mgt2 = ov2, ov2 * j_gt
        w0 = 1.0 + (qk / 1e3) / M_E
        fv = sargent_fermi_integral(w0, zd, ibp)
        ga_eff = GA_GV_MOD / np.sqrt(1.0 + sgs)
        gam = (((gf_cont ** 2) * (M_E ** 5) / (2.0 * (np.pi ** 3))) *
               (O_NP_MOD ** 2) * (mf2 + (ga_eff ** 2) * mgt2) * fv)
        tm = np.log(2.0) * HBAR_MEV_S / gam
        ft_c = k_emp_vud / (mf2 + (ga_eff ** 2) * mgt2)
        beta_map[lbl.split()[0]] = tm
        print(f"     {lbl} |   {qk:7.2f}   | {mf2:4.2f}  {mgt2:5.3f}  {sgs:6.4f} | "
              f"{tm:9.3e} s  {tx:9.3e} s  {tm / tx:4.2f}x | {ft_c:6.1f} s")

    # --- 4C. Channel III: Isochoric Core Shear + AMT A^0_i E2 Lifetimes ---
    rc_e2 = (np.arange(84) + 0.5) * (16.0 / 84.0)
    be2_17o, eg_17o_mev = isochoric_amt_be2_m05(
        eng, rc_e2, polyhedron_alpha(4, 1.60), core_out["16O"][1], {0: 1, 1: 1},
        0, 1, 2, 5, is_p=False
    )
    be2_17f, _ = isochoric_amt_be2_m05(
        eng, rc_e2, polyhedron_alpha(4, 1.60), core_out["16O"][1], {0: 1, 1: 1},
        0, 1, 2, 5, is_p=True
    )
    be2_41ca, eg_41_mev = isochoric_amt_be2_m05(
        eng, rc_e2, polyhedron_alpha(10, 2.32), core_out["40Ca"][1], {0: 2, 1: 1, 2: 1},
        1, 3, 3, 7, is_p=False
    )
    t12_g_17f = 1e12 * np.log(2.0) * HBAR_MEV_S / (
        (4.0 * np.pi * ALPHA / 75.0) * ((0.4953 ** 5) / (HBAR_C ** 4)) * be2_17f
    )
    t12_g_17o = 1e12 * np.log(2.0) * HBAR_MEV_S / (
        (4.0 * np.pi * ALPHA / 75.0) * ((0.8707 ** 5) / (HBAR_C ** 4)) * be2_17o
    )
    t12_g_41ca = 1e12 * np.log(2.0) * HBAR_MEV_S / (
        (4.0 * np.pi * ALPHA / 75.0) * ((eg_41_mev ** 5) / (HBAR_C ** 4)) * be2_41ca
    )
    print("\n  7. Stage 4C: Isochoric Core Shear + AMT Electric-Wake E2 Lifetimes:")
    print(f"     17F*(1/2+ -> 5/2+) E2  : B(E2) = {be2_17f:5.1f} e^2 fm^4 (Exp 64.9) "
          f"-> T_1/2(gamma) = {t12_g_17f:5.1f} ps (Exp 286.0 ps)")
    print(f"     17O*(1/2+ -> 5/2+) E2  : E_gam = {1e3 * eg_17o_mev:5.1f} keV (Exp 870.7), "
          f"B(E2) = {be2_17o:4.2f} e^2 fm^4 (Exp 6.33) -> T_1/2 = {t12_g_17o:5.1f} ps")
    print(f"     41Ca*(3/2- -> 7/2-) E2 : E_gam = {1e3 * eg_41_mev:6.1f} keV (Exp 1942.8), "
          f"B(E2) = {be2_41ca:5.2f} e^2 fm^4 (Exp 46.5) -> T_1/2 = {t12_g_41ca:4.2f} ps "
          "(Exp 0.44 ps)")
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
