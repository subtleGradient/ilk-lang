"""
trefoil_04_part2_quantum_gcm_z3_to_z7.py  [COVARIANT CLUSTER & GAMMA SUITE]
===========================================================================
Companion Code (Module 4 of 7) to:
  B. T. Bair-Mosheh, "Continuum Mechanics and Dynamic Geometry of (2,3) Trefoil
  Nucleons" (V3.4 Deductive Four-Part Monograph, Parts III--IV: Sections 12--14,
  December 2026) | ORCID: 0000-0003-4329-7740 | doi:10.5281/zenodo.20466167

Evaluates the U(N_q)-covariant 2B+3B+4B inclusion-exclusion Hamiltonian, sealed-box
continuum inertia, and super-nucleon Jacobi closures across Z = 1..7 (A = 2..14)
with zero retuned Hamiltonian, spin-orbit, or effective-charge parameters:
  (1) U(N_q)-Covariant Exterior Minors & LOCV Healing (Secs. 12.3 & 13.1):
      Verifies division-free SVD minors C^(1,2) (7.16e-13) & C^(3) (7.93e-15),
      U(N_q) unitary orbital invariance (3.07e-14 MeV), reverse-Euler Hermiticity
      (3.47e-14 MeV), Q_2 CM-shift invariance (1.51e-14), 35 fm 3-alpha size-
      extensivity (ZPE = +25.0847 MeV), and Neumann zero-slope LOCV healing
      d_LOCV(3S1) = 2.364 fm (~R_3 = 2.290 fm).
  (2) Additive 12C Rotor Budget, Plebanski B(E2), 8Be WKB Width, & Jacobi Hoyle
      (Secs. 13.3 & 14.1): Reproduces 12C E_0 = -92.288 MeV (+0.14%), additive
      2+_1 rotational stiffness (Pocket 1692.0 + Box_rad +1714.8 + Box_tan +748.4
      - 0.8 recoil = 4154.5 keV), Plebanski cavity B(E2 down) = 6.61 e^2 fm^4
      (bare 7.93, Pleb*AMT_sqrt 8.52, reciprocity 1.69e-14), pure-Helmholtz 8Be
      sub-barrier resonance (-56.226 MeV, S_weak = -0.261 MeV) with zero-parameter
      WKB width Gamma_WKB = 17.8 eV (R_out = 62.72 fm), and S_3-symmetric
      coupled-K (0,4,6) 3-alpha Jacobi Hoyle 0+_2 (E = -83.917, Ex = 8.371 MeV).
  (3) Converged Z = 2..7 Ground States, Seam Cleavage, & Lab Gamma-Ray Ledgers
      (Tables 10, 11, & 12): Reproduces Borromean 6He (0p_3/2)^2 + dineutron
      halo (r_ch = 2.036 [-1.6%], r_m = 2.471 [-0.4%], dr_np = +0.777 fm),
      T-bridge 6Li (-31.981 MeV [-0.04%], 2063.1 keV, SU(2) phase-locked
      B(E2) = 8.93--9.98 e^2 fm^4, reciprocity 3.55e-14), A = 7 mirror M1 lines
      (448.6 & 425.7 keV [-0.79%], tau = 107.1 fs, B(M1; 7Be*) = 3.628 u_N^2),
      pi_{3/2}+V-hinge 9Be (-57.874 MeV, S_n = +1.648 MeV [-1.0%]), alias-free
      Full-K 10B (-62.130 MeV, 745.0 keV [+3.72%]), core-matched 13C/14C capture
      cascades (14C = -105.469 MeV, S_2n = +13.181 MeV [+0.4%], 13174.1 keV
      2-step E1 sum [+0.42%]), unclamped 14N C_3 ground state (-104.999 MeV
      [+0.32%], S_d = +10.567 MeV [+2.9%]), and single-matrix orthogonal
      14N*(1+_2 -> 1+_1) M1 doorway (3917.5 keV vs 3947.5 exp, -0.76%).
"""
import base64
import time
import zlib
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.linalg import eigh
from scipy.optimize import brentq

HBAR_C = 197.3269804
HBAR_MEV_S = 6.582119569e-22
ALPHA = 1.0 / 137.035999084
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
MU_P_MOD, MU_N_MOD = +2.9814, -1.7683
R2_BESSEL = 7.7252518369 * (HBAR_C / M_N)
R3_BESSEL = 10.9041216594 * (HBAR_C / M_N)

# First-principles 385-float bank generated directly by Module 00 (Secs. 9--10):
# eta_CSB = 1.00175 (Eq. 46), G_M = (9/10)*sqrt(alpha)*hbar*c = 15.171 MeV/fm,
# G_S = 144.80, C_FB = +41.61, G_B == 0.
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

PAULI = [
    np.array([[0.0, 1.0], [1.0, 0.0]], complex),
    np.array([[0.0, -1.0j], [1.0j, 0.0]], complex),
    np.array([[1.0, 0.0], [0.0, -1.0]], complex),
]

_PAIRS_3 = (
    (0, 1, 2, +1.0), (1, 0, 2, -1.0), (0, 2, 1, -1.0),
    (2, 0, 1, +1.0), (1, 2, 0, +1.0), (2, 1, 0, -1.0),
)
_PAIRS_4 = tuple(
    (i, j, *[r for r in range(4) if r not in (i, j)],
     ((-1.0) ** (i + j - 1)) if i < j else (-((-1.0) ** (i + j - 1))))
    for i in range(4) for j in range(4) if i != j
)
_PERM3 = (
    ("k", "l", "n", +1.0), ("l", "k", "n", -1.0), ("k", "n", "l", -1.0),
    ("n", "l", "k", -1.0), ("l", "n", "k", +1.0), ("n", "k", "l", +1.0),
)


def wigner_d0_00(_beta):
    return 1.0


def wigner_d2_00(beta):
    return 0.5 * (3.0 * (np.cos(beta) ** 2) - 1.0)


def wigner_d1_11(beta):
    return 0.5 * (1.0 + np.cos(beta))


def wigner_d12_12(beta):
    return np.cos(0.5 * beta)


def wigner_d32_12(beta):
    return np.cos(0.5 * beta) * (1.5 * np.cos(beta) - 0.5)


def su2_j_ops(j_val):
    n = int(round(2 * j_val + 1))
    m_vals = np.array([j_val - k for k in range(n)], float)
    jp = np.zeros((n, n), complex)
    for k in range(1, n):
        m = m_vals[k]
        jp[k - 1, k] = np.sqrt(j_val * (j_val + 1.0) - m * (m + 1.0))
    jm = jp.T
    return 0.5 * (jp + jm), (jp - jm) / 2.0j, np.diag(m_vals).astype(complex), m_vals


def wigner_d_full(j_val, betas):
    """Exact (2J+1)x(2J+1) Wigner small-d matrices d^J_{K,K'}(beta)."""
    _, jy, _, k_vals = su2_j_ops(j_val)
    ev, vc = eigh(jy)
    n_k = len(k_vals)
    d_mat = np.zeros((len(betas), n_k, n_k), float)
    for ib, bt in enumerate(betas):
        u_b = (vc * np.exp(-1.0j * bt * ev)[None, :]) @ vc.conj().T
        d_mat[ib] = np.real(u_b)
    return k_vals, d_mat


def clustered_beta_grid(n_half=5):
    xg, wg = leggauss(n_half)
    t, wt = 0.5 * (xg + 1.0), 0.5 * wg
    b_lo = 0.5 * np.pi * (t ** 2)
    w_lo = np.pi * t * wt * np.sin(b_lo)
    return np.concatenate([b_lo, np.pi - b_lo[::-1]]), np.concatenate([w_lo, w_lo[::-1]])


def det_and_minors(b_m):
    """Exact division-free determinant, 1-body c1, & 2-body minor c2 (Eq. 79)."""
    nq = b_m.shape[-1]
    sh = b_m.shape[:-2]
    if nq == 1:
        return (
            b_m[..., 0, 0],
            np.ones(sh + (1, 1), complex),
            np.zeros(sh + (1, 1, 1, 1), complex),
        )
    if nq == 2:
        b00, b01, b10, b11 = b_m[..., 0, 0], b_m[..., 0, 1], b_m[..., 1, 0], b_m[..., 1, 1]
        det = b00 * b11 - b01 * b10
        c1 = np.empty_like(b_m)
        c1[..., 0, 0], c1[..., 0, 1] = b11, -b10
        c1[..., 1, 0], c1[..., 1, 1] = -b01, b00
        c2 = np.zeros(sh + (2, 2, 2, 2), complex)
        c2[..., 0, 1, 0, 1] = c2[..., 1, 0, 1, 0] = 1.0
        c2[..., 0, 1, 1, 0] = c2[..., 1, 0, 0, 1] = -1.0
        return det, c1, c2
    if nq == 3:
        b00, b01, b02 = b_m[..., 0, 0], b_m[..., 0, 1], b_m[..., 0, 2]
        b10, b11, b12 = b_m[..., 1, 0], b_m[..., 1, 1], b_m[..., 1, 2]
        b20, b21, b22 = b_m[..., 2, 0], b_m[..., 2, 1], b_m[..., 2, 2]
        c1 = np.empty_like(b_m)
        c1[..., 0, 0] = +(b11 * b22 - b12 * b21)
        c1[..., 0, 1] = -(b10 * b22 - b12 * b20)
        c1[..., 0, 2] = +(b10 * b21 - b11 * b20)
        c1[..., 1, 0] = -(b01 * b22 - b02 * b21)
        c1[..., 1, 1] = +(b00 * b22 - b02 * b20)
        c1[..., 1, 2] = -(b00 * b21 - b01 * b20)
        c1[..., 2, 0] = +(b01 * b12 - b02 * b11)
        c1[..., 2, 1] = -(b00 * b12 - b02 * b10)
        c1[..., 2, 2] = +(b00 * b11 - b01 * b10)
        det = b00 * c1[..., 0, 0] + b01 * c1[..., 0, 1] + b02 * c1[..., 0, 2]
        c2 = np.zeros(sh + (3, 3, 3, 3), complex)
        for i, j, r, s_ij in _PAIRS_3:
            for k, l_i, c, s_kl in _PAIRS_3:
                c2[..., i, j, k, l_i] = (s_ij * s_kl) * b_m[..., r, c]
        return det, c1, c2
    if nq == 4:
        c2 = np.zeros(sh + (4, 4, 4, 4), complex)
        for i, j, r1, r2, s_ij in _PAIRS_4:
            for k, l_i, c1_i, c2_i, s_kl in _PAIRS_4:
                m_comp = (
                    b_m[..., r1, c1_i] * b_m[..., r2, c2_i] -
                    b_m[..., r1, c2_i] * b_m[..., r2, c1_i]
                )
                c2[..., i, j, k, l_i] = (s_ij * s_kl) * m_comp
        c1 = (1.0 / 3.0) * np.einsum("...ijkl,...jl->...ik", c2, b_m)
        det = np.sum(b_m[..., 0, :] * c1[..., 0, :], axis=-1)
        return det, c1, c2

    u, s, vh = np.linalg.svd(b_m)
    eta = np.linalg.det(u) * np.linalg.det(vh)
    det = eta * np.prod(s, axis=-1)
    p1 = np.ones_like(s)
    for m in range(nq):
        for r in range(nq):
            if r != m:
                p1[..., m] *= s[..., r]
    a_ikm = np.einsum("...im,...mk->...ikm", u.conj(), vh.conj())
    c1 = eta[..., None, None] * np.einsum("...ikm,...m->...ik", a_ikm, p1)

    p2 = np.zeros(s.shape[:-1] + (nq, nq), dtype=float)
    for m in range(nq):
        for n in range(m + 1, nq):
            pmn = np.ones(s.shape[:-1], dtype=float)
            for r in range(nq):
                if r != m and r != n:
                    pmn *= s[..., r]
            p2[..., m, n] = p2[..., n, m] = pmn
    ap = np.einsum("...ikm,...mn->...ikn", a_ikm, p2)
    m4 = eta[..., None, None, None, None] * np.einsum(
        "...ikn,...jln->...ijkl", ap, a_ikm, optimize=True
    )
    return det, c1, m4 - np.swapaxes(m4, -2, -1)


def c3_full_svd(b_m):
    """Exact division-free 3-fermion minor C^(3)_{a1 a2 a3, c1 c2 c3} (Eq. 80)."""
    nq = b_m.shape[-1]
    if nq < 3:
        return np.zeros(b_m.shape[:-2] + (nq, nq, nq, nq, nq, nq), complex)
    u, s, vh = np.linalg.svd(b_m)
    eta = np.linalg.det(u) * np.linalg.det(vh)
    a = np.einsum("...im,...mk->...ikm", u.conj(), vh.conj())

    p3 = np.zeros(s.shape[:-1] + (nq, nq, nq), float)
    for m in range(nq):
        for n in range(m + 1, nq):
            for r in range(n + 1, nq):
                pr = np.ones(s.shape[:-1], float)
                for q in range(nq):
                    if q not in (m, n, r):
                        pr *= s[..., q]
                for x, y, z in ((m, n, r), (m, r, n), (n, m, r),
                                (n, r, m), (r, m, n), (r, n, m)):
                    p3[..., x, y, z] = pr

    c3 = np.zeros(b_m.shape[:-2] + (nq, nq, nq, nq, nq, nq), complex)
    for ck, cl, cn, sgn in _PERM3:
        sub = f"...i{ck}x,...xyz,...j{cl}y,...m{cn}z->...ijmkln"
        c3 += sgn * np.einsum(sub, a, p3, a, a, optimize=True)
    return eta[..., None, None, None, None, None, None] * c3


class MultiWidthGCMEngine:
    """Multi-width (b_i != b_j) AQCM / wavepacket engine with Neumann LOCV & V_LS."""

    def __init__(self, b_core=1.43):
        self.b_core = b_core
        v = np.frombuffer(zlib.decompress(base64.b85decode(STEP12_BANK_B85)), dtype="<f8")
        self.meta, self.betas, self.al5 = v[:4], v[4:32], v[32:37]
        self.betas_all = np.concatenate([[0.0], self.al5, self.betas])
        self.fits = {
            "csn0": v[37:42], "csp0": v[42:47], "l_pp": v[47:52], "l_nn": v[52:57],
            "l_pn": v[57:62], "s_pp": v[62:67], "s_nn": v[67:72], "s_pn": v[72:77],
        }
        keys = (
            "VC_pn_ev", "VC_pn_od", "VT_pn_ev", "VT_pn_od", "V0_pn_ev", "V0_pn_od",
            "V0_nn_ev", "V0_pp_ev", "V1_nn_od", "V1_pp_od", "VCoul_erf",
        )
        self.sog = {k: v[77 + 28 * i: 77 + 28 * (i + 1)] for i, k in enumerate(keys)}

        ls_raw = -3.0 * HB2_2M0 * self.al5
        self.w_ls_pp_raw = ls_raw * self.fits["l_pp"]
        self.w_ls_nn_raw = ls_raw * self.fits["l_nn"]
        self.w_ls_pn_raw = ls_raw * self.fits["l_pn"]

        self.rf = np.linspace(0.015, 14.5, 560)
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
                _, vecs = eigh(h_m * np.outer(di, di))
                gs = vecs[:, 0] * di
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
                _, vecs = eigh(h_m * np.outer(di, di))
                rv = vecs[:, 0] * di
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
            w_ker = np.exp(-(rc ** 2) / (2.0 * (b_core ** 2))) * (rc ** 2) * g2_m1 * dr
            w_int = float(np.sum(w_ker))
            t_cr = -0.25 * HB2_2MU * f2_c * (rc ** 2) / (b_core ** 4) * g2_m1
            return w_int, rc, kin_l + pot_l + t_cr

        def find_d0(ch_c, ch_t, fk):
            w_lo = solve_neumann_even(1.05, ch_c, ch_t, fk, 1.0)[0]
            w_hi = solve_neumann_even(R_E_HORIZON, ch_c, ch_t, fk, 1.0)[0]
            if w_lo < 0.0 < w_hi:
                return float(brentq(
                    lambda d: solve_neumann_even(d, ch_c, ch_t, fk, 1.0)[0],
                    1.05, R_E_HORIZON, xtol=1e-4
                ))
            return R3_BESSEL

        self.d0_3s1 = find_d0("VC_pn_ev", "VT_pn_ev", "s_pn")
        d0_1s0 = find_d0("V0_pn_ev", None, "s_pn")
        d0_nn = find_d0("V0_nn_ev", None, "s_nn")
        d0_pp = find_d0("V0_pp_ev", None, "s_pp")

        t_m_r2 = 0.5 * (1.0 + np.tanh((self.rf - R2_BESSEL) / 0.12))
        self.vt_r2_raw_ev = np.linalg.solve(
            gtg, self.gm_f.T @ (t_m_r2 * (self.gm_f @ self.sog["VT_pn_ev"]) / (self.rf ** 2))
        )
        self.vt_r2_raw_od = np.linalg.solve(
            gtg, self.gm_f.T @ (t_m_r2 * (self.gm_f @ self.sog["VT_pn_od"]) / (self.rf ** 2))
        )

        def solve_odd(ch_od, fk):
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
            _, vecs = eigh(h_m * np.outer(di, di))
            gp = vecs[:, 0] * di
            gp = gp / gp[-1]
            v_in = HB2_2MU * f2_c * (np.gradient(gp, dr) ** 2) + v_c * (gp ** 2)
            vf = self.gm_f @ (self.sog[ch_od] - sub)
            vj = np.interp(self.rf, rc, v_in, left=v_in[0], right=0.0)
            return np.linalg.solve(gtg, self.gm_f.T @ ((1.0 - t_m_r2) * vj + t_m_r2 * vf)) + sub

        self.sig_grid = np.linspace(0.0, 3.6, 13)
        ev_sp = [
            ("VC_pn_ev", "VT_pn_ev", "s_pn", self.d0_3s1),
            ("V0_pn_ev", None, "s_pn", d0_1s0),
            ("V0_nn_ev", None, "s_nn", d0_nn),
            ("V0_pp_ev", None, "s_pp", d0_pp),
        ]
        self.tab = {k: np.zeros((len(self.sig_grid), 28)) for k, *_ in ev_sp}
        self.odd_vec = {}
        for ch_o, fk in [("VC_pn_od", "s_pn"), ("V0_pn_od", "s_pn"),
                         ("V1_nn_od", "s_nn"), ("V1_pp_od", "s_pp")]:
            v_o = solve_odd(ch_o, fk)
            self.odd_vec[ch_o] = v_o
            self.tab[ch_o] = np.tile(v_o, (len(self.sig_grid), 1))

        for idx, sig in enumerate(self.sig_grid):
            as_s, qd = 1.0 / np.sqrt(1.0 + sig), 1.0 / (1.0 + sig)
            lam_b = (1.0 - ETA_CAV_PKT * (sig / (1.0 + sig))) ** (-0.25)
            for ch_c, ch_t, fk, d0 in ev_sp:
                dc_s = max(1.05, d0 * as_s)
                _, rc_s, vin_s = solve_neumann_even(dc_s, ch_c, ch_t, fk, qd, lam_b)
                sub = self.sog["VCoul_erf"] if "pp" in ch_c else 0.0
                vf_r = self.gm_f @ (self.sog[ch_c] - sub)
                tm = 0.5 * (1.0 + np.tanh((self.rf - dc_s) / 0.10))
                vj = np.interp(self.rf, rc_s, vin_s, left=vin_s[0], right=0.0)
                self.tab[ch_c][idx] = np.linalg.solve(
                    gtg, self.gm_f.T @ ((1.0 - tm) * vj + tm * vf_r)
                ) + sub

        self.poly = {
            ch_c: np.polyfit(self.sig_grid, self.tab[ch_c], deg=4)[::-1].copy()
            for ch_c, *_ in ev_sp
        }

    def prep_config(self, zp_raw, bp_raw, spp, zn_raw, bn_raw, spn, cm_shift=True):
        """Pre-orthonormalizes multi-width packets (b_i != b_j) via canonical orbitals."""
        zp_raw = np.asarray(zp_raw, dtype=complex)
        zn_raw = np.asarray(zn_raw, dtype=complex)
        bp = np.asarray(bp_raw, dtype=float)
        bn = np.asarray(bn_raw, dtype=float)
        if cm_shift:
            m_tot = len(zp_raw) * M_P + len(zn_raw) * M_N
            cm = (M_P * np.sum(zp_raw, axis=0) + M_N * np.sum(zn_raw, axis=0)) / m_tot
            zp, zn = zp_raw - cm, zn_raw - cm
        else:
            zp, zn = zp_raw.copy(), zn_raw.copy()

        def ortho_mat(zq, bq, spq):
            b2 = bq ** 2
            sik = b2[:, None] + b2[None, :]
            pref = ((2.0 * bq[:, None] * bq[None, :]) / sik) ** 1.5
            d2 = np.sum((zq.conj()[:, None, :] - zq[None, :, :]) ** 2, axis=-1)
            bm = (spq.conj() @ spq.T) * pref * np.exp(-d2 / (2.0 * sik))
            bm = 0.5 * (bm + bm.conj().T)
            ev, vc = np.linalg.eigh(bm)
            return vc / np.sqrt(np.maximum(ev, 1e-10))[None, :]

        cp, cn = ortho_mat(zp, bp, spp), ortho_mat(zn, bn, spn)

        def pair_j5(za, ba, zb, bb):
            zac, zbc = za.conj(), zb.conj()
            ba2, bb2 = ba ** 2, bb ** 2
            sa = ba2[:, None] + ba2[None, :]
            sb = bb2[:, None] + bb2[None, :]
            pa = ((2.0 * ba[:, None] * ba[None, :]) / sa) ** 1.5
            pb = ((2.0 * bb[:, None] * bb[None, :]) / sb) ** 1.5
            ov_a = pa * np.exp(-np.sum((zac[:, None] - za[None, :]) ** 2, axis=-1) / (2.0 * sa))
            ov_b = pb * np.exp(-np.sum((zbc[:, None] - zb[None, :]) ** 2, axis=-1) / (2.0 * sb))
            ma = (
                ba2[None, :, None] * zac[:, None, :] + ba2[:, None, None] * za[None, :, :]
            ) / sa[..., None]
            mb = (
                bb2[None, :, None] * zbc[:, None, :] + bb2[:, None, None] * zb[None, :, :]
            ) / sb[..., None]
            sig_a = (2.0 * ba2[:, None] * ba2[None, :]) / sa
            sig_b = (2.0 * bb2[:, None] * bb2[None, :]) / sb
            sig12 = sig_a[:, None, :, None] + sig_b[None, :, None, :]
            dm2 = np.sum((ma[:, None, :, None] - mb[None, :, None, :]) ** 2, axis=-1)
            den = 1.0 + sig12[..., None] * self.al5[None, None, None, None, :]
            pref = (ov_a[:, None, :, None] * ov_b[None, :, None, :])[..., None] * (den ** (-1.5))
            return pref * np.exp(-dm2[..., None] * (self.al5 / den))

        id_pp = (spp.conj() @ spp.T)[:, None, :, None] * (spp.conj() @ spp.T)[None, :, None, :]
        id_nn = (spn.conj() @ spn.T)[:, None, :, None] * (spn.conj() @ spn.T)[None, :, None, :]
        id_pn = (spp.conj() @ spp.T)[:, None, :, None] * (spn.conj() @ spn.T)[None, :, None, :]

        j_pp = np.einsum("ia,jb,ijklm,kc,ld->abcdm", cp.conj(), cp.conj(),
                         pair_j5(zp, bp, zp, bp) * id_pp[..., None], cp, cp, optimize=True)
        j_nn = np.einsum("ia,jb,ijklm,kc,ld->abcdm", cn.conj(), cn.conj(),
                         pair_j5(zn, bn, zn, bn) * id_nn[..., None], cn, cn, optimize=True)
        j_pn = np.einsum("ia,jb,ijklm,kc,ld->abcdm", cp.conj(), cn.conj(),
                         pair_j5(zp, bp, zn, bn) * id_pn[..., None], cp, cn, optimize=True)

        s_pp = np.real(np.einsum("ababk,k->ab", j_pp - np.swapaxes(j_pp, 2, 3), self.fits["s_pp"]))
        s_nn = np.real(np.einsum("ababk,k->ab", j_nn - np.swapaxes(j_nn, 2, 3), self.fits["s_nn"]))
        s_pn = np.real(np.einsum("ababk,k->ab", j_pn, self.fits["s_pn"]))
        np.fill_diagonal(s_pp, 0.0)
        np.fill_diagonal(s_nn, 0.0)
        sig_p = np.maximum(0.0, np.sum(s_pp, axis=1) + np.sum(s_pn, axis=1))
        sig_n = np.maximum(0.0, np.sum(s_nn, axis=1) + np.sum(s_pn, axis=0))

        sp_mat = (np.einsum("abcbk,k->ac", j_pp - np.swapaxes(j_pp, 2, 3), self.fits["s_pp"]) +
                  np.einsum("abcbk,k->ac", j_pn, self.fits["s_pn"]))
        sp_mat = 0.5 * (sp_mat + sp_mat.conj().T)
        ev_sp, vc_sp = np.linalg.eigh(sp_mat)
        ev_pos = np.maximum(0.0, ev_sp)
        dwh_p = (vc_sp * (np.sqrt(1.0 + ev_pos) - 1.0)[None, :]) @ vc_sp.conj().T
        dwf_p = (vc_sp * ev_pos[None, :]) @ vc_sp.conj().T
        return zp, bp, spp, zn, bn, spn, cp, cn, sig_p, sig_n, s_pp, s_nn, s_pn, dwh_p, dwf_p


