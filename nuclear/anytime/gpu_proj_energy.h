// Batched M05 O(3) projection energy (H_C3 and H_LOCV4) for diagonal configurations; one body for CUDA and Metal.
// Physics: upstream 03af72a (B. T. Bair-Mosheh), following proto/m05core.ilk/impl/c99/_vec.h. Arrangement ours:
//  * every orbital-basis contraction is rewritten in the raw Gaussian basis with G = B^-T. The orthonormaliser c
//    only enters two per-configuration matrices A1, A2 (built on the host in double);
//  * the 28-Gaussian potential sums cancel ~4000-fold, so they are tabulated on the host in double as cubic
//    pieces in dm^2 (FP32 cannot sum them directly);
//  * one thread handles one (rotation, pair-of-pairs centre) and keeps no per-thread matrices.
//
// CFG record (per configuration): pts[NA*3], A1[NA*NA], A2[NA*NA], ptan[NA*9], f_bar, df_cm, dt_cm.
// ST record (per configuration x rotation): B[NA*NA], G[NA*NA], ptsv[NA*3], pbar[9], logdet, base, r2.
// CON: b2, hc2, hb2_2m0, m_tot, coul_3b, r_sig, den_co_pref, co_rate, 1/step, nint, rate3[5], chan[5][3],
//      then table[nint][11][4].

#define CFG_STRIDE (NA * 3 + 2 * NA * NA + NA * 9 + 3)
#define ST_STRIDE (2 * NA * NA + NA * 3 + 12)
#define CON_TAB 30
#define NPAIR (NA * (NA + 1) / 2)
#define NCENTRE (NPAIR * NPAIR)

INLINE REAL fro_sym(const THREAD REAL Gm[NA][NA], const G REAL *A, const THREAD REAL raw[NA][NA]) {
    // sum G o 0.5 (A raw + raw A^T)
    REAL s = 0;
    for (int i = 0; i < NA; i++)
        for (int k = 0; k < NA; k++) {
            REAL t = 0;
            for (int q = 0; q < NA; q++) t += A[i * NA + q] * raw[q][k] + raw[i][q] * A[k * NA + q];
            s += Gm[i][k] * (REAL(0.5) * t);
        }
    return s;
}

// out = Gm raw^T
INLINE void mul_gt(const THREAD REAL Gm[NA][NA], const THREAD REAL raw[NA][NA], THREAD REAL out[NA][NA]) {
    for (int a = 0; a < NA; a++)
        for (int c = 0; c < NA; c++) {
            REAL t = 0;
            for (int d = 0; d < NA; d++) t += Gm[a][d] * raw[c][d];
            out[a][c] = t;
        }
}

