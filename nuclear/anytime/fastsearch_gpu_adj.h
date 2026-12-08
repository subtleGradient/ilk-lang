// Reverse-mode derivative of gpu_proj_energy.h's E_LOCV4 (OURS); one body for CUDA and Metal.
// Physics: upstream M05 03af72a (B. T. Bair-Mosheh). Include after gpu_proj_energy.h. The entry points that own the
// threads and the atomic adds are in fastsearch_gpu_adj.cu (CUDA) and fastsearch_metal.m (Metal).
//
// Per (configuration, rotation): adj_centre accumulates, over centres, the adjoints of what the centres read
// (B, G, rotated points v, bra points u, pbar, df_cm, dt_cm) and the centre energy; adj_prep adds the one-body
// terms and carries everything back to the CFG record. The screens (overlap, rotation weight, s_loc clip) are held
// fixed, as a derivative must. The potential table is differentiated as the cubic pieces it is.
//
// ACC record: Bbar[NA*NA], Gbar[NA*NA], vbar[NA*3], ubar[NA*3], pbarbar[9], dfbar, dtbar, e_locv.
// OUT record: h (base + e_locv), dh/dCFG[CFG_STRIDE], d(4 logdet)/dpts[NA*3].

#define ACC_B 0
#define ACC_G (NA * NA)
#define ACC_V (2 * NA * NA)
#define ACC_U (2 * NA * NA + 3 * NA)
#define ACC_PB (2 * NA * NA + 6 * NA)
#define ACC_DF (ACC_PB + 9)
#define ACC_DT (ACC_PB + 10)
#define ACC_E (ACC_PB + 11)
#define ACC_STRIDE (ACC_PB + 12)
#define OUT_STRIDE (1 + CFG_STRIDE + 3 * NA)
#define D3(p, q) ((p)[0] * (q)[0] + (p)[1] * (q)[1] + (p)[2] * (q)[2])