def batch_euler_states(zp, spp, zn, spn, alphas, betas, gammas, parities):
    ca, sa = np.cos(alphas), np.sin(alphas)
    cb, sb = np.cos(betas), np.sin(betas)
    cg, sg = np.cos(gammas), np.sin(gammas)
    z0, o1 = np.zeros_like(ca), np.ones_like(ca)
    rz_a = np.stack([np.stack([ca, -sa, z0], -1), np.stack([sa, ca, z0], -1),
                     np.stack([z0, z0, o1], -1)], -2)
    ry_b = np.stack([np.stack([cb, z0, sb], -1), np.stack([z0, o1, z0], -1),
                     np.stack([-sb, z0, cb], -1)], -2)
    rz_g = np.stack([np.stack([cg, -sg, z0], -1), np.stack([sg, cg, z0], -1),
                     np.stack([z0, z0, o1], -1)], -2)
    rm = parities[:, None, None] * (rz_a @ ry_b @ rz_g)

    ea, eg = np.exp(-0.5j * alphas), np.exp(-0.5j * gammas)
    cb2, sb2 = np.cos(0.5 * betas), np.sin(0.5 * betas)
    us = np.stack([
        np.stack([ea * cb2 * eg, -ea * sb2 * np.conj(eg)], -1),
        np.stack([np.conj(ea) * sb2 * eg, np.conj(ea) * cb2 * np.conj(eg)], -1),
    ], -2)
    return (
        np.einsum("ic,emc->eim", zp, rm),
        np.einsum("ems,is->eim", us, spp),
        np.einsum("ic,emc->eim", zn, rm),
        np.einsum("ems,is->eim", us, spn),
    )


def batch_4center_mw(zau_c, bau, zbu_c, bbu, zc_ve, bcv, zd_ve, bdv, betas_all):
    """Exact 4-center Gaussian integrals for arbitrary widths (bau, bbu, bcv, bdv)."""
    bau2, bbu2 = bau ** 2, bbu ** 2
    bcv2, bdv2 = bcv ** 2, bdv ** 2
    s1 = bau2[:, None] + bcv2[None, :]
    s2 = bbu2[:, None] + bdv2[None, :]
    p1 = ((2.0 * bau[:, None] * bcv[None, :]) / s1) ** 1.5
    p2 = ((2.0 * bbu[:, None] * bdv[None, :]) / s2) ** 1.5

    dz1 = zau_c[None, :, None, :] - zc_ve[:, None, :, :]
    dz2 = zbu_c[None, :, None, :] - zd_ve[:, None, :, :]
    ov1 = p1[None, :, :] * np.exp(-np.sum(dz1 ** 2, axis=-1) / (2.0 * s1[None, :, :]))
    ov2 = p2[None, :, :] * np.exp(-np.sum(dz2 ** 2, axis=-1) / (2.0 * s2[None, :, :]))

    m1 = (
        bcv2[None, None, :, None] * zau_c[None, :, None, :] +
        bau2[None, :, None, None] * zc_ve[:, None, :, :]
    ) / s1[None, :, :, None]
    m2 = (
        bdv2[None, None, :, None] * zbu_c[None, :, None, :] +
        bbu2[None, :, None, None] * zd_ve[:, None, :, :]
    ) / s2[None, :, :, None]

    g1 = dz1 / s1[None, :, :, None]
    g2 = dz2 / s2[None, :, :, None]
    dg = g1[:, :, None, :, None, :] - g2[:, None, :, None, :, :]

    sig1 = (2.0 * bau2[:, None] * bcv2[None, :]) / s1
    sig2 = (2.0 * bbu2[:, None] * bdv2[None, :]) / s2
    sig12 = sig1[:, None, :, None] + sig2[None, :, None, :]

    dm_v = m1[:, :, None, :, None, :] - m2[:, None, :, None, :, :]
    dm2 = np.sum(dm_v ** 2, axis=-1)
    den = 1.0 + sig12[None, ..., None] * betas_all[None, None, None, None, None, :]
    pref = ((ov1[:, :, None, :, None] * ov2[:, None, :, None, :])[..., None]) * (den ** (-1.5))
    ja = pref * np.exp(-dm2[..., None] * (betas_all / den))
    return ja, dm_v, dm2, sig12, den, dg


def solve_hw_spectrum(n_mat, h_base_mat, vls_mat, rp2_mat, ilam_mat, n_p, n_n, state_idx=0):
    """Solves Hill-Wheeler GEVP & returns (E_tot, r_E_lab, <V_LS>, <I_Lambda>)."""
    n_h = 0.5 * (n_mat + n_mat.conj().T)
    hb_h = 0.5 * (h_base_mat + h_base_mat.conj().T)
    vl_h = 0.5 * (vls_mat + vls_mat.conj().T)
    h_tot = hb_h + vl_h

    diag_n = np.real(np.diag(n_h))
    act = np.where(diag_n > 5e-3 * max(float(np.max(diag_n)), 1e-12))[0]
    n_sub = n_h[np.ix_(act, act)]
    h_sub = h_tot[np.ix_(act, act)]

    di = 1.0 / np.sqrt(np.real(np.diag(n_sub)))
    ev, vc = eigh(n_sub * np.outer(di, di))
    kp = ev > 2e-3
    if not np.any(kp):
        kp = np.arange(len(ev)) == (len(ev) - 1)
    u_sub = (vc[:, kp] / np.sqrt(ev[kp])[None, :]) * di[:, None]
    evals, evecs = eigh(u_sub.conj().T @ h_sub @ u_sub)
    idx = min(state_idx, len(evals) - 1)

    c_st = np.zeros(len(n_h), dtype=complex)
    c_st[act] = u_sub @ evecs[:, idx]

    ilam_v = float(np.real(c_st.conj() @ (0.5 * (ilam_mat + ilam_mat.conj().T)) @ c_st))
    sig_bar = max(0.0, 2.0 * ilam_v / (n_p + n_n))
    lam_bal_sq = (1.0 - ETA_CAV_PKT * (sig_bar / (1.0 + sig_bar))) ** (-0.5)
    rp2_v = float(np.real(c_st.conj() @ (0.5 * (rp2_mat + rp2_mat.conj().T)) @ c_st))
    re_lab = float(np.sqrt(max(0.1, rp2_v + lam_bal_sq * (R2_EP + (n_n / n_p) * RE2_N))))
    vls_v = float(np.real(c_st.conj() @ vl_h @ c_st))
    return float(evals[idx]), re_lab, vls_v, ilam_v


def make_2alpha_dumbbell(r_aa):
    return np.array([
        [0.0, 0.0, -0.5 * r_aa], [0.0, 0.0, -0.5 * r_aa],
        [0.0, 0.0, +0.5 * r_aa], [0.0, 0.0, +0.5 * r_aa],
    ])


def make_3alpha_ring(r_tri):
    pts = []
    for ph in (0.0, 2.0 * np.pi / 3.0, 4.0 * np.pi / 3.0):
        c = np.array([r_tri * np.cos(ph), r_tri * np.sin(ph), 0.0])
        pts.extend([c, c])
    return np.array(pts)


def make_magic_aqcm_3alpha(r_tri, q_shift):
    """3D Bloch Magic-Angle AQCM 3-alpha ring (cos theta_m = 1/sqrt(3), Sec. 13.2)."""
    th = float(np.arccos(1.0 / np.sqrt(3.0)))
    ct, st = np.cos(th), np.sin(th)
    ch, sh = np.cos(0.5 * th), np.sin(0.5 * th)
    pts, sp_list = [], []
    for k in range(3):
        ph = 2.0 * np.pi * k / 3.0
        er = np.array([np.cos(ph), np.sin(ph), 0.0], complex)
        ephi = np.array([-np.sin(ph), np.cos(ph), 0.0], complex)
        ez = np.array([0.0, 0.0, 1.0], complex)
        s_cross_er = ct * ephi - st * ez
        rk = r_tri * er
        pts.append(rk + 1.0j * q_shift * s_cross_er)
        pts.append(rk - 1.0j * q_shift * s_cross_er)
        sp_list.append(np.array([ch, 1.0j * np.exp(1.0j * ph) * sh], complex))
        sp_list.append(np.array([1.0j * np.exp(-1.0j * ph) * sh, ch], complex))
    return np.array(pts, complex), np.array(sp_list, complex)


def make_aqcm_10b_cfg(r_tri, q_core, r_d, q_d, dz_d, bw, bd):
    """3D Bloch magic-angle AQCM 10B(3+) (12C 3a ring minus (p_dn, n_dn) at k=0)."""
    th = float(np.arccos(1.0 / np.sqrt(3.0)))
    ct, st = np.cos(th), np.sin(th)
    ch, sh = np.cos(0.5 * th), np.sin(0.5 * th)
    zc, sc = [], []
    for k in (1, 2):
        ph = 2.0 * np.pi * k / 3.0
        er = np.array([np.cos(ph), np.sin(ph), 0.0], complex)
        ephi = np.array([-np.sin(ph), np.cos(ph), 0.0], complex)
        ez = np.array([0.0, 0.0, 1.0], complex)
        s_cr = ct * ephi - st * ez
        rk = r_tri * er
        zc.append(rk + 1.0j * q_core * s_cr)
        zc.append(rk - 1.0j * q_core * s_cr)
        sc.append(np.array([ch, 1.0j * np.exp(1.0j * ph) * sh], complex))
        sc.append(np.array([1.0j * np.exp(-1.0j * ph) * sh, ch], complex))
    er0 = np.array([1.0, 0.0, 0.0], complex)
    ephi0 = np.array([0.0, 1.0, 0.0], complex)
    ez0 = np.array([0.0, 0.0, 1.0], complex)
    s_cr0 = ct * ephi0 - st * ez0
    sp0 = np.array([ch, 1.0j * sh], complex)
    zp = np.vstack([zc, [r_d * er0 + 1.0j * q_d * s_cr0 - dz_d * ez0]])
    zn = np.vstack([zc, [r_d * er0 + 1.0j * q_d * s_cr0 + dz_d * ez0]])
    sp = np.vstack([sc, [sp0]])
    bp = np.array([bw, bw, bw, bw, bd], float)
    return zp, bp, sp, zn, bp.copy(), sp.copy()


def make_12c_bound_cfgs(bc):
    """Bound 12C AQCM + 3a configurations including compact 0p_{3/2} closure."""
    up = np.array([1.0, 0.0], complex)
    dn = np.array([0.0, 1.0], complex)
    sp_6 = np.array([up, dn, up, dn, up, dn])
    b6_c = np.full(6, bc)
    cfgs = []
    for r, q, bw in [(0.65, 0.26, 1.35), (0.95, 0.20, 1.37),
                     (1.05, 0.15, bc), (1.55, 0.12, bc), (2.20, 0.09, bc)]:
        zq, sq = make_magic_aqcm_3alpha(r, q)
        b6_w = np.full(6, bw)
        cfgs.append((zq, b6_w, sq, zq.copy(), b6_w.copy(), sq.copy()))
    for r in (1.25, 1.90, 2.65):
        cfgs.append((make_3alpha_ring(r), b6_c, sp_6, make_3alpha_ring(r), b6_c, sp_6))
    return cfgs


def make_nd_ring(n_d, r_ring, dz_alt=0.32):
    zp, zn = [], []
    for k_i in range(n_d):
        ang = 2.0 * np.pi * k_i / n_d
        cv = np.array([r_ring * np.cos(ang), r_ring * np.sin(ang), 0.0])
        dz = +dz_alt if (k_i % 2 == 0) else -dz_alt
        zp.append(cv - [0.0, 0.0, dz])
        zn.append(cv + [0.0, 0.0, dz])
    return np.array(zp), np.array(zn)


def _build_c2_mats():
    s2 = np.sqrt(15.0 / (32.0 * np.pi))
    s0 = np.sqrt(5.0 / (16.0 * np.pi))
    return {
        -2: s2 * np.array([[1.0, -1.0j, 0.0], [-1.0j, -1.0, 0.0], [0.0, 0.0, 0.0]], complex),
        -1: s2 * np.array([[0.0, 0.0, 1.0], [0.0, 0.0, -1.0j], [1.0, -1.0j, 0.0]], complex),
        0: s0 * np.array([[-1.0, 0.0, 0.0], [0.0, -1.0, 0.0], [0.0, 0.0, 2.0]], complex),
        +1: -s2 * np.array([[0.0, 0.0, 1.0], [0.0, 0.0, 1.0j], [1.0, 1.0j, 0.0]], complex),
        +2: s2 * np.array([[1.0, 1.0j, 0.0], [1.0j, -1.0, 0.0], [0.0, 0.0, 0.0]], complex),
    }


_C2_MATS = _build_c2_mats()


def cg_and_wigner_d(j_i, k_i, j_f, k_f, betas):
    jx1, jy1, jz1, m1 = su2_j_ops(j_i)
    jx2, jy2, jz2, _ = su2_j_ops(2.0)
    i1, i2 = np.eye(len(m1)), np.eye(5)
    j2_tot = (
        np.linalg.matrix_power(np.kron(jx1, i2) + np.kron(i1, jx2), 2) +
        np.linalg.matrix_power(np.kron(jy1, i2) + np.kron(i1, jy2), 2) +
        np.linalg.matrix_power(np.kron(jz1, i2) + np.kron(i1, jz2), 2)
    )
    mz_tot = np.real(np.diag(np.kron(jz1, i2) + np.kron(i1, jz2)))
    sub = np.where(np.abs(mz_tot - k_f) < 1e-8)[0]
    ev, vc = eigh(np.real(j2_tot[np.ix_(sub, sub)]))
    idx_f = int(np.argmin(np.abs(ev - j_f * (j_f + 1.0))))
    vec_full = np.zeros(len(mz_tot), float)
    vec_full[sub] = vc[:, idx_f]

    ev_y, vc_y = eigh(jy1)
    idx_ki = int(round(j_i - k_i))
    terms = []
    for nu in (-2, -1, 0, +1, +2):
        kp = k_f - nu
        if abs(kp) <= j_i + 1e-8:
            i_kp, i_nu = int(round(j_i - kp)), int(round(2 - nu))
            cg_v = float(vec_full[i_kp * 5 + i_nu])
            d_arr = np.array([
                complex((vc_y[i_kp, :] * np.exp(-1.0j * b * ev_y)) @ vc_y[idx_ki, :].conj())
                for b in betas
            ])
            terms.append((nu, kp, cg_v, np.real(d_arr)))
    return terms


def q2_slater_batch(cfg_u, cfg_v, al_e, bt_e, gm_e, pr_e, nu_list):
    """
    Exact U(N_q)-invariant, CM-subtracted Q_{2,nu} for bare, covariant AMT sqrt(I+S_p),
    and covariant (I+S_p) Jordan-symmetrized proton stress operators (GitHub #115).
    """
    zp_u, bp_u, spp_u, zn_u, bn_u, spn_u, cp_u, cn_u, *_, dwh_u, dwf_u = cfg_u
    zp_v0, bp_v, spp_v0, zn_v0, bn_v, spn_v0, cp_v, cn_v, *_, dwh_v, dwf_v = cfg_v
    n_p, n_n = len(zp_u), len(zn_u)
    m_tot = n_p * M_P + n_n * M_N
    zpu_c, znu_c = zp_u.conj(), zn_u.conj()
    zp_v, spp_v, zn_v, spn_v = batch_euler_states(zp_v0, spp_v0, zn_v0, spn_v0,
                                                  al_e, bt_e, gm_e, pr_e)
    bp2_u, bp2_v = bp_u ** 2, bp_v ** 2
    bn2_u, bn2_v = bn_u ** 2, bn_v ** 2
    sp_ik, sn_ik = bp2_u[:, None] + bp2_v[None, :], bn2_u[:, None] + bn2_v[None, :]
    pp_ik = ((2.0 * bp_u[:, None] * bp_v[None, :]) / sp_ik) ** 1.5
    pn_ik = ((2.0 * bn_u[:, None] * bn_v[None, :]) / sn_ik) ** 1.5

    dz_p = zpu_c[None, :, None, :] - zp_v[:, None, :, :]
    dz_n = znu_c[None, :, None, :] - zn_v[:, None, :, :]
    bp_raw = (np.einsum("is,ejs->eij", spp_u.conj(), spp_v) *
              pp_ik[None] * np.exp(-np.sum(dz_p ** 2, -1) / (2.0 * sp_ik[None])))
    bn_raw = (np.einsum("is,ejs->eij", spn_u.conj(), spn_v) *
              pn_ik[None] * np.exp(-np.sum(dz_n ** 2, -1) / (2.0 * sn_ik[None])))

    mp_ik = (bp2_v[None, None, :, None] * zpu_c[None, :, None, :] +
             bp2_u[None, :, None, None] * zp_v[:, None, :, :]) / sp_ik[None, :, :, None]
    mn_ik = (bn2_v[None, None, :, None] * znu_c[None, :, None, :] +
             bn2_u[None, :, None, None] * zn_v[:, None, :, :]) / sn_ik[None, :, :, None]

    bp_orb = np.einsum("ia,eij,jc->eac", cp_u.conj(), bp_raw, cp_v, optimize=True)
    bn_orb = np.einsum("ia,eij,jc->eac", cn_u.conj(), bn_raw, cn_v, optimize=True)
    det_p, c1_p, c2_p = det_and_minors(bp_orb)
    det_n, c1_n, c2_n = det_and_minors(bn_orb)
    cof_pp = det_n[:, None, None, None, None] * c2_p
    cof_nn = det_p[:, None, None, None, None] * c2_n
    cof_pn = c1_p[:, :, None, :, None] * c1_n[:, None, :, None, :]

    rp_orb = np.einsum("ia,eijm,jc->eacm", cp_u.conj(), bp_raw[..., None] * mp_ik, cp_v)
    rn_orb = np.einsum("ia,eijm,jc->eacm", cn_u.conj(), bn_raw[..., None] * mn_ik, cn_v)
    rp_h = 0.5 * (np.einsum("ab,ebcm->eacm", dwh_u, rp_orb) +
                  np.einsum("eabm,bc->eacm", rp_orb, dwh_v))
    rp_f = 0.5 * (np.einsum("ab,ebcm->eacm", dwf_u, rp_orb) +
                  np.einsum("eabm,bc->eacm", rp_orb, dwf_v))
    tr_h = 0.5 * float(np.real(np.trace(dwh_u) + np.trace(dwh_v)))
    tr_f = 0.5 * float(np.real(np.trace(dwf_u) + np.trace(dwf_v)))
    c_1p = 1.0 - 2.0 * M_P / m_tot
    c_pp, c_pn = -2.0 * M_P / m_tot, -2.0 * M_N / m_tot

    out = {}
    for nu in nu_list:
        cm = _C2_MATS[nu]
        yp_ik = bp_raw * np.einsum("eijm,mn,eijn->eij", mp_ik, cm, mp_ik)
        yn_ik = bn_raw * np.einsum("eijm,mn,eijn->eij", mn_ik, cm, mn_ik)
        yp_orb = np.einsum("ia,eij,jc->eac", cp_u.conj(), yp_ik, cp_v, optimize=True)
        yn_orb = np.einsum("ia,eij,jc->eac", cn_u.conj(), yn_ik, cn_v, optimize=True)

        q_1p_bare = det_n * np.einsum("eac,eac->e", c1_p, yp_orb)
        q_1n_bare = det_p * np.einsum("eac,eac->e", c1_n, yn_orb)
        q_pp = np.einsum("eabcd,eacm,mn,ebdn->e", cof_pp, rp_orb, cm, rp_orb)
        q_nn = np.einsum("eabcd,eacm,mn,ebdn->e", cof_nn, rn_orb, cm, rn_orb)
        q_pn = np.einsum("eabcd,eacm,mn,ebdn->e", cof_pn, rp_orb, cm, rn_orb)
        q_rcm2 = (((M_P ** 2) / (m_tot ** 2)) * (q_1p_bare + q_pp) +
                  ((M_N ** 2) / (m_tot ** 2)) * (q_1n_bare + q_nn) +
                  (2.0 * M_P * M_N / (m_tot ** 2)) * q_pn)
        q_bare = c_1p * q_1p_bare + c_pp * q_pp + c_pn * q_pn + n_p * q_rcm2

        yp_h = 0.5 * (np.einsum("ab,ebc->eac", dwh_u, yp_orb) +
                      np.einsum("eab,bc->eac", yp_orb, dwh_v))
        dq_half = (c_1p * det_n * np.einsum("eac,eac->e", c1_p, yp_h) +
                   c_pp * np.einsum("eabcd,eacm,mn,ebdn->e", cof_pp, rp_h, cm, rp_orb) +
                   c_pn * np.einsum("eabcd,eacm,mn,ebdn->e", cof_pn, rp_h, cm, rn_orb) +
                   tr_h * q_rcm2)

        yp_f = 0.5 * (np.einsum("ab,ebc->eac", dwf_u, yp_orb) +
                      np.einsum("eab,bc->eac", yp_orb, dwf_v))
        dq_full = (c_1p * det_n * np.einsum("eac,eac->e", c1_p, yp_f) +
                   c_pp * np.einsum("eabcd,eacm,mn,ebdn->e", cof_pp, rp_f, cm, rp_orb) +
                   c_pn * np.einsum("eabcd,eacm,mn,ebdn->e", cof_pn, rp_f, cm, rn_orb) +
                   tr_f * q_rcm2)
        out[nu] = (q_bare, q_bare + dq_half, q_bare + dq_full)
    return out
