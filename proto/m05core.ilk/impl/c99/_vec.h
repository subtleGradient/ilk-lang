/* m05core: the vector part of the kernel. A template: include it after defining
 *   M05_VW    lanes per vector (2: NEON / SSE2; 4: AVX2)
 *   M05_F(x)  the instantiation's name for x
 *   M05_ATTR  a function attribute (the target ISA), or empty
 * It uses GNU C vector extensions (gcc and clang), not intrinsics, so one source serves arm64 and x86-64.
 * Built with -ffp-contract=off: no fused multiply-add.
 *
 * Where it differs from the Python (same sums, different arrangement):
 *   - the pocket matrix K depends on a quadruple (i,j,k,l) only through the centre of {i,j} x {k,l}, so it is
 *     built once per centre (up to 4 quadruples share it);
 *   - Python forms K @ M_exchange (quadruples x na^2 x na^2) and reads 4 entries per row. Here only those entries
 *     are formed, as X = G T^t G with T = K o B;
 *   - the 28-Gaussian sums are contracted with their weight vectors first;
 *   - exp is the 13th-order polynomial below (column vexp checks it), and d^2 is |M - m|^2 directly.
 */
#include "_proj.h"

typedef double M05_F(vd) __attribute__((vector_size(8 * M05_VW), may_alias));
typedef int64_t M05_F(vi) __attribute__((vector_size(8 * M05_VW), may_alias));

#define VD M05_F(vd)
#define VI M05_F(vi)
#define M05_INL static inline __attribute__((always_inline)) M05_ATTR

M05_INL VD M05_F(set1)(double x) {
#if M05_VW == 2
    return (VD){x, x};
#else
    return (VD){x, x, x, x};
#endif
}

M05_INL double M05_F(hsum)(VD x) {
#if M05_VW == 2
    return x[0] + x[1];
#else
    return (x[0] + x[2]) + (x[1] + x[3]);
#endif
}

/* exp(x) for x <= 709; 0 below -708 (no subnormal results). x = k ln2/64 + r, |r| <= ln2/128;
 * exp(x) = 2^(k>>6) * 2^((k&63)/64) * (1 + r + r^2/2 + ... + r^5/120). Truncation error < 4e-17. */
M05_INL VD M05_F(exp)(VD x) {
    const double shift = 6755399441055744.0; /* 1.5 * 2^52: rounds to nearest integer in the low bits */
    const double invln = 92.332482616893656877;                                  /* 64 / ln2 */
    const double lnhi = 6.93147180369123816490e-01 / 64.0, lnlo = 1.90821492927058770002e-10 / 64.0;
    const VD shv = M05_F(set1)(shift);
    VI keep = (VI)(x >= M05_F(set1)(-708.0));
    VD t = x * invln + shift;
    VD kd = t - shift;
    VD r = (x - kd * lnhi) - kd * lnlo;
    VI ki = (VI)t - (VI)shv;
    VI jj = ki & 63;
    VI tab;
    for (int l = 0; l < M05_VW; l++) tab[l] = (int64_t)m05_exp2_64[jj[l]];
    VD sc = (VD)(tab + ((ki - jj) << 46));
    VD r2 = r * r;
    VD p = (0.5 + r * (1.0 / 6.0)) + r2 * (1.0 / 24.0 + r * (1.0 / 120.0));
    VD y = sc + sc * (r + r2 * p);
    return (VD)((VI)y & keep);
}

M05_INL VD M05_F(load)(const double *p) { return *(const VD *)p; }
M05_INL void M05_F(store)(double *p, VD x) { *(VD *)p = x; }

/* dot of two vectors of n lanes (n a multiple of M05_VW, both aligned) */
M05_INL double M05_F(dot)(const double *a, const double *b, long n) {
    VD s = M05_F(set1)(0.0);
    for (long i = 0; i < n; i += M05_VW) s += M05_F(load)(a + i) * M05_F(load)(b + i);
    return M05_F(hsum)(s);
}

/* The 11 Gaussian functionals at squared distance dm2, times ov4. */
M05_INL void M05_F(jfun)(const m05_consts *k, double dm2, double ov4, double *out) {
    double e[M05_NG] __attribute__((aligned(32)));
    for (int g = 0; g < M05_NG; g += M05_VW) M05_F(store)(e + g, M05_F(exp)(M05_F(load)(k->jrate + g) * dm2));
    for (int q = 0; q < M05_NJ; q++) out[q] = ov4 * M05_F(dot)(k->jw[q], e, M05_NG);
}