// One centre {i,jj} x {kk,ll}: its energy, and the adjoints added into acc (a thread's private record).
INLINE void adj_centre(const G REAL *cfg, const G REAL *st, const G REAL *con, int centre, THREAD REAL *acc) {
    const G REAL *pts = cfg, *sc = cfg + 3 * NA + 2 * NA * NA + 9 * NA;
    const G REAL *B = st, *gm = st + NA * NA, *v = gm + NA * NA, *pbar = v + 3 * NA;
    const REAL b2 = con[0], hb2 = con[2], coul3 = con[4], r_sig = con[5];
    const REAL ib4 = REAL(1) / (b2 * b2);
    const REAL HF = REAL(0.5), QT = REAL(0.25), TWO = REAL(2);
    const G REAL *rate3 = con + 10, *chan = con + 15, *tab = con + CON_TAB;
    int i, jj, kk, ll;
    pair_of(centre / NPAIR, &i, &jj);
    pair_of(centre % NPAIR, &kk, &ll);

    int ri[4], rj[4], rk[4], rl[4], nr = 0;
#define ROW(I, J, K, L)                                                    \
    do {                                                                   \
        if (B[(I) * NA + (K)] * B[(J) * NA + (L)] > REAL(1e-5)) {          \
            ri[nr] = (I), rj[nr] = (J), rk[nr] = (K), rl[nr] = (L), nr++;  \
        }                                                                  \
    } while (0)
    ROW(i, jj, kk, ll);
    if (i != jj) ROW(jj, i, kk, ll);
    if (kk != ll) ROW(i, jj, ll, kk);
    if (i != jj && kk != ll) ROW(jj, i, ll, kk);
#undef ROW
    if (!nr) return;
    REAL cm[3], cmb[3] = {0, 0, 0};
    for (int m = 0; m < 3; m++)
        cm[m] = QT * ((pts[i * 3 + m] + pts[jj * 3 + m]) + (v[kk * 3 + m] + v[ll * 3 + m]));

    // forward: pocket sums u[ch], y[a][ch][m] = sum_n T_ch[m,n] G[i_a,n], x = sum_m y[m] G[m,k_b]
    REAL u0 = 0, u1 = 0, u2 = 0;
    REAL x[3][2][2], xb[3][2][2], y[2][3][NA];
    for (int c = 0; c < 3; c++)
        for (int p = 0; p < 2; p++) x[c][p][0] = 0, x[c][p][1] = 0, xb[c][p][0] = 0, xb[c][p][1] = 0;
    for (int m = 0; m < NA; m++) {
        REAL ya0 = 0, ya1 = 0, ya2 = 0, yb0 = 0, yb1 = 0, yb2 = 0;
        REAL hx = cm[0] - HF * pts[3 * m], hy = cm[1] - HF * pts[3 * m + 1], hz = cm[2] - HF * pts[3 * m + 2];
        for (int n = 0; n < NA; n++) {
            REAL dx = hx - HF * v[3 * n], dy = hy - HF * v[3 * n + 1], dz = hz - HF * v[3 * n + 2];
            REAL d2 = dx * dx + dy * dy + dz * dz;
            REAL k0 = 0, k1 = 0, k2 = 0;
            for (int a = 0; a < 5; a++) {
                REAL ex = EXP(d2 * rate3[a]);
                k0 += ex * chan[3 * a];
                k1 += ex * chan[3 * a + 1];
                k2 += ex * chan[3 * a + 2];
            }
            REAL bv = B[m * NA + n], gv_ = gm[m * NA + n], ga = gm[i * NA + n], gb = gm[jj * NA + n];
            k0 *= bv, k1 *= bv, k2 *= bv;
            u0 += k0 * gv_, u1 += k1 * gv_, u2 += k2 * gv_;
            ya0 += k0 * ga, ya1 += k1 * ga, ya2 += k2 * ga;
            yb0 += k0 * gb, yb1 += k1 * gb, yb2 += k2 * gb;
        }
        y[0][0][m] = ya0, y[0][1][m] = ya1, y[0][2][m] = ya2;
        y[1][0][m] = yb0, y[1][1][m] = yb1, y[1][2][m] = yb2;
        REAL gk = gm[m * NA + kk], gl = gm[m * NA + ll];
        for (int p = 0; p < 2; p++)
            for (int c = 0; c < 3; c++) x[c][p][0] += y[p][c][m] * gk, x[c][p][1] += y[p][c][m] * gl;
    }
    const REAL u_hp = HF * (u1 + u0), u_hn = HF * (u2 + u0);
    const REAL s_raw = r_sig * FMAX(u_hp + u_hn, REAL(1e-12));
    const REAL s_loc = s_raw < 0 ? REAL(0) : (s_raw > REAL(3.6) ? REAL(3.6) : s_raw);

    REAL s_box = 0, s_box_t = 0, energy = 0;
    REAL ub0 = 0, ub1 = 0, ub2 = 0, uhpb = 0, uhnb = 0, slb = 0;
    const REAL s_box_bar = QT * hb2 * sc[1], s_box_t_bar = QT * hb2 * sc[2];
    const int nint = (int)con[9];
    for (int r = 0; r < nr; r++) {
        int I = ri[r], J = rj[r], K = rk[r], L = rl[r];
        int ai = (I == i) ? 0 : 1, aj = 1 - ai;
        int bk = (K == kk) ? 0 : 1, bl = 1 - bk;
        if (i == jj) ai = aj = 0;
        if (kk == ll) bk = bl = 0;
        REAL dm[3], dm2 = 0;
        for (int m = 0; m < 3; m++) {
            dm[m] = HF * (pts[3 * I + m] + v[3 * K + m]) - HF * (pts[3 * J + m] + v[3 * L + m]);
            dm2 += dm[m] * dm[m];
        }
        const REAL b_ik = B[I * NA + K], b_jl = B[J * NA + L];
        const REAL ov = b_ik * b_jl;
        REAL s = dm2 * con[8];
        int q = (int)s;
        if (q > nint - 1) q = nint - 1;
        const REAL t = s - REAL(q);
        const G REAL *c = tab + (size_t)q * 44;
        REAL P[11], J_[11];
        for (int f = 0; f < 11; f++) {
            P[f] = c[4 * f] + t * (c[4 * f + 1] + t * (c[4 * f + 2] + t * c[4 * f + 3]));
            J_[f] = ov * P[f];
        }
        const REAL w_int = ov * con[6] * EXP(con[7] * dm2);

        const REAL g_ik = gm[I * NA + K], g_jl = gm[J * NA + L], g_il = gm[I * NA + L], g_jk = gm[J * NA + K];
        const REAL c_dir = g_ik * g_jl, c_exc = g_il * g_jk;
        const REAL cev = HF * (c_dir + c_exc), cod = HF * (c_dir - c_exc);
        REAL rv[3], akv[3], blv[3], aiv[3], bjv[3];
        for (int m = 0; m < 3; m++) {
            rv[m] = HF * dm[m];
            akv[m] = cm[m] - v[K * 3 + m];
            blv[m] = cm[m] - v[L * 3 + m];
            aiv[m] = cm[m] - pts[I * 3 + m];
            bjv[m] = cm[m] - pts[J * 3 + m];
        }
        REAL akt[3], blt[3], ait[3], bjt[3], rt[3];
        for (int n = 0; n < 3; n++) {
            REAL p0 = pbar[n], p1 = pbar[3 + n], p2 = pbar[6 + n];
            akt[n] = akv[0] * p0 + akv[1] * p1 + akv[2] * p2;
            blt[n] = blv[0] * p0 + blv[1] * p1 + blv[2] * p2;
            ait[n] = aiv[0] * p0 + aiv[1] * p1 + aiv[2] * p2;
            bjt[n] = bjv[0] * p0 + bjv[1] * p1 + bjv[2] * p2;
            rt[n] = rv[0] * p0 + rv[1] * p1 + rv[2] * p2;
        }
        const REAL rm2 = D3(rv, rv), rmt2 = D3(rv, rt);
        REAL dka[3], dbr[3], dkt[3], dbt[3];
        for (int m = 0; m < 3; m++) {
            dka[m] = blv[m] - akv[m];
            dbr[m] = bjv[m] - aiv[m];
            dkt[m] = blt[m] - akt[m];
            dbt[m] = bjt[m] - ait[m];
        }
        const REAL ket = -ib4 * (D3(akv, blv) + HF * D3(dka, rv) - QT * rm2);
        const REAL bra = -ib4 * (D3(aiv, bjv) + HF * D3(dbr, rv) - QT * rm2);
        const REAL ket_t = -ib4 * (D3(akv, blt) + HF * D3(dkt, rv) - QT * rmt2);
        const REAL bra_t = -ib4 * (D3(aiv, bjt) + HF * D3(dbt, rv) - QT * rmt2);
        const REAL c_box = REAL(16) * c_dir - REAL(4) * c_exc;
        s_box += c_box * HF * (ket + bra) * w_int;
        s_box_t += c_box * HF * (ket_t + bra_t) * w_int;

        const REAL x0_ik = x[0][ai][bk], x1_ik = x[1][ai][bk], x2_ik = x[2][ai][bk];
        const REAL x0_jl = x[0][aj][bl], x1_jl = x[1][aj][bl], x2_jl = x[2][aj][bl];
        const REAL x0_il = x[0][ai][bl], x1_il = x[1][ai][bl], x2_il = x[2][ai][bl];
        const REAL x0_jk = x[0][aj][bk], x1_jk = x[1][aj][bk], x2_jk = x[2][aj][bk];
        const REAL cof_ppp = TWO * cev * u1 - HF * (g_jl * x1_ik + g_ik * x1_jl + g_jk * x1_il + g_il * x1_jk);
        const REAL cof_nnn = TWO * cev * u2 - HF * (g_jl * x2_ik + g_ik * x2_jl + g_jk * x2_il + g_il * x2_jk);
        const REAL hp_ik = TWO * g_ik * u_hp - HF * (x1_ik + x0_ik);
        const REAL hp_il = TWO * g_il * u_hp - HF * (x1_il + x0_il);
        const REAL hn_jl = TWO * g_jl * u_hn - HF * (x2_jl + x0_jl);
        const REAL hn_jk = TWO * g_jk * u_hn - HF * (x2_jk + x0_jk);
        const REAL cof3 = HF * (hp_ik * g_jl + g_ik * hn_jl + hp_il * g_jk + g_il * hn_jk);
        const REAL sec = J_[7] + s_loc * J_[8] + (s_loc * s_loc) * J_[9] + (s_loc * s_loc * s_loc) * J_[10];
        const REAL a34 = J_[2] + coul3 * J_[3], pp = J_[4] + HF * coul3 * J_[3];
        energy += cev * J_[0] + cod * J_[1] + cev * (TWO * u0) * a34 + REAL(3) * cod * (TWO * u0) * (coul3 * J_[3]) +
                  cof_ppp * pp + cof_nnn * J_[5] + cof3 * (r_sig * sec);

        // back
        const REAL c3b = r_sig * sec, cr = cof3 * r_sig;
        slb += cr * (J_[8] + TWO * s_loc * J_[9] + REAL(3) * s_loc * s_loc * J_[10]);
        REAL Jb[11];
        Jb[0] = cev;
        Jb[1] = cod;
        Jb[2] = cev * TWO * u0;
        Jb[3] = cev * TWO * u0 * coul3 + REAL(6) * cod * u0 * coul3 + HF * coul3 * cof_ppp;
        Jb[4] = cof_ppp;
        Jb[5] = cof_nnn;
        Jb[6] = 0;
        Jb[7] = cr;
        Jb[8] = cr * s_loc;
        Jb[9] = cr * s_loc * s_loc;
        Jb[10] = cr * s_loc * s_loc * s_loc;
        const REAL cevb = J_[0] + TWO * u0 * a34 + TWO * u1 * pp + TWO * u2 * J_[5];
        const REAL codb = J_[1] + REAL(6) * u0 * coul3 * J_[3];
        ub0 += TWO * cev * a34 + REAL(6) * cod * coul3 * J_[3];
        ub1 += TWO * cev * pp;
        ub2 += TWO * cev * J_[5];
        const REAL ppb = pp, nnb = J_[5];
        REAL g_jlb = -HF * (x1_ik * ppb + x2_ik * nnb);
        REAL g_ikb = -HF * (x1_jl * ppb + x2_jl * nnb);
        REAL g_jkb = -HF * (x1_il * ppb + x2_il * nnb);
        REAL g_ilb = -HF * (x1_jk * ppb + x2_jk * nnb);
        xb[1][ai][bk] -= HF * g_jl * ppb;
        xb[1][aj][bl] -= HF * g_ik * ppb;
        xb[1][ai][bl] -= HF * g_jk * ppb;
        xb[1][aj][bk] -= HF * g_il * ppb;
        xb[2][ai][bk] -= HF * g_jl * nnb;
        xb[2][aj][bl] -= HF * g_ik * nnb;
        xb[2][ai][bl] -= HF * g_jk * nnb;
        xb[2][aj][bk] -= HF * g_il * nnb;
        const REAL hp_ikb = HF * g_jl * c3b, hn_jlb = HF * g_ik * c3b;
        const REAL hp_ilb = HF * g_jk * c3b, hn_jkb = HF * g_il * c3b;
        g_jlb += HF * hp_ik * c3b + TWO * u_hn * hn_jlb;
        g_ikb += HF * hn_jl * c3b + TWO * u_hp * hp_ikb;
        g_jkb += HF * hp_il * c3b + TWO * u_hn * hn_jkb;
        g_ilb += HF * hn_jk * c3b + TWO * u_hp * hp_ilb;
        uhpb += TWO * (g_ik * hp_ikb + g_il * hp_ilb);
        uhnb += TWO * (g_jl * hn_jlb + g_jk * hn_jkb);
        xb[1][ai][bk] -= HF * hp_ikb, xb[0][ai][bk] -= HF * hp_ikb;
        xb[1][ai][bl] -= HF * hp_ilb, xb[0][ai][bl] -= HF * hp_ilb;
        xb[2][aj][bl] -= HF * hn_jlb, xb[0][aj][bl] -= HF * hn_jlb;
        xb[2][aj][bk] -= HF * hn_jkb, xb[0][aj][bk] -= HF * hn_jkb;

        const REAL skin = HF * (s_box_bar * (ket + bra) + s_box_t_bar * (ket_t + bra_t));
        const REAL cdirb = HF * cevb + HF * codb + REAL(16) * skin * w_int;
        const REAL cexcb = HF * cevb - HF * codb - REAL(4) * skin * w_int;
        g_ikb += g_jl * cdirb;
        g_jlb += g_ik * cdirb;
        g_ilb += g_jk * cexcb;
        g_jkb += g_il * cexcb;
        acc[ACC_G + I * NA + K] += g_ikb;
        acc[ACC_G + J * NA + L] += g_jlb;
        acc[ACC_G + I * NA + L] += g_ilb;
        acc[ACC_G + J * NA + K] += g_jkb;

        const REAL ketb = s_box_bar * c_box * HF * w_int, ketb_t = s_box_t_bar * c_box * HF * w_int;
        const REAL wb = c_box * skin;
        REAL akvb[3], blvb[3], aivb[3], bjvb[3], rvb[3], aktb[3], bltb[3], aitb[3], bjtb[3], rtb[3];
        for (int m = 0; m < 3; m++) {
            akvb[m] = -ib4 * (ketb * (blv[m] - HF * rv[m]) + ketb_t * blt[m]);
            blvb[m] = -ib4 * ketb * (akv[m] + HF * rv[m]);
            aivb[m] = -ib4 * (ketb * (bjv[m] - HF * rv[m]) + ketb_t * bjt[m]);
            bjvb[m] = -ib4 * ketb * (aiv[m] + HF * rv[m]);
            rvb[m] = -ib4 * (ketb * (HF * dka[m] - HF * rv[m]) + ketb * (HF * dbr[m] - HF * rv[m]) +
                             ketb_t * (HF * dkt[m] - QT * rt[m]) + ketb_t * (HF * dbt[m] - QT * rt[m]));
            bltb[m] = -ib4 * ketb_t * (akv[m] + HF * rv[m]);
            aktb[m] = HF * ib4 * ketb_t * rv[m];
            bjtb[m] = -ib4 * ketb_t * (aiv[m] + HF * rv[m]);
            aitb[m] = HF * ib4 * ketb_t * rv[m];
            rtb[m] = HF * ib4 * ketb_t * rv[m];
        }
        for (int m = 0; m < 3; m++) {
            const REAL p0 = pbar[3 * m], p1 = pbar[3 * m + 1], p2 = pbar[3 * m + 2];
            akvb[m] += p0 * aktb[0] + p1 * aktb[1] + p2 * aktb[2];
            blvb[m] += p0 * bltb[0] + p1 * bltb[1] + p2 * bltb[2];
            aivb[m] += p0 * aitb[0] + p1 * aitb[1] + p2 * aitb[2];
            bjvb[m] += p0 * bjtb[0] + p1 * bjtb[1] + p2 * bjtb[2];
            rvb[m] += p0 * rtb[0] + p1 * rtb[1] + p2 * rtb[2];
            for (int n = 0; n < 3; n++)
                acc[ACC_PB + 3 * m + n] += akv[m] * aktb[n] + blv[m] * bltb[n] + aiv[m] * aitb[n] +
                                           bjv[m] * bjtb[n] + rv[m] * rtb[n];
        }
        // J functionals and w back to ov and dm2
        REAL ovb = wb * w_int / ov, dm2b = wb * w_int * con[7];
        for (int f = 0; f < 11; f++) {
            ovb += Jb[f] * P[f];
            dm2b += Jb[f] * ov * con[8] *
                    (c[4 * f + 1] + t * (TWO * c[4 * f + 2] + t * REAL(3) * c[4 * f + 3]));
        }
        acc[ACC_B + I * NA + K] += ovb * b_jl;
        acc[ACC_B + J * NA + L] += ovb * b_ik;
        for (int m = 0; m < 3; m++) {
            cmb[m] += akvb[m] + blvb[m] + aivb[m] + bjvb[m];
            const REAL dmb = HF * (TWO * dm[m] * dm2b + HF * rvb[m]);   // d/d(dm) times d(dm)/d(point) = 1/2
            acc[ACC_V + K * 3 + m] += dmb - akvb[m];
            acc[ACC_V + L * 3 + m] += -dmb - blvb[m];
            acc[ACC_U + I * 3 + m] += dmb - aivb[m];
            acc[ACC_U + J * 3 + m] += -dmb - bjvb[m];
        }
    }
    acc[ACC_DF] += QT * hb2 * s_box;
    acc[ACC_DT] += QT * hb2 * s_box_t;
    acc[ACC_E] += energy + QT * hb2 * (sc[1] * s_box + sc[2] * s_box_t);

    if (s_raw > 0 && s_raw < REAL(3.6) && u_hp + u_hn > REAL(1e-12)) uhpb += r_sig * slb, uhnb += r_sig * slb;
    const REAL ubr[3] = {ub0 + HF * (uhpb + uhnb), ub1 + HF * uhpb, ub2 + HF * uhnb};

    // x and u back to T and G; T = K o B back to B and the distances (the exponentials are recomputed)
    for (int m = 0; m < NA; m++) {
        REAL H[2][3];
        const REAL gk = gm[m * NA + kk], gl = gm[m * NA + ll];
        REAL gkb = 0, glb = 0;
        for (int p = 0; p < 2; p++)
            for (int c = 0; c < 3; c++) {
                H[p][c] = xb[c][p][0] * gk + xb[c][p][1] * gl;
                gkb += xb[c][p][0] * y[p][c][m];
                glb += xb[c][p][1] * y[p][c][m];
            }
        acc[ACC_G + m * NA + kk] += gkb;
        acc[ACC_G + m * NA + ll] += glb;
        const REAL hx = cm[0] - HF * pts[3 * m], hy = cm[1] - HF * pts[3 * m + 1], hz = cm[2] - HF * pts[3 * m + 2];
        REAL ux = 0, uy = 0, uz = 0;
        for (int n = 0; n < NA; n++) {
            const REAL dx = hx - HF * v[3 * n], dy = hy - HF * v[3 * n + 1], dz = hz - HF * v[3 * n + 2];
            const REAL d2 = dx * dx + dy * dy + dz * dz;
            REAL ex[5], k0 = 0, k1 = 0, k2 = 0;
            for (int a = 0; a < 5; a++) {
                ex[a] = EXP(d2 * rate3[a]);
                k0 += ex[a] * chan[3 * a];
                k1 += ex[a] * chan[3 * a + 1];
                k2 += ex[a] * chan[3 * a + 2];
            }
            const REAL bv = B[m * NA + n], gv_ = gm[m * NA + n], ga = gm[i * NA + n], gb = gm[jj * NA + n];
            const REAL tb0 = gv_ * ubr[0] + ga * H[0][0] + gb * H[1][0];
            const REAL tb1 = gv_ * ubr[1] + ga * H[0][1] + gb * H[1][1];
            const REAL tb2 = gv_ * ubr[2] + ga * H[0][2] + gb * H[1][2];
            const REAL T0 = k0 * bv, T1 = k1 * bv, T2 = k2 * bv;
            acc[ACC_G + m * NA + n] += T0 * ubr[0] + T1 * ubr[1] + T2 * ubr[2];
            acc[ACC_G + i * NA + n] += T0 * H[0][0] + T1 * H[0][1] + T2 * H[0][2];
            acc[ACC_G + jj * NA + n] += T0 * H[1][0] + T1 * H[1][1] + T2 * H[1][2];
            acc[ACC_B + m * NA + n] += tb0 * k0 + tb1 * k1 + tb2 * k2;
            REAL d2b = 0;
            for (int a = 0; a < 5; a++)
                d2b += ex[a] * rate3[a] * (tb0 * chan[3 * a] + tb1 * chan[3 * a + 1] + tb2 * chan[3 * a + 2]);
            d2b *= TWO * bv;
            const REAL ddx = dx * d2b, ddy = dy * d2b, ddz = dz * d2b;
            ux += ddx, uy += ddy, uz += ddz;
            acc[ACC_V + 3 * n] -= HF * ddx;
            acc[ACC_V + 3 * n + 1] -= HF * ddy;
            acc[ACC_V + 3 * n + 2] -= HF * ddz;
        }
        cmb[0] += ux, cmb[1] += uy, cmb[2] += uz;
        acc[ACC_U + 3 * m] -= HF * ux;
        acc[ACC_U + 3 * m + 1] -= HF * uy;
        acc[ACC_U + 3 * m + 2] -= HF * uz;
    }
    for (int m = 0; m < 3; m++) {
        const REAL q = QT * cmb[m];
        acc[ACC_U + i * 3 + m] += q;
        acc[ACC_U + jj * 3 + m] += q;
        acc[ACC_V + kk * 3 + m] += q;
        acc[ACC_V + ll * 3 + m] += q;
    }
}