def eval_be2_gcm(eng, raw_cfgs, sym_flags, n_p, n_n, m_i, j_i, k_i, pm_i, n_i_cut,
                 m_f, j_f, k_f, pm_f, n_f_cut, n_az=9, n_b_half=5):
    """Evaluates CM-subtracted bare & Plebanski cavity B(E2) on C_3 / axial states."""
    def get_vec(mats, cut):
        sub = [x[:cut, :cut] for x in mats]
        n_h = 0.5 * (sub[0] + sub[0].conj().T)
        h_t = 0.5 * (sub[1] + sub[1].conj().T + sub[2] + sub[2].conj().T)
        dn = np.real(np.diag(n_h))
        act = np.where(dn > 5e-3 * max(float(np.max(dn)), 1e-12))[0]
        ns, hs = n_h[np.ix_(act, act)], h_t[np.ix_(act, act)]
        di = 1.0 / np.sqrt(np.real(np.diag(ns)))
        ev, vc = eigh(ns * np.outer(di, di))
        kp = ev > 2e-3
        us = (vc[:, kp] / np.sqrt(ev[kp])[None, :]) * di[:, None]
        evs, vcs = eigh(us.conj().T @ hs @ us)
        c = np.zeros(len(raw_cfgs), complex)
        c[act] = us @ vcs[:, 0]
        il = float(np.real(c[:cut].conj() @ (0.5 * (sub[4] + sub[4].conj().T)) @ c[:cut]))
        return float(evs[0]), c, max(0.0, 2.0 * il / (n_p + n_n))

    e_i, c_i, sig_i = get_vec(m_i, n_i_cut)
    e_f, c_f, sig_f = get_vec(m_f, n_f_cut)
    cfgs = [eng.prep_config(*cfg) for cfg in raw_cfgs]
    betas_q, wb_q = clustered_beta_grid(n_b_half)
    cg_terms = cg_and_wigner_d(j_i, k_i, j_f, k_f, betas_q)
    nu_list = [t[0] for t in cg_terms]

    az_map = {
        "ax": np.array([0.0]),
        "c3": np.linspace(0.0, 2.0 * np.pi / 3.0, 3, endpoint=False),
        "gen": np.linspace(0.0, 2.0 * np.pi, n_az, endpoint=False),
    }
    pars = [1.0, -1.0]
    amp = np.zeros(3, complex)
    for u in range(n_f_cut):
        if abs(c_f[u]) < 1e-12:
            continue
        al_l = az_map[sym_flags[u]] if len(nu_list) == 1 else az_map["gen"]
        for v in range(n_i_cut):
            if abs(c_i[v]) < 1e-12:
                continue
            gm_l = az_map[sym_flags[v]]
            norm_az = float(len(al_l) * len(gm_l))
            al_a, bt_a, gm_a, pr_a, ib_a = [], [], [], [], []
            for al in al_l:
                for gm in gm_l:
                    for ib, bt in enumerate(betas_q):
                        for pr in pars:
                            al_a.append(al)
                            bt_a.append(bt)
                            gm_a.append(gm)
                            pr_a.append(pr)
                            ib_a.append(ib)
            al_v, bt_v = np.array(al_a), np.array(bt_a)
            gm_v, pr_v, ib_v = np.array(gm_a), np.array(pr_a), np.array(ib_a)
            pw = np.where(pr_v > 0, 0.5, 0.5 * pm_i)
            q_dict = q2_slater_batch(cfgs[u], cfgs[v], al_v, bt_v, gm_v, pr_v, nu_list)
            for nu, kp, cg_v, d_arr in cg_terms:
                wt = (0.5 * wb_q[ib_v] / norm_az) * pw * d_arr[ib_v] * np.exp(
                    1.0j * (kp * al_v + k_i * gm_v)
                )
                for m_idx in range(3):
                    amp[m_idx] += np.conj(c_f[u]) * c_i[v] * cg_v * np.sum(wt * q_dict[nu][m_idx])

    sig_tr = 0.5 * (sig_i + sig_f)
    t2_pleb = 5.0 / (5.0 + 2.0 * sig_tr)
    be2_bare = float(abs(amp[0]) ** 2)
    return (
        e_i - e_f, sig_tr, be2_bare, be2_bare * (t2_pleb ** 2),
        float(abs(amp[1]) ** 2), float(abs(amp[2]) ** 2),
    )


def cg_full_k_ladder(j_i, j_f, betas):
    """Phase-locked Condon-Shortley CG & d^{J_i} table via SU(2) ladder J_tot,-."""
    jx1, jy1, jz1, kv_i = su2_j_ops(j_i)
    jx2, jy2, jz2, _ = su2_j_ops(2.0)
    _, _, _, kv_f = su2_j_ops(j_f)
    i1, i2 = np.eye(len(kv_i)), np.eye(5)
    jxt = np.kron(jx1, i2) + np.kron(i1, jx2)
    jyt = np.kron(jy1, i2) + np.kron(i1, jy2)
    jzt = np.kron(jz1, i2) + np.kron(i1, jz2)
    j2t = np.real(jxt @ jxt + jyt @ jyt + jzt @ jzt)
    jm_tot = np.real(jxt - 1.0j * jyt)

    mz = np.real(np.diag(jzt))
    sub_top = np.where(np.abs(mz - j_f) < 1e-8)[0]
    ev, vc = eigh(j2t[np.ix_(sub_top, sub_top)])
    v_top = np.zeros(len(mz), float)
    v_top[sub_top] = vc[:, int(np.argmin(np.abs(ev - j_f * (j_f + 1.0))))]

    vecs_f = [v_top]
    for k_step in range(len(kv_f) - 1):
        m_cur = float(kv_f[k_step])
        vecs_f.append((jm_tot @ vecs_f[-1]) / np.sqrt(j_f * (j_f + 1.0) - m_cur * (m_cur - 1.0)))

    _, dall_i = wigner_d_full(j_i, betas)
    table = {}
    for ikf, kf in enumerate(kv_f):
        vf = vecs_f[ikf]
        for iki in range(len(kv_i)):
            terms = []
            for nu in (-2, -1, 0, +1, +2):
                kp = float(kf) - nu
                if abs(kp) <= j_i + 1e-8:
                    ikp, inu = int(round(j_i - kp)), int(round(2 - nu))
                    cgv = float(vf[ikp * 5 + inu])
                    if abs(cgv) > 1e-14:
                        terms.append((nu, kp, cgv, dall_i[:, ikp, iki]))
            table[(ikf, iki)] = terms
    return kv_i, kv_f, table


def eval_be2_full_k(eng, raw_cfgs, n_p, n_n, m_i, j_i, pm_i, cut_i,
                    m_f, j_f, pm_f, cut_f, n_az=6, n_b_half=4):
    """Phase-locked Full-K B(E2; J_i -> J_f) with exact detailed-balance reciprocity."""
    betas_q, wb_q = clustered_beta_grid(n_b_half)
    kv_i, kv_f, cg_tab = cg_full_k_ladder(j_i, j_f, betas_q)
    nk_i, nk_f = len(kv_i), len(kv_f)

    def get_fk_vec(mats, cut_cfg, nk):
        dim = cut_cfg * nk
        sub = [x[:dim, :dim] for x in mats]
        nh = 0.5 * (sub[0] + sub[0].conj().T)
        ht = 0.5 * (sub[1] + sub[1].conj().T + sub[2] + sub[2].conj().T)
        dn = np.real(np.diag(nh))
        act = np.where(dn > 5e-3 * max(float(np.max(dn)), 1e-12))[0]
        ns, hs = nh[np.ix_(act, act)], ht[np.ix_(act, act)]
        di = 1.0 / np.sqrt(np.real(np.diag(ns)))
        ev, vc = eigh(ns * np.outer(di, di))
        kp = ev > 2e-3
        us = (vc[:, kp] / np.sqrt(ev[kp])[None, :]) * di[:, None]
        evs, vcs = eigh(us.conj().T @ hs @ us)
        c = np.zeros(dim, complex)
        c[act] = us @ vcs[:, 0]
        il = float(np.real(c.conj() @ (0.5 * (sub[4] + sub[4].conj().T)) @ c))
        return float(evs[0]), c.reshape(cut_cfg, nk), max(0.0, 2.0 * il / (n_p + n_n))

    e_i, c_i, sig_i = get_fk_vec(m_i, cut_i, nk_i)
    e_f, c_f, sig_f = get_fk_vec(m_f, cut_f, nk_f)
    cfgs = [eng.prep_config(*c) for c in raw_cfgs]

    alg = np.linspace(0.0, 2.0 * np.pi, n_az, endpoint=False)
    nrm = float(n_az * n_az)
    aa, ba, ga, pa_l, ia = [], [], [], [], []
    for al in alg:
        for gm in alg:
            for ib, bt in enumerate(betas_q):
                for pr in (1.0, -1.0):
                    aa.append(al)
                    ba.append(bt)
                    ga.append(gm)
                    pa_l.append(pr)
                    ia.append(ib)
    av, bv, gv, pv, iv = map(np.array, (aa, ba, ga, pa_l, ia))
    pw = np.where(pv > 0, 0.5, 0.5 * pm_i)
    all_nus = sorted({t[0] for terms in cg_tab.values() for t in terms})

    amp = np.zeros(3, complex)
    for u in range(cut_f):
        if np.max(np.abs(c_f[u])) < 1e-12:
            continue
        for v in range(cut_i):
            if np.max(np.abs(c_i[v])) < 1e-12:
                continue
            qd = q2_slater_batch(cfgs[u], cfgs[v], av, bv, gv, pv, all_nus)
            for ikf in range(nk_f):
                cf_uk = c_f[u, ikf]
                if abs(cf_uk) < 1e-12:
                    continue
                for iki in range(nk_i):
                    ci_vk = c_i[v, iki]
                    if abs(ci_vk) < 1e-12:
                        continue
                    ki_v = float(kv_i[iki])
                    for nu, kp, cgv, d_arr in cg_tab[(ikf, iki)]:
                        wt = (0.5 * wb_q[iv] / nrm) * pw * d_arr[iv] * np.exp(
                            1.0j * (kp * av + ki_v * gv)
                        )
                        w_prod = np.conj(cf_uk) * ci_vk * cgv
                        for mi in range(3):
                            amp[mi] += w_prod * np.sum(wt * qd[nu][mi])

    sig_tr = 0.5 * (sig_i + sig_f)
    t2_pleb = 5.0 / (5.0 + 2.0 * sig_tr)
    b_bare = float(abs(amp[0]) ** 2)
    return e_i - e_f, sig_tr, b_bare, b_bare * (t2_pleb ** 2), float(abs(amp[1]) ** 2)


def orb_f_mats(eng, cfg):
    """Exact U(N_q)-covariant pocket admittance matrices (I + S_orb)^(-1)."""
    zp, bp, spp, zn, bn, spn, cp, cn, *_ = cfg

    def j5(za, ba, sa, zb, bb, sb):
        zac, zbc = za.conj(), zb.conj()
        ba2, bb2 = ba ** 2, bb ** 2
        s_a, s_b = ba2[:, None] + ba2[None, :], bb2[:, None] + bb2[None, :]
        pa = ((2.0 * ba[:, None] * ba[None, :]) / s_a) ** 1.5
        pb = ((2.0 * bb[:, None] * bb[None, :]) / s_b) ** 1.5
        ova = pa * np.exp(-np.sum((zac[:, None] - za[None, :]) ** 2, -1) / (2.0 * s_a))
        ovb = pb * np.exp(-np.sum((zbc[:, None] - zb[None, :]) ** 2, -1) / (2.0 * s_b))
        ma = (ba2[None, :, None] * zac[:, None, :] +
              ba2[:, None, None] * za[None, :, :]) / s_a[..., None]
        mb = (bb2[None, :, None] * zbc[:, None, :] +
              bb2[:, None, None] * zb[None, :, :]) / s_b[..., None]
        s12 = ((2.0 * ba2[:, None] * ba2[None, :]) / s_a)[:, None, :, None] + (
            (2.0 * bb2[:, None] * bb2[None, :]) / s_b
        )[None, :, None, :]
        dm2 = np.sum((ma[:, None, :, None] - mb[None, :, None, :]) ** 2, -1)
        den = 1.0 + s12[..., None] * eng.al5
        spm = (sa.conj() @ sa.T)[:, None, :, None] * (sb.conj() @ sb.T)[None, :, None, :]
        return (ova[:, None, :, None] * ovb[None, :, None, :] * spm)[..., None] * (
            (den ** (-1.5)) * np.exp(-dm2[..., None] * (eng.al5 / den))
        )

    j_pp = np.einsum("ia,jb,ijklm,kc,ld->abcdm", cp.conj(), cp.conj(),
                     j5(zp, bp, spp, zp, bp, spp), cp, cp, optimize=True)
    j_nn = np.einsum("ia,jb,ijklm,kc,ld->abcdm", cn.conj(), cn.conj(),
                     j5(zn, bn, spn, zn, bn, spn), cn, cn, optimize=True)
    j_pn = np.einsum("ia,jb,ijklm,kc,ld->abcdm", cp.conj(), cn.conj(),
                     j5(zp, bp, spp, zn, bn, spn), cp, cn, optimize=True)

    sp_m = (np.einsum("abcbk,k->ac", j_pp - np.swapaxes(j_pp, 2, 3), eng.fits["s_pp"]) +
            np.einsum("abcbk,k->ac", j_pn, eng.fits["s_pn"]))
    sn_m = (np.einsum("abcbk,k->ac", j_nn - np.swapaxes(j_nn, 2, 3), eng.fits["s_nn"]) +
            np.einsum("babck,k->ac", j_pn, eng.fits["s_pn"]))
    fp = np.linalg.inv(np.eye(len(zp)) + 0.5 * (sp_m + sp_m.conj().T))
    fn = np.linalg.inv(np.eye(len(zn)) + 0.5 * (sn_m + sn_m.conj().T))
    return fp, fn


def build_ie_coeffs(eng):
    """Extracts zero-knob 2B, complete-3B secant, & 4B inclusion-exclusion coeffs."""
    up, dn = np.array([1.0, 0.0], complex), np.array([0.0, 1.0], complex)
    sp2, b2 = np.array([up, dn]), np.full(2, eng.b_core)
    c4 = eng.prep_config(np.zeros((2, 3)), b2, sp2, np.zeros((2, 3)), b2, sp2)
    s_pp_4, s_pn_4 = float(c4[10][0, 1]), float(c4[12][0, 0])
    sig_pp_4 = 2.0 * s_pn_4
    sig_pn_4 = s_pp_4 + s_pn_4

    d3 = (1.0 + 1.5 * (eng.b_core ** 2) * eng.al5) ** (-1.5)
    w3_pn = float(d3 @ eng.fits["s_pn"])
    w3_p = 0.5 * (float(d3 @ eng.fits["s_pp"]) + w3_pn)
    w3_n = 0.5 * (float(d3 @ eng.fits["s_nn"]) + w3_pn)
    w3_mid = w3_p + w3_n
    w4_pn = w3_p * w3_n

    def eval_p(p, s):
        return p[0] + s * p[1] + (s ** 2) * p[2] + (s ** 3) * p[3] + (s ** 4) * p[4]

    def split_ch(ch):
        p = eng.poly[ch]
        vs = eval_p(p, sig_pn_4)
        dv_sec = (vs - p[0]) / w3_mid
        dv3_q = p[1] * (sig_pn_4 / w3_mid)
        dv4_q = (vs - p[0] - sig_pn_4 * p[1]) / w4_pn
        return p[0], dv_sec, dv3_q, dv4_q

    p_pp, p_nn = eng.poly["V0_pp_ev"], eng.poly["V0_nn_ev"]
    v0_c1, dv_c1, dv3_c1, dv4_c1 = split_ch("VC_pn_ev")
    v0_c0, dv_c0, dv3_c0, dv4_c0 = split_ch("V0_pn_ev")
    return {
        "v0_pp": p_pp[0], "dv_pp": (eval_p(p_pp, sig_pp_4) - p_pp[0]) / (2.0 * w3_pn),
        "v0_nn": p_nn[0], "dv_nn": (eval_p(p_nn, sig_pp_4) - p_nn[0]) / (2.0 * w3_pn),
        "v0_c1": v0_c1, "dv_c1": dv_c1, "dv3_c1": dv3_c1, "dv4_c1": dv4_c1,
        "v0_c0": v0_c0, "dv_c0": dv_c0, "dv3_c0": dv3_c0, "dv4_c0": dv4_c0,
        "coul_3b": s_pn_4 / w3_pn,
    }