/* sum(ginv o 0.5 (Fu K + K Fv)) */
M05_INL double M05_F(sym_trace)(int na, const double *ginv, const double *fu, const double *k, const double *fv) {
    double s = 0.0;
    for (int a = 0; a < na; a++)
        for (int c = 0; c < na; c++) {
            double t = 0.0;
            for (int b = 0; b < na; b++) t += fu[a * na + b] * k[b * na + c] + k[a * na + b] * fv[b * na + c];
            s += ginv[a * na + c] * (0.5 * t);
        }
    return s;
}

/* One representative rotation: n_eff and the (unweighted) h_c3, h_locv and r^2 terms. */
static M05_ATTR void M05_F(rep)(void *vctx, long item, void *scratch) {
    m05_repctx *ctx = (m05_repctx *)vctx;
    const m05_job *j = ctx->job;
    const m05_consts *k = ctx->k;
    const int na = (int)j->na;
    const long ls = k->stride_lanes, nl = (long)na * ls;
    const long e = ctx->rep_e[item];
    const double b2 = k->b2, b4 = b2 * b2, inv_b4 = 1.0 / b4;
    const double *rm = j->rm + 9 * e;

    double *sp = (double *)scratch;
    double *mx = sp;      sp += nl;
    double *my = sp;      sp += nl;
    double *mz = sp;      sp += nl;
    double *bl_ = sp;     sp += nl;   /* B in lane layout */
    double *glane = sp;   sp += nl;   /* G[i][n] */
    double *gcol = sp;    sp += nl;   /* G[m][c] stored as gcol[c*ls + m] */
    double *t0 = sp;      sp += nl;
    double *t1 = sp;      sp += nl;
    double *t2 = sp;      sp += nl;
    double *y = sp;       sp += (size_t)6 * ls;   /* vector-aligned: every offset so far is a multiple of ls */
    double *d2m = sp;     sp += (size_t)na * na;
    double *b = sp;       sp += (size_t)na * na;
    double *orb = sp;     sp += (size_t)na * na;
    double *tmp = sp;     sp += (size_t)na * na;
    double *w = sp;       sp += (size_t)na * na;
    double *vv = sp;      sp += (size_t)na * na;
    double *ginv = sp;    sp += (size_t)na * na;
    double *g = sp;       sp += (size_t)na * na;   /* gp_e */
    double *korb = sp;    sp += (size_t)na * na;
    double *raw = sp;     sp += (size_t)na * na;
    double *pi = sp;      sp += (size_t)3 * na * na;
    double *pibar = sp;   sp += (size_t)3 * na * na;
    double *gpt = sp;     sp += (size_t)na * na;
    double *qgt = sp;     sp += (size_t)na * na;
    double *mik = sp;     sp += (size_t)3 * na * na;
    double *ptsv = sp;    sp += (size_t)3 * na;
    double *ptv = sp;     sp += (size_t)9 * na;
    double *s = sp;
    const double *ptsu = j->u.pts;

    m05_geometry(j, e, ptsv, d2m, b);
    m05_congruence(na, j->u.c, b, j->v.c, orb, tmp);
    m05_jacobi(na, orb, w, vv, s);
    /* ginv = (b_orb^-1)^T = sum_c (U S)_c V_c^T / s_c^2 */
    for (int a = 0; a < na; a++)
        for (int c = 0; c < na; c++) {
            double t = 0.0;
            for (int q = 0; q < na; q++) t += w[q * na + a] * vv[q * na + c] / (s[q] * s[q]);
            ginv[a * na + c] = t;
        }
    /* gp_e = c_u ginv c_v^T */
    m05_matmul(na, j->u.c, ginv, tmp);
    for (int i = 0; i < na; i++)
        for (int c = 0; c < na; c++) {
            double t = 0.0;
            for (int q = 0; q < na; q++) t += tmp[i * na + q] * j->v.c[c * na + q];
            g[i * na + c] = t;
        }
    for (int i = 0; i < na; i++)
        for (int c = 0; c < na; c++)
            for (int m = 0; m < 3; m++) mik[(i * na + c) * 3 + m] = 0.5 * (ptsu[i * 3 + m] + ptsv[c * 3 + m]);

    /* kinetic t1 */
    for (int q = 0; q < na * na; q++) raw[q] = b[q] * (1.5 / b2 - d2m[q] / (4.0 * b4));
    m05_congruence(na, j->u.c, raw, j->v.c, korb, tmp);
    const double mt = k->m_tot, mp = j->m_p, mn = j->m_n, hc2 = j->hbar_c * j->hbar_c;
    double t1v = 2.0 * hc2 *
        ((1.0 / (2.0 * mp) - 1.0 / (2.0 * mt)) * M05_F(sym_trace)(na, ginv, j->u.fp, korb, j->v.fp) +
         (1.0 / (2.0 * mn) - 1.0 / (2.0 * mt)) * M05_F(sym_trace)(na, ginv, j->u.fn, korb, j->v.fn) +
         ((0.25 - mp / mt) / (2.0 * mp)) * M05_F(sym_trace)(na, ginv, j->u.dfp, korb, j->v.dfp) +
         ((0.25 - mn / mt) / (2.0 * mn)) * M05_F(sym_trace)(na, ginv, j->u.dfn, korb, j->v.dfn));

    /* pi_orb[m] = c_u^T (0.5/b^2 dz_m B) c_v */
    for (int m = 0; m < 3; m++) {
        for (int i = 0; i < na; i++)
            for (int c = 0; c < na; c++)
                raw[i * na + c] = (0.5 / b2) * (ptsu[i * 3 + m] - ptsv[c * 3 + m]) * b[i * na + c];
        m05_congruence(na, j->u.c, raw, j->v.c, pi + (size_t)m * na * na, tmp);
    }
    double vpi[3];
    for (int m = 0; m < 3; m++) {
        double t = 0.0;
        for (int q = 0; q < na * na; q++) t += ginv[q] * pi[(size_t)m * na * na + q];
        vpi[m] = t;
    }
    /* pi_ex = sum_m tr((ginv P_m^T)^2) */
    double pi_ex = 0.0;
    for (int m = 0; m < 3; m++) {
        const double *pm = pi + (size_t)m * na * na;
        for (int a = 0; a < na; a++)
            for (int c = 0; c < na; c++) {
                double t = 0.0;
                for (int d = 0; d < na; d++) t += ginv[a * na + d] * pm[c * na + d];
                gpt[a * na + c] = t;
            }
        for (int a = 0; a < na; a++)
            for (int c = 0; c < na; c++) pi_ex += gpt[a * na + c] * gpt[c * na + a];
    }
    double t2v = (hc2 / (2.0 * mt)) * (k->f_bar + k->df_cm) *
        (16.0 * (vpi[0] * vpi[0] + vpi[1] * vpi[1] + vpi[2] * vpi[2]) - 4.0 * pi_ex);

    /* surface tangential projectors */
    for (int c = 0; c < na; c++)
        for (int m = 0; m < 3; m++)
            for (int n = 0; n < 3; n++) {
                double t = 0.0;
                for (int p = 0; p < 3; p++)
                    for (int q = 0; q < 3; q++)
                        t += rm[m * 3 + p] * j->v.ptan[c * 9 + p * 3 + q] * rm[n * 3 + q];
                ptv[c * 9 + m * 3 + n] = t;
            }
    for (int i = 0; i < na; i++)
        for (int c = 0; c < na; c++) {
            double tr = 0.0, quad = 0.0;
            for (int m = 0; m < 3; m++) {
                double zm = ptsu[i * 3 + m] - ptsv[c * 3 + m];
                for (int n = 0; n < 3; n++) {
                    double pt = 0.5 * (j->u.ptan[i * 9 + m * 3 + n] + ptv[c * 9 + m * 3 + n]);
                    quad += zm * pt * (ptsu[i * 3 + n] - ptsv[c * 3 + n]);
                    if (m == n) tr += pt;
                }
            }
            raw[i * na + c] = b[i * na + c] * (0.5 * tr / b2 - quad / (4.0 * b4));
        }
    m05_congruence(na, j->u.c, raw, j->v.c, korb, tmp);
    double dt_tan = 2.0 * hc2 *
        (((0.25 - mp / mt) / (2.0 * mp)) * M05_F(sym_trace)(na, ginv, j->u.dtp, korb, j->v.dtp) +
         ((0.25 - mn / mt) / (2.0 * mn)) * M05_F(sym_trace)(na, ginv, j->u.dtn, korb, j->v.dtn));
    double pbar[9];
    for (int q = 0; q < 9; q++) {
        double a = 0.0, c = 0.0;
        for (int i = 0; i < na; i++) a += j->u.ptan[i * 9 + q];
        for (int i = 0; i < na; i++) c += ptv[i * 9 + q];
        pbar[q] = 0.5 * (a / na + c / na);
    }

    /* lane layout of B, G and the na^2 midpoints (m, n): rows n, lanes along m, padded to ls */
    for (int n = 0; n < na; n++)
        for (long m = 0; m < ls; m++) {
            long q = (long)n * ls + m;
            if (m < na) {
                mx[q] = mik[(m * na + n) * 3 + 0];
                my[q] = mik[(m * na + n) * 3 + 1];
                mz[q] = mik[(m * na + n) * 3 + 2];
                bl_[q] = b[m * na + n];
                glane[q] = g[m * na + n];
                gcol[q] = 0.0;
            } else {
                mx[q] = my[q] = mz[q] = 0.0;
                bl_[q] = glane[q] = gcol[q] = 0.0;
            }
        }

    for (int c = 0; c < na; c++)       /* G column c, lanes along its row index */
        for (int m = 0; m < na; m++) gcol[(long)c * ls + m] = g[m * na + c];

    double s_box = 0.0, s_box_t = 0.0, v2b = 0.0, v_a = 0.0, v_b = 0.0, v_p = 0.0, v_n = 0.0;
    double v_c3 = 0.0, v_locv = 0.0;
    int64_t centres = 0, rows = 0;
    const double r_sig = k->r_sig_pn, coul3 = j->coul_3b;

    for (int i = 0; i < na; i++)
        for (int jj = i; jj < na; jj++)
            for (int kk = 0; kk < na; kk++)
                for (int ll = kk; ll < na; ll++) {
                    /* the ordered quadruples sharing this centre, those passing the overlap screen */
                    int ri[4], rj[4], rk[4], rl[4], nr = 0;
                    double rov[4];
#define M05_ROW(I, J, K, L)                                                 \
    do {                                                                    \
        double ov_ = b[(I) * na + (K)] * b[(J) * na + (L)];                 \
        if (ov_ > 1e-5) {                                                   \
            ri[nr] = (I), rj[nr] = (J), rk[nr] = (K), rl[nr] = (L);         \
            rov[nr] = ov_;                                                  \
            nr++;                                                           \
        }                                                                   \
    } while (0)
                    M05_ROW(i, jj, kk, ll);
                    if (i != jj) M05_ROW(jj, i, kk, ll);
                    if (kk != ll) M05_ROW(i, jj, ll, kk);
                    if (i != jj && kk != ll) M05_ROW(jj, i, ll, kk);
#undef M05_ROW
                    if (!nr) continue;
                    centres++;
                    rows += nr;
                    double cm[3];
                    for (int m = 0; m < 3; m++)
                        cm[m] = 0.25 * ((ptsu[i * 3 + m] + ptsu[jj * 3 + m]) + (ptsv[kk * 3 + m] + ptsv[ll * 3 + m]));

                    /* K for the three pocket channels at every midpoint, T = K o B, u = sum T o G */
                    VD cx = M05_F(set1)(cm[0]), cy = M05_F(set1)(cm[1]), cz = M05_F(set1)(cm[2]);
                    VD u0v = M05_F(set1)(0.0), u1v = u0v, u2v = u0v;
                    for (long q = 0; q < nl; q += M05_VW) {
                        VD dx = cx - M05_F(load)(mx + q);
                        VD dy = cy - M05_F(load)(my + q);
                        VD dz = cz - M05_F(load)(mz + q);
                        VD d2 = dx * dx + dy * dy + dz * dz;
                        VD k0 = M05_F(set1)(0.0), k1 = k0, k2 = k0;
                        for (int a = 0; a < M05_NA5; a++) {
                            VD ex = M05_F(exp)(d2 * k->rate3[a]);
                            k0 += ex * k->chan[a][0];
                            k1 += ex * k->chan[a][1];
                            k2 += ex * k->chan[a][2];
                        }
                        VD bv = M05_F(load)(bl_ + q), gv = M05_F(load)(glane + q);
                        VD a0 = k0 * bv, a1 = k1 * bv, a2 = k2 * bv;
                        M05_F(store)(t0 + q, a0);
                        M05_F(store)(t1 + q, a1);
                        M05_F(store)(t2 + q, a2);
                        u0v += a0 * gv;
                        u1v += a1 * gv;
                        u2v += a2 * gv;
                    }
                    double u0 = M05_F(hsum)(u0v), u1 = M05_F(hsum)(u1v), u2 = M05_F(hsum)(u2v);

                    /* x[ch][a][b] = (G T^t G)[i'][k'], i' in {i,j}, k' in {k,l}: first Y[i'][m] = sum_n T[m,n] G[i',n]
                     * for all m (six independent accumulators), then X = Y . G[:,k'] */
                    double x[3][2][2];
                    const int ks[2] = {kk, ll};
                    for (long mc = 0; mc < ls; mc += M05_VW) {
                        VD ya0 = M05_F(set1)(0.0), ya1 = ya0, ya2 = ya0, yb0 = ya0, yb1 = ya0, yb2 = ya0;
                        for (int n = 0; n < na; n++) {
                            long q = (long)n * ls + mc;
                            double ga = g[i * na + n], gb = g[jj * na + n];
                            VD a0 = M05_F(load)(t0 + q), a1 = M05_F(load)(t1 + q), a2 = M05_F(load)(t2 + q);
                            ya0 += a0 * ga;
                            ya1 += a1 * ga;
                            ya2 += a2 * ga;
                            yb0 += a0 * gb;
                            yb1 += a1 * gb;
                            yb2 += a2 * gb;
                        }
                        M05_F(store)(y + mc, ya0);
                        M05_F(store)(y + ls + mc, ya1);
                        M05_F(store)(y + 2 * ls + mc, ya2);
                        M05_F(store)(y + 3 * ls + mc, yb0);
                        M05_F(store)(y + 4 * ls + mc, yb1);
                        M05_F(store)(y + 5 * ls + mc, yb2);
                    }
                    for (int ia = 0; ia < 2; ia++)
                        for (int ib = 0; ib < 2; ib++) {
                            const double *gc = gcol + (long)ks[ib] * ls;
                            for (int ch = 0; ch < 3; ch++)
                                x[ch][ia][ib] = M05_F(dot)(y + (size_t)(3 * ia + ch) * ls, gc, ls);
                        }
                    const double u_hp = 0.5 * (u1 + u0), u_hn = 0.5 * (u2 + u0);
                    double s_loc = r_sig * fmax(u_hp + u_hn, 1e-12);
                    s_loc = s_loc < 0.0 ? 0.0 : (s_loc > 3.6 ? 3.6 : s_loc);

                    /* the quadruple (i,j,k,l) and its mirror (j,i,l,k) have the same J functionals */
                    double jv[2][M05_NJ], wv[2];
                    int have[2] = {0, 0};
                    for (int r = 0; r < nr; r++) {
                        int I = ri[r], J = rj[r], K = rk[r], L = rl[r];
                        /* ai: position of I within {i,jj}, etc. */
                        int ai = (I == i) ? 0 : 1, aj = 1 - ai;
                        int bk = (K == kk) ? 0 : 1, bl = 1 - bk;
                        if (i == jj) ai = aj = 0;
                        if (kk == ll) bk = bl = 0;
                        const double *mp1 = mik + (I * na + K) * 3, *mp2 = mik + (J * na + L) * 3;
                        double dm[3] = {mp1[0] - mp2[0], mp1[1] - mp2[1], mp1[2] - mp2[2]};
                        double dm2 = dm[0] * dm[0] + dm[1] * dm[1] + dm[2] * dm[2];
                        double ov = rov[r];
                        /* class 0: (i,j,k,l) and (j,i,l,k); class 1: (j,i,k,l) and (i,j,l,k) */
                        int cls = (i == jj || kk == ll) ? 0 : ((I == i) != (K == kk));
                        if (!have[cls]) {
                            M05_F(jfun)(k, dm2, ov, jv[cls]);
                            wv[cls] = ov * k->den_co_pref * exp(k->co_rate * dm2);
                            have[cls] = 1;
                        }
                        const double *J_ = jv[cls];

                        double g_ik = g[I * na + K], g_jl = g[J * na + L];
                        double g_il = g[I * na + L], g_jk = g[J * na + K];
                        double c_dir = g_ik * g_jl, c_exc = g_il * g_jk;
                        double cev = 0.5 * (c_dir + c_exc), cod = 0.5 * (c_dir - c_exc);

                        /* surface kinetic terms */
                        double w_int = wv[cls];
                        double rv[3] = {0.5 * dm[0], 0.5 * dm[1], 0.5 * dm[2]};
                        double akv[3], blv[3], aiv[3], bjv[3];
                        for (int m = 0; m < 3; m++) {
                            akv[m] = cm[m] - ptsv[K * 3 + m];
                            blv[m] = cm[m] - ptsv[L * 3 + m];
                            aiv[m] = cm[m] - ptsu[I * 3 + m];
                            bjv[m] = cm[m] - ptsu[J * 3 + m];
                        }
                        double akt[3], blt[3], ait[3], bjt[3], rt[3];
                        for (int n = 0; n < 3; n++) {
                            akt[n] = akv[0] * pbar[n] + akv[1] * pbar[3 + n] + akv[2] * pbar[6 + n];
                            blt[n] = blv[0] * pbar[n] + blv[1] * pbar[3 + n] + blv[2] * pbar[6 + n];
                            ait[n] = aiv[0] * pbar[n] + aiv[1] * pbar[3 + n] + aiv[2] * pbar[6 + n];
                            bjt[n] = bjv[0] * pbar[n] + bjv[1] * pbar[3 + n] + bjv[2] * pbar[6 + n];
                            rt[n] = rv[0] * pbar[n] + rv[1] * pbar[3 + n] + rv[2] * pbar[6 + n];
                        }
#define M05_D3(p, q) ((p)[0] * (q)[0] + (p)[1] * (q)[1] + (p)[2] * (q)[2])
                        double rm2 = M05_D3(rv, rv), rmt2 = M05_D3(rv, rt);
                        double dka[3] = {blv[0] - akv[0], blv[1] - akv[1], blv[2] - akv[2]};
                        double dbr[3] = {bjv[0] - aiv[0], bjv[1] - aiv[1], bjv[2] - aiv[2]};
                        double dkt[3] = {blt[0] - akt[0], blt[1] - akt[1], blt[2] - akt[2]};
                        double dbt[3] = {bjt[0] - ait[0], bjt[1] - ait[1], bjt[2] - ait[2]};
                        double ket = -inv_b4 * (M05_D3(akv, blv) + 0.5 * M05_D3(dka, rv) - 0.25 * rm2);
                        double bra = -inv_b4 * (M05_D3(aiv, bjv) + 0.5 * M05_D3(dbr, rv) - 0.25 * rm2);
                        double ket_t = -inv_b4 * (M05_D3(akv, blt) + 0.5 * M05_D3(dkt, rv) - 0.25 * rmt2);
                        double bra_t = -inv_b4 * (M05_D3(aiv, bjt) + 0.5 * M05_D3(dbt, rv) - 0.25 * rmt2);
#undef M05_D3
                        double c_box = 16.0 * c_dir - 4.0 * c_exc;
                        s_box += c_box * 0.5 * (ket + bra) * w_int;
                        s_box_t += c_box * 0.5 * (ket_t + bra_t) * w_int;

                        v2b += cev * J_[0] + cod * J_[1];

                        double x0_ik = x[0][ai][bk], x1_ik = x[1][ai][bk], x2_ik = x[2][ai][bk];
                        double x0_jl = x[0][aj][bl], x1_jl = x[1][aj][bl], x2_jl = x[2][aj][bl];
                        double x0_il = x[0][ai][bl], x1_il = x[1][ai][bl], x2_il = x[2][ai][bl];
                        double x0_jk = x[0][aj][bk], x1_jk = x[1][aj][bk], x2_jk = x[2][aj][bk];
                        double cof_ppp = 2.0 * cev * u1 - 0.5 * (g_jl * x1_ik + g_ik * x1_jl + g_jk * x1_il + g_il * x1_jk);
                        double cof_nnn = 2.0 * cev * u2 - 0.5 * (g_jl * x2_ik + g_ik * x2_jl + g_jk * x2_il + g_il * x2_jk);
                        double hp_ik = 2.0 * g_ik * u_hp - 0.5 * (x1_ik + x0_ik);
                        double hp_il = 2.0 * g_il * u_hp - 0.5 * (x1_il + x0_il);
                        double hn_jl = 2.0 * g_jl * u_hn - 0.5 * (x2_jl + x0_jl);
                        double hn_jk = 2.0 * g_jk * u_hn - 0.5 * (x2_jk + x0_jk);
                        double cof3 = 0.5 * (hp_ik * g_jl + g_ik * hn_jl + hp_il * g_jk + g_il * hn_jk);

                        v_a += cev * (2.0 * u0) * (J_[2] + coul3 * J_[3]);
                        v_b += 3.0 * cod * (2.0 * u0) * (coul3 * J_[3]);
                        v_p += cof_ppp * (J_[4] + 0.5 * coul3 * J_[3]);
                        v_n += cof_nnn * J_[5];
                        v_c3 += cof3 * J_[6];
                        double sec = J_[7] + s_loc * J_[8] + (s_loc * s_loc) * J_[9] + (s_loc * s_loc * s_loc) * J_[10];
                        v_locv += cof3 * (r_sig * sec);
                    }
                }

    t2v += 0.25 * j->hb2_2m0 * k->df_cm * s_box;
    /* pit_ex = sum_n sum_ab (Q_n ginv^T)_ab (ginv P_n^T)_ab, Q = pi . pbar */
    double pit_ex = 0.0;
    for (int n = 0; n < 3; n++)
        for (int q = 0; q < na * na; q++)
            pibar[(size_t)n * na * na + q] = pi[q] * pbar[n] + pi[(size_t)na * na + q] * pbar[3 + n] +
                                             pi[(size_t)2 * na * na + q] * pbar[6 + n];
    for (int m = 0; m < 3; m++) {
        const double *pm = pi + (size_t)m * na * na, *qm = pibar + (size_t)m * na * na;
        for (int a = 0; a < na; a++)
            for (int c = 0; c < na; c++) {
                double t = 0.0, u = 0.0;
                for (int d = 0; d < na; d++) {
                    t += ginv[a * na + d] * pm[c * na + d];
                    u += qm[a * na + d] * ginv[c * na + d];
                }
                gpt[a * na + c] = t;
                qgt[a * na + c] = u;
            }
        for (int q = 0; q < na * na; q++) pit_ex += qgt[q] * gpt[q];
    }
    double vpbar_dot = 0.0;
    for (int n = 0; n < 3; n++)
        vpbar_dot += vpi[n] * (vpi[0] * pbar[n] + vpi[1] * pbar[3 + n] + vpi[2] * pbar[6 + n]);
    dt_tan += k->dt_cm * (0.25 * j->hb2_2m0 * s_box_t + (hc2 / (2.0 * mt)) * (16.0 * vpbar_dot - 4.0 * pit_ex));

    double r2_1b = 0.0;
    for (int q = 0; q < na * na; q++) {
        const double *mm = mik + q * 3;
        r2_1b += g[q] * b[q] * (mm[0] * mm[0] + mm[1] * mm[1] + mm[2] * mm[2] + 1.5 * b2);
    }
    double h_base = t1v + t2v + dt_tan + v2b + (v_a + v_b + v_p + v_n);
    ctx->res[item][0] = ctx->det4[e];
    ctx->res[item][1] = h_base + v_c3;
    ctx->res[item][2] = h_base + v_locv;
    ctx->res[item][3] = (r2_1b / (double)na) - ((1.5 * b2) / (double)(4 * na));
    __atomic_fetch_add(&ctx->centres, centres, __ATOMIC_RELAXED);
    __atomic_fetch_add(&ctx->rows, rows, __ATOMIC_RELAXED);
}

/* exp of n floats widened to double (column vexp) */
static M05_ATTR void M05_F(exp_array)(double *out, const float *x, long n) {
    for (long i = 0; i < n; i += M05_VW) {
        VD v = M05_F(set1)(0.0);
        for (int l = 0; l < M05_VW && i + l < n; l++) v[l] = (double)x[i + l];
        VD y = M05_F(exp)(v);
        for (int l = 0; l < M05_VW && i + l < n; l++) memcpy(out + i + l, &y[l], sizeof(double));
    }
}

#undef VD
#undef VI
#undef M05_INL