INLINE void en_prep(const G REAL *cfg, const G REAL *rm, const G REAL *con, G REAL *st) {
    const G REAL *pts = cfg, *A1 = cfg + 3 * NA, *A2 = A1 + NA * NA, *ptan = A2 + NA * NA, *sc = ptan + 9 * NA;
    const REAL b2 = con[0], hc2 = con[1], mt = con[3];
    const REAL inv4b2 = REAL(0.25) / b2;
    G REAL *gB = st, *gG = st + NA * NA, *gv = gG + NA * NA, *gp = gv + 3 * NA, *tail = gp + 9;
    REAL v[NA][3], B[NA][NA], a[NA][NA], Gm[NA][NA];
    for (int k = 0; k < NA; k++)
        for (int m = 0; m < 3; m++) {
            v[k][m] = rm[3 * m] * pts[3 * k] + rm[3 * m + 1] * pts[3 * k + 1] + rm[3 * m + 2] * pts[3 * k + 2];
            gv[3 * k + m] = v[k][m];
        }
    for (int i = 0; i < NA; i++)
        for (int k = 0; k < NA; k++) {
            REAL d2 = 0;
            for (int m = 0; m < 3; m++) {
                REAL d = pts[3 * i + m] - v[k][m];
                d2 += d * d;
            }
            B[i][k] = EXP(-d2 * inv4b2);
            a[i][k] = B[i][k];
            Gm[i][k] = REAL(i == k);
            gB[i * NA + k] = B[i][k];
        }
    // Gauss-Jordan with partial pivoting: a -> I, Gm -> B^-1
    REAL logdet = 0;
    for (int k = 0; k < NA; k++) {
        int piv = k;
        REAL best = FABS(a[k][k]);
        for (int i = k + 1; i < NA; i++)
            if (FABS(a[i][k]) > best) best = FABS(a[i][k]), piv = i;
        if (best == REAL(0)) {
            tail[0] = REAL(-1e30), tail[1] = 0, tail[2] = 0;
            return;
        }
        if (piv != k)
            for (int j = 0; j < NA; j++) {
                REAL t = a[k][j]; a[k][j] = a[piv][j]; a[piv][j] = t;
                t = Gm[k][j]; Gm[k][j] = Gm[piv][j]; Gm[piv][j] = t;
            }
        logdet += LOG(best);
        REAL inv = REAL(1) / a[k][k];
        for (int j = 0; j < NA; j++) a[k][j] *= inv, Gm[k][j] *= inv;
        for (int i = 0; i < NA; i++) {
            if (i == k) continue;
            REAL f = a[i][k];
            for (int j = 0; j < NA; j++) a[i][j] -= f * a[k][j], Gm[i][j] -= f * Gm[k][j];
        }
    }
    for (int i = 0; i < NA; i++)          // G = B^-T
        for (int k = i + 1; k < NA; k++) {
            REAL t = Gm[i][k]; Gm[i][k] = Gm[k][i]; Gm[k][i] = t;
        }
    for (int i = 0; i < NA; i++)
        for (int k = 0; k < NA; k++) gG[i * NA + k] = Gm[i][k];

    REAL raw[NA][NA], X[NA][NA];
    // kinetic t1 and the one-body radius
    REAL r2 = 0;
    for (int i = 0; i < NA; i++)
        for (int k = 0; k < NA; k++) {
            REAL d2 = 0, s2 = 0;
            for (int m = 0; m < 3; m++) {
                REAL d = pts[3 * i + m] - v[k][m], s = pts[3 * i + m] + v[k][m];
                d2 += d * d;
                s2 += s * s;
            }
            raw[i][k] = B[i][k] * (REAL(1.5) / b2 - d2 / (REAL(4) * b2 * b2));
            r2 += Gm[i][k] * B[i][k] * (REAL(0.25) * s2 + REAL(1.5) * b2);
        }
    REAL t1 = REAL(2) * hc2 * fro_sym(Gm, A1, raw);
    // pbar and the rotated surface projectors
    REAL ptv[NA][9], pbar[9];
    for (int c = 0; c < NA; c++)
        for (int m = 0; m < 3; m++)
            for (int n = 0; n < 3; n++) {
                REAL t = 0;
                for (int p = 0; p < 3; p++)
                    for (int q = 0; q < 3; q++) t += rm[m * 3 + p] * ptan[c * 9 + p * 3 + q] * rm[n * 3 + q];
                ptv[c][m * 3 + n] = t;
            }
    for (int q = 0; q < 9; q++) {
        REAL x = 0, y = 0;
        for (int i = 0; i < NA; i++) x += ptan[i * 9 + q], y += ptv[i][q];
        pbar[q] = REAL(0.5) * (x / REAL(NA) + y / REAL(NA));
        gp[q] = pbar[q];
    }
    // momentum terms: raw_m = (0.5/b^2) (u_i - v_k)_m B_ik
    REAL vpi[3], pi_ex = 0, pit_ex = 0;
    for (int m = 0; m < 3; m++) {
        for (int i = 0; i < NA; i++)
            for (int k = 0; k < NA; k++) raw[i][k] = (REAL(0.5) / b2) * (pts[3 * i + m] - v[k][m]) * B[i][k];
        REAL t = 0;
        for (int i = 0; i < NA; i++)
            for (int k = 0; k < NA; k++) t += Gm[i][k] * raw[i][k];
        vpi[m] = t;
        mul_gt(Gm, raw, X);
        for (int i = 0; i < NA; i++)
            for (int k = 0; k < NA; k++) pi_ex += X[i][k] * X[k][i];
        REAL q[NA][NA], Y[NA][NA];
        for (int i = 0; i < NA; i++)
            for (int k = 0; k < NA; k++) {
                REAL d0 = pts[3 * i] - v[k][0], d1 = pts[3 * i + 1] - v[k][1], d2_ = pts[3 * i + 2] - v[k][2];
                q[i][k] = (REAL(0.5) / b2) * (d0 * pbar[m] + d1 * pbar[3 + m] + d2_ * pbar[6 + m]) * B[i][k];
            }
        mul_gt(Gm, q, Y);
        for (int i = 0; i < NA; i++)
            for (int k = 0; k < NA; k++) pit_ex += Y[i][k] * X[k][i];
    }
    REAL f_bar = sc[0], df_cm = sc[1], dt_cm = sc[2];
    REAL t2 = (hc2 / (REAL(2) * mt)) * (f_bar + df_cm) *
              (REAL(16) * (vpi[0] * vpi[0] + vpi[1] * vpi[1] + vpi[2] * vpi[2]) - REAL(4) * pi_ex);
    // surface tangential kinetic term
    for (int i = 0; i < NA; i++)
        for (int k = 0; k < NA; k++) {
            REAL tr = 0, quad = 0;
            for (int m = 0; m < 3; m++) {
                REAL zm = pts[3 * i + m] - v[k][m];
                for (int n = 0; n < 3; n++) {
                    REAL pt = REAL(0.5) * (ptan[i * 9 + m * 3 + n] + ptv[k][m * 3 + n]);
                    quad += zm * pt * (pts[3 * i + n] - v[k][n]);
                    if (m == n) tr += pt;
                }
            }
            raw[i][k] = B[i][k] * (REAL(0.5) * tr / b2 - quad / (REAL(4) * b2 * b2));
        }
    REAL dt_tan = REAL(2) * hc2 * fro_sym(Gm, A2, raw);
    REAL vpbar = 0;
    for (int n = 0; n < 3; n++) vpbar += vpi[n] * (vpi[0] * pbar[n] + vpi[1] * pbar[3 + n] + vpi[2] * pbar[6 + n]);
    dt_tan += dt_cm * (hc2 / (REAL(2) * mt)) * (REAL(16) * vpbar - REAL(4) * pit_ex);
    tail[0] = logdet;
    tail[1] = t1 + t2 + dt_tan;
    tail[2] = r2 / REAL(NA) - REAL(1.5) * b2 / REAL(4 * NA);
}