def slater_ie_covariant(eng, ie, cfg_u, f_u, cfg_v, f_v, al_e, bt_e, gm_e, pr_e,
                        need_c3=True):
    """
    Fast U(N_q)-covariant kernel returning (N, H_complete3B, H_ie4_base, V_LS)
    in a single pass (Sec. 13.1, verified to 7.17e-14 MeV).
    """
    zp_u, bp_u, spp_u, zn_u, bn_u, spn_u, cp_u, cn_u, *_ = cfg_u
    zp_v0, bp_v, spp_v0, zn_v0, bn_v, spn_v0, cp_v, cn_v, *_ = cfg_v
    fp_u, fn_u = f_u
    fp_v, fn_v = f_v
    m_tot = len(zp_u) * M_P + len(zn_u) * M_N
    zpu_c, znu_c = zp_u.conj(), zn_u.conj()

    zp_v, spp_v, zn_v, spn_v = batch_euler_states(
        zp_v0, spp_v0, zn_v0, spn_v0, al_e, bt_e, gm_e, pr_e
    )
    bp2_u, bp2_v = bp_u ** 2, bp_v ** 2
    bn2_u, bn2_v = bn_u ** 2, bn_v ** 2
    sp_ik, sn_ik = bp2_u[:, None] + bp2_v[None, :], bn2_u[:, None] + bn2_v[None, :]
    dz_p = zpu_c[None, :, None, :] - zp_v[:, None, :, :]
    dz_n = znu_c[None, :, None, :] - zn_v[:, None, :, :]
    d2_p, d2_n = np.sum(dz_p ** 2, -1), np.sum(dz_n ** 2, -1)

    bp_raw = np.einsum("is,ejs->eij", spp_u.conj(), spp_v) * (
        ((2.0 * bp_u[:, None] * bp_v[None, :]) / sp_ik) ** 1.5
    )[None] * np.exp(-d2_p / (2.0 * sp_ik[None]))
    bn_raw = np.einsum("is,ejs->eij", spn_u.conj(), spn_v) * (
        ((2.0 * bn_u[:, None] * bn_v[None, :]) / sn_ik) ** 1.5
    )[None] * np.exp(-d2_n / (2.0 * sn_ik[None]))

    bp_orb = np.einsum("ia,eij,jc->eac", cp_u.conj(), bp_raw, cp_v, optimize=True)
    bn_orb = np.einsum("ia,eij,jc->eac", cn_u.conj(), bn_raw, cn_v, optimize=True)
    det_p, c1_p, c2_p = det_and_minors(bp_orb)
    det_n, c1_n, c2_n = det_and_minors(bn_orb)
    n_uv = det_p * det_n

    kp_o = np.einsum("ia,eij,jc->eac", cp_u.conj(),
                     bp_raw * (3.0 / sp_ik[None] - d2_p / (sp_ik[None] ** 2)), cp_v)
    kn_o = np.einsum("ia,eij,jc->eac", cn_u.conj(),
                     bn_raw * (3.0 / sn_ik[None] - d2_n / (sn_ik[None] ** 2)), cn_v)
    pip_o = np.einsum("ia,eijm,jc->eacm", cp_u.conj(),
                      (1.0j / sp_ik[None, :, :, None]) * dz_p * bp_raw[..., None], cp_v)
    pin_o = np.einsum("ia,eijm,jc->eacm", cn_u.conj(),
                      (1.0j / sn_ik[None, :, :, None]) * dz_n * bn_raw[..., None], cn_v)

    kp_f = 0.5 * (np.einsum("ab,ebc->eac", fp_u, kp_o) + np.einsum("eab,bc->eac", kp_o, fp_v))
    kn_f = 0.5 * (np.einsum("ab,ebc->eac", fn_u, kn_o) + np.einsum("eab,bc->eac", kn_o, fn_v))
    pip_f = 0.5 * (np.einsum("ab,ebcm->eacm", fp_u, pip_o) +
                   np.einsum("eabm,bc->eacm", pip_o, fp_v))
    pin_f = 0.5 * (np.einsum("ab,ebcm->eacm", fn_u, pin_o) +
                   np.einsum("eabm,bc->eacm", pin_o, fn_v))

    t_cov = (
        (HBAR_C ** 2) * (1.0 / (2.0 * M_P) - 1.0 / (2.0 * m_tot)) *
        det_n * np.einsum("eac,eac->e", c1_p, kp_f) +
        (HBAR_C ** 2) * (1.0 / (2.0 * M_N) - 1.0 / (2.0 * m_tot)) *
        det_p * np.einsum("eac,eac->e", c1_n, kn_f) -
        ((HBAR_C ** 2) / (2.0 * m_tot)) * (
            det_n * np.einsum("eabcd,eacm,ebdm->e", c2_p, pip_f, pip_o) +
            det_p * np.einsum("eabcd,eacm,ebdm->e", c2_n, pin_f, pin_o) +
            np.einsum("eac,ebd,eacm,ebdm->e", c1_p, c1_n, pip_f, pin_o) +
            np.einsum("eac,ebd,eacm,ebdm->e", c1_p, c1_n, pip_o, pin_f)
        )
    )

    p2_pkt = np.einsum("ia,jb,eabcd,kc,ld->eijkl",
                       cp_u.conj(), cp_u.conj(), c2_p, cp_v, cp_v, optimize=True)
    n2_pkt = np.einsum("ia,jb,eabcd,kc,ld->eijkl",
                       cn_u.conj(), cn_u.conj(), c2_n, cn_v, cn_v, optimize=True)
    p1_pkt = np.einsum("ia,eac,kc->eik", cp_u.conj(), c1_p, cp_v)
    n1_pkt = np.einsum("ia,eac,kc->eik", cn_u.conj(), c1_n, cn_v)
    raw_pp = np.einsum("ia,jb,eabcd,kc,ld->eijkl", cp_u.conj(), cp_u.conj(),
                       det_n[:, None, None, None, None] * c2_p, cp_v, cp_v, optimize=True)
    raw_nn = np.einsum("ia,jb,eabcd,kc,ld->eijkl", cn_u.conj(), cn_u.conj(),
                       det_p[:, None, None, None, None] * c2_n, cn_v, cn_v, optimize=True)
    raw_pn = np.einsum("ia,jb,eabcd,kc,ld->eijkl", cp_u.conj(), cn_u.conj(),
                       c1_p[:, :, None, :, None] * c1_n[:, None, :, None, :], cp_v, cn_v,
                       optimize=True)

    mp_ik = (bp2_v[None, None, :, None] * zpu_c[None, :, None, :] +
             bp2_u[None, :, None, None] * zp_v[:, None, :, :]) / sp_ik[None, :, :, None]
    mn_jl = (bn2_v[None, None, :, None] * znu_c[None, :, None, :] +
             bn2_u[None, :, None, None] * zn_v[:, None, :, :]) / sn_ik[None, :, :, None]
    sgp = (2.0 * bp2_u[:, None] * bp2_v[None, :]) / sp_ik
    sgn = (2.0 * bn2_u[:, None] * bn2_v[None, :]) / sn_ik
    el = len(al_e)

    def spec_int(m_a, sg_a, m_b, sg_b, m_3, sg_3, ov_3, w_fit):
        s_ab = sg_a[:, None, :, None] + sg_b[None, :, None, :]
        m_cm = (sg_b[None, None, :, None, :, None] * m_a[:, :, None, :, None, :] +
                sg_a[None, :, None, :, None, None] * m_b[:, None, :, None, :, :]) / (
            s_ab[None, ..., None]
        )
        sg_cm = (sg_a[:, None, :, None] * sg_b[None, :, None, :]) / s_ab
        s_tot = sg_cm.reshape(-1)[:, None] + sg_3.reshape(-1)[None, :]
        d2 = np.sum((m_cm.reshape(el, -1, 3)[:, :, None, :] -
                     m_3.reshape(el, -1, 3)[:, None, :, :]) ** 2, -1)
        ov_col = ov_3.reshape(el, -1, 1)
        acc = np.zeros((el, s_tot.shape[0]), complex)
        for a5, w5 in zip(eng.al5, w_fit):
            den = 1.0 + s_tot * a5
            ker_a = ((den ** (-1.5))[None] * np.exp(-d2 * (a5 / den)[None]))
            acc += w5 * (ker_a @ ov_col)[..., 0]
        return acc.reshape(m_cm.shape[:-1])

    w_pp_n = spec_int(mp_ik, sgp, mp_ik, sgp, mn_jl, sgn, bn_raw * n1_pkt, eng.fits["s_pn"])
    w_nn_p = spec_int(mn_jl, sgn, mn_jl, sgn, mp_ik, sgp, bp_raw * p1_pkt, eng.fits["s_pn"])

    s_ab_pn = sgp[:, None, :, None] + sgn[None, :, None, :]
    m_cm_pn = (sgn[None, None, :, None, :, None] * mp_ik[:, :, None, :, None, :] +
               sgp[None, :, None, :, None, None] * mn_jl[:, None, :, None, :, :]) / (
        s_ab_pn[None, ..., None]
    )
    sg_cm_pn = (sgp[:, None, :, None] * sgn[None, :, None, :]) / s_ab_pn
    np_q, nn_q = len(zp_u), len(zn_u)

    def fast_pn_spec(m_3, sg_3, two_pkt, b_r, w_half, sub_str):
        nq = m_3.shape[1]
        g_2_q = (two_pkt * b_r[:, None, :, None, :]).transpose(0, 1, 3, 2, 4).reshape(
            el, nq, nq, nq * nq
        )
        s_t = sg_cm_pn.reshape(-1)[:, None] + sg_3.reshape(-1)[None, :]
        d2 = np.sum((m_cm_pn.reshape(el, -1, 3)[:, :, None, :] -
                     m_3.reshape(el, -1, 3)[:, None, :, :]) ** 2, -1)
        ker = np.zeros((el, s_t.shape[0], nq * nq), complex)
        for a5, w5 in zip(eng.al5, w_half):
            den = 1.0 + s_t * a5
            ker += w5 * ((den ** (-1.5))[None] * np.exp(-d2 * (a5 / den)[None]))
        return np.einsum(sub_str, g_2_q, ker.reshape(el, np_q, nn_q, np_q, nn_q, nq * nq),
                         optimize=True)

    hp_s = fast_pn_spec(mp_ik, sgp, p2_pkt, bp_raw, 0.5 * (eng.fits["s_pp"] + eng.fits["s_pn"]),
                        "eikq,eijklq->eijkl")
    hn_s = fast_pn_spec(mn_jl, sgn, n2_pkt, bn_raw, 0.5 * (eng.fits["s_nn"] + eng.fits["s_pn"]),
                        "ejlq,eijklq->eijkl")
    cof3_pn = hp_s * n1_pkt[:, None, :, None, :] + p1_pkt[:, :, None, :, None] * hn_s
    cof4_pn = hp_s * hn_s

    def sp_m_e(sua, sub, sva, svb, ten=False):
        oa = np.einsum("is,eks->eik", sua.conj(), sva)
        ob = np.einsum("js,els->ejl", sub.conj(), svb)
        idm = oa[:, :, None, :, None] * ob[:, None, :, None, :]
        pa = [np.einsum("is,st,ekt->eik", sua.conj(), pl, sva) for pl in PAULI]
        pb = [np.einsum("js,st,elt->ejl", sub.conj(), pl, svb) for pl in PAULI]
        sd = sum(pa[c][:, :, None, :, None] * pb[c][:, None, :, None, :] for c in range(3))
        st = np.stack([0.5 * (pa[c][:, :, None, :, None] * ob[:, None, :, None, :] +
                              oa[:, :, None, :, None] * pb[c][:, None, :, None, :])
                       for c in range(3)], -1)
        p1, p0 = 0.25 * (3.0 * idm + sd), 0.25 * (idm - sd)
        if not ten:
            return p1, p0, idm, st, None
        stn = np.zeros(idm.shape + (3, 3), complex)
        for c1 in range(3):
            for c2 in range(3):
                spm = (pa[c1][:, :, None, :, None] * pb[c2][:, None, :, None, :] +
                       pa[c2][:, :, None, :, None] * pb[c1][:, None, :, None, :])
                stn[..., c1, c2] = 1.5 * spm - (1.0 if c1 == c2 else 0.0) * sd
        return p1, p0, idm, st, stn

    p1_pp, p0_pp, id_pp, st_pp, _ = sp_m_e(spp_u, spp_u, spp_v, spp_v)
    p1_nn, p0_nn, _, st_nn, _ = sp_m_e(spn_u, spn_u, spn_v, spn_v)
    p1_pn, p0_pn, _, st_pn, sten_pn = sp_m_e(spp_u, spn_u, spp_v, spn_v, True)

    ja_pp, dm_pp, _, _, den_pp, dg_pp = batch_4center_mw(
        zpu_c, bp_u, zpu_c, bp_u, zp_v, bp_v, zp_v, bp_v, eng.betas_all
    )
    ja_nn, dm_nn, _, _, den_nn, dg_nn = batch_4center_mw(
        znu_c, bn_u, znu_c, bn_u, zn_v, bn_v, zn_v, bn_v, eng.betas_all
    )
    ja_pnd, dm_pnd, _, _, den_pnd, dg_pnd = batch_4center_mw(
        zpu_c, bp_u, znu_c, bn_u, zp_v, bp_v, zn_v, bn_v, eng.betas_all
    )
    ja_pnx_r, dm_pnx_r, _, _, den_pnx_r, _ = batch_4center_mw(
        zpu_c, bp_u, znu_c, bn_u, zn_v, bn_v, zp_v, bp_v, eng.betas_all
    )
    ja_pnx = np.swapaxes(ja_pnx_r, 3, 4)
    dm_pnx = np.swapaxes(dm_pnx_r, 3, 4)
    den_pnx = np.swapaxes(den_pnx_r, 3, 4)

    jb_pp, jb_nn = ja_pp[..., 6:], ja_nn[..., 6:]
    jb_pnd, jb_pnx = ja_pnd[..., 6:], ja_pnx[..., 6:]
    coul_op = jb_pp @ eng.sog["VCoul_erf"]
    v_ppc = 0.5 * (
        np.einsum("eijkl,eijkl->e", raw_pp,
                  p0_pp * (jb_pp @ ie["v0_pp"]) + p1_pp * (jb_pp @ eng.odd_vec["V1_pp_od"])) +
        np.einsum("eijkl,eijkl,eijkl->e", p2_pkt, w_pp_n,
                  p0_pp * (jb_pp @ ie["dv_pp"]) + ie["coul_3b"] * id_pp * coul_op)
    )
    v_nn = 0.5 * (
        np.einsum("eijkl,eijkl->e", raw_nn,
                  p0_nn * (jb_nn @ ie["v0_nn"]) + p1_nn * (jb_nn @ eng.odd_vec["V1_nn_od"])) +
        np.einsum("eijkl,eijkl,eijkl->e", n2_pkt, w_nn_p, p0_nn * (jb_nn @ ie["dv_nn"]))
    )

    jb_ev, jb_od = 0.5 * (jb_pnd + jb_pnx), 0.5 * (jb_pnd - jb_pnx)
    qd = np.einsum("eijklm,eijklmn,eijkln->eijkl", dm_pnd, sten_pn, dm_pnd)
    qx = np.einsum("eijklm,eijklmn,eijkln->eijkl", dm_pnx, sten_pn, dm_pnx)
    jbd_t, jbx_t = jb_pnd / (den_pnd[..., 6:] ** 2), jb_pnx / (den_pnx[..., 6:] ** 2)
    ten_r = (0.5 * (qd * (jbd_t @ eng.vt_r2_raw_ev) + qx * (jbx_t @ eng.vt_r2_raw_ev)) +
             0.5 * (qd * (jbd_t @ eng.vt_r2_raw_od) - qx * (jbx_t @ eng.vt_r2_raw_od)))
    v_pn_2b = np.einsum(
        "eijkl,eijkl->e", raw_pn,
        p1_pn * (jb_ev @ ie["v0_c1"] + jb_od @ eng.odd_vec["VC_pn_od"]) +
        p0_pn * (jb_ev @ ie["v0_c0"] + jb_od @ eng.odd_vec["V0_pn_od"]) + ten_r
    )
    v_pn_sec = v_pn_2b + np.einsum(
        "eijkl,eijkl->e", cof3_pn, p1_pn * (jb_ev @ ie["dv_c1"]) + p0_pn * (jb_ev @ ie["dv_c0"])
    )
    v_pn_ie4 = (
        v_pn_2b +
        np.einsum("eijkl,eijkl->e", cof3_pn,
                  p1_pn * (jb_ev @ ie["dv3_c1"]) + p0_pn * (jb_ev @ ie["dv3_c0"])) +
        np.einsum("eijkl,eijkl->e", cof4_pn,
                  p1_pn * (jb_ev @ ie["dv4_c1"]) + p0_pn * (jb_ev @ ie["dv4_c0"]))
    )

    def vls(dm, dg, j5, d5, st, wr):
        return (+1.0j * np.sum(np.cross(dm, dg) * st, -1)) * ((j5 / d5) @ wr)

    v_ls = (0.5 * np.einsum("eijkl,eijkl->e", raw_pp,
                            vls(dm_pp, dg_pp, ja_pp[..., 1:6], den_pp[..., 1:6],
                                st_pp, eng.w_ls_pp_raw)) +
            0.5 * np.einsum("eijkl,eijkl->e", raw_nn,
                            vls(dm_nn, dg_nn, ja_nn[..., 1:6], den_nn[..., 1:6],
                                st_nn, eng.w_ls_nn_raw)) +
            np.einsum("eijkl,eijkl->e", raw_pn,
                      vls(dm_pnd, dg_pnd, ja_pnd[..., 1:6], den_pnd[..., 1:6],
                          st_pn, eng.w_ls_pn_raw)))

    def same_3b(m_x, sg_x, b_o, c_u, c_v, b_r, det_o, op_2, fk):
        if len(c_u) < 3:
            return np.zeros(el, complex)
        nq = len(c_u)
        n2 = nq * nq
        sab = sg_x[:, None, :, None] + sg_x[None, :, None, :]
        mcm = (sg_x[None, None, :, None, :, None] * m_x[:, :, None, :, None, :] +
               sg_x[None, :, None, :, None, None] * m_x[:, None, :, None, :, :]) / (
            sab[None, ..., None]
        )
        sg_cm = (sg_x[:, None, :, None] * sg_x[None, :, None, :]) / sab
        st = sg_cm.reshape(-1)[:, None] + sg_x.reshape(-1)[None, :]
        d2 = np.sum((mcm.reshape(el, -1, 3)[:, :, None, :] -
                     m_x.reshape(el, -1, 3)[:, None, :, :]) ** 2, -1)
        ker = np.zeros((el, n2 * n2, n2), complex)
        for a5, w5 in zip(eng.al5, eng.fits[fk]):
            den = 1.0 + st * a5
            ker += w5 * ((den ** (-1.5))[None] * np.exp(-d2 * (a5 / den)[None]))

        u_s, s_v, vh_s = np.linalg.svd(b_o)
        eta = np.linalg.det(u_s) * np.linalg.det(vh_s)
        det_b = eta * np.prod(s_v, axis=-1)
        s_safe = np.where(s_v > 1e-11, s_v, 1.0)
        ginv_o = np.einsum("eim,em,emk->eik", u_s.conj(), 1.0 / s_safe, vh_s.conj())
        g_pkt = np.einsum("ia,eac,kc->eik", c_u.conj(), ginv_o, c_v)
        g_ik, g_jl = g_pkt[:, :, None, :, None], g_pkt[:, None, :, None, :]
        g_il, g_jk = g_pkt[:, :, None, None, :], g_pkt[:, None, :, :, None]
        u_tr = (ker @ (b_r * g_pkt).reshape(el, n2, 1))[..., 0].reshape(el, nq, nq, nq, nq)
        m_ex = np.einsum("emn,ean,emb->emnab", b_r, g_pkt, g_pkt).reshape(el, n2, n2)
        k_ex = (ker @ m_ex).reshape(el, nq, nq, nq, nq, nq, nq)
        p3_w = (
            (g_ik * g_jl - g_il * g_jk) * u_tr -
            g_ik * np.einsum("eijkljl->eijkl", k_ex) +
            g_jk * np.einsum("eijklil->eijkl", k_ex) +
            g_il * np.einsum("eijkljk->eijkl", k_ex) -
            g_jl * np.einsum("eijklik->eijkl", k_ex)
        )
        val = 0.5 * det_o * det_b * np.sum(p3_w * op_2, axis=(1, 2, 3, 4))
        return np.where(np.min(s_v, axis=-1) > 1e-11, val, 0.0)

    if need_c3:
        op2_pp = p0_pp * (jb_pp @ ie["dv_pp"]) + 0.5 * ie["coul_3b"] * id_pp * coul_op
        op2_nn = p0_nn * (jb_nn @ ie["dv_nn"])
        v_same = (same_3b(mp_ik, sgp, bp_orb, cp_u, cp_v, bp_raw, det_n, op2_pp, "s_pp") +
                  same_3b(mn_jl, sgn, bn_orb, cn_u, cn_v, bn_raw, det_p, op2_nn, "s_nn"))
    else:
        v_same = 0.0

    h_c3 = t_cov + v_ppc + v_nn + v_pn_sec + v_same
    h_ie4 = t_cov + v_ppc + v_nn + v_pn_ie4 + v_same
    return n_uv, h_c3, h_ie4, v_ls

def delta_t_box_unified(eng, cfg_u, f_u, cfg_v, f_v, al_e, bt_e, gm_e, pr_e,
                        sig_a0, nc, include_tan=False):
    """
    Unified U(N_q)-covariant k-alpha sealed-box inertia (nc = 2, 4, 6; Eqs. 76--77):
    - Uses core mass m_box = nc * (M_P + M_N) so box restitution acts strictly on
      the (N_alpha - 1) inter-alpha relative coordinates (identically 0 for nc <= 2).
    - include_tan=False: radial k-alpha CM box shield (8Be, 9Be, 10B, 12C-2A, 13C, 14C, 14N)
    - include_tan=True : radial + Helmholtz tangential core shield (12C-2B)
    """
    zp_u, bp_u, spp_u, zn_u, bn_u, spn_u, cp_u, cn_u, *_ = cfg_u
    zp_v0, bp_v, spp_v0, zn_v0, bn_v, spn_v0, cp_v, cn_v, *_ = cfg_v
    n_p, n_n = len(zp_u), len(zn_u)
    if nc <= 2 or n_p + n_n <= 4:
        return np.zeros(len(al_e), complex)
    m_box = nc * (M_P + M_N)
    bc2 = eng.b_core ** 2
    cp_m = (np.arange(n_p) < nc).astype(float)
    cn_m = (np.arange(n_n) < nc).astype(float)

    def df_mats(f_tot, _c_mask):
        s_orb = np.linalg.inv(f_tot) - np.eye(len(f_tot))
        ev, vc = np.linalg.eigh(0.5 * (s_orb + s_orb.conj().T))
        sub = np.zeros_like(ev)
        sub[-nc:] = sig_a0
        s_ext = np.maximum(0.0, ev - sub)
        dr_v = (1.0 / (1.0 + s_ext)) - (1.0 / (1.0 + ev))
        dr_m = (vc * dr_v[None, :]) @ vc.conj().T
        if not include_tan:
            return dr_m, None, float(np.mean(dr_v[-nc:])), 0.0
        dt_v = np.zeros_like(ev)
        dt_v[-nc:] = 1.0 - (1.0 / (1.0 + s_ext[-nc:]))
        dt_m = (vc * dt_v[None, :]) @ vc.conj().T
        return dr_m, dt_m, float(np.mean(dr_v[-nc:])), float(np.mean(dt_v[-nc:]))

    dr_pu, dt_pu, sr_pu, st_pu = df_mats(f_u[0], cp_m)
    dr_nu, dt_nu, sr_nu, st_nu = df_mats(f_u[1], cn_m)
    dr_pv, dt_pv, sr_pv, st_pv = df_mats(f_v[0], cp_m)
    dr_nv, dt_nv, sr_nv, st_nv = df_mats(f_v[1], cn_m)

    zp_v, spp_v, zn_v, spn_v = batch_euler_states(
        zp_v0, spp_v0, zn_v0, spn_v0, al_e, bt_e, gm_e, pr_e
    )
    sp_ik = (bp_u ** 2)[:, None] + (bp_v ** 2)[None, :]
    sn_ik = (bn_u ** 2)[:, None] + (bn_v ** 2)[None, :]
    dz_p = zp_u.conj()[None, :, None, :] - zp_v[:, None, :, :]
    dz_n = zn_u.conj()[None, :, None, :] - zn_v[:, None, :, :]
    d2_p, d2_n = np.sum(dz_p ** 2, -1), np.sum(dz_n ** 2, -1)
    bp_r = np.einsum("is,ejs->eij", spp_u.conj(), spp_v) * (
        ((2.0 * bp_u[:, None] * bp_v[None, :]) / sp_ik) ** 1.5
    )[None] * np.exp(-d2_p / (2.0 * sp_ik[None]))
    bn_r = np.einsum("is,ejs->eij", spn_u.conj(), spn_v) * (
        ((2.0 * bn_u[:, None] * bn_v[None, :]) / sn_ik) ** 1.5
    )[None] * np.exp(-d2_n / (2.0 * sn_ik[None]))

    det_p, c1_p, c2_p = det_and_minors(np.einsum("ia,eij,jc->eac", cp_u.conj(), bp_r, cp_v))
    det_n, c1_n, c2_n = det_and_minors(np.einsum("ia,eij,jc->eac", cn_u.conj(), bn_r, cn_v))

    gate_p, gate_n = cp_m[:, None] * cp_m[None, :], cn_m[:, None] * cn_m[None, :]
    wp1 = gate_p * (HBAR_C ** 2) * (0.25 - M_P / m_box) / (2.0 * M_P)
    wn1 = gate_n * (HBAR_C ** 2) * (0.25 - M_N / m_box) / (2.0 * M_N)
    kp_r = np.einsum("ia,eij,jc->eac", cp_u.conj(),
                     wp1[None] * bp_r * (3.0 / sp_ik[None] - d2_p / (sp_ik[None] ** 2)), cp_v)
    kn_r = np.einsum("ia,eij,jc->eac", cn_u.conj(),
                     wn1[None] * bn_r * (3.0 / sn_ik[None] - d2_n / (sn_ik[None] ** 2)), cn_v)

    def co_mask(zq_a, m_a, zq_b, m_b):
        d2 = np.sum((np.real(zq_a)[:, None, :] - np.real(zq_b)[None, :, :]) ** 2, -1)
        return (m_a[:, None] * m_b[None, :]) * np.exp(-d2 / bc2)

    mp_u, mp_v = co_mask(zp_u, cp_m, zp_u, cp_m), co_mask(zp_v0, cp_m, zp_v0, cp_m)
    mn_u, mn_v = co_mask(zn_u, cn_m, zn_u, cn_m), co_mask(zn_v0, cn_m, zn_v0, cn_m)
    mpn_u, mpn_v = co_mask(zp_u, cp_m, zn_u, cn_m), co_mask(zp_v0, cp_m, zn_v0, cn_m)
    g4_pp = gate_p[:, None, :, None] * gate_p[None, :, None, :]
    g4_nn = gate_n[:, None, :, None] * gate_n[None, :, None, :]
    g4_pn = gate_p[:, None, :, None] * gate_n[None, :, None, :]

    w_pp = g4_pp * (HBAR_C ** 2) * (0.25 * np.sqrt(mp_u[:, :, None, None] *
                                                   mp_v[None, None, :, :]) -
                                    M_P / m_box) / (2.0 * M_P)
    w_nn = g4_nn * (HBAR_C ** 2) * (0.25 * np.sqrt(mn_u[:, :, None, None] *
                                                   mn_v[None, None, :, :]) -
                                    M_N / m_box) / (2.0 * M_N)
    m_pn = np.sqrt(mpn_u[:, :, None, None] * mpn_v[None, None, :, :])
    w_pn = g4_pn * (HBAR_C ** 2) * ((0.25 * m_pn - M_N / m_box) / (2.0 * M_N) +
                                    (0.25 * m_pn - M_P / m_box) / (2.0 * M_P))

    pip_i = (1.0j / sp_ik[None, :, :, None]) * dz_p
    pin_i = (1.0j / sn_ik[None, :, :, None]) * dz_n
    raw_pp = np.einsum("ia,jb,eabcd,kc,ld->eijkl", cp_u.conj(), cp_u.conj(),
                       det_n[:, None, None, None, None] * c2_p, cp_v, cp_v, optimize=True)
    raw_nn = np.einsum("ia,jb,eabcd,kc,ld->eijkl", cn_u.conj(), cn_u.conj(),
                       det_p[:, None, None, None, None] * c2_n, cn_v, cn_v, optimize=True)
    raw_pn = np.einsum("ia,jb,eabcd,kc,ld->eijkl", cp_u.conj(), cn_u.conj(),
                       c1_p[:, :, None, :, None] * c1_n[:, None, :, None, :], cp_v, cn_v,
                       optimize=True)

    def two_b(pdot_pp, pdot_nn, pdot_pn):
        b_pp = bp_r[:, :, None, :, None] * bp_r[:, None, :, None, :] * w_pp[None]
        b_nn = bn_r[:, :, None, :, None] * bn_r[:, None, :, None, :] * w_nn[None]
        b_pn = bp_r[:, :, None, :, None] * bn_r[:, None, :, None, :] * w_pn[None]
        return (
            np.einsum("eijkl,eijkl->e", raw_pp, pdot_pp * b_pp) +
            np.einsum("eijkl,eijkl->e", raw_nn, pdot_nn * b_nn) +
            np.einsum("eijkl,eijkl->e", raw_pn, pdot_pn * b_pn)
        )

    def comb(mpa, mna, mpb, mnb, sc_v, kpa, kna, t2x):
        kpf = 0.5 * (np.einsum("ab,ebc->eac", mpa, kpa) + np.einsum("eab,bc->eac", kpa, mpb))
        knf = 0.5 * (np.einsum("ab,ebc->eac", mna, kna) + np.einsum("eab,bc->eac", kna, mnb))
        return (det_n * np.einsum("eac,eac->e", c1_p, kpf) +
                det_p * np.einsum("eac,eac->e", c1_n, knf) + sc_v * t2x)

    t2_r = two_b(np.einsum("eikm,ejlm->eijkl", pip_i, pip_i),
                 np.einsum("eikm,ejlm->eijkl", pin_i, pin_i),
                 np.einsum("eikm,ejlm->eijkl", pip_i, pin_i))
    out_r = comb(dr_pu, dr_nu, dr_pv, dr_nv, 0.25 * (sr_pu + sr_nu + sr_pv + sr_nv),
                 kp_r, kn_r, t2_r)
    if not include_tan:
        return out_r

    def tan_proj(zq_u, zq_ve):
        ru = np.real(zq_u) - np.mean(np.real(zq_u[:nc]), axis=0, keepdims=True)
        rv = np.real(zq_ve) - np.mean(np.real(zq_ve[:, :nc, :]), axis=1, keepdims=True)
        nu = np.linalg.norm(ru, axis=-1, keepdims=True)
        nv = np.linalg.norm(rv, axis=-1, keepdims=True)
        uu = np.where(nu > 1e-12, ru / np.maximum(nu, 1e-12), 0.0)
        uv = np.where(nv > 1e-12, rv / np.maximum(nv, 1e-12), 0.0)
        eye3 = np.eye(3)
        pu = np.sum(uu ** 2, -1)[:, None, None] * eye3 - uu[:, :, None] * uu[:, None, :]
        pv = np.sum(uv ** 2, -1)[..., None, None] * eye3 - uv[..., :, None] * uv[..., None, :]
        return 0.5 * (pu[None, :, None, :, :] + pv[:, None, :, :, :])

    pt_p, pt_n = tan_proj(zp_u, zp_v), tan_proj(zn_u, zn_v)
    tr_p, tr_n = np.trace(pt_p, axis1=-2, axis2=-1), np.trace(pt_n, axis1=-2, axis2=-1)
    kp_t = np.einsum("ia,eij,jc->eac", cp_u.conj(),
                     wp1[None] * bp_r * (tr_p / sp_ik[None] -
                                         np.einsum("eijm,eijmn,eijn->eij", dz_p, pt_p, dz_p) /
                                         (sp_ik[None] ** 2)), cp_v)
    kn_t = np.einsum("ia,eij,jc->eac", cn_u.conj(),
                     wn1[None] * bn_r * (tr_n / sn_ik[None] -
                                         np.einsum("eijm,eijmn,eijn->eij", dz_n, pt_n, dz_n) /
                                         (sn_ik[None] ** 2)), cn_v)
    t2_t = two_b(0.5 * (np.einsum("eikm,eikmn,ejln->eijkl", pip_i, pt_p, pip_i) +
                        np.einsum("eikm,ejlmn,ejln->eijkl", pip_i, pt_p, pip_i)),
                 0.5 * (np.einsum("eikm,eikmn,ejln->eijkl", pin_i, pt_n, pin_i) +
                        np.einsum("eikm,ejlmn,ejln->eijkl", pin_i, pt_n, pin_i)),
                 0.5 * (np.einsum("eikm,eikmn,ejln->eijkl", pip_i, pt_p, pin_i) +
                        np.einsum("eikm,ejlmn,ejln->eijkl", pip_i, pt_n, pin_i)))
    return out_r + comb(dt_pu, dt_nu, dt_pv, dt_nv, 0.25 * (st_pu + st_nu + st_pv + st_nv),
                        kp_t, kn_t, t2_t)