// out = A B
INLINE void mat_mul(const THREAD REAL A[NA][NA], const THREAD REAL Bm[NA][NA], THREAD REAL out[NA][NA]) {
    for (int a = 0; a < NA; a++)
        for (int c = 0; c < NA; c++) {
            REAL t = 0;
            for (int d = 0; d < NA; d++) t += A[a][d] * Bm[d][c];
            out[a][c] = t;
        }
}

// Adjoint of s = scale * sum Gm o 0.5 (A raw + raw A^T), with A a configuration matrix.
INLINE void back_fro_sym(REAL scale, const THREAD REAL Gm[NA][NA], const G REAL *A, const THREAD REAL raw[NA][NA],
                         THREAD REAL Gmb[NA][NA], THREAD REAL rawb[NA][NA], G REAL *Ab) {
    const REAL h = REAL(0.5) * scale;
    for (int i = 0; i < NA; i++)
        for (int k = 0; k < NA; k++) {
            REAL g = 0, r = 0, a = 0;
            for (int q = 0; q < NA; q++) {
                g += A[i * NA + q] * raw[q][k] + raw[i][q] * A[k * NA + q];
                r += A[q * NA + i] * Gm[q][k] + Gm[i][q] * A[q * NA + k];       // (A^T G + G A)_ik
                a += Gm[i][q] * raw[k][q] + Gm[q][i] * raw[q][k];               // (G raw^T + G^T raw)_ik
            }
            Gmb[i][k] += h * g;
            rawb[i][k] = h * r;
            Ab[i * NA + k] = h * a;
        }
}