INLINE void pair_of(int p, THREAD int *i, THREAD int *j) {
    int a = 0, left = NA;
    while (p >= left) p -= left, left--, a++;
    *i = a;
    *j = a + p;
}

// Contribution of one centre {i,jj} x {kk,ll} (its up to four ordered quadruples) to H_C3 and H_LOCV4.
INLINE void en_centre(const G REAL *cfg, const G REAL *st, const G REAL *con, int centre, THREAD REAL *out) {
    const G REAL *pts = cfg, *sc = cfg + 3 * NA + 2 * NA * NA + 9 * NA;
    const G REAL *B = st, *gm = st + NA * NA, *v = gm + NA * NA, *pbar = v + 3 * NA;
    const REAL b2 = con[0], hb2 = con[2], coul3 = con[4], r_sig = con[5];
    const REAL inv_b4 = REAL(1) / (b2 * b2);
    const G REAL *rate3 = con + 10, *chan = con + 15, *tab = con + CON_TAB;
    out[0] = 0;
    out[1] = 0;
    int i, jj, kk, ll;
    pair_of(centre / NPAIR, &i, &jj);
    pair_of(centre % NPAIR, &kk, &ll);

    int ri[4], rj[4], rk[4], rl[4], nr = 0;
    REAL rov[4];
#define ROW(I, J, K, L)                                     \
    do {                                                    \
        REAL ov_ = B[(I) * NA + (K)] * B[(J) * NA + (L)];   \
        if (ov_ > REAL(1e-5)) {                             \
            ri[nr] = (I), rj[nr] = (J), rk[nr] = (K), rl[nr] = (L); \
            rov[nr] = ov_;                                  \
            nr++;                                           \
        }                                                   \
    } while (0)
    ROW(i, jj, kk, ll);
    if (i != jj) ROW(jj, i, kk, ll);
    if (kk != ll) ROW(i, jj, ll, kk);
    if (i != jj && kk != ll) ROW(jj, i, ll, kk);
#undef ROW
    if (!nr) return;
    REAL cm[3];
    for (int m = 0; m < 3; m++)
        cm[m] = REAL(0.25) * ((pts[i * 3 + m] + pts[jj * 3 + m]) + (v[kk * 3 + m] + v[ll * 3 + m]));

    REAL u0 = 0, u1 = 0, u2 = 0;
    REAL x[3][2][2];
    for (int c = 0; c < 3; c++)
        for (int p = 0; p < 2; p++) x[c][p][0] = 0, x[c][p][1] = 0;
    for (int m = 0; m < NA; m++) {
        REAL ya0 = 0, ya1 = 0, ya2 = 0, yb0 = 0, yb1 = 0, yb2 = 0;
        REAL hx = cm[0] - REAL(0.5) * pts[3 * m], hy = cm[1] - REAL(0.5) * pts[3 * m + 1],
             hz = cm[2] - REAL(0.5) * pts[3 * m + 2];
        for (int n = 0; n < NA; n++) {
            REAL dx = hx - REAL(0.5) * v[3 * n], dy = hy - REAL(0.5) * v[3 * n + 1], dz = hz - REAL(0.5) * v[3 * n + 2];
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
        REAL gk = gm[m * NA + kk], gl = gm[m * NA + ll];
        x[0][0][0] += ya0 * gk, x[1][0][0] += ya1 * gk, x[2][0][0] += ya2 * gk;
        x[0][1][0] += yb0 * gk, x[1][1][0] += yb1 * gk, x[2][1][0] += yb2 * gk;
        x[0][0][1] += ya0 * gl, x[1][0][1] += ya1 * gl, x[2][0][1] += ya2 * gl;
        x[0][1][1] += yb0 * gl, x[1][1][1] += yb1 * gl, x[2][1][1] += yb2 * gl;
    }
    const REAL u_hp = REAL(0.5) * (u1 + u0), u_hn = REAL(0.5) * (u2 + u0);
    REAL s_loc = r_sig * FMAX(u_hp + u_hn, REAL(1e-12));
    s_loc = s_loc < 0 ? REAL(0) : (s_loc > REAL(3.6) ? REAL(3.6) : s_loc);

    REAL s_box = 0, s_box_t = 0, common = 0, v_c3 = 0, v_locv = 0;
    const int nint = (int)con[9];
    REAL jv[2][11], wv[2];
    int have[2] = {0, 0};
    for (int r = 0; r < nr; r++) {
        int I = ri[r], J = rj[r], K = rk[r], L = rl[r];
        int ai = (I == i) ? 0 : 1, aj = 1 - ai;
        int bk = (K == kk) ? 0 : 1, bl = 1 - bk;
        if (i == jj) ai = aj = 0;
        if (kk == ll) bk = bl = 0;
        REAL dm[3], dm2 = 0;
        for (int m = 0; m < 3; m++) {
            dm[m] = REAL(0.5) * (pts[3 * I + m] + v[3 * K + m]) - REAL(0.5) * (pts[3 * J + m] + v[3 * L + m]);
            dm2 += dm[m] * dm[m];
        }
        REAL ov = rov[r];
        int cls = (i == jj || kk == ll) ? 0 : (int)((I == i) != (K == kk));
        if (!have[cls]) {
            REAL s = dm2 * con[8];
            int q = (int)s;
            if (q > nint - 1) q = nint - 1;
            REAL t = s - REAL(q);
            const G REAL *c = tab + (size_t)q * 44;
            for (int f = 0; f < 11; f++)
                jv[cls][f] = ov * (c[4 * f] + t * (c[4 * f + 1] + t * (c[4 * f + 2] + t * c[4 * f + 3])));
            wv[cls] = ov * con[6] * EXP(con[7] * dm2);
            have[cls] = 1;
        }

        REAL g_ik = gm[I * NA + K], g_jl = gm[J * NA + L], g_il = gm[I * NA + L], g_jk = gm[J * NA + K];
        REAL c_dir = g_ik * g_jl, c_exc = g_il * g_jk;
        REAL cev = REAL(0.5) * (c_dir + c_exc), cod = REAL(0.5) * (c_dir - c_exc);

        REAL w_int = wv[cls];
        REAL rv[3], akv[3], blv[3], aiv[3], bjv[3];
        for (int m = 0; m < 3; m++) {
            rv[m] = REAL(0.5) * dm[m];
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
#define D3(p, q) ((p)[0] * (q)[0] + (p)[1] * (q)[1] + (p)[2] * (q)[2])
        REAL rm2 = D3(rv, rv), rmt2 = D3(rv, rt);
        REAL dka[3], dbr[3], dkt[3], dbt[3];
        for (int m = 0; m < 3; m++) {
            dka[m] = blv[m] - akv[m];
            dbr[m] = bjv[m] - aiv[m];
            dkt[m] = blt[m] - akt[m];
            dbt[m] = bjt[m] - ait[m];
        }
        const REAL HF = REAL(0.5), QT = REAL(0.25);
        REAL ket = -inv_b4 * (D3(akv, blv) + HF * D3(dka, rv) - QT * rm2);
        REAL bra = -inv_b4 * (D3(aiv, bjv) + HF * D3(dbr, rv) - QT * rm2);
        REAL ket_t = -inv_b4 * (D3(akv, blt) + HF * D3(dkt, rv) - QT * rmt2);
        REAL bra_t = -inv_b4 * (D3(aiv, bjt) + HF * D3(dbt, rv) - QT * rmt2);
#undef D3
        REAL c_box = REAL(16) * c_dir - REAL(4) * c_exc;
        s_box += c_box * HF * (ket + bra) * w_int;
        s_box_t += c_box * HF * (ket_t + bra_t) * w_int;

        const THREAD REAL *J_ = jv[cls];
        common += cev * J_[0] + cod * J_[1];

        REAL x0_ik = x[0][ai][bk], x1_ik = x[1][ai][bk], x2_ik = x[2][ai][bk];
        REAL x0_jl = x[0][aj][bl], x1_jl = x[1][aj][bl], x2_jl = x[2][aj][bl];
        REAL x0_il = x[0][ai][bl], x1_il = x[1][ai][bl], x2_il = x[2][ai][bl];
        REAL x0_jk = x[0][aj][bk], x1_jk = x[1][aj][bk], x2_jk = x[2][aj][bk];
        REAL cof_ppp = REAL(2) * cev * u1 - HF * (g_jl * x1_ik + g_ik * x1_jl + g_jk * x1_il + g_il * x1_jk);
        REAL cof_nnn = REAL(2) * cev * u2 - HF * (g_jl * x2_ik + g_ik * x2_jl + g_jk * x2_il + g_il * x2_jk);
        REAL hp_ik = REAL(2) * g_ik * u_hp - HF * (x1_ik + x0_ik);
        REAL hp_il = REAL(2) * g_il * u_hp - HF * (x1_il + x0_il);
        REAL hn_jl = REAL(2) * g_jl * u_hn - HF * (x2_jl + x0_jl);
        REAL hn_jk = REAL(2) * g_jk * u_hn - HF * (x2_jk + x0_jk);
        REAL cof3 = HF * (hp_ik * g_jl + g_ik * hn_jl + hp_il * g_jk + g_il * hn_jk);

        common += cev * (REAL(2) * u0) * (J_[2] + coul3 * J_[3]);
        common += REAL(3) * cod * (REAL(2) * u0) * (coul3 * J_[3]);
        common += cof_ppp * (J_[4] + HF * coul3 * J_[3]);
        common += cof_nnn * J_[5];
        v_c3 += cof3 * J_[6];
        REAL sec = J_[7] + s_loc * J_[8] + (s_loc * s_loc) * J_[9] + (s_loc * s_loc * s_loc) * J_[10];
        v_locv += cof3 * (r_sig * sec);
    }
    common += REAL(0.25) * hb2 * (sc[1] * s_box + sc[2] * s_box_t);
    out[0] = common + v_c3;
    out[1] = common + v_locv;
}