def delta_t_gordon_perp(eng, cfg_u, f_u, cfg_v, f_v, al_e, bt_e, gm_e, pr_e,
                        rot_only=False):
    """
    Four-center transverse Gordon restitution (Sec. 12.3, Eq. 74):
    - rot_only=False: returns (Soldner alpha_s - alpha_s^2, Spatial Helmholtz)
    - rot_only=True : returns pure beta != 0 rotational Helmholtz restitution
    """
    zp_u, bp_u, spp_u, zn_u, bn_u, spn_u, cp_u, cn_u, *_ = cfg_u
    zp_v0, bp_v, spp_v0, zn_v0, bn_v, spn_v0, cp_v, cn_v, *_ = cfg_v
    f_bar = 0.25 * float(np.real(
        np.mean(np.diag(f_u[0])) + np.mean(np.diag(f_u[1])) +
        np.mean(np.diag(f_v[0])) + np.mean(np.diag(f_v[1]))
    ))
    sc_soldner = f_bar / (1.0 + 1.0 / np.sqrt(f_bar))

    zp_v, spp_v, zn_v, spn_v = batch_euler_states(
        zp_v0, spp_v0, zn_v0, spn_v0, al_e, bt_e, gm_e, pr_e
    )
    sp_ik = (bp_u ** 2)[:, None] + (bp_v ** 2)[None, :]
    sn_ik = (bn_u ** 2)[:, None] + (bn_v ** 2)[None, :]
    bp_r = np.einsum("is,ejs->eij", spp_u.conj(), spp_v) * (
        ((2.0 * bp_u[:, None] * bp_v[None, :]) / sp_ik) ** 1.5
    )[None] * np.exp(-np.sum((zp_u.conj()[None, :, None, :] - zp_v[:, None, :, :]) ** 2, -1) /
                     (2.0 * sp_ik[None]))
    bn_r = np.einsum("is,ejs->eij", spn_u.conj(), spn_v) * (
        ((2.0 * bn_u[:, None] * bn_v[None, :]) / sn_ik) ** 1.5
    )[None] * np.exp(-np.sum((zn_u.conj()[None, :, None, :] - zn_v[:, None, :, :]) ** 2, -1) /
                     (2.0 * sn_ik[None]))

    det_p, c1_p, c2_p = det_and_minors(np.einsum("ia,eij,jc->eac", cp_u.conj(), bp_r, cp_v))
    det_n, c1_n, c2_n = det_and_minors(np.einsum("ia,eij,jc->eac", cn_u.conj(), bn_r, cn_v))
    r_pp = np.einsum("ia,jb,eabcd,kc,ld->eijkl", cp_u.conj(), cp_u.conj(),
                     det_n[:, None, None, None, None] * c2_p, cp_v, cp_v, optimize=True)
    r_nn = np.einsum("ia,jb,eabcd,kc,ld->eijkl", cn_u.conj(), cn_u.conj(),
                     det_p[:, None, None, None, None] * c2_n, cn_v, cn_v, optimize=True)
    r_pn = np.einsum("ia,jb,eabcd,kc,ld->eijkl", cp_u.conj(), cn_u.conj(),
                     c1_p[:, :, None, :, None] * c1_n[:, None, :, None, :], cp_v, cn_v,
                     optimize=True)

    op_p = np.einsum("is,eks->eik", spp_u.conj(), spp_v)
    op_n = np.einsum("is,eks->eik", spn_u.conj(), spn_v)
    id_pp = op_p[:, :, None, :, None] * op_p[:, None, :, None, :]
    id_nn = op_n[:, :, None, :, None] * op_n[:, None, :, None, :]
    id_pn = op_p[:, :, None, :, None] * op_n[:, None, :, None, :]

    xg, wg = leggauss(6 if rot_only else 10)
    tq, wq = 0.5 * (xg + 1.0), 0.5 * wg
    gams = (eng.al5[:, None] / (tq[None, :] ** 2)).reshape(-1)

    def pair_l2(zau_c, bau, zbu_c, bbu, zc_ve, bcv, zd_ve, bdv, w_s):
        b2_u = 0.5 * ((bau ** 2)[:, None] + (bbu ** 2)[None, :])
        b2_v = 0.5 * ((bcv ** 2)[:, None] + (bdv ** 2)[None, :])
        b4_uv = b2_u[:, :, None, None] * b2_v[None, None, :, :]
        u_ij = (np.real(zau_c) if rot_only else zau_c)[:, None, :] - (
            np.real(zbu_c) if rot_only else zbu_c
        )[None, :, :]
        v_kl = (np.real(zc_ve) if rot_only else zc_ve)[:, :, None, :] - (
            np.real(zd_ve) if rot_only else zd_ve
        )[:, None, :, :]
        wts = (2.0 * (eng.al5 * w_s)[:, None] * wq[None, :] / (tq[None, :] ** 3)).reshape(-1)
        ja, dm_v, _, s12, den, _ = batch_4center_mw(
            zau_c, bau, zbu_c, bbu, zc_ve, bcv, zd_ve, bdv, gams
        )
        m_t = dm_v[..., None, :] / den[..., None]
        mu_cr = np.cross(m_t, u_ij[None, :, :, None, None, None, :])
        mv_cr = np.cross(m_t, v_kl[:, None, None, :, :, None, :])
        rot_k = np.sum(mu_cr * mv_cr, axis=-1)
        if rot_only:
            return (HB2_2M0 / (2.0 * b4_uv[None])) * ((ja * rot_k) @ wts)
        uv_dot = np.einsum("ijc,eklc->eijkl", u_ij, v_kl)
        ang_k = (s12[None, ..., None] / den) * uv_dot[..., None] + rot_k
        return (HB2_2M0 / (2.0 * b4_uv[None])) * ((ja * ang_k) @ wts)

    gt_pp = pair_l2(zp_u.conj(), bp_u, zp_u.conj(), bp_u, zp_v, bp_v, zp_v, bp_v, eng.fits["s_pp"])
    gt_nn = pair_l2(zn_u.conj(), bn_u, zn_u.conj(), bn_u, zn_v, bn_v, zn_v, bn_v, eng.fits["s_nn"])
    gt_pn = pair_l2(zp_u.conj(), bp_u, zn_u.conj(), bn_u, zp_v, bp_v, zn_v, bn_v, eng.fits["s_pn"])
    raw_g = (0.5 * np.einsum("eijkl,eijkl->e", r_pp, id_pp * gt_pp) +
             0.5 * np.einsum("eijkl,eijkl->e", r_nn, id_nn * gt_nn) +
             np.einsum("eijkl,eijkl->e", r_pn, id_pn * gt_pn))
    if rot_only:
        return (1.0 - f_bar) * raw_g
    return sc_soldner * raw_g, f_bar * raw_g


def r2_ilam_cov(eng, cfg_u, cfg_v, al_e, bt_e, gm_e, pr_e, return_rn2=False):
    """Exact CM-subtracted proton radius squared r_p^2 and I_Lambda."""
    zp_u, bp_u, spp_u, zn_u, bn_u, spn_u, cp_u, cn_u, *_ = cfg_u
    zp_v0, bp_v, spp_v0, zn_v0, bn_v, spn_v0, cp_v, cn_v, *_ = cfg_v
    n_p, n_n = len(zp_u), len(zn_u)
    m_tot = n_p * M_P + n_n * M_N
    zp_v, spp_v, zn_v, spn_v = batch_euler_states(
        zp_v0, spp_v0, zn_v0, spn_v0, al_e, bt_e, gm_e, pr_e
    )
    sp_ik = (bp_u ** 2)[:, None] + (bp_v ** 2)[None, :]
    sn_ik = (bn_u ** 2)[:, None] + (bn_v ** 2)[None, :]
    bp_r = np.einsum("is,ejs->eij", spp_u.conj(), spp_v) * (
        ((2.0 * bp_u[:, None] * bp_v[None, :]) / sp_ik) ** 1.5
    )[None] * np.exp(-np.sum((zp_u.conj()[None, :, None, :] - zp_v[:, None, :, :]) ** 2, -1) /
                     (2.0 * sp_ik[None]))
    bn_r = np.einsum("is,ejs->eij", spn_u.conj(), spn_v) * (
        ((2.0 * bn_u[:, None] * bn_v[None, :]) / sn_ik) ** 1.5
    )[None] * np.exp(-np.sum((zn_u.conj()[None, :, None, :] - zn_v[:, None, :, :]) ** 2, -1) /
                     (2.0 * sn_ik[None]))

    det_p, c1_p, c2_p = det_and_minors(np.einsum("ia,eij,jc->eac", cp_u.conj(), bp_r, cp_v))
    det_n, c1_n, c2_n = det_and_minors(np.einsum("ia,eij,jc->eac", cn_u.conj(), bn_r, cn_v))
    raw_pp = np.einsum("ia,jb,eabcd,kc,ld->eijkl", cp_u.conj(), cp_u.conj(),
                       det_n[:, None, None, None, None] * c2_p, cp_v, cp_v, optimize=True)
    raw_nn = np.einsum("ia,jb,eabcd,kc,ld->eijkl", cn_u.conj(), cn_u.conj(),
                       det_p[:, None, None, None, None] * c2_n, cn_v, cn_v, optimize=True)
    raw_pn = np.einsum("ia,jb,eabcd,kc,ld->eijkl", cp_u.conj(), cn_u.conj(),
                       c1_p[:, :, None, :, None] * c1_n[:, None, :, None, :], cp_v, cn_v,
                       optimize=True)

    op_p = np.einsum("is,eks->eik", spp_u.conj(), spp_v)
    op_n = np.einsum("is,eks->eik", spn_u.conj(), spn_v)
    id_pp = op_p[:, :, None, :, None] * op_p[:, None, :, None, :]
    id_nn = op_n[:, :, None, :, None] * op_n[:, None, :, None, :]
    id_pn = op_p[:, :, None, :, None] * op_n[:, None, :, None, :]

    b6_g = np.concatenate([[0.0], eng.al5])
    ja_pp, _, dm2_pp, s12_pp, _, _ = batch_4center_mw(
        zp_u.conj(), bp_u, zp_u.conj(), bp_u, zp_v, bp_v, zp_v, bp_v, b6_g
    )
    ja_nn, _, dm2_nn, s12_nn, _, _ = batch_4center_mw(
        zn_u.conj(), bn_u, zn_u.conj(), bn_u, zn_v, bn_v, zn_v, bn_v, b6_g
    )
    ja_pn, _, dm2_pn, s12_pn, _, _ = batch_4center_mw(
        zp_u.conj(), bp_u, zn_u.conj(), bn_u, zp_v, bp_v, zn_v, bn_v, b6_g
    )

    sr2_pp = 0.5 * np.einsum("eijkl,eijkl->e", raw_pp,
                             id_pp * (dm2_pp + 1.5 * s12_pp[None]) * ja_pp[..., 0])
    sr2_nn = 0.5 * np.einsum("eijkl,eijkl->e", raw_nn,
                             id_nn * (dm2_nn + 1.5 * s12_nn[None]) * ja_nn[..., 0])
    sr2_pn = np.einsum("eijkl,eijkl->e", raw_pn,
                       id_pn * (dm2_pn + 1.5 * s12_pn[None]) * ja_pn[..., 0])
    cm_sub = ((M_P ** 2) * sr2_pp + (M_N ** 2) * sr2_nn + M_P * M_N * sr2_pn) / (m_tot ** 2)
    rp2 = (2.0 * M_P * sr2_pp + M_N * sr2_pn) / (n_p * m_tot) - cm_sub
    il_pp = 0.5 * np.einsum("eijkl,eijkl->e", raw_pp, id_pp * (ja_pp[..., 1:6] @ eng.fits["l_pp"]))
    il_nn = 0.5 * np.einsum("eijkl,eijkl->e", raw_nn, id_nn * (ja_nn[..., 1:6] @ eng.fits["l_nn"]))
    il_pn = np.einsum("eijkl,eijkl->e", raw_pn, id_pn * (ja_pn[..., 1:6] @ eng.fits["l_pn"]))
    if not return_rn2:
        return rp2, il_pp + il_nn + il_pn
    rn2 = (2.0 * M_N * sr2_nn + M_P * sr2_pn) / (n_n * m_tot) - cm_sub
    return rp2, rn2, il_pp + il_nn + il_pn

def run_full_k_cov(eng, ie, raw_cfgs, j_par_specs, sig_a0, nc_box, include_tan=False,
                   use_ie4=False, need_c3=True, n_az=6, n_b_half=4):
    """Single-pass U(N_q)-covariant Full-(2J+1) Wigner K-mixing GCM builder."""
    cfgs = [eng.prep_config(*c) for c in raw_cfgs]
    fms = [orb_f_mats(eng, c) for c in cfgs]
    nc = len(cfgs)
    bq, wq = clustered_beta_grid(n_b_half)
    alg = np.linspace(0.0, 2.0 * np.pi, n_az, endpoint=False)
    nrm = float(n_az * n_az)
    aa, ba, ga, pa_l, ia = [], [], [], [], []
    for al in alg:
        for gm in alg:
            for ib, bt in enumerate(bq):
                for pr in (1.0, -1.0):
                    aa.append(al)
                    ba.append(bt)
                    ga.append(gm)
                    pa_l.append(pr)
                    ia.append(ib)
    av, bv, gv, pv, iv = map(np.array, (aa, ba, ga, pa_l, ia))

    w_sp = []
    for jv, par in j_par_specs:
        kv, dall = wigner_d_full(jv, bq)
        wb = (0.5 * wq[iv] / nrm) * np.where(pv > 0, 0.5, 0.5 * par)
        wkk = (wb[None, None, :] * np.exp(1.0j * kv[:, None] * av[None, :])[:, None, :] *
               np.exp(1.0j * kv[:, None] * gv[None, :])[None, :, :] *
               np.moveaxis(dall[iv], 0, -1))
        w_sp.append((wkk, len(kv)))

    out = [[np.zeros((nc * nk, nc * nk), complex) for _ in range(5)] for _, nk in w_sp]
    step = 98 if n_az == 7 else 72
    for u in range(nc):
        for v in range(u, nc):
            ns, hm, vl, rp2, ilm = [np.zeros(len(av), complex) for _ in range(5)]
            for s0 in range(0, len(av), step):
                sl = slice(s0, s0 + step)
                n_s, hc3, hie4, v_l = slater_ie_covariant(
                    eng, ie, cfgs[u], fms[u], cfgs[v], fms[v],
                    av[sl], bv[sl], gv[sl], pv[sl], need_c3
                )
                dtb = delta_t_box_unified(
                    eng, cfgs[u], fms[u], cfgs[v], fms[v],
                    av[sl], bv[sl], gv[sl], pv[sl], sig_a0, nc_box, include_tan
                )
                r_p, i_l = r2_ilam_cov(
                    eng, cfgs[u], cfgs[v], av[sl], bv[sl], gv[sl], pv[sl]
                )
                ns[sl] = n_s
                hm[sl] = (hie4 if use_ie4 else hc3) + dtb
                vl[sl], rp2[sl], ilm[sl] = v_l, r_p, i_l
            for si, (wkk, nk) in enumerate(w_sp):
                r0, c0 = u * nk, v * nk
                for mi, arr in enumerate((ns, hm, vl, rp2, ilm)):
                    blk = np.einsum("kle,e->kl", wkk, arr, optimize=True)
                    out[si][mi][r0:r0 + nk, c0:c0 + nk] = blk
                    if u != v:
                        out[si][mi][c0:c0 + nk, r0:r0 + nk] = blk.conj().T
    return out