// The one-body terms: recompute their forward values, then carry every adjoint back to the CFG record.
INLINE void adj_prep(const G REAL *cfg, const G REAL *rm, const G REAL *con, const G REAL *st, const G REAL *acc,
                     G REAL *out) {
    const G REAL *pts = cfg, *A1 = cfg + 3 * NA, *A2 = A1 + NA * NA, *ptan = A2 + NA * NA, *sc = ptan + 9 * NA;
    const G REAL *gB = st, *gG = st + NA * NA, *gv = gG + NA * NA, *pbar = gv + 3 * NA, *tail = pbar + 9;
    const REAL b2 = con[0], hc2 = con[1], mt = con[3];
    const REAL HF = REAL(0.5), QT = REAL(0.25), TWO = REAL(2);
    const REAL P2 = hc2 / (TWO * mt);
    G REAL *gcfg = out + 1, *gpts = gcfg, *gA1 = gcfg + 3 * NA, *gA2 = gA1 + NA * NA, *gptan = gA2 + NA * NA,
           *gsc = gptan + 9 * NA, *Lp = gcfg + CFG_STRIDE;

    REAL v[NA][3], B[NA][NA], Gm[NA][NA], ptv[NA][9];
    REAL Bb[NA][NA], Gmb[NA][NA], ub[NA][3], vb[NA][3], ptvb[NA][9], ptub[NA][9], pbb[9];
    for (int k = 0; k < NA; k++) {
        for (int m = 0; m < 3; m++)
            v[k][m] = gv[3 * k + m], vb[k][m] = acc[ACC_V + 3 * k + m], ub[k][m] = acc[ACC_U + 3 * k + m];
        for (int q = 0; q < 9; q++) ptvb[k][q] = 0, ptub[k][q] = 0;
    }
    for (int i = 0; i < NA; i++)
        for (int k = 0; k < NA; k++) {
            B[i][k] = gB[i * NA + k], Gm[i][k] = gG[i * NA + k];
            Bb[i][k] = acc[ACC_B + i * NA + k], Gmb[i][k] = acc[ACC_G + i * NA + k];
        }
    for (int q = 0; q < 9; q++) pbb[q] = acc[ACC_PB + q];
    for (int c = 0; c < NA; c++)
        for (int m = 0; m < 3; m++)
            for (int n = 0; n < 3; n++) {
                REAL t = 0;
                for (int p = 0; p < 3; p++)
                    for (int q = 0; q < 3; q++) t += rm[m * 3 + p] * ptan[c * 9 + p * 3 + q] * rm[n * 3 + q];
                ptv[c][m * 3 + n] = t;
            }

    // forward values of the momentum terms: vpi, X_m = G raw_m^T, Y_m = G q_m^T
    REAL raw[NA][NA], rawb[NA][NA], X[3][NA][NA], vpi[3], pi_ex = 0, pit_ex = 0;
    for (int m = 0; m < 3; m++) {
        for (int i = 0; i < NA; i++)
            for (int k = 0; k < NA; k++) raw[i][k] = (HF / b2) * (pts[3 * i + m] - v[k][m]) * B[i][k];
        REAL t = 0;
        for (int i = 0; i < NA; i++)
            for (int k = 0; k < NA; k++) t += Gm[i][k] * raw[i][k];
        vpi[m] = t;
        mul_gt(Gm, raw, X[m]);
        for (int i = 0; i < NA; i++)
            for (int k = 0; k < NA; k++) pi_ex += X[m][i][k] * X[m][k][i];
    }
    const REAL f_bar = sc[0], df_cm = sc[1], dt_cm = sc[2];
    const REAL c2 = P2 * (f_bar + df_cm), c3 = dt_cm * P2;
    REAL Xb[NA][NA], Y[NA][NA], q_[NA][NA];
    REAL vpib[3];
    for (int m = 0; m < 3; m++) vpib[m] = c2 * REAL(32) * vpi[m];
    for (int m = 0; m < 3; m++) {
        for (int i = 0; i < NA; i++)
            for (int k = 0; k < NA; k++) {
                REAL s = 0;
                for (int n = 0; n < 3; n++) s += (pts[3 * i + n] - v[k][n]) * pbar[3 * n + m];
                q_[i][k] = (HF / b2) * s * B[i][k];
            }
        mul_gt(Gm, q_, Y);
        for (int i = 0; i < NA; i++)
            for (int k = 0; k < NA; k++) pit_ex += Y[i][k] * X[m][k][i];
        // Y_bar = -4 c3 X^T;  X_bar = -8 c2 X^T - 4 c3 Y^T
        for (int a = 0; a < NA; a++)
            for (int c = 0; c < NA; c++) {
                Xb[a][c] = -REAL(8) * c2 * X[m][c][a] - REAL(4) * c3 * Y[c][a];
                rawb[a][c] = -REAL(4) * c3 * X[m][c][a];                       // Y_bar, held here
            }
        // Y = G q^T: G_bar += Y_bar q; q_bar = Y_bar^T G
        mat_mul(rawb, q_, raw);
        for (int a = 0; a < NA; a++)
            for (int c = 0; c < NA; c++) Gmb[a][c] += raw[a][c];
        for (int i = 0; i < NA; i++)
            for (int k = 0; k < NA; k++) {
                REAL t = 0;
                for (int a = 0; a < NA; a++) t += rawb[a][i] * Gm[a][k];       // (Y_bar^T G)_ik
                const REAL z0 = pts[3 * i] - v[k][0], z1 = pts[3 * i + 1] - v[k][1], z2 = pts[3 * i + 2] - v[k][2];
                const REAL s = z0 * pbar[m] + z1 * pbar[3 + m] + z2 * pbar[6 + m];
                const REAL w = t * (HF / b2);
                Bb[i][k] += w * s;
                for (int n = 0; n < 3; n++) {
                    ub[i][n] += w * pbar[3 * n + m] * B[i][k];
                    vb[k][n] -= w * pbar[3 * n + m] * B[i][k];
                }
                pbb[m] += w * z0 * B[i][k];
                pbb[3 + m] += w * z1 * B[i][k];
                pbb[6 + m] += w * z2 * B[i][k];
            }
        // X = G raw_m^T: G_bar += X_bar raw_m; raw_bar = X_bar^T G
        for (int i = 0; i < NA; i++)
            for (int k = 0; k < NA; k++) raw[i][k] = (HF / b2) * (pts[3 * i + m] - v[k][m]) * B[i][k];
        mat_mul(Xb, raw, q_);
        for (int a = 0; a < NA; a++)
            for (int c = 0; c < NA; c++) Gmb[a][c] += q_[a][c];
        for (int i = 0; i < NA; i++)
            for (int k = 0; k < NA; k++) {
                REAL t = 0;
                for (int a = 0; a < NA; a++) t += Xb[a][i] * Gm[a][k];
                rawb[i][k] = t;
            }
        // vpi_bar needs all of pit_ex's neighbours but not Y: add its dt part now that vpi is complete
        REAL vm = vpib[m];
        for (int n = 0; n < 3; n++) vm += REAL(16) * c3 * vpi[n] * (pbar[3 * n + m] + pbar[3 * m + n]);
        for (int i = 0; i < NA; i++)
            for (int k = 0; k < NA; k++) {
                Gmb[i][k] += vm * raw[i][k];
                const REAL w = (rawb[i][k] + vm * Gm[i][k]) * (HF / b2);
                Bb[i][k] += w * (pts[3 * i + m] - v[k][m]);
                ub[i][m] += w * B[i][k];
                vb[k][m] -= w * B[i][k];
            }
    }
    REAL vpbar = 0;
    for (int n = 0; n < 3; n++) vpbar += vpi[n] * (vpi[0] * pbar[n] + vpi[1] * pbar[3 + n] + vpi[2] * pbar[6 + n]);
    for (int m = 0; m < 3; m++)
        for (int n = 0; n < 3; n++) pbb[3 * m + n] += REAL(16) * c3 * vpi[n] * vpi[m];
    const REAL fbar_b = P2 * (REAL(16) * (vpi[0] * vpi[0] + vpi[1] * vpi[1] + vpi[2] * vpi[2]) - REAL(4) * pi_ex);
    gsc[0] = fbar_b;
    gsc[1] = fbar_b + acc[ACC_DF];
    gsc[2] = P2 * (REAL(16) * vpbar - REAL(4) * pit_ex) + acc[ACC_DT];

    // surface tangential term: forward raw, then back
    for (int i = 0; i < NA; i++)
        for (int k = 0; k < NA; k++) {
            REAL tr = 0, quad = 0;
            for (int m = 0; m < 3; m++) {
                const REAL zm = pts[3 * i + m] - v[k][m];
                for (int n = 0; n < 3; n++) {
                    const REAL pt = HF * (ptan[i * 9 + m * 3 + n] + ptv[k][m * 3 + n]);
                    quad += zm * pt * (pts[3 * i + n] - v[k][n]);
                    if (m == n) tr += pt;
                }
            }
            raw[i][k] = B[i][k] * (HF * tr / b2 - quad / (REAL(4) * b2 * b2));
        }
    back_fro_sym(TWO * hc2, Gm, A2, raw, Gmb, rawb, gA2);
    for (int i = 0; i < NA; i++)
        for (int k = 0; k < NA; k++) {
            REAL z[3], Pt[9], tr, quad = 0;
            for (int m = 0; m < 3; m++) z[m] = pts[3 * i + m] - v[k][m];
            for (int q = 0; q < 9; q++) Pt[q] = HF * (ptan[i * 9 + q] + ptv[k][q]);
            tr = Pt[0] + Pt[4] + Pt[8];
            for (int m = 0; m < 3; m++)
                for (int n = 0; n < 3; n++) quad += z[m] * Pt[3 * m + n] * z[n];
            const REAL r = rawb[i][k], bik = B[i][k];
            Bb[i][k] += r * (HF * tr / b2 - quad / (REAL(4) * b2 * b2));
            const REAL trb = r * bik * HF / b2, quadb = -r * bik / (REAL(4) * b2 * b2);
            for (int m = 0; m < 3; m++) {
                REAL zb = 0;
                for (int n = 0; n < 3; n++) {
                    const REAL ptb = quadb * z[m] * z[n] + (m == n ? trb : REAL(0));
                    ptub[i][3 * m + n] += HF * ptb;
                    ptvb[k][3 * m + n] += HF * ptb;
                    zb += quadb * (Pt[3 * m + n] + Pt[3 * n + m]) * z[n];
                }
                ub[i][m] += zb;
                vb[k][m] -= zb;
            }
        }
    // t1
    for (int i = 0; i < NA; i++)
        for (int k = 0; k < NA; k++) {
            REAL d2 = 0;
            for (int m = 0; m < 3; m++) d2 += (pts[3 * i + m] - v[k][m]) * (pts[3 * i + m] - v[k][m]);
            raw[i][k] = B[i][k] * (REAL(1.5) / b2 - d2 / (REAL(4) * b2 * b2));
        }
    back_fro_sym(TWO * hc2, Gm, A1, raw, Gmb, rawb, gA1);
    for (int i = 0; i < NA; i++)
        for (int k = 0; k < NA; k++) {
            REAL d2 = 0;
            for (int m = 0; m < 3; m++) d2 += (pts[3 * i + m] - v[k][m]) * (pts[3 * i + m] - v[k][m]);
            Bb[i][k] += rawb[i][k] * (REAL(1.5) / b2 - d2 / (REAL(4) * b2 * b2));
            const REAL d2b = -rawb[i][k] * B[i][k] / (REAL(4) * b2 * b2);
            for (int m = 0; m < 3; m++) {
                const REAL w = TWO * (pts[3 * i + m] - v[k][m]) * d2b;
                ub[i][m] += w;
                vb[k][m] -= w;
            }
        }
    // pbar
    for (int i = 0; i < NA; i++)
        for (int q = 0; q < 9; q++) {
            ptub[i][q] += HF * pbb[q] / REAL(NA);
            ptvb[i][q] += HF * pbb[q] / REAL(NA);
        }
    // G = B^-T: B_bar -= G G_bar^T G
    for (int a = 0; a < NA; a++)
        for (int c = 0; c < NA; c++) {
            REAL t = 0;
            for (int d = 0; d < NA; d++) t += Gm[a][d] * Gmb[c][d];
            X[0][a][c] = t;
        }
    mat_mul(X[0], Gm, X[1]);
    for (int a = 0; a < NA; a++)
        for (int c = 0; c < NA; c++) Bb[a][c] -= X[1][a][c];
    // B = exp(-|u - v|^2 / 4 b^2); also L = d(4 logdet)/dpts, whose B_bar is 4 G
    REAL Lu[NA][3], Lv[NA][3];
    for (int i = 0; i < NA; i++)
        for (int m = 0; m < 3; m++) Lu[i][m] = 0, Lv[i][m] = 0;
    for (int i = 0; i < NA; i++)
        for (int k = 0; k < NA; k++) {
            const REAL w = -QT / b2 * B[i][k] * TWO;
            for (int m = 0; m < 3; m++) {
                const REAL z = pts[3 * i + m] - v[k][m];
                ub[i][m] += Bb[i][k] * w * z;
                vb[k][m] -= Bb[i][k] * w * z;
                Lu[i][m] += REAL(4) * Gm[i][k] * w * z;
                Lv[k][m] -= REAL(4) * Gm[i][k] * w * z;
            }
        }
    // v = R pts and ptv = R ptan R^T
    for (int k = 0; k < NA; k++) {
        for (int c = 0; c < 3; c++) {
            REAL t = ub[k][c], l = Lu[k][c];
            for (int m = 0; m < 3; m++) t += vb[k][m] * rm[m * 3 + c], l += Lv[k][m] * rm[m * 3 + c];
            gpts[3 * k + c] = t;
            Lp[3 * k + c] = l;
        }
        for (int p = 0; p < 3; p++)
            for (int q = 0; q < 3; q++) {
                REAL t = ptub[k][3 * p + q];
                for (int m = 0; m < 3; m++)
                    for (int n = 0; n < 3; n++) t += rm[m * 3 + p] * ptvb[k][m * 3 + n] * rm[n * 3 + q];
                gptan[k * 9 + p * 3 + q] = t;
            }
    }
    out[0] = tail[1] + acc[ACC_E];
}