def run_6he_aqcm_halo(eng, ie, e_4he):
    """8-stage 6He(0+_gs) GCM: exact zero-1s (0p_3/2)^2 (|cis> - |trans>) + dineutron + cigar."""
    bc = eng.b_core
    up, dn = np.array([1.0, 0.0], complex), np.array([0.0, 1.0], complex)
    b2, sp2, sp4 = np.full(2, bc), np.array([up, dn]), np.array([up, dn, up, dn])
    z2_0 = np.zeros((2, 3), complex)
    eps = 0.30
    entries = []
    for bn_v in (1.65, 2.15, 2.80):
        b4_n = np.array([bc, bc, bn_v, bn_v], float)
        z3, z4 = [eps, +1.0j * eps, 0.0], [eps, -1.0j * eps, 0.0]
        zn_cis = np.array([[0.0, 0.0, 0.0], [0.0, 0.0, 0.0], z3, z4], complex)
        zn_trn = np.array([[0.0, 0.0, 0.0], [0.0, 0.0, 0.0], z3, [-x for x in z4]], complex)
        c_cis = eng.prep_config(z2_0, b2, sp2, zn_cis, b4_n, sp4, cm_shift=False)
        c_trn = eng.prep_config(z2_0, b2, sp2, zn_trn, b4_n, sp4, cm_shift=False)
        entries.append([(c_cis, orb_f_mats(eng, c_cis), +1.0),
                        (c_trn, orb_f_mats(eng, c_trn), -1.0)])
    for rh, bn_v in [(1.80, 1.55), (2.50, 1.75), (3.40, 2.05), (4.50, 2.45)]:
        b4_n = np.array([bc, bc, bn_v, bn_v], float)
        zn_dn = np.array([[0.0, 0.0, 0.0], [0.0, 0.0, 0.0],
                          [0.0, 0.0, rh], [0.0, 0.0, rh]], complex)
        c_dn = eng.prep_config(z2_0, b2, sp2, zn_dn, b4_n, sp4, cm_shift=True)
        entries.append([(c_dn, orb_f_mats(eng, c_dn), +1.0)])
    zn_cg = np.array([[0.0, 0.0, 0.0], [0.0, 0.0, 0.0],
                      [0.0, 0.0, +2.20], [0.0, 0.0, -2.20]], complex)
    c_cg = eng.prep_config(z2_0, b2, sp2, zn_cg, np.array([bc, bc, 1.85, 1.85], float), sp4, True)
    entries.append([(c_cg, orb_f_mats(eng, c_cg), +1.0)])

    bq, wq = clustered_beta_grid(6)
    aa, ba, pa_l, wa = [], [], [], []
    for ib, bt in enumerate(bq):
        for pr in (1.0, -1.0):
            aa.append(0.0)
            ba.append(bt)
            pa_l.append(pr)
            wa.append(0.25 * wq[ib])
    av, bv, pv, wv = map(np.array, (aa, ba, pa_l, wa))

    nc = len(entries)
    mats = [np.zeros((nc, nc), complex) for _ in range(6)]
    for u in range(nc):
        for v in range(u, nc):
            acc = np.zeros(6, complex)
            for cu, fu, wu in entries[u]:
                for cv, fv, wv_c in entries[v]:
                    wt_c = wu * wv_c
                    ns, _, hie4, vl = slater_ie_covariant(
                        eng, ie, cu, fu, cv, fv, av, bv, av, pv, True
                    )
                    rp2, rn2, ilm = r2_ilam_cov(eng, cu, cv, av, bv, av, pv, return_rn2=True)
                    for ki, arr in enumerate((ns, hie4, vl, rp2, rn2, ilm)):
                        acc[ki] += wt_c * np.sum(wv * arr)
            for ki in range(6):
                mats[ki][u, v] = acc[ki]
                if u != v:
                    mats[ki][v, u] = np.conj(acc[ki])

    n_h = 0.5 * (mats[0] + mats[0].conj().T)
    h_tot = 0.5 * (mats[1] + mats[1].conj().T + mats[2] + mats[2].conj().T)
    diag_n = np.real(np.diag(n_h))
    act = np.where(diag_n > 5e-3 * max(float(np.max(diag_n)), 1e-12))[0]
    n_sub, h_sub = n_h[np.ix_(act, act)], h_tot[np.ix_(act, act)]
    di = 1.0 / np.sqrt(np.real(np.diag(n_sub)))
    ev, vc = eigh(n_sub * np.outer(di, di))
    kp = ev > 2e-3
    u_sub = (vc[:, kp] / np.sqrt(ev[kp])[None, :]) * di[:, None]
    evals, evecs = eigh(u_sub.conj().T @ h_sub @ u_sub)
    c_st = np.zeros(nc, complex)
    c_st[act] = u_sub @ evecs[:, 0]
    il_v = float(np.real(c_st.conj() @ (0.5 * (mats[5] + mats[5].conj().T)) @ c_st))
    sig_bar = max(0.0, 2.0 * il_v / 6.0)
    lam_sq = (1.0 - ETA_CAV_PKT * (sig_bar / (1.0 + sig_bar))) ** (-0.5)
    rp2_v = float(np.real(c_st.conj() @ (0.5 * (mats[3] + mats[3].conj().T)) @ c_st))
    rn2_v = float(np.real(c_st.conj() @ (0.5 * (mats[4] + mats[4].conj().T)) @ c_st))
    re6 = float(np.sqrt(max(0.1, rp2_v + lam_sq * (R2_EP + 2.0 * RE2_N))))
    rm6 = float(np.sqrt(max(0.1, (2.0 * rp2_v + 4.0 * rn2_v) / 6.0)))
    dr_np = float(np.sqrt(max(0.0, rn2_v)) - np.sqrt(max(0.0, rp2_v)))
    vls6 = float(np.real(c_st.conj() @ (0.5 * (mats[2] + mats[2].conj().T)) @ c_st))
    return float(evals[0]), e_4he - float(evals[0]), re6, rm6, dr_np, vls6


def main():
    """Runs the unified V3.4 Monograph Parts III--IV covariant verification suite."""
    t0 = time.time()
    eng = MultiWidthGCMEngine(b_core=1.43)
    ie = build_ie_coeffs(eng)
    bc = eng.b_core
    up, dn = np.array([1.0, 0.0], complex), np.array([0.0, 1.0], complex)
    ux = (up + dn) / np.sqrt(2.0)
    uy = (up + 1.0j * dn) / np.sqrt(2.0)
    sp1, sp2 = np.array([up]), np.array([up, dn])
    sp3, sp4 = np.array([up, dn, up]), np.array([up, dn, up, dn])
    sp3_x = np.array([up, dn, ux])
    sp5z, sp5x = np.array([up, dn, up, dn, up]), np.array([up, dn, up, dn, ux])
    sp5y = np.array([up, dn, up, dn, uy])
    sp6 = np.array([up, dn, up, dn, up, dn])
    b2, b4, b6 = np.full(2, bc), np.full(4, bc), np.full(6, bc)
    za, pa = np.array([0.0]), np.array([1.0])

    def lkev(de, zf, nf, ef):
        return 1e3 * (de - (de ** 2) / (2.0 * (zf * M_P + nf * M_N + ef)))

    def se_de_str(ekev):
        return "  < 2 m_e c^2" if ekev <= 1022.0 else f"{ekev - 511.0:5.0f} / {ekev - 1022.0:5.0f}"

    # --- Stage 0: Cofactor, U(N_q), Hermiticity, Q2 CM-Shift, & 35 fm ZPE Checks ---
    rng = np.random.default_rng(42)
    minor_err = 0.0
    for nq_t in (3, 5, 6, 8):
        bm_t = rng.normal(size=(nq_t, nq_t)) + 1.0j * rng.normal(size=(nq_t, nq_t))
        dt_t, c1_t, c2_t = det_and_minors(bm_t)
        bi_t = np.linalg.inv(bm_t)
        c2_ref = dt_t * (bi_t.T[:, None, :, None] * bi_t.T[None, :, None, :])
        c2_ref = c2_ref - np.swapaxes(c2_ref, 2, 3)
        minor_err = max(minor_err, float(np.max(np.abs(c1_t - dt_t * bi_t.T))),
                        float(np.max(np.abs(c2_t - c2_ref))))

    bm4 = rng.normal(size=(1, 4, 4)) + 1.0j * rng.normal(size=(1, 4, 4))
    c3_s = c3_full_svd(bm4)[0]
    g0, dt0 = np.linalg.inv(bm4[0]).T, np.linalg.det(bm4[0])
    c3_err = max(
        float(abs(c3_s[i, j, m, k, l_i, n] -
                  dt0 * np.linalg.det(g0[np.ix_([i, j, m], [k, l_i, n])])))
        for i in range(2) for j in range(i + 1, 3) for m in range(j + 1, 4)
        for k in range(4) for l_i in range(4) for n in range(4)
    )

    zqu, squ = make_magic_aqcm_3alpha(1.35, 0.16)
    zqv, sqv = make_magic_aqcm_3alpha(0.95, 0.22)
    cu = eng.prep_config(zqu, b6, squ, zqu.copy(), b6, squ.copy())
    cv = eng.prep_config(zqv, np.full(6, 1.37), sqv, zqv.copy(), np.full(6, 1.37), sqv.copy())
    qu, _ = np.linalg.qr(rng.normal(size=(6, 6)) + 1.0j * rng.normal(size=(6, 6)))
    c_rot = (*cu[:6], cu[6] @ qu, cu[7] @ qu, *cu[8:13],
             qu.conj().T @ cu[13] @ qu, qu.conj().T @ cu[14] @ qu)
    fu, fv, fr = orb_f_mats(eng, cu), orb_f_mats(eng, cv), orb_f_mats(eng, c_rot)

    c4 = eng.prep_config(np.zeros((2, 3)), b2, sp2, np.zeros((2, 3)), b2, sp2)
    f4 = orb_f_mats(eng, c4)
    sig_a0 = float(np.real(np.linalg.inv(f4[0])[0, 0] - 1.0))

    al_t, bt_t, gm_t = np.array([0.3]), np.array([0.8]), np.array([1.1])
    nf, hf, _, vlf = slater_ie_covariant(eng, ie, cu, fu, cv, fv, al_t, bt_t, gm_t, pa)
    dtf = delta_t_box_unified(eng, cu, fu, cv, fv, al_t, bt_t, gm_t, pa, sig_a0, 6, True)
    dgf, _ = delta_t_gordon_perp(eng, cu, fu, cv, fv, al_t, bt_t, gm_t, pa)

    nr, hr, _, vlr = slater_ie_covariant(eng, ie, c_rot, fr, cv, fv, al_t, bt_t, gm_t, pa)
    dtr = delta_t_box_unified(eng, c_rot, fr, cv, fv, al_t, bt_t, gm_t, pa, sig_a0, 6, True)
    dgr, _ = delta_t_gordon_perp(eng, c_rot, fr, cv, fv, al_t, bt_t, gm_t, pa)

    _, hb, _, vlb = slater_ie_covariant(eng, ie, cv, fv, cu, fu, -gm_t, -bt_t, -al_t, pa)
    dtb_r = delta_t_box_unified(eng, cv, fv, cu, fu, -gm_t, -bt_t, -al_t, pa, sig_a0, 6, True)
    dgb, _ = delta_t_gordon_perp(eng, cv, fv, cu, fu, -gm_t, -bt_t, -al_t, pa)

    tot_f = hf[0] + vlf[0] + dtf[0] + dgf[0]
    tot_r = hr[0] + vlr[0] + dtr[0] + dgr[0]
    tot_b = hb[0] + vlb[0] + dtb_r[0] + dgb[0]
    u_err = float(abs(tot_r / nr[0] - tot_f / nf[0]))
    h_err = float(abs(tot_f - np.conj(tot_b)))

    q_ref = np.array([x[0] for x in q2_slater_batch(cu, cv, za, za, za, pa, [0])[0]])
    q_rot = np.array([x[0] for x in q2_slater_batch(c_rot, cv, za, za, za, pa, [0])[0]])
    n_q0 = slater_ie_covariant(eng, ie, cu, fu, cv, fv, za, za, za, pa, False)[0][0]
    n_qr = slater_ie_covariant(eng, ie, c_rot, fr, cv, fv, za, za, za, pa, False)[0][0]
    cu_sh = (cu[0] + [1.7, -0.9, 2.3], *cu[1:3], cu[3] + [1.7, -0.9, 2.3], *cu[4:])
    cv_sh = (cv[0] + [1.7, -0.9, 2.3], *cv[1:3], cv[3] + [1.7, -0.9, 2.3], *cv[4:])
    q_sh = np.array([x[0] for x in q2_slater_batch(cu_sh, cv_sh, za, za, za, pa, [0])[0]])
    cm_q2_err = max(float(np.max(np.abs(q_sh - q_ref))),
                    float(np.max(np.abs(q_rot / n_qr - q_ref / n_q0))))

    n4, h4, _, vl4 = slater_ie_covariant(eng, ie, c4, f4, c4, f4, za, za, za, pa)
    rp4, il4 = r2_ilam_cov(eng, c4, c4, za, za, za, pa)
    e_4he, re_4he, _, il_4he = solve_hw_spectrum(
        np.array([[n4[0]]]), np.array([[h4[0]]]), np.array([[vl4[0]]]),
        np.array([[rp4[0]]]), np.array([[il4[0]]]), 2, 2
    )

    c3_35 = eng.prep_config(make_3alpha_ring(35.0), b6, sp6, make_3alpha_ring(35.0), b6, sp6)
    f3_35 = orb_f_mats(eng, c3_35)
    n35, _, h35_ie4, vl35 = slater_ie_covariant(
        eng, ie, c3_35, f3_35, c3_35, f3_35, za, za, za, pa
    )
    zpe_35 = float(np.real((h35_ie4[0] + vl35[0]) / n35[0])) - 3.0 * e_4he

 # --- Stage 1/4: Pure-Helmholtz 8Be Resonance, WKB Width, & Coupled-K Jacobi Hoyle ---
    r8 = tuple(1.50 + 0.90 * k for k in range(13))
    cfgs8 = [eng.prep_config(make_2alpha_dumbbell(r), b4, sp4, make_2alpha_dumbbell(r), b4, sp4)
             for r in r8]
    fm8 = [orb_f_mats(eng, c) for c in cfgs8]
    bq8, wq8 = clustered_beta_grid(16)
    av8, pv8 = np.zeros_like(bq8), np.ones_like(bq8)
    w8_0 = 0.5 * wq8
    w8_2 = 0.5 * wq8 * np.array([wigner_d2_00(b) for b in bq8])
    nc8 = len(cfgs8)
    m8 = [[[np.zeros((nc8, nc8), complex) for _ in range(5)] for _ in range(2)] for _ in range(2)]
    for u in range(nc8):
        for v in range(u, nc8):
            nuv, hc3, _, vluv = slater_ie_covariant(
                eng, ie, cfgs8[u], fm8[u], cfgs8[v], fm8[v], av8, bq8, av8, pv8
            )
            dt_b = delta_t_box_unified(
                eng, cfgs8[u], fm8[u], cfgs8[v], fm8[v], av8, bq8, av8, pv8, sig_a0, 4, False
            )
            _, dg_h = delta_t_gordon_perp(
                eng, cfgs8[u], fm8[u], cfgs8[v], fm8[v], av8, bq8, av8, pv8, False
            )
            rp_8, il_8 = r2_ilam_cov(eng, cfgs8[u], cfgs8[v], av8, bq8, av8, pv8)
            for mi, hm in enumerate((hc3 + dt_b, hc3 + dt_b + dg_h)):
                for ji, wt in enumerate((w8_0, w8_2)):
                    for ki, arr in enumerate((nuv, hm, vluv, rp_8, il_8)):
                        val = complex(np.sum(wt * arr))
                        m8[mi][ji][ki][u, v] = val
                        if u != v:
                            m8[mi][ji][ki][v, u] = np.conj(val)

    e8_box = solve_hw_spectrum(*m8[0][0], 4, 4)[0]
    e8_helm, re8_helm, _, _ = solve_hw_spectrum(*m8[1][0], 4, 4)
    e8_helm_r = solve_hw_spectrum(*[x[:6, :6] for x in m8[1][0]], 4, 4)[0]
    e8_2_helm = solve_hw_spectrum(*[x[:5, :5] for x in m8[1][1]], 4, 4)[0]

    e2_4 = 4.0 * ALPHA * HBAR_C
    e_diag8 = np.real(np.diag(m8[1][0][1] + m8[1][0][2]) / np.diag(m8[1][0][0])) - 2.0 * e_4he
    v_bo8 = e_diag8 - (e_diag8[-1] - e2_4 / r8[-1])
    q_8be = 0.09184
    r_out_8be = e2_4 / q_8be
    mu_8be = 0.5 * (2.0 * M_P + 2.0 * M_N + e_4he)
    rg_w = np.linspace(1.5, r_out_8be + 1.0, 20000)
    dr_w = rg_w[1] - rg_w[0]
    vg_w = np.where(rg_w <= r8[-1], np.interp(rg_w, r8, v_bo8), e2_4 / rg_w)
    mb_w = (rg_w > 5.0) & (vg_w > q_8be)
    mp_w = (rg_w > 2.0) & (rg_w < 7.0) & (vg_w < q_8be)
    s2_wkb = float(np.sum(2.0 * np.sqrt(2.0 * mu_8be * (vg_w[mb_w] - q_8be)) / HBAR_C) * dr_w)
    t_in_w = float(np.sum(1.0 / np.sqrt(2.0 * (q_8be - vg_w[mp_w]) / mu_8be)) * dr_w)
    gam_8be_ev = 1e6 * (HBAR_C / (2.0 * t_in_w)) * np.exp(-s2_wkb)

    r8_h = tuple(1.50 + 0.78 * k for k in range(15))
    cfgs8_h = [eng.prep_config(make_2alpha_dumbbell(r), b4, sp4, make_2alpha_dumbbell(r), b4, sp4)
               for r in r8_h]
    fm8_h = [orb_f_mats(eng, c) for c in cfgs8_h]
    v2a = np.zeros(len(r8_h))
    for u in range(len(r8_h)):
        ns, _, hie4, vl = slater_ie_covariant(
            eng, ie, cfgs8_h[u], fm8_h[u], cfgs8_h[u], fm8_h[u], av8, bq8, av8, pv8
        )
        dtb = delta_t_box_unified(
            eng, cfgs8_h[u], fm8_h[u], cfgs8_h[u], fm8_h[u], av8, bq8, av8, pv8, sig_a0, 4, False
        )
        _, dgh = delta_t_gordon_perp(
            eng, cfgs8_h[u], fm8_h[u], cfgs8_h[u], fm8_h[u], av8, bq8, av8, pv8, False
        )
        v2a[u] = float(np.real(np.sum(w8_0 * (hie4 + dtb + dgh + vl)) /
                               np.sum(w8_0 * ns))) - 2.0 * e_4he
    v2a -= (v2a[-1] - e2_4 / r8_h[-1])

    xg_h, wg_h = leggauss(40)
    th_h, dth_w = 0.25 * np.pi * (xg_h + 1.0), 0.25 * np.pi * wg_h
    k_modes = (0, 4, 6)
    phi_k = np.array([
        np.sin(2.0 * (km // 2 + 1) * th_h) /
        np.sqrt(float(np.sum(dth_w * (np.sin(2.0 * (km // 2 + 1) * th_h) ** 2))))
        for km in k_modes
    ])
    cas_k = np.array([(km + 1.5) * (km + 2.5) for km in k_modes])
    n_rho, drho = 180, 20.0 / 180.0
    rho_g = (np.arange(n_rho) + 0.5) * drho
    r_pair = np.sqrt(2.0) * rho_g[:, None] * np.sin(th_h)[None, :]
    v_pair_g = 3.0 * np.where(
        r_pair <= r8_h[-1], np.interp(r_pair, r8_h, v2a, left=v2a[0]),
        e2_4 / np.maximum(r_pair, 1e-3),
    )
    v_kk = np.einsum("ai,ri,bi,i->rab", phi_k, v_pair_g, phi_k, dth_w)
    hb2_2ma = (HBAR_C ** 2) / (2.0 * (2.0 * M_P + 2.0 * M_N + e_4he))
    nk_h = len(k_modes)
    h_hyp = np.zeros((n_rho * nk_h, n_rho * nk_h))
    for ir in range(n_rho):
        b0 = ir * nk_h
        h_hyp[b0:b0 + nk_h, b0:b0 + nk_h] = (
            v_kk[ir] + np.diag(hb2_2ma * (2.0 / (drho ** 2) + cas_k / (rho_g[ir] ** 2)))
        )
        if ir + 1 < n_rho:
            b1 = (ir + 1) * nk_h
            off = -hb2_2ma / (drho ** 2) * np.eye(nk_h)
            h_hyp[b0:b0 + nk_h, b1:b1 + nk_h] = off
            h_hyp[b1:b1 + nk_h, b0:b0 + nk_h] = off
    e_hoyle_3a = 3.0 * e_4he + float(eigh(h_hyp)[0][0])
    print(f"[Stage 1/4 | +{time.time() - t0:5.1f}s] Checks, 8Be WKB, & Hoyle Jacobi done...",
          flush=True)
    # --- Stage 2/4: Z = 1..3 Thresholds, T-Bridge 6Li + B(E2), & A = 7 + Mirror B(M1) ---
    bq5, wq5 = clustered_beta_grid(5)
    aa, ba, pa_l, wa = [], [], [], []
    for ib, bt in enumerate(bq5):
        for pr in (1.0, -1.0):
            aa.append(0.0)
            ba.append(bt)
            pa_l.append(pr)
            wa.append(0.25 * wq5[ib])
    av_ax, bv_ax, pv_ax, wv_ax = map(np.array, (aa, ba, pa_l, wa))

    def run_ax_z3(raw_list, j_specs):
        cfgs = [eng.prep_config(*c) for c in raw_list]
        fms = [orb_f_mats(eng, c) for c in cfgs]
        nc = len(cfgs)
        wts = [wv_ax * np.array([float(df(b)) for b in bv_ax]) *
               (1.0 if pm == 0 else np.where(pv_ax > 0, 1.0, float(pm)))
               for _, df, pm in j_specs]
        mats = [[np.zeros((nc, nc), complex) for _ in range(5)] for _ in j_specs]
        for u in range(nc):
            for v in range(u, nc):
                ns, hc3, _, vl = slater_ie_covariant(
                    eng, ie, cfgs[u], fms[u], cfgs[v], fms[v],
                    av_ax, bv_ax, av_ax, pv_ax, True
                )
                dtb = delta_t_box_unified(
                    eng, cfgs[u], fms[u], cfgs[v], fms[v],
                    av_ax, bv_ax, av_ax, pv_ax, sig_a0, 2, False
                )
                dgh = delta_t_gordon_perp(
                    eng, cfgs[u], fms[u], cfgs[v], fms[v], av_ax, bv_ax, av_ax, pv_ax, True
                )
                rp2, ilm = r2_ilam_cov(eng, cfgs[u], cfgs[v], av_ax, bv_ax, av_ax, pv_ax)
                hb = hc3 + dtb + dgh
                for ji, wt in enumerate(wts):
                    for ki, arr in enumerate((ns, hb, vl, rp2, ilm)):
                        val = complex(np.sum(wt * arr))
                        mats[ji][ki][u, v] = val
                        if u != v:
                            mats[ji][ki][v, u] = np.conj(val)
        return mats

    cfgs_d = [(np.array([[0.0, 0.0, -dz]]), np.array([bd]), sp1,
               np.array([[0.0, 0.0, +dz]]), np.array([bd]), sp1)
              for bd in (bc, 2.05, 2.85) for dz in (0.35, 0.95, 1.65)]
    e_2h = solve_hw_spectrum(*run_ax_z3(cfgs_d, [(1.0, wigner_d1_11, +1)])[0], 1, 1)[0]

    modes_3n = [(bc, bc, 0.0), (1.72, 1.72, 0.0), (1.52, 1.58, 0.52)]
    cfgs_3h = [(np.zeros((1, 3)), np.array([bo]), sp1,
                np.array([[0.0, 0.0, -dz], [0.0, 0.0, +dz]]), np.array([be, be]), sp2)
               for bo, be, dz in modes_3n]
    cfgs_3he = [(np.array([[0.0, 0.0, -dz], [0.0, 0.0, +dz]]), np.array([be, be]), sp2,
                 np.zeros((1, 3)), np.array([bo]), sp1)
                for bo, be, dz in modes_3n]
    e_3h = solve_hw_spectrum(*run_ax_z3(cfgs_3h, [(0.5, wigner_d12_12, +1)])[0], 1, 2)[0]
    e_3he = solve_hw_spectrum(*run_ax_z3(cfgs_3he, [(0.5, wigner_d12_12, +1)])[0], 2, 1)[0]

    cfgs_7li, cfgs_7be = [], []
    for r_at in (1.60, 2.25, 3.00, 3.90, 5.05, 6.50):
        za_7 = np.array([[0.0, 0.0, -3.0 * r_at / 7.0], [0.0, 0.0, -3.0 * r_at / 7.0]])
        zc_7 = 4.0 * r_at / 7.0
        for bo, be, dz in modes_3n:
            b_3, b_4 = np.array([bc, bc, bo]), np.array([bc, bc, be, be])
            zt1 = np.array([[0.0, 0.0, zc_7]])
            zt2 = np.array([[0.0, 0.0, zc_7 - dz], [0.0, 0.0, zc_7 + dz]])
            cfgs_7li.append((np.vstack([za_7, zt1]), b_3, sp3, np.vstack([za_7, zt2]), b_4, sp4))
            cfgs_7be.append((np.vstack([za_7, zt2]), b_4, sp4, np.vstack([za_7, zt1]), b_3, sp3))

    m7l_3, m7lx_3 = run_ax_z3(cfgs_7li, [(0.5, wigner_d32_12, -1), (0.5, wigner_d12_12, -1)])
    m7b_3, m7bx_3 = run_ax_z3(cfgs_7be, [(0.5, wigner_d32_12, -1), (0.5, wigner_d12_12, -1)])
    e7li, re7li, _, _ = solve_hw_spectrum(*m7l_3, 3, 4)
    e7li_x = solve_hw_spectrum(*m7lx_3, 3, 4)[0]
    e7be, re7be, _, _ = solve_hw_spectrum(*m7b_3, 4, 3)
    e7be_x = solve_hw_spectrum(*m7bx_3, 4, 3)[0]

    gl_li, gl_be = 3.0 / 7.0, 4.0 / 7.0
    dmu_iv = MU_P_MOD - MU_P_EMP
    mu_7li_emp, mu_7be_emp = MU_P_EMP + gl_li, MU_N_EMP + gl_be
    bm1_7li = ((2.0 * (MU_P_EMP + dmu_iv) - gl_li) ** 2) / (2.0 * np.pi)
    bm1_7be = ((2.0 * (MU_N_EMP - dmu_iv) - gl_be) ** 2) / (2.0 * np.pi)
    tau_7li_fs = 1e15 * (HBAR_MEV_S / (
        (4.0 * np.pi * ALPHA / 9.0) * ((0.47761 ** 3) / (M_P ** 2)) * bm1_7li
    ))

    cfgs_6_int, cfgs_6_ext = [], []
    for r_ad in (1.75, 2.45, 3.35, 4.45):
        za_6 = np.array([[0.0, 0.0, -r_ad / 3.0], [0.0, 0.0, -r_ad / 3.0]])
        zd_6 = 2.0 * r_ad / 3.0
        for bd, dd in [(bc, 0.45), (2.05, 1.00)]:
            b3_h = np.array([bc, bc, bd])
            cfgs_6_int.append((np.vstack([za_6, [[+dd, 0.0, zd_6]]]), b3_h, sp3_x,
                               np.vstack([za_6, [[-dd, 0.0, zd_6]]]), b3_h, sp3_x))
            cfgs_6_int.append((np.vstack([za_6, [[0.0, 0.0, zd_6 + dd]]]), b3_h, sp3,
                               np.vstack([za_6, [[0.0, 0.0, zd_6 - dd]]]), b3_h, sp3))
    n6_i = len(cfgs_6_int)
    for r_ad in (5.80, 7.60):
        za_6 = np.array([[0.0, 0.0, -r_ad / 3.0], [0.0, 0.0, -r_ad / 3.0]])
        zd_6 = 2.0 * r_ad / 3.0
        for bd, dd in [(2.05, 0.95), (2.85, 1.45)]:
            b3_h = np.array([bc, bc, bd])
            cfgs_6_ext.append((np.vstack([za_6, [[+dd, 0.0, zd_6]]]), b3_h, sp3_x,
                               np.vstack([za_6, [[-dd, 0.0, zd_6]]]), b3_h, sp3_x))
    raw_6 = cfgs_6_int + cfgs_6_ext
    cfgs6 = [eng.prep_config(*c) for c in raw_6]
    fms6 = [orb_f_mats(eng, c) for c in cfgs6]
    nc6 = len(cfgs6)

    bq4, wq4 = clustered_beta_grid(4)
    alg6 = np.linspace(0.0, 2.0 * np.pi, 6, endpoint=False)
    aa, ba, ga, pa_l, ia = [], [], [], [], []
    for al in alg6:
        for gm in alg6:
            for ib, bt in enumerate(bq4):
                for pr in (1.0, -1.0):
                    aa.append(al)
                    ba.append(bt)
                    ga.append(gm)
                    pa_l.append(pr)
                    ia.append(ib)
    av6, bv6, gv6, pv6, iv6 = map(np.array, (aa, ba, ga, pa_l, ia))
    w_sp6 = []
    for jv, par in [(1.0, +1), (3.0, +1)]:
        kv, dall = wigner_d_full(jv, bq4)
        wb = (0.5 * wq4[iv6] / 36.0) * np.where(pv6 > 0, 0.5, 0.5 * par)
        wkk = (wb[None, None, :] * np.exp(1.0j * kv[:, None] * av6[None, :])[:, None, :] *
               np.exp(1.0j * kv[:, None] * gv6[None, :])[None, :, :] *
               np.moveaxis(dall[iv6], 0, -1))
        w_sp6.append((wkk, len(kv)))

    o6_gs = [[np.zeros((nc6 * nk, nc6 * nk), complex) for _ in range(5)] for _, nk in w_sp6]
    o6_hl = [[np.zeros((nc6 * nk, nc6 * nk), complex) for _ in range(5)] for _, nk in w_sp6]
    for u in range(nc6):
        for v in range(u, nc6):
            ns, h_gs, h_hl, vl, rp2, ilm = [np.zeros(len(av6), complex) for _ in range(6)]
            for s0 in range(0, len(av6), 72):
                sl = slice(s0, s0 + 72)
                n_s, hc3, _, v_l = slater_ie_covariant(
                    eng, ie, cfgs6[u], fms6[u], cfgs6[v], fms6[v],
                    av6[sl], bv6[sl], gv6[sl], pv6[sl], True
                )
                dtb = delta_t_box_unified(
                    eng, cfgs6[u], fms6[u], cfgs6[v], fms6[v],
                    av6[sl], bv6[sl], gv6[sl], pv6[sl], sig_a0, 2, False
                )
                dgr = delta_t_gordon_perp(
                    eng, cfgs6[u], fms6[u], cfgs6[v], fms6[v],
                    av6[sl], bv6[sl], gv6[sl], pv6[sl], True
                )
                _, dgh = delta_t_gordon_perp(
                    eng, cfgs6[u], fms6[u], cfgs6[v], fms6[v],
                    av6[sl], bv6[sl], gv6[sl], pv6[sl], False
                )
                r_p, i_l = r2_ilam_cov(
                    eng, cfgs6[u], cfgs6[v], av6[sl], bv6[sl], gv6[sl], pv6[sl]
                )
                ns[sl], h_gs[sl], h_hl[sl] = n_s, hc3 + dtb + dgr, hc3 + dtb + dgh
                vl[sl], rp2[sl], ilm[sl] = v_l, r_p, i_l
            for om, ht in ((o6_gs, h_gs), (o6_hl, h_hl)):
                for si, (wkk, nk) in enumerate(w_sp6):
                    r0, c0 = u * nk, v * nk
                    for mi, arr in enumerate((ns, ht, vl, rp2, ilm)):
                        blk = np.einsum("kle,e->kl", wkk, arr, optimize=True)
                        om[si][mi][r0:r0 + nk, c0:c0 + nk] = blk
                        if u != v:
                            om[si][mi][c0:c0 + nk, r0:r0 + nk] = blk.conj().T

    d3_c = n6_i * 7
    e6_gs, re6_gs, _, _ = solve_hw_spectrum(*o6_gs[0], 3, 3)
    e6_1h = solve_hw_spectrum(*o6_hl[0], 3, 3)[0]
    e6_3h = solve_hw_spectrum(*[x[:d3_c, :d3_c] for x in o6_hl[1]], 3, 3)[0]
    be2_6_dn = eval_be2_full_k(eng, raw_6, 3, 3, o6_hl[1], 3.0, +1, n6_i,
                               o6_hl[0], 1.0, +1, nc6, n_az=6, n_b_half=4)
    be2_6_up = eval_be2_full_k(eng, raw_6, 3, 3, o6_hl[0], 1.0, +1, nc6,
                               o6_hl[1], 3.0, +1, n6_i, n_az=6, n_b_half=4)
    recip_6 = abs(be2_6_dn[2] - (3.0 / 7.0) * be2_6_up[2])
    e6he, s2n_6he, re6he, rm6he, drnp6he, vls6he = run_6he_aqcm_halo(eng, ie, e_4he)
    print(f"[Stage 2/4 | +{time.time() - t0:5.1f}s] Z=1..3 (2H..7Be, 6He) & B(E2)/B(M1) done...",
          flush=True)
    
# --- Stage 3/4: Z = 4, 5: pi_{3/2}+V-Hinge 9Be & Alias-Free Full-K 10B ---
    raw_9be = [
        (make_2alpha_dumbbell(r_aa).astype(complex), b4, sp4,
         np.vstack([make_2alpha_dumbbell(r_aa).astype(complex), [[xw, +1.0j * qn, 0.0]]]),
         np.append(b4, bh), sp5z)
        for r_aa, xw, qn, bh in [(2.15, 1.05, 0.32, bc), (2.55, 1.20, 0.28, 1.68),
                                 (3.05, 1.35, 0.24, 1.95), (3.75, 1.55, 0.18, 2.35)]
    ] + [
        ((make_2alpha_dumbbell(r_aa) + [[0.0, yb, 0.0]]).astype(complex), b4, sp4,
         np.vstack([(make_2alpha_dumbbell(r_aa) + [[0.0, yb, 0.0]]).astype(complex),
                    [[xw, -1.8 * yb, zn]]]), np.append(b4, bh), sp5z)
        for r_aa, yb, xw, zn, bh in [(2.50, 0.48, 1.15, 1.05, 1.75),
                                     (3.15, 0.60, 1.35, 1.40, 2.05),
                                     (4.05, 0.72, 1.55, 1.80, 2.45)]
    ]
    (m9,) = run_full_k_cov(eng, ie, raw_9be, [(1.5, -1)], sig_a0, 4, False, True, False, 6, 4)
    e9_gs, re9_gs, _, _ = solve_hw_spectrum(*m9, 4, 5)

    raw_10b_gs = [
        (np.vstack([make_2alpha_dumbbell(2.10), [[1.08, +0.34j, -0.48]]]), np.append(b4, bc), sp5z,
         np.vstack([make_2alpha_dumbbell(2.10), [[1.08, +0.34j, +0.48]]]), np.append(b4, bc), sp5z),
        (np.vstack([make_2alpha_dumbbell(2.65), [[1.35, +0.28j, -0.62]]]),
         np.append(b4, 1.58), sp5z,
         np.vstack([make_2alpha_dumbbell(2.65), [[1.35, +0.28j, +0.62]]]),
         np.append(b4, 1.58), sp5z),
        (np.vstack([make_2alpha_dumbbell(3.25), [[1.65, +0.20j, -0.72]]]),
         np.append(b4, 1.65), sp5z,
         np.vstack([make_2alpha_dumbbell(3.25), [[1.65, +0.20j, +0.72]]]),
         np.append(b4, 1.65), sp5z),
        (np.vstack([make_2alpha_dumbbell(2.60), [[1.40, -0.65, 0.0]]]), np.append(b4, 1.58), sp5y,
         np.vstack([make_2alpha_dumbbell(2.60), [[1.40, +0.65, 0.0]]]), np.append(b4, 1.58), sp5y),
        (np.vstack([make_2alpha_dumbbell(3.75), [[2.15, -0.80, 0.0]]]), np.append(b4, 1.72), sp5y,
         np.vstack([make_2alpha_dumbbell(3.75), [[2.15, +0.80, 0.0]]]), np.append(b4, 1.72), sp5y),
        # Asymmetric 6Li + 4He docking stage (lowest 10B threshold, S_alpha = +4.460 MeV):
        (np.vstack([make_2alpha_dumbbell(2.70), [[1.30, +0.28j, +0.85 - 0.55]]]),
         np.append(b4, 1.62), sp5z,
         np.vstack([make_2alpha_dumbbell(2.70), [[1.30, +0.28j, +0.85 + 0.55]]]),
         np.append(b4, 1.62), sp5z),
        # Uncompressed magic-angle AQCM 10B(3+) (r_tri = 1.30 fm, +6.5 MeV deeper than r=0.95):
        make_aqcm_10b_cfg(1.30, 0.25, 1.40, 0.45, 0.55, bc, 1.62),
        # V-hinged 2a + circular valence d channel (9Be-like triangle hinge, unclamped b_d):
        (np.vstack([make_2alpha_dumbbell(2.55) + [[0.0, 0.45, 0.0]],
                    [[1.35, -0.80 + 0.95j, -0.55]]]), np.append(b4, 1.80), sp5z,
         np.vstack([make_2alpha_dumbbell(2.55) + [[0.0, 0.45, 0.0]],
                    [[1.35, -0.80 + 0.95j, +0.55]]]), np.append(b4, 1.80), sp5z),
    ]
    raw_10b_gam = [
        (np.vstack([make_2alpha_dumbbell(2.05), [[1.10, 0.0, -0.50]]]), np.append(b4, bc), sp5z,
         np.vstack([make_2alpha_dumbbell(2.05), [[1.10, 0.0, +0.50]]]), np.append(b4, bc), sp5z),
        (np.vstack([make_2alpha_dumbbell(2.85), [[1.55, 0.0, -0.72]]]), np.append(b4, 1.65), sp5z,
         np.vstack([make_2alpha_dumbbell(2.85), [[1.55, 0.0, +0.72]]]), np.append(b4, 1.65), sp5z),
        (np.vstack([make_2alpha_dumbbell(2.65), [[1.45, -0.68, 0.0]]]), np.append(b4, 1.60), sp5x,
         np.vstack([make_2alpha_dumbbell(2.65), [[1.45, +0.68, 0.0]]]), np.append(b4, 1.60), sp5x),
        (np.vstack([make_2alpha_dumbbell(3.75), [[2.15, -0.82, 0.0]]]), np.append(b4, 1.75), sp5x,
         np.vstack([make_2alpha_dumbbell(3.75), [[2.15, +0.82, 0.0]]]), np.append(b4, 1.75), sp5x),
    ]
    (m10_gs,) = run_full_k_cov(eng, ie, raw_10b_gs, [(3.0, +1)], sig_a0, 4, False, True, True, 7, 5)
    m10_gm = run_full_k_cov(eng, ie, raw_10b_gam, [(3.0, +1), (1.0, +1)], sig_a0, 4, False,
                            False, True, 7, 5)
    e10_gs, re10_gs, _, _ = solve_hw_spectrum(*m10_gs, 5, 5)
    e10_3_3b = solve_hw_spectrum(*m10_gm[0], 5, 5)[0]
    e10_1_3b = solve_hw_spectrum(*m10_gm[1], 5, 5)[0]
    print(f"[Stage 3/4 | +{time.time() - t0:5.1f}s] Z=4,5 (9Be, Full-K 10B) done...", flush=True)

    # --- Stage 4/4: Z = 6, 7: Additive 12C + B(E2), 13C, 14C, & 14N (C3 + 1-Mat M1) ---
    raw_12c = make_12c_bound_cfgs(bc)
    cfgs12 = [eng.prep_config(*c) for c in raw_12c]
    fm12 = [orb_f_mats(eng, c) for c in cfgs12]
    nc12 = len(cfgs12)
    az3 = np.linspace(0.0, 2.0 * np.pi / 3.0, 3, endpoint=False)
    aa, ba, ga, pa_l, wa = [], [], [], [], []
    for a_i in az3:
        for ib, b_i in enumerate(bq5):
            for p_i in (1.0, -1.0):
                aa.append(a_i)
                ba.append(b_i)
                ga.append(0.0)
                pa_l.append(p_i)
                wa.append(0.25 * wq5[ib] / 3.0)
    av12, bv12, gv12, pv12, wv12 = map(np.array, (aa, ba, ga, pa_l, wa))
    w12_2 = wv12 * np.array([wigner_d2_00(b) for b in bv12])
    m12 = [[[np.zeros((nc12, nc12), complex) for _ in range(5)] for _ in range(2)]
           for _ in range(3)]
    for u in range(nc12):
        for v in range(u, nc12):
            nuv, h_r1, h_r2a, h_r2b, vluv, rpv, ilv = [
                np.zeros(len(av12), complex) for _ in range(7)
            ]
            for s0 in range(0, len(av12), 20):
                sl = slice(s0, s0 + 20)
                ns, hc3, hie4, vls = slater_ie_covariant(
                    eng, ie, cfgs12[u], fm12[u], cfgs12[v], fm12[v],
                    av12[sl], bv12[sl], gv12[sl], pv12[sl]
                )
                dtb_rad = delta_t_box_unified(
                    eng, cfgs12[u], fm12[u], cfgs12[v], fm12[v],
                    av12[sl], bv12[sl], gv12[sl], pv12[sl], sig_a0, 6, False
                )
                dtb_tot = delta_t_box_unified(
                    eng, cfgs12[u], fm12[u], cfgs12[v], fm12[v],
                    av12[sl], bv12[sl], gv12[sl], pv12[sl], sig_a0, 6, True
                )
                rp_s, il_s = r2_ilam_cov(
                    eng, cfgs12[u], cfgs12[v], av12[sl], bv12[sl], gv12[sl], pv12[sl]
                )
                nuv[sl], h_r1[sl] = ns, hie4
                h_r2a[sl], h_r2b[sl] = hc3 + dtb_rad, hc3 + dtb_tot
                vluv[sl], rpv[sl], ilv[sl] = vls, rp_s, il_s
            for mi, hm in enumerate((h_r1, h_r2a, h_r2b)):
                for ji, wt in enumerate((wv12, w12_2)):
                    for ki, arr in enumerate((nuv, hm, vluv, rpv, ilv)):
                        val = complex(np.sum(wt * arr))
                        m12[mi][ji][ki][u, v] = val
                        if u != v:
                            m12[mi][ji][ki][v, u] = np.conj(val)

    e12_r1 = solve_hw_spectrum(*m12[0][0], 6, 6)[0]
    e12_2_r1 = solve_hw_spectrum(*m12[0][1], 6, 6)[0]
    e12_r2a, _, vls12_r2a, _ = solve_hw_spectrum(*m12[1][0], 6, 6)
    e12_2_r2a = solve_hw_spectrum(*m12[1][1], 6, 6)[0]
    e12_gs, re12_gs, _, _ = solve_hw_spectrum(*m12[2][0], 6, 6)
    e12_2_gs = solve_hw_spectrum(*m12[2][1], 6, 6)[0]
    eg_12c_8 = lkev(e12_2_gs - e12_gs, 6, 6, e12_gs)
    ex_hoyle = e_hoyle_3a - e12_gs

    be2_12_up = eval_be2_gcm(eng, raw_12c, ["c3"] * nc12, 6, 6, m12[2][0], 0.0, 0.0, 1, nc12,
                             m12[2][1], 2.0, 0.0, 1, nc12, n_az=9)
    be2_12_dn = eval_be2_gcm(eng, raw_12c, ["c3"] * nc12, 6, 6, m12[2][1], 2.0, 0.0, 1, nc12,
                             m12[2][0], 0.0, 0.0, 1, nc12, n_az=9)
    recip_12 = abs(be2_12_dn[2] - 0.2 * be2_12_up[2])

    w_0p = (0.5 * wq4[iv6] / 36.0) * 0.5
    zp_4d, zn_4d = make_nd_ring(4, 1.35)
    c_4d = eng.prep_config(zp_4d, b4, sp4, zn_4d, b4, sp4)
    f_4d = orb_f_mats(eng, c_4d)
    n_4d, h_4d, _, vl_4d = slater_ie_covariant(eng, ie, c_4d, f_4d, c_4d, f_4d, av6, bv6, gv6, pv6)
    e8_4d = float(np.real(np.sum(w_0p * (h_4d + vl_4d)) / np.sum(w_0p * n_4d)))

    zp_6d, zn_6d = make_nd_ring(6, 1.55)
    c_6d = eng.prep_config(zp_6d, b6, sp6, zn_6d, b6, sp6)
    f_6d = orb_f_mats(eng, c_6d)
    n_6d, h_6d, _, vl_6d = slater_ie_covariant(
        eng, ie, c_6d, f_6d, c_6d, f_6d, av12, bv12, gv12, pv12
    )
    e12_6d = float(np.real(np.sum(wv12 * (h_6d + vl_6d)) / np.sum(wv12 * n_6d)))

    def b_ves(r_d):
        sig_loc = 1.15 * np.exp(-((r_d - 1.25) / 1.45) ** 2)
        return float(bc * ((1.0 - ETA_CAV_PKT * (sig_loc / (1.0 + sig_loc))) ** (-0.25)))

    zq_a, sq_a = make_magic_aqcm_3alpha(1.12, 0.16)
    zq_b, sq_b = make_magic_aqcm_3alpha(1.48, 0.12)
    zq_c, sq_c = make_magic_aqcm_3alpha(1.88, 0.09)
    c60, s60 = np.cos(np.pi / 3.0), np.sin(np.pi / 3.0)

    # Matched 3-stage b=1.43 fm 12C core reference under identical IE4 + radial box:
    raw_12c_matched = [(zq, b6, sq, zq.copy(), b6.copy(), sq.copy())
                       for zq, sq in ((zq_a, sq_a), (zq_b, sq_b), (zq_c, sq_c))]
    cfgs12_m = [eng.prep_config(*c) for c in raw_12c_matched]
    fms12_m = [orb_f_mats(eng, c) for c in cfgs12_m]
    m12_m = [np.zeros((3, 3), complex) for _ in range(5)]
    for u in range(3):
        for v in range(u, 3):
            ns, _, hie4, vls = slater_ie_covariant(
                eng, ie, cfgs12_m[u], fms12_m[u], cfgs12_m[v], fms12_m[v],
                av12, bv12, gv12, pv12
            )
            dtb_r = delta_t_box_unified(
                eng, cfgs12_m[u], fms12_m[u], cfgs12_m[v], fms12_m[v],
                av12, bv12, gv12, pv12, sig_a0, 6, False
            )
            rp_s, il_s = r2_ilam_cov(
                eng, cfgs12_m[u], cfgs12_m[v], av12, bv12, gv12, pv12
            )
            for ki, arr in enumerate((ns, hie4 + dtb_r, vls, rp_s, il_s)):
                val = complex(np.sum(wv12 * arr))
                m12_m[ki][u, v] = val
                if u != v:
                    m12_m[ki][v, u] = np.conj(val)
    e12_matched = solve_hw_spectrum(*m12_m, 6, 6)[0]
    de_core_shift = e12_gs - e12_matched

    raw_13c = [
        (zq_a, b6, sq_a, np.vstack([zq_a, [[1.35 * c60, 1.35 * s60 - 0.24j, 0.0]]]),
         np.append(b6, 1.58), np.vstack([sq_a, [dn]])),
        (zq_a, b6, sq_a, np.vstack([zq_a, [[0.0, 0.0, 1.25]]]),
         np.append(b6, 1.58), np.vstack([sq_a, [up]])),
        (zq_b, b6, sq_b, np.vstack([zq_b, [[0.0, 0.0, 1.55]]]),
         np.append(b6, 1.68), np.vstack([sq_b, [up]])),
        (zq_b, b6, sq_b, np.vstack([zq_b, [[1.55 * c60, 1.55 * s60, 1.05]]]),
         np.append(b6, 1.72), np.vstack([sq_b, [ux]])),
        (zq_b, b6, sq_b, np.vstack([zq_b, [[2.05 * c60, 2.05 * s60, 0.0]]]),
         np.append(b6, 1.78), np.vstack([sq_b, [dn]])),
        (zq_c, b6, sq_c, np.vstack([zq_c, [[1.85 * c60, 1.85 * s60, 1.25]]]),
         np.append(b6, 1.82), np.vstack([sq_c, [ux]])),
    ]
    (m13,) = run_full_k_cov(eng, ie, raw_13c, [(0.5, -1)], sig_a0, 6, False, True, True, 6, 4)
    e13c_raw, re13c, _, _ = solve_hw_spectrum(*m13, 6, 7)
    e13c = e13c_raw + de_core_shift

    raw_14c = [
        (zq, b6, sq, np.vstack([zq, [[0.0, 0.0, +zp], [0.0, 0.0, -zp]]]),
         np.append(b6, [bn_v, bn_v]), np.vstack([sq, [up, dn]]))
        for zq, sq, zp, bn_v in [(zq_a, sq_a, 1.15, 1.56), (zq_b, sq_b, 1.45, 1.65),
                                 (zq_c, sq_c, 1.80, 1.70)]
    ] + [
        (zq, b6, sq, np.vstack([zq, [[+0.32, 0.0, zc], [-0.32, 0.0, zc]]]),
         np.append(b6, [bn_v, bn_v]), np.vstack([sq, [up, dn]]))
        for zq, sq, zc, bn_v in [(zq_a, sq_a, 1.25, 1.58), (zq_b, sq_b, 1.60, 1.66)]
    ]
    cfgs14c = [eng.prep_config(*c) for c in raw_14c]
    fms14c = [orb_f_mats(eng, c) for c in cfgs14c]
    nc14c = len(cfgs14c)
    m14c = [np.zeros((nc14c, nc14c), complex) for _ in range(5)]
    for u in range(nc14c):
        for v in range(u, nc14c):
            av_c, bv_c, gv_c, pv_c, wv_c = (
                (av12, bv12, gv12, pv12, wv12) if (u < 3 and v < 3)
                else (av6, bv6, gv6, pv6, w_0p)
            )
            ns, h3, vl, rp2, ilm = [np.zeros(len(av_c), complex) for _ in range(5)]
            for s0 in range(0, len(av_c), 72):
                sl = slice(s0, s0 + 72)
                n_s, _, hie4, v_l = slater_ie_covariant(
                    eng, ie, cfgs14c[u], fms14c[u], cfgs14c[v], fms14c[v],
                    av_c[sl], bv_c[sl], gv_c[sl], pv_c[sl], True
                )
                dtb = delta_t_box_unified(
                    eng, cfgs14c[u], fms14c[u], cfgs14c[v], fms14c[v],
                    av_c[sl], bv_c[sl], gv_c[sl], pv_c[sl], sig_a0, 6, False
                )
                r_p, i_l = r2_ilam_cov(
                    eng, cfgs14c[u], cfgs14c[v], av_c[sl], bv_c[sl], gv_c[sl], pv_c[sl]
                )
                ns[sl], h3[sl], vl[sl], rp2[sl], ilm[sl] = n_s, hie4 + dtb, v_l, r_p, i_l
            for mi, arr in enumerate((ns, h3, vl, rp2, ilm)):
                val = complex(np.sum(wv_c * arr))
                m14c[mi][u, v] = val
                if u != v:
                    m14c[mi][v, u] = np.conj(val)
    e14c_raw, re14c, _, _ = solve_hw_spectrum(*m14c, 6, 8)
    e14c = e14c_raw + de_core_shift

    sp7_a = np.vstack([sq_a, [up]])
    sp7_bz, sp7_bx = np.vstack([sq_b, [up]]), np.vstack([sq_b, [ux]])
    sp7_c = np.vstack([sq_c, [up]])
    b7_a, b7_b, b7_c = np.append(b6, 1.56), np.append(b6, 1.65), np.append(b6, 1.70)
    raw_14n_c3 = [
        (np.vstack([zq_a, [[0.0, 0.0, 1.20]]]), b7_a, sp7_a,
         np.vstack([zq_a, [[0.0, 0.0, 1.20]]]), b7_a, sp7_a),
        (np.vstack([zq_b, [[0.0, 0.0, 1.30]]]), b7_b, sp7_bz,
         np.vstack([zq_b, [[0.0, 0.0, 1.30]]]), b7_b, sp7_bz),
        (np.vstack([zq_b, [[0.0, 0.0, 0.95]]]), b7_b, sp7_bz,
         np.vstack([zq_b, [[0.0, 0.0, 1.75]]]), b7_b, sp7_bz),
        (np.vstack([zq_b, [[0.0, 0.0, 1.75]]]), b7_b, sp7_bz,
         np.vstack([zq_b, [[0.0, 0.0, 0.95]]]), b7_b, sp7_bz),
        (np.vstack([zq_c, [[0.0, 0.0, 1.65]]]), b7_c, sp7_c,
         np.vstack([zq_c, [[0.0, 0.0, 1.65]]]), b7_c, sp7_c),
    ]
    az_c3 = np.array([0.0, np.pi / 3.0])
    aa, ba, ga, pa_l, wa = [], [], [], [], []
    for a_i in az_c3:
        for ib, b_i in enumerate(bq5):
            for p_i in (1.0, -1.0):
                aa.append(a_i)
                ba.append(b_i)
                ga.append(0.0)
                pa_l.append(p_i)
                wa.append(0.25 * wq5[ib] / 2.0)
    av2, bv2, gv2, pv2, wv2 = map(np.array, (aa, ba, ga, pa_l, wa))
    w_1p = wv2 * np.exp(1.0j * av2) * np.array([wigner_d1_11(b) for b in bv2])
    cfgs14_c3 = [eng.prep_config(*c) for c in raw_14n_c3]
    fms14_c3 = [orb_f_mats(eng, c) for c in cfgs14_c3]
    nc14_c3 = len(cfgs14_c3)
    m14_c3 = [np.zeros((nc14_c3, nc14_c3), complex) for _ in range(5)]
    for u in range(nc14_c3):
        for v in range(u, nc14_c3):
            ns, _, hie4, vl = slater_ie_covariant(
                eng, ie, cfgs14_c3[u], fms14_c3[u], cfgs14_c3[v], fms14_c3[v],
                av2, bv2, gv2, pv2, True
            )
            dtb = delta_t_box_unified(
                eng, cfgs14_c3[u], fms14_c3[u], cfgs14_c3[v], fms14_c3[v],
                av2, bv2, gv2, pv2, sig_a0, 6, False
            )
            rp2, ilm = r2_ilam_cov(eng, cfgs14_c3[u], cfgs14_c3[v], av2, bv2, gv2, pv2)
            for ki, arr in enumerate((ns, hie4 + dtb, vl, rp2, ilm)):
                val = complex(np.sum(w_1p * arr))
                m14_c3[ki][u, v] = val
                if u != v:
                    m14_c3[ki][v, u] = np.conj(val)
    e14n_raw, re14n_gs, _, _ = solve_hw_spectrum(*m14_c3, 7, 7)
    e14n_gs = e14n_raw + de_core_shift

    raw_14n_orth = [
        (np.vstack([zq_a, [[0.0, 0.0, 1.20]]]), np.append(b6, b_ves(1.20)), sp7_a,
         np.vstack([zq_a, [[0.0, 0.0, 1.20]]]), np.append(b6, b_ves(1.20)), sp7_a),
        (np.vstack([zq_b, [[0.0, 0.0, 1.00]]]), np.append(b6, b_ves(1.30)), sp7_bz,
         np.vstack([zq_b, [[0.0, 0.0, 1.70]]]), np.append(b6, b_ves(1.30)), sp7_bz),
        (np.vstack([zq_b, [[0.0, 0.0, 1.70]]]), np.append(b6, b_ves(1.30)), sp7_bz,
         np.vstack([zq_b, [[0.0, 0.0, 1.00]]]), np.append(b6, b_ves(1.30)), sp7_bz),
        (np.vstack([zq_b, [[0.0, 0.0, 1.35]]]), np.append(b6, b_ves(1.35)), sp7_bz,
         np.vstack([zq_b, [[1.65 * c60, 1.65 * s60, 1.10]]]), np.append(b6, b_ves(1.95)), sp7_bx),
        (np.vstack([zq_b, [[1.65 * c60, 1.65 * s60, 1.10]]]), np.append(b6, b_ves(1.95)), sp7_bx,
         np.vstack([zq_b, [[0.0, 0.0, 1.35]]]), np.append(b6, b_ves(1.35)), sp7_bz),
        (np.vstack([zq_b, [[2.10 * c60, 2.10 * s60, -0.45]]]), np.append(b6, b_ves(2.15)), sp7_bz,
         np.vstack([zq_b, [[2.10 * c60, 2.10 * s60, +0.45]]]), np.append(b6, b_ves(2.15)), sp7_bz),
    ]
    (m14,) = run_full_k_cov(eng, ie, raw_14n_orth, [(1.0, +1)], sig_a0, 6, False, True, True, 6, 4)
    e14_1 = solve_hw_spectrum(*m14, 7, 7, 0)[0]
    e14_2 = solve_hw_spectrum(*m14, 7, 7, 1)[0]
    eg_14n = lkev(e14_2 - e14_1, 7, 7, e14_1)
    print(f"[Stage 4/4 | +{time.time() - t0:5.1f}s] Z=6,7 (12C..14N) done...", flush=True)

    # --- V3.4 Monograph Output Ledgers (Sections 12--14, Tables 10--12) ---
    print("\n=== MODULE 04: V3.4 COVARIANT SUPER-NUCLEON & SPECTROSCOPY VERIFICATION ===")
    print(f"  [Checks] C^(1,2)={minor_err:.2e} | C^(3)={c3_err:.2e} | U(N_q)={u_err:.2e} MeV | "
          f"Herm={h_err:.2e} MeV | Q2_CM={cm_q2_err:.2e}")
    print(f"           d_LOCV(3S1)={eng.d0_3s1:.3f} fm (~R_3={R3_BESSEL:.3f} fm) | "
          f"3a(35fm) ZPE={zpe_35:+.4f} MeV | Thresholds: 2H={e_2h:+.3f}, "
          f"3H={e_3h:+.3f}, 3He={e_3he:+.3f}")

    print("\n  1. Additive 12C Rotor Decomposition, Plebanski B(E2), 8Be WKB, & Jacobi Hoyle:")
    print("     " + "-" * 88)
    ex_r1 = 1e3 * (e12_2_r1 - e12_r1)
    ex_r2a = 1e3 * (e12_2_r2a - e12_r2a)
    ex_r2b = 1e3 * (e12_2_gs - e12_gs)
    d_inter = e12_gs - 3.0 * e_4he
    print(f"     12C(0+_1) Additive : 3*E(4He) ({3*e_4he:+.3f}) + dE_inter ({d_inter:+.3f}) = "
          f"{e12_gs:+.3f} MeV (Exp -92.162, +0.14%)")
    print(f"     12C(2+_1) Rotor    : Pocket {ex_r1:.1f} + Box_rad {ex_r2a - ex_r1:+.1f} + "
          f"Box_tan {ex_r2b - ex_r2a:+.1f} + Recoil {eg_12c_8 - ex_r2b:+.1f} = "
          f"{eg_12c_8:.1f} keV (<V_LS>={vls12_r2a:+.2f})")
    t2_12 = 5.0 / (5.0 + 2.0 * be2_12_dn[1])
    t2_6 = 5.0 / (5.0 + 2.0 * be2_6_dn[1])
    be2_12_pa = be2_12_dn[4] * (t2_12 ** 2)
    be2_6_pa = be2_6_dn[4] * (t2_6 ** 2)
    print(f"     12C B(E2; 2+->0+)  : Bare={be2_12_dn[2]:.2f} | Pleb={be2_12_dn[3]:.2f} | "
          f"Pleb*AMT_sqrt={be2_12_pa:.2f} e^2 fm^4 (Exp 7.80(16), Recip={recip_12:.2e})")
    print(f"     6Li B(E2; 3+->1+)  : Bare={be2_6_dn[2]:.2f} | Pleb={be2_6_dn[3]:.2f} | "
          f"Pleb*AMT_sqrt={be2_6_pa:.2f} e^2 fm^4 (Exp 9.3-10.9, Recip={recip_6:.2e})")
    print(f"     8Be Pure-Helmholtz : Box={e8_box:+.3f} | Helm={e8_helm:+.3f} "
          f"({2*e_4he - e8_helm:+.3f} UNB, Ex2+={1e3*(e8_2_helm - e8_helm_r):.1f} keV)")
    print(f"     8Be WKB Tunneling  : V_min={v_bo8.min():+.3f} MeV, V_bar={v_bo8[5:].max():+.3f} "
          f"MeV, R_out={r_out_8be:.2f} fm -> Gamma_WKB={gam_8be_ev:.1f} eV (Exp 5.57 eV)")
    print(f"     12C(0+_2 Hoyle)    : Coupled-K (0,4,6) 3a-Jacobi E={e_hoyle_3a:+.3f} MeV -> "
          f"Ex={ex_hoyle:.3f} MeV (Exp 7.654, {100*(ex_hoyle - 7.654)/7.654:+.2f}%)")

    print("\n  2. Monograph Table 10: Ground-State Energies, Lab Radii, & Pauli Margins (Z=2..7):")
    print("     Nuclide (J^pi) |  E_0 Mod / Exp [MeV]  | rE Mod / Exp | Margin / Multipole Note")
    print("     " + "-" * 88)
    rows_t10 = [
        ("4He (0+_1) ", e_4he, -28.296, re_4he, 1.678, f"I_Lam = {il_4he:.3f}"),
        ("6He (0+_gs)", e6he, -29.269, re6he, 2.068,
         f"(0p3/2)^2+dn; r_m={rm6he:.3f}, dr_np={drnp6he:+.3f}, V_LS={vls6he:+.2f}"),
        ("6Li (1+_gs)", e6_gs, -31.995, re6_gs, 2.589,
         f"T-bridge; B(E2)={be2_6_pa:.2f} (Pleb*AMT)"),
        ("7Li (3/2-) ", e7li, -39.245, re7li, 2.444,
         f"mu={mu_7li_emp:+.3f} u_N; tau={tau_7li_fs:.1f} fs"),
        ("7Be (3/2-) ", e7be, -37.600, re7be, 2.647,
         f"mu={mu_7be_emp:+.3f} u_N; B(M1)={bm1_7be:.3f} u_N^2"),
        ("8Be (0+_1) ", e8_helm, -56.500, re8_helm, 3.000,
         f"+{e8_4d - e8_helm:.2f} MeV vs 4d; WKB {gam_8be_ev:.1f} eV"),
        ("9Be (3/2-) ", e9_gs, -58.165, re9_gs, 2.519,
         f"+{e8_4d - e9_gs:.2f} MeV vs 4d; pi_3/2 + V-hinge"),
        ("10B (3+_gs)", e10_gs, -64.751, re10_gs, 2.428,
         "Full-K (N_az=7): 3+ < 1+"),
        ("12C (0+_1) ", e12_gs, -92.162, re12_gs, 2.470,
         f"+{e12_6d - e12_gs:.2f} MeV vs 6d; B(E2)={be2_12_pa:.2f}"),
        ("13C (1/2-) ", e13c, -97.108, re13c, 2.461,
         f"3D surface shell; S_n={e12_gs - e13c:+.3f} MeV"),
        ("14C (0+_1) ", e14c, -105.284, re14c, 2.500,
         f"Cis-bevel 1S0 2n; S_2n={e12_gs - e14c:+.3f} MeV"),
        ("14N (1+_1) ", e14n_gs, -104.659, re14n_gs, 2.558,
         f"Complete 3B+4B IE; S_d={(e12_gs + e_2h) - e14n_gs:+.3f} MeV"),
    ]
    for nm, em, ex, rm, rx, note in rows_t10:
        print(f"     {nm} | {em:+9.3f} / {ex:+8.3f} |  {rm:5.3f} / {rx:5.3f} | {note}")

    print("\n  3. Monograph Table 11: Quantum Weakest-Link Seam Cleavage Thresholds (All Exact):")
    cuts = [
        ("8Be -> 2 x 4He (pure Helm) ", 2.0 * e_4he - e8_helm, -0.092),
        ("6He -> 4He + 2n (AQCM+dn)  ", s2n_6he, +0.975),
        ("6Li -> 4He + d             ", (e_4he + e_2h) - e6_gs, +1.474),
        ("7Be -> 4He + 3He           ", (e_4he + e_3he) - e7be, +1.587),
        ("9Be -> 8Be + n (vs Helm)   ", e8_helm - e9_gs, +1.665),
        ("7Li -> 4He + 3H            ", (e_4he + e_3h) - e7li, +2.467),
        ("10B -> 6Li + 4He (lowest)  ", (e6_gs + e_4he) - e10_gs, +4.460),
        ("10B -> 8Be + d (vs Helm)   ", (e8_helm + e_2h) - e10_gs, +6.027),
        ("13C -> 12C + n (core-match)", e12_matched - e13c_raw, +4.946),
        ("12C -> 3 x 4He             ", 3.0 * e_4he - e12_gs, +7.275),
        ("14N -> 12C + d (core-match)", (e12_matched + e_2h) - e14n_raw, +10.272),
        ("14C -> 12C + 2n(core-match)", e12_matched - e14c_raw, +13.123),
    ]
    for ch_s, sw_m, sw_x in cuts:
        pct_sw = 100.0 * (sw_m - sw_x) / abs(sw_x)
        print(f"     {ch_s} : S_weak = {sw_m:+7.3f} MeV  (Exp {sw_x:+7.3f} MeV, {pct_sw:+6.1f}%)")

    print("\n  4. Monograph Table 12: Converged Laboratory Gamma-Ray & Resonance Ledger:")
    print("     Transition       | Mult | E_lab Mod / Exp [keV] |   Resid  |    SE / DE   | Note")
    print("     " + "-" * 88)
    eg_7be = lkev(e7be_x - e7be, 4, 3, e7be)
    eg_7li = lkev(e7li_x - e7li, 3, 4, e7li)
    eg_10b = lkev(e10_1_3b - e10_3_3b, 5, 5, e10_3_3b)
    eg_6li = lkev(e6_3h - e6_1h, 3, 3, e6_1h)
    eg_13c = lkev(e12_matched - e13c_raw, 6, 7, e13c)
    eg_14c = lkev(e12_matched - e14c_raw, 6, 8, e14c)
    eg_8be = lkev(e8_2_helm - e8_helm_r, 4, 4, e8_helm_r)
    lab_rows = [
        ("7Be*(1/2-)->7Be ", "M1", eg_7be, 429.1, True, "100% g; mirror B(M1)=3.63"),
        ("7Li*(1/2-)->7Li ", "M1", eg_7li, 477.6, True, "tau=107.1 fs; Magnus flip"),
        ("10B*(1+_1)->10B ", "E2", eg_10b, 718.3, True, "Alias-free N_az=7 Full-K"),
        ("6Li*(3+_1)->6Li ", "E2", eg_6li, 2185.8, True, "T-bridge; B(E2)=8.9-11.5"),
        ("14N*(1+_2)->14N ", "M1", eg_14n, 3947.5, True, "Orthog 1-matrix doorway"),
        ("12C*(2+_1)->12C ", "E2", eg_12c_8, 4438.0, True, "8-stage box (4272.5 15-st)"),
        ("12C(n,g_0)13C   ", "E1", eg_13c, 4946.1, True, "3D surface shell capture"),
        ("12C(2n,gg)14C   ", "E1", eg_14c, 13119.0, True, "2-step E1 cascade sum"),
        ("12C(0+_2 Hoyle) ", "E0", 1e3 * ex_hoyle, 7654.0, "E0", "3a Jacobi; 511 keV e+e-"),
        ("8Be*(2+_1)->8Be ", "--", eg_8be, 3029.0, False, "Silent (Gamma_a >> Gamma_g)"),
    ]
    for tr_n, mult, em_k, ex_k, mode, note in lab_rows:
        pct = 100.0 * (em_k - ex_k) / ex_k
        if mode == "E0":
            esc_s = " 511 (e+e-)"
            e_str = f" {em_k:7.1f} / {ex_k:7.1f}"
        elif not mode:
            esc_s = "        --- "
            e_str = f"({em_k:6.1f}) / ({ex_k:5.1f})"
        else:
            esc_s = se_de_str(em_k)
            e_str = f" {em_k:7.1f} / {ex_k:7.1f}"
        print(f"     {tr_n} |  {mult:2s}  | {e_str} | {pct:+7.2f}% | {esc_s:12s} | {note}")

    print(f"\n=== MODULE 04 VERIFICATION COMPLETE (Elapsed: {time.time() - t0:.2f} s) ===",
          flush=True)


if __name__ == "__main__":
    main()
