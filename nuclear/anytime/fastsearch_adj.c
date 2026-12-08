/* fastsearch_adj: reverse-mode gradient of E_LOCV4 through the m05core projection kernel (OURS).
 *
 * The physics is Binyamin's M05 (03af72a) as ported in proto/m05core.ilk; this file differentiates that port by hand.
 * One call returns n, n*E_LOCV4 and dE_LOCV4 / d(every configuration array the kernel reads); the Python side
 * contracts those with d(configuration)/d(alpha centres). The rotation screen, the rotation classes, the 1e-5
 * overlap screen and the s_loc clip are piecewise constant and are held fixed, as a derivative must.
 *
 * Gradient layout (flat), m = na*na:
 *   Pu 3na | Pv 3na | Cu m | Cv m | Fu 6m (fp fn dfp dfn dtp dtn) | Fv 6m | ptanu 9na | ptanv 9na
 * Compile with -DFS_AVX2 for 4 lanes.
 */
#include "_proj.h"
#ifdef FS_AVX2
#include "_vexp4.h"
#define VW 4
#define V(x) ilkv4_##x
#define ATTR __attribute__((target("avx2")))
#else
#include "_vexp2.h"
#define VW 2
#define V(x) ilkv2_##x
#define ATTR
#endif
#define VD V(vd)

#define D3(p, q) ((p)[0] * (q)[0] + (p)[1] * (q)[1] + (p)[2] * (q)[2])

/* c = a^T b */
static void tmatmul(int n, const double *a, const double *b, double *c) {
    for (int i = 0; i < n; i++)
        for (int j = 0; j < n; j++) {
            double s = 0.0;
            for (int k = 0; k < n; k++) s += a[k * n + i] * b[k * n + j];
            c[i * n + j] = s;
        }
}
/* c = a b^T */
static void matmult(int n, const double *a, const double *b, double *c) {
    for (int i = 0; i < n; i++)
        for (int j = 0; j < n; j++) {
            double s = 0.0;
            for (int k = 0; k < n; k++) s += a[i * n + k] * b[j * n + k];
            c[i * n + j] = s;
        }
}
/* adjoint of k = cu^T raw cv: raw_bar (set), cu_bar and cv_bar (add) */
static void back_congruence(int n, const double *cu, const double *raw, const double *cv, const double *kbar,
                            double *rawbar, double *cubar, double *cvbar, double *t1, double *t2) {
    m05_matmul(n, cu, kbar, t1);
    matmult(n, t1, cv, rawbar);
    matmult(n, cv, kbar, t1);          /* cv kbar^T */
    m05_matmul(n, raw, t1, t2);
    for (int q = 0; q < n * n; q++) cubar[q] += t2[q];
    m05_matmul(n, cu, kbar, t1);       /* cu kbar */
    tmatmul(n, raw, t1, t2);
    for (int q = 0; q < n * n; q++) cvbar[q] += t2[q];
}
/* adjoint of s = scale * sum(ginv o 0.5 (fu k + k fv)) */
static void back_symtrace(int n, double scale, const double *ginv, const double *fu, const double *k,
                          const double *fv, double *ginvbar, double *kbar, double *fubar, double *fvbar, double *t1,
                          double *t2) {
    m05_matmul(n, fu, k, t1);
    m05_matmul(n, k, fv, t2);
    for (int q = 0; q < n * n; q++) ginvbar[q] += scale * 0.5 * (t1[q] + t2[q]);
    tmatmul(n, fu, ginv, t1);
    matmult(n, ginv, fv, t2);
    for (int q = 0; q < n * n; q++) kbar[q] += scale * 0.5 * (t1[q] + t2[q]);
    matmult(n, ginv, k, t1);
    tmatmul(n, k, ginv, t2);
    for (int q = 0; q < n * n; q++) {
        fubar[q] += scale * 0.5 * t1[q];
        fvbar[q] += scale * 0.5 * t2[q];
    }
}

typedef struct {
    const m05_job *job;
    const m05_consts *k;
    const long *rep_e;
    const double *det4;
    long ng, nl_; /* length of G and of L */
    double *res;  /* [nrep, 2 + ng + nl_] : det4, h, G, L */
} fs_ctx;

static ATTR void fs_rep(void *vctx, long item, void *scratch) {
    fs_ctx *ctx = (fs_ctx *)vctx;
    const m05_job *j = ctx->job;
    const m05_consts *k = ctx->k;
    const int na = (int)j->na, mm = na * na;
    const long ls = k->stride_lanes, nl = (long)na * ls;
    const long e = ctx->rep_e[item];
    const double b2 = k->b2, b4 = b2 * b2, ib4 = 1.0 / b4;
    const double *rm = j->rm + 9 * e, *Pu = j->u.pts;

    double *out = ctx->res + (size_t)item * (2 + ctx->ng + ctx->nl_);
    double *G = out + 2, *L = G + ctx->ng;
    memset(G, 0, (size_t)(ctx->ng + ctx->nl_) * sizeof(double));
    double *gPu = G, *gPv = gPu + 3 * na, *gCu = gPv + 3 * na, *gCv = gCu + mm, *gFu = gCv + mm,
           *gFv = gFu + 6 * mm, *gptu = gFv + 6 * mm, *gptv = gptu + 9 * na;

    double *sp = (double *)scratch;
#define TAKE(name, len) double *name = sp; sp += (len)
    /* lane-layout arrays first (vector aligned) */
    TAKE(mx, nl); TAKE(my, nl); TAKE(mz, nl); TAKE(bl, nl); TAKE(gl, nl);
    TAKE(gcol, nl);
    TAKE(t0, nl); TAKE(t1, nl); TAKE(t2, nl); TAKE(K0, nl); TAKE(K1, nl); TAKE(K2, nl);
    TAKE(Ex, 5 * nl); TAKE(D2c, nl);
    TAKE(y, 6 * ls); TAKE(H, 2 * ls); TAKE(Tb0, ls); TAKE(Tb1, ls); TAKE(Tb2, ls);
    TAKE(glb, nl); TAKE(gcb, nl); TAKE(blb, nl); TAKE(mxb, nl); TAKE(myb, nl); TAKE(mzb, nl);
    TAKE(d2m, mm); TAKE(b, mm); TAKE(orb, mm); TAKE(tmp, mm); TAKE(tmp2, mm); TAKE(w, mm); TAKE(vv, mm);
    TAKE(ginv, mm); TAKE(g, mm); TAKE(raw1, mm); TAKE(korb1, mm); TAKE(rawt, mm); TAKE(korbt, mm);
    TAKE(rawp, 3 * mm); TAKE(pi, 3 * mm); TAKE(pibar, 3 * mm); TAKE(gpt, 3 * mm); TAKE(qgt, 3 * mm);
    TAKE(mik, 3 * mm); TAKE(ptsv, 3 * na); TAKE(ptv, 9 * na); TAKE(s, na);
    TAKE(ginvb, mm); TAKE(gb, mm); TAKE(bb, mm); TAKE(d2b, mm); TAKE(mikb, 3 * mm); TAKE(ptsvb, 3 * na);
    TAKE(ptvb, 9 * na); TAKE(pib, 3 * mm); TAKE(pibarb, 3 * mm); TAKE(kb, mm); TAKE(rawb, mm); TAKE(Fub, mm);
    TAKE(Fvb, mm); TAKE(Fu, mm); TAKE(Fv, mm);
#undef TAKE

    /* ------------------------------------------------ forward: one-body ------------------------------------ */
    m05_geometry(j, e, ptsv, d2m, b);
    m05_congruence(na, j->u.c, b, j->v.c, orb, tmp);
    m05_jacobi(na, orb, w, vv, s);
    for (int a = 0; a < na; a++)
        for (int c = 0; c < na; c++) {
            double t = 0.0;
            for (int q = 0; q < na; q++) t += w[q * na + a] * vv[q * na + c] / (s[q] * s[q]);
            ginv[a * na + c] = t;
        }
    m05_matmul(na, j->u.c, ginv, tmp);
    matmult(na, tmp, j->v.c, g);
    for (int i = 0; i < na; i++)
        for (int c = 0; c < na; c++)
            for (int m = 0; m < 3; m++) mik[(i * na + c) * 3 + m] = 0.5 * (Pu[i * 3 + m] + ptsv[c * 3 + m]);

    const double mt = k->m_tot, mp = j->m_p, mn = j->m_n, hc2 = j->hbar_c * j->hbar_c;
    const double *Fus[6] = {j->u.fp, j->u.fn, j->u.dfp, j->u.dfn, j->u.dtp, j->u.dtn};
    const double *Fvs[6] = {j->v.fp, j->v.fn, j->v.dfp, j->v.dfn, j->v.dtp, j->v.dtn};
    const double al[4] = {1.0 / (2.0 * mp) - 1.0 / (2.0 * mt), 1.0 / (2.0 * mn) - 1.0 / (2.0 * mt),
                          (0.25 - mp / mt) / (2.0 * mp), (0.25 - mn / mt) / (2.0 * mn)};

    for (int q = 0; q < mm; q++) raw1[q] = b[q] * (1.5 / b2 - d2m[q] / (4.0 * b4));
    m05_congruence(na, j->u.c, raw1, j->v.c, korb1, tmp);
    for (int q = 0; q < mm; q++) {
        Fu[q] = al[0] * Fus[0][q] + al[1] * Fus[1][q] + al[2] * Fus[2][q] + al[3] * Fus[3][q];
        Fv[q] = al[0] * Fvs[0][q] + al[1] * Fvs[1][q] + al[2] * Fvs[2][q] + al[3] * Fvs[3][q];
    }
    m05_matmul(na, Fu, korb1, tmp);
    m05_matmul(na, korb1, Fv, tmp2);
    double t1v = 0.0;
    for (int q = 0; q < mm; q++) t1v += ginv[q] * 0.5 * (tmp[q] + tmp2[q]);
    t1v *= 2.0 * hc2;

    for (int m = 0; m < 3; m++) {
        double *r = rawp + (size_t)m * mm;
        for (int i = 0; i < na; i++)
            for (int c = 0; c < na; c++)
                r[i * na + c] = (0.5 / b2) * (Pu[i * 3 + m] - ptsv[c * 3 + m]) * b[i * na + c];
        m05_congruence(na, j->u.c, r, j->v.c, pi + (size_t)m * mm, tmp);
    }
    double vpi[3];
    for (int m = 0; m < 3; m++) {
        double t = 0.0;
        for (int q = 0; q < mm; q++) t += ginv[q] * pi[(size_t)m * mm + q];
        vpi[m] = t;
    }
    double pi_ex = 0.0;
    for (int m = 0; m < 3; m++) {
        double *A = gpt + (size_t)m * mm;
        matmult(na, ginv, pi + (size_t)m * mm, A);
        for (int a = 0; a < na; a++)
            for (int c = 0; c < na; c++) pi_ex += A[a * na + c] * A[c * na + a];
    }
    const double P2 = hc2 / (2.0 * mt);
    double t2v = P2 * (k->f_bar + k->df_cm) * (16.0 * D3(vpi, vpi) - 4.0 * pi_ex);

    for (int c = 0; c < na; c++)
        for (int m = 0; m < 3; m++)
            for (int n = 0; n < 3; n++) {
                double t = 0.0;
                for (int p = 0; p < 3; p++)
                    for (int q = 0; q < 3; q++) t += rm[m * 3 + p] * j->v.ptan[c * 9 + p * 3 + q] * rm[n * 3 + q];
                ptv[c * 9 + m * 3 + n] = t;
            }
    for (int i = 0; i < na; i++)
        for (int c = 0; c < na; c++) {
            double tr = 0.0, quad = 0.0;
            for (int m = 0; m < 3; m++) {
                double zm = Pu[i * 3 + m] - ptsv[c * 3 + m];
                for (int n = 0; n < 3; n++) {
                    double pt = 0.5 * (j->u.ptan[i * 9 + m * 3 + n] + ptv[c * 9 + m * 3 + n]);
                    quad += zm * pt * (Pu[i * 3 + n] - ptsv[c * 3 + n]);
                    if (m == n) tr += pt;
                }
            }
            rawt[i * na + c] = b[i * na + c] * (0.5 * tr / b2 - quad / (4.0 * b4));
        }
    m05_congruence(na, j->u.c, rawt, j->v.c, korbt, tmp);
    for (int q = 0; q < mm; q++) {
        Fu[q] = al[2] * Fus[4][q] + al[3] * Fus[5][q];
        Fv[q] = al[2] * Fvs[4][q] + al[3] * Fvs[5][q];
    }
    m05_matmul(na, Fu, korbt, tmp);
    m05_matmul(na, korbt, Fv, tmp2);
    double dt_tan = 0.0;
    for (int q = 0; q < mm; q++) dt_tan += ginv[q] * 0.5 * (tmp[q] + tmp2[q]);
    dt_tan *= 2.0 * hc2;
    double pbar[9], pbarb[9] = {0};
    for (int q = 0; q < 9; q++) {
        double a = 0.0, c = 0.0;
        for (int i = 0; i < na; i++) a += j->u.ptan[i * 9 + q];
        for (int i = 0; i < na; i++) c += ptv[i * 9 + q];
        pbar[q] = 0.5 * (a / na + c / na);
    }

    for (int n = 0; n < na; n++)
        for (long m = 0; m < ls; m++) {
            long q = (long)n * ls + m;
            int in = m < na;
            mx[q] = in ? mik[(m * na + n) * 3 + 0] : 0.0;
            my[q] = in ? mik[(m * na + n) * 3 + 1] : 0.0;
            mz[q] = in ? mik[(m * na + n) * 3 + 2] : 0.0;
            bl[q] = in ? b[m * na + n] : 0.0;
            gl[q] = in ? g[m * na + n] : 0.0;
            gcol[q] = 0.0;
        }
    for (int c = 0; c < na; c++)
        for (int m = 0; m < na; m++) gcol[(long)c * ls + m] = g[m * na + c];

    /* ------------------------------------------------ zero the adjoints ------------------------------------ */
    memset(ginvb, 0, mm * sizeof(double));
    memset(gb, 0, mm * sizeof(double));
    memset(bb, 0, mm * sizeof(double));
    memset(d2b, 0, mm * sizeof(double));
    memset(mikb, 0, 3 * mm * sizeof(double));
    memset(ptsvb, 0, 3 * na * sizeof(double));
    memset(ptvb, 0, 9 * na * sizeof(double));
    memset(pib, 0, 3 * mm * sizeof(double));
    memset(pibarb, 0, 3 * mm * sizeof(double));
    memset(glb, 0, nl * sizeof(double));
    memset(gcb, 0, nl * sizeof(double));
    memset(blb, 0, nl * sizeof(double));
    memset(mxb, 0, nl * sizeof(double));
    memset(myb, 0, nl * sizeof(double));
    memset(mzb, 0, nl * sizeof(double));

    const double s_box_bar = 0.25 * j->hb2_2m0 * k->df_cm, s_box_t_bar = k->dt_cm * 0.25 * j->hb2_2m0;
    double s_box = 0.0, s_box_t = 0.0, vsum = 0.0;
    const double r_sig = k->r_sig_pn, coul3 = j->coul_3b;

    /* ------------------------------------------------ quadruples: forward and back per centre -------------- */
    for (int i = 0; i < na; i++)
        for (int jj = i; jj < na; jj++)
            for (int kk = 0; kk < na; kk++)
                for (int ll = kk; ll < na; ll++) {
                    int ri[4], rj[4], rk[4], rl[4], nr = 0;
                    double rov[4];
#define ROW(I, J, K, L)                                         \
    do {                                                        \
        double ov_ = b[(I) * na + (K)] * b[(J) * na + (L)];     \
        if (ov_ > 1e-5) {                                       \
            ri[nr] = (I), rj[nr] = (J), rk[nr] = (K), rl[nr] = (L); \
            rov[nr] = ov_;                                      \
            nr++;                                               \
        }                                                       \
    } while (0)
                    ROW(i, jj, kk, ll);
                    if (i != jj) ROW(jj, i, kk, ll);
                    if (kk != ll) ROW(i, jj, ll, kk);
                    if (i != jj && kk != ll) ROW(jj, i, ll, kk);
#undef ROW
                    if (!nr) continue;
                    double cm[3], cmb[3] = {0, 0, 0};
                    for (int m = 0; m < 3; m++)
                        cm[m] = 0.25 * ((Pu[i * 3 + m] + Pu[jj * 3 + m]) + (ptsv[kk * 3 + m] + ptsv[ll * 3 + m]));
                    VD cx = V(set1)(cm[0]), cy = V(set1)(cm[1]), cz = V(set1)(cm[2]);
                    VD u0v = V(set1)(0.0), u1v = u0v, u2v = u0v;
                    for (long q = 0; q < nl; q += VW) {
                        VD dx = cx - V(load)(mx + q), dy = cy - V(load)(my + q), dz = cz - V(load)(mz + q);
                        VD d2 = dx * dx + dy * dy + dz * dz;
                        VD k0 = V(set1)(0.0), k1 = k0, k2 = k0;
                        for (int a = 0; a < M05_NA5; a++) {
                            VD ex = V(exp)(d2 * k->rate3[a]);
                            V(store)(Ex + (size_t)a * nl + q, ex);
                            k0 += ex * k->chan[a][0];
                            k1 += ex * k->chan[a][1];
                            k2 += ex * k->chan[a][2];
                        }
                        VD bv = V(load)(bl + q), gv = V(load)(gl + q);
                        VD a0 = k0 * bv, a1 = k1 * bv, a2 = k2 * bv;
                        V(store)(K0 + q, k0); V(store)(K1 + q, k1); V(store)(K2 + q, k2);
                        V(store)(t0 + q, a0); V(store)(t1 + q, a1); V(store)(t2 + q, a2);
                        u0v += a0 * gv;
                        u1v += a1 * gv;
                        u2v += a2 * gv;
                    }
                    double u[3] = {V(hsum)(u0v), V(hsum)(u1v), V(hsum)(u2v)};
                    double x[3][2][2], xb[3][2][2] = {{{0}}}, ub[3] = {0, 0, 0};
                    const int is[2] = {i, jj}, ks[2] = {kk, ll};
                    for (long mc = 0; mc < ls; mc += VW) {
                        VD ya0 = V(set1)(0.0), ya1 = ya0, ya2 = ya0, yb0 = ya0, yb1 = ya0, yb2 = ya0;
                        for (int n = 0; n < na; n++) {
                            long q = (long)n * ls + mc;
                            double ga = g[i * na + n], gbb = g[jj * na + n];
                            VD a0 = V(load)(t0 + q), a1 = V(load)(t1 + q), a2 = V(load)(t2 + q);
                            ya0 += a0 * ga; ya1 += a1 * ga; ya2 += a2 * ga;
                            yb0 += a0 * gbb; yb1 += a1 * gbb; yb2 += a2 * gbb;
                        }
                        V(store)(y + mc, ya0); V(store)(y + ls + mc, ya1); V(store)(y + 2 * ls + mc, ya2);
                        V(store)(y + 3 * ls + mc, yb0); V(store)(y + 4 * ls + mc, yb1); V(store)(y + 5 * ls + mc, yb2);
                    }
                    for (int ia = 0; ia < 2; ia++)
                        for (int ib = 0; ib < 2; ib++) {
                            const double *gc = gcol + (long)ks[ib] * ls;
                            for (int ch = 0; ch < 3; ch++) x[ch][ia][ib] = V(dot)(y + (size_t)(3 * ia + ch) * ls, gc, ls);
                        }
                    const double u_hp = 0.5 * (u[1] + u[0]), u_hn = 0.5 * (u[2] + u[0]);
                    const double s_raw = r_sig * fmax(u_hp + u_hn, 1e-12);
                    const double sl = s_raw < 0.0 ? 0.0 : (s_raw > 3.6 ? 3.6 : s_raw);
                    double uhpb = 0.0, uhnb = 0.0, slb = 0.0;

                    /* per class: J functionals (shared by a row and its mirror) and their adjoint sums */
                    double jv[2][M05_NJ], wv[2], Jb[2][M05_NJ], wbs[2] = {0, 0}, dm2c[2], ge[2][M05_NG] __attribute__((aligned(32)));
                    int have[2] = {0, 0};
                    double rowov[4], rowovb[4], dmr[4][3], dmrb[4][3], rdm2b[2] = {0, 0};
                    int rcls[4];
                    for (int r = 0; r < nr; r++) {
                        int I = ri[r], J = rj[r], K = rk[r], L_ = rl[r];
                        int ai = (I == i) ? 0 : 1, aj = 1 - ai;
                        int bk = (K == kk) ? 0 : 1, bl_i = 1 - bk;
                        if (i == jj) ai = aj = 0;
                        if (kk == ll) bk = bl_i = 0;
                        const double *mp1 = mik + (I * na + K) * 3, *mp2 = mik + (J * na + L_) * 3;
                        double *dm = dmr[r];
                        for (int m = 0; m < 3; m++) dm[m] = mp1[m] - mp2[m];
                        double ov = rov[r];
                        int cls = (i == jj || kk == ll) ? 0 : ((I == i) != (K == kk));
                        rcls[r] = cls;
                        rowov[r] = ov;
                        if (!have[cls]) {
                            double dm2 = D3(dm, dm);
                            dm2c[cls] = dm2;
                            for (int q = 0; q < M05_NG; q += VW)
                                V(store)(ge[cls] + q, V(exp)(V(load)(k->jrate + q) * dm2));
                            for (int q = 0; q < M05_NJ; q++) {
                                jv[cls][q] = ov * V(dot)(k->jw[q], ge[cls], M05_NG);
                                Jb[cls][q] = 0.0;
                            }
                            wv[cls] = ov * k->den_co_pref * exp(k->co_rate * dm2);
                            have[cls] = 1;
                        }
                        const double *J_ = jv[cls];
                        double g_ik = g[I * na + K], g_jl = g[J * na + L_], g_il = g[I * na + L_], g_jk = g[J * na + K];
                        double c_dir = g_ik * g_jl, c_exc = g_il * g_jk;
                        double cev = 0.5 * (c_dir + c_exc), cod = 0.5 * (c_dir - c_exc);
                        double w_int = wv[cls];
                        double rv[3], akv[3], blv[3], aiv[3], bjv[3];
                        for (int m = 0; m < 3; m++) {
                            rv[m] = 0.5 * dm[m];
                            akv[m] = cm[m] - ptsv[K * 3 + m];
                            blv[m] = cm[m] - ptsv[L_ * 3 + m];
                            aiv[m] = cm[m] - Pu[I * 3 + m];
                            bjv[m] = cm[m] - Pu[J * 3 + m];
                        }
                        double akt[3], blt[3], ait[3], bjt[3], rt[3];
                        for (int n = 0; n < 3; n++) {
                            akt[n] = akv[0] * pbar[n] + akv[1] * pbar[3 + n] + akv[2] * pbar[6 + n];
                            blt[n] = blv[0] * pbar[n] + blv[1] * pbar[3 + n] + blv[2] * pbar[6 + n];
                            ait[n] = aiv[0] * pbar[n] + aiv[1] * pbar[3 + n] + aiv[2] * pbar[6 + n];
                            bjt[n] = bjv[0] * pbar[n] + bjv[1] * pbar[3 + n] + bjv[2] * pbar[6 + n];
                            rt[n] = rv[0] * pbar[n] + rv[1] * pbar[3 + n] + rv[2] * pbar[6 + n];
                        }
                        double rm2 = D3(rv, rv), rmt2 = D3(rv, rt);
                        double dka[3], dbr[3], dkt[3], dbt[3];
                        for (int m = 0; m < 3; m++) {
                            dka[m] = blv[m] - akv[m];
                            dbr[m] = bjv[m] - aiv[m];
                            dkt[m] = blt[m] - akt[m];
                            dbt[m] = bjt[m] - ait[m];
                        }
                        double ket = -ib4 * (D3(akv, blv) + 0.5 * D3(dka, rv) - 0.25 * rm2);
                        double bra = -ib4 * (D3(aiv, bjv) + 0.5 * D3(dbr, rv) - 0.25 * rm2);
                        double ket_t = -ib4 * (D3(akv, blt) + 0.5 * D3(dkt, rv) - 0.25 * rmt2);
                        double bra_t = -ib4 * (D3(aiv, bjt) + 0.5 * D3(dbt, rv) - 0.25 * rmt2);
                        double c_box = 16.0 * c_dir - 4.0 * c_exc;
                        s_box += c_box * 0.5 * (ket + bra) * w_int;
                        s_box_t += c_box * 0.5 * (ket_t + bra_t) * w_int;

                        double x0_ik = x[0][ai][bk], x1_ik = x[1][ai][bk], x2_ik = x[2][ai][bk];
                        double x0_jl = x[0][aj][bl_i], x1_jl = x[1][aj][bl_i], x2_jl = x[2][aj][bl_i];
                        double x0_il = x[0][ai][bl_i], x1_il = x[1][ai][bl_i], x2_il = x[2][ai][bl_i];
                        double x0_jk = x[0][aj][bk], x1_jk = x[1][aj][bk], x2_jk = x[2][aj][bk];
                        double cof_ppp = 2.0 * cev * u[1] - 0.5 * (g_jl * x1_ik + g_ik * x1_jl + g_jk * x1_il + g_il * x1_jk);
                        double cof_nnn = 2.0 * cev * u[2] - 0.5 * (g_jl * x2_ik + g_ik * x2_jl + g_jk * x2_il + g_il * x2_jk);
                        double hp_ik = 2.0 * g_ik * u_hp - 0.5 * (x1_ik + x0_ik);
                        double hp_il = 2.0 * g_il * u_hp - 0.5 * (x1_il + x0_il);
                        double hn_jl = 2.0 * g_jl * u_hn - 0.5 * (x2_jl + x0_jl);
                        double hn_jk = 2.0 * g_jk * u_hn - 0.5 * (x2_jk + x0_jk);
                        double cof3 = 0.5 * (hp_ik * g_jl + g_ik * hn_jl + hp_il * g_jk + g_il * hn_jk);
                        double sec = J_[7] + sl * J_[8] + (sl * sl) * J_[9] + (sl * sl * sl) * J_[10];
                        double a34 = J_[2] + coul3 * J_[3], pp = J_[4] + 0.5 * coul3 * J_[3];
                        vsum += cev * J_[0] + cod * J_[1] + cev * (2.0 * u[0]) * a34 +
                                3.0 * cod * (2.0 * u[0]) * (coul3 * J_[3]) + cof_ppp * pp + cof_nnn * J_[5] +
                                cof3 * (r_sig * sec);

                        /* ---- back ---- */
                        double c3b = r_sig * sec;
                        slb += cof3 * r_sig * (J_[8] + 2.0 * sl * J_[9] + 3.0 * sl * sl * J_[10]);
                        double *Jbb = Jb[cls];
                        Jbb[0] += cev;
                        Jbb[1] += cod;
                        Jbb[2] += cev * 2.0 * u[0];
                        Jbb[3] += cev * 2.0 * u[0] * coul3 + 6.0 * cod * u[0] * coul3 + 0.5 * coul3 * cof_ppp;
                        Jbb[4] += cof_ppp;
                        Jbb[5] += cof_nnn;
                        double cr = cof3 * r_sig;
                        Jbb[7] += cr;
                        Jbb[8] += cr * sl;
                        Jbb[9] += cr * sl * sl;
                        Jbb[10] += cr * sl * sl * sl;
                        double cevb = J_[0] + 2.0 * u[0] * a34 + 2.0 * u[1] * pp + 2.0 * u[2] * J_[5];
                        double codb = J_[1] + 6.0 * u[0] * coul3 * J_[3];
                        ub[0] += 2.0 * cev * a34 + 6.0 * cod * coul3 * J_[3];
                        ub[1] += 2.0 * cev * pp;
                        ub[2] += 2.0 * cev * J_[5];
                        double ppb = pp, nnb = J_[5];
                        double g_ikb = 0, g_jlb = 0, g_ilb = 0, g_jkb = 0;
                        g_jlb += -0.5 * x1_ik * ppb - 0.5 * x2_ik * nnb;
                        g_ikb += -0.5 * x1_jl * ppb - 0.5 * x2_jl * nnb;
                        g_jkb += -0.5 * x1_il * ppb - 0.5 * x2_il * nnb;
                        g_ilb += -0.5 * x1_jk * ppb - 0.5 * x2_jk * nnb;
                        xb[1][ai][bk] += -0.5 * g_jl * ppb;
                        xb[1][aj][bl_i] += -0.5 * g_ik * ppb;
                        xb[1][ai][bl_i] += -0.5 * g_jk * ppb;
                        xb[1][aj][bk] += -0.5 * g_il * ppb;
                        xb[2][ai][bk] += -0.5 * g_jl * nnb;
                        xb[2][aj][bl_i] += -0.5 * g_ik * nnb;
                        xb[2][ai][bl_i] += -0.5 * g_jk * nnb;
                        xb[2][aj][bk] += -0.5 * g_il * nnb;
                        double hp_ikb = 0.5 * g_jl * c3b, hn_jlb = 0.5 * g_ik * c3b;
                        double hp_ilb = 0.5 * g_jk * c3b, hn_jkb = 0.5 * g_il * c3b;
                        g_jlb += 0.5 * hp_ik * c3b;
                        g_ikb += 0.5 * hn_jl * c3b;
                        g_jkb += 0.5 * hp_il * c3b;
                        g_ilb += 0.5 * hn_jk * c3b;
                        g_ikb += 2.0 * u_hp * hp_ikb;
                        g_ilb += 2.0 * u_hp * hp_ilb;
                        g_jlb += 2.0 * u_hn * hn_jlb;
                        g_jkb += 2.0 * u_hn * hn_jkb;
                        uhpb += 2.0 * (g_ik * hp_ikb + g_il * hp_ilb);
                        uhnb += 2.0 * (g_jl * hn_jlb + g_jk * hn_jkb);
                        xb[1][ai][bk] += -0.5 * hp_ikb;   xb[0][ai][bk] += -0.5 * hp_ikb;
                        xb[1][ai][bl_i] += -0.5 * hp_ilb; xb[0][ai][bl_i] += -0.5 * hp_ilb;
                        xb[2][aj][bl_i] += -0.5 * hn_jlb; xb[0][aj][bl_i] += -0.5 * hn_jlb;
                        xb[2][aj][bk] += -0.5 * hn_jkb;   xb[0][aj][bk] += -0.5 * hn_jkb;

                        double skin = 0.5 * (s_box_bar * (ket + bra) + s_box_t_bar * (ket_t + bra_t));
                        double cdirb = 0.5 * cevb + 0.5 * codb + 16.0 * skin * w_int;
                        double cexcb = 0.5 * cevb - 0.5 * codb - 4.0 * skin * w_int;
                        g_ikb += g_jl * cdirb;
                        g_jlb += g_ik * cdirb;
                        g_ilb += g_jk * cexcb;
                        g_jkb += g_il * cexcb;
                        gb[I * na + K] += g_ikb;
                        gb[J * na + L_] += g_jlb;
                        gb[I * na + L_] += g_ilb;
                        gb[J * na + K] += g_jkb;

                        double ketb = s_box_bar * c_box * 0.5 * w_int, brab = ketb;
                        double ketb_t = s_box_t_bar * c_box * 0.5 * w_int, brab_t = ketb_t;
                        wbs[cls] += c_box * skin;
                        double akvb[3], blvb[3], aivb[3], bjvb[3], rvb[3], aktb[3], bltb[3], aitb[3], bjtb[3], rtb[3];
                        for (int m = 0; m < 3; m++) {
                            akvb[m] = -ib4 * (ketb * (blv[m] - 0.5 * rv[m]) + ketb_t * blt[m]);
                            blvb[m] = -ib4 * ketb * (akv[m] + 0.5 * rv[m]);
                            aivb[m] = -ib4 * (brab * (bjv[m] - 0.5 * rv[m]) + brab_t * bjt[m]);
                            bjvb[m] = -ib4 * brab * (aiv[m] + 0.5 * rv[m]);
                            rvb[m] = -ib4 * (ketb * (0.5 * dka[m] - 0.5 * rv[m]) + brab * (0.5 * dbr[m] - 0.5 * rv[m]) +
                                             ketb_t * (0.5 * dkt[m] - 0.25 * rt[m]) +
                                             brab_t * (0.5 * dbt[m] - 0.25 * rt[m]));
                            bltb[m] = -ib4 * ketb_t * (akv[m] + 0.5 * rv[m]);
                            aktb[m] = 0.5 * ib4 * ketb_t * rv[m];
                            bjtb[m] = -ib4 * brab_t * (aiv[m] + 0.5 * rv[m]);
                            aitb[m] = 0.5 * ib4 * brab_t * rv[m];
                            rtb[m] = 0.25 * ib4 * (ketb_t + brab_t) * rv[m];
                        }
                        for (int m = 0; m < 3; m++) {
                            const double *p = pbar + 3 * m;
                            akvb[m] += D3(p, aktb);
                            blvb[m] += D3(p, bltb);
                            aivb[m] += D3(p, aitb);
                            bjvb[m] += D3(p, bjtb);
                            rvb[m] += D3(p, rtb);
                            for (int n = 0; n < 3; n++)
                                pbarb[3 * m + n] += akv[m] * aktb[n] + blv[m] * bltb[n] + aiv[m] * aitb[n] +
                                                    bjv[m] * bjtb[n] + rv[m] * rtb[n];
                        }
                        for (int m = 0; m < 3; m++) {
                            cmb[m] += akvb[m] + blvb[m] + aivb[m] + bjvb[m];
                            ptsvb[K * 3 + m] -= akvb[m];
                            ptsvb[L_ * 3 + m] -= blvb[m];
                            gPu[I * 3 + m] -= aivb[m];
                            gPu[J * 3 + m] -= bjvb[m];
                            dmrb[r][m] = 0.5 * rvb[m];
                        }
                    }
                    /* class-level: J functionals and w back to ov and dm2 */
                    double covb[2] = {0, 0}; /* d/d(ov) times ov */
                    for (int c = 0; c < 2; c++) {
                        if (!have[c]) continue;
                        double d2s = 0.0;
                        for (int q = 0; q < M05_NJ; q++) covb[c] += Jb[c][q] * jv[c][q];
                        covb[c] += wbs[c] * wv[c];
                        double cov = 0.0;
                        for (int r = 0; r < nr; r++)
                            if (rcls[r] == c) { cov = rowov[r]; break; }
                        VD acc = V(set1)(0.0);
                        for (int gq = 0; gq < M05_NG; gq += VW) {
                            VD z = V(set1)(0.0);
                            for (int q = 0; q < M05_NJ; q++) z += V(load)(k->jw[q] + gq) * Jb[c][q];
                            acc += z * V(load)(ge[c] + gq) * V(load)(k->jrate + gq);
                        }
                        d2s = cov * V(hsum)(acc) + wbs[c] * wv[c] * k->co_rate;
                        rdm2b[c] = d2s;
                    }
                    /* the J_ and w of a class use the first row's ov (the mirror's ov is the same product) */
                    for (int c = 0; c < 2; c++) {
                        if (!have[c]) continue;
                        int r0 = 0;
                        while (rcls[r0] != c) r0++;
                        rowovb[r0] = covb[c] / rowov[r0];
                        for (int r = r0 + 1; r < nr; r++)
                            if (rcls[r] == c) rowovb[r] = 0.0;
                        for (int m = 0; m < 3; m++) dmrb[r0][m] += 2.0 * dmr[r0][m] * rdm2b[c];
                    }
                    for (int r = 0; r < nr; r++) {
                        int I = ri[r], J = rj[r], K = rk[r], L_ = rl[r];
                        for (int m = 0; m < 3; m++) {
                            mikb[(I * na + K) * 3 + m] += dmrb[r][m];
                            mikb[(J * na + L_) * 3 + m] -= dmrb[r][m];
                        }
                        bb[I * na + K] += rowovb[r] * b[J * na + L_];
                        bb[J * na + L_] += rowovb[r] * b[I * na + K];
                    }

                    if (s_raw > 0.0 && s_raw < 3.6 && u_hp + u_hn > 1e-12) {
                        uhpb += r_sig * slb;
                        uhnb += r_sig * slb;
                    }
                    ub[1] += 0.5 * uhpb;
                    ub[2] += 0.5 * uhnb;
                    ub[0] += 0.5 * (uhpb + uhnb);

                    /* x and u back to T and g; T back to K, B; K back to the distances */
                    for (int ch = 0; ch < 3; ch++) {
                        double *Tb = ch == 0 ? Tb0 : ch == 1 ? Tb1 : Tb2;
                        (void)Tb;
                    }
                    double *Hc = H; /* H[ch][a][m] kept per channel below */
                    (void)Hc;
                    {
                        /* H[ch][a][m] = sum_b xb[ch][a][b] g[m, k_b] */
                        double Hs[6][M05_MAX_NA + 4] __attribute__((aligned(32)));
                        for (int ch = 0; ch < 3; ch++)
                            for (int a = 0; a < 2; a++)
                                for (long mc = 0; mc < ls; mc += VW)
                                    V(store)(Hs[2 * ch + a] + mc, V(load)(gcol + (long)ks[0] * ls + mc) * xb[ch][a][0] +
                                                                      V(load)(gcol + (long)ks[1] * ls + mc) * xb[ch][a][1]);
                        for (int ib = 0; ib < 2; ib++) {
                            double *dst = gcb + (long)ks[ib] * ls;
                            for (long mc = 0; mc < ls; mc += VW) {
                                VD z = V(load)(dst + mc);
                                for (int ch = 0; ch < 3; ch++)
                                    for (int a = 0; a < 2; a++) z += V(load)(y + (size_t)(3 * a + ch) * ls + mc) * xb[ch][a][ib];
                                V(store)(dst + mc, z);
                            }
                        }
                        VD cbx = V(set1)(0.0), cby = cbx, cbz = cbx;
                        for (int n = 0; n < na; n++) {
                            const double ga = g[i * na + n], gbb = g[jj * na + n];
                            VD ya = V(set1)(0.0), yb = ya;
                            for (long mc = 0; mc < ls; mc += VW) {
                                long q = (long)n * ls + mc;
                                VD gv = V(load)(gl + q), bv = V(load)(bl + q);
                                VD tb0 = gv * ub[0] + V(load)(Hs[0] + mc) * ga + V(load)(Hs[1] + mc) * gbb;
                                VD tb1 = gv * ub[1] + V(load)(Hs[2] + mc) * ga + V(load)(Hs[3] + mc) * gbb;
                                VD tb2 = gv * ub[2] + V(load)(Hs[4] + mc) * ga + V(load)(Hs[5] + mc) * gbb;
                                VD a0 = V(load)(t0 + q), a1 = V(load)(t1 + q), a2 = V(load)(t2 + q);
                                ya += a0 * V(load)(Hs[0] + mc) + a1 * V(load)(Hs[2] + mc) + a2 * V(load)(Hs[4] + mc);
                                yb += a0 * V(load)(Hs[1] + mc) + a1 * V(load)(Hs[3] + mc) + a2 * V(load)(Hs[5] + mc);
                                V(store)(glb + q, V(load)(glb + q) + a0 * ub[0] + a1 * ub[1] + a2 * ub[2]);
                                V(store)(blb + q, V(load)(blb + q) + tb0 * V(load)(K0 + q) + tb1 * V(load)(K1 + q) +
                                                      tb2 * V(load)(K2 + q));
                                VD d2cb = V(set1)(0.0);
                                for (int a = 0; a < M05_NA5; a++)
                                    d2cb += V(load)(Ex + (size_t)a * nl + q) * k->rate3[a] *
                                            (tb0 * k->chan[a][0] + tb1 * k->chan[a][1] + tb2 * k->chan[a][2]);
                                d2cb *= bv * 2.0;
                                VD ddx = (cx - V(load)(mx + q)) * d2cb;
                                VD ddy = (cy - V(load)(my + q)) * d2cb;
                                VD ddz = (cz - V(load)(mz + q)) * d2cb;
                                cbx += ddx; cby += ddy; cbz += ddz;
                                V(store)(mxb + q, V(load)(mxb + q) - ddx);
                                V(store)(myb + q, V(load)(myb + q) - ddy);
                                V(store)(mzb + q, V(load)(mzb + q) - ddz);
                            }
                            gb[i * na + n] += V(hsum)(ya);
                            gb[jj * na + n] += V(hsum)(yb);
                        }
                        cmb[0] += V(hsum)(cbx);
                        cmb[1] += V(hsum)(cby);
                        cmb[2] += V(hsum)(cbz);
                    }
                    for (int m = 0; m < 3; m++) {
                        double q = 0.25 * cmb[m];
                        gPu[i * 3 + m] += q;
                        gPu[jj * 3 + m] += q;
                        ptsvb[kk * 3 + m] += q;
                        ptsvb[ll * 3 + m] += q;
                    }
                }

    /* ------------------------------------------------ the closing terms ------------------------------------ */
    for (int n = 0; n < 3; n++)
        for (int q = 0; q < mm; q++)
            pibar[(size_t)n * mm + q] = pi[q] * pbar[n] + pi[(size_t)mm + q] * pbar[3 + n] +
                                        pi[(size_t)2 * mm + q] * pbar[6 + n];
    double pit_ex = 0.0;
    for (int m = 0; m < 3; m++) {
        double *Gm = gpt + (size_t)m * mm, *Qm = qgt + (size_t)m * mm;
        matmult(na, pibar + (size_t)m * mm, ginv, Qm);
        for (int q = 0; q < mm; q++) pit_ex += Qm[q] * Gm[q];
    }
    double vpbar_dot = 0.0;
    for (int n = 0; n < 3; n++) vpbar_dot += vpi[n] * (vpi[0] * pbar[n] + vpi[1] * pbar[3 + n] + vpi[2] * pbar[6 + n]);
    const double Z = 0.25 * j->hb2_2m0 * s_box_t + P2 * (16.0 * vpbar_dot - 4.0 * pit_ex);
    t2v += 0.25 * j->hb2_2m0 * k->df_cm * s_box;
    dt_tan += k->dt_cm * Z;
    out[0] = ctx->det4[e];
    out[1] = t1v + t2v + dt_tan + vsum;

    /* adjoints of the rotation-independent constants */
    const double fbar_b = P2 * (16.0 * D3(vpi, vpi) - 4.0 * pi_ex);
    const double dfcm_b = fbar_b + 0.25 * j->hb2_2m0 * s_box;
    const double dtcm_b = Z;
    double vpib[3] = {0, 0, 0};
    const double vpbar_b = k->dt_cm * P2 * 16.0, pit_b = -k->dt_cm * P2 * 4.0;
    for (int n = 0; n < 3; n++)
        for (int m = 0; m < 3; m++) {
            vpib[n] += vpbar_b * vpi[m] * (pbar[3 * m + n] + pbar[3 * n + m]);
            pbarb[3 * m + n] += vpbar_b * vpi[m] * vpi[n];
        }
    /* pit_ex */
    for (int m = 0; m < 3; m++) {
        double *Gm = gpt + (size_t)m * mm, *Qm = qgt + (size_t)m * mm, *pm = pi + (size_t)m * mm;
        /* Gm = ginv pm^T, Qm = qm ginv^T */
        for (int q = 0; q < mm; q++) tmp[q] = pit_b * Qm[q];   /* Gm_bar */
        m05_matmul(na, tmp, pm, tmp2);
        for (int q = 0; q < mm; q++) ginvb[q] += tmp2[q];
        tmatmul(na, tmp, ginv, tmp2);
        for (int q = 0; q < mm; q++) pib[(size_t)m * mm + q] += tmp2[q];
        for (int q = 0; q < mm; q++) tmp[q] = pit_b * Gm[q];   /* Qm_bar */
        m05_matmul(na, tmp, ginv, tmp2);
        for (int q = 0; q < mm; q++) pibarb[(size_t)m * mm + q] += tmp2[q];
        tmatmul(na, tmp, pibar + (size_t)m * mm, tmp2);
        for (int q = 0; q < mm; q++) ginvb[q] += tmp2[q];
    }
    for (int m = 0; m < 3; m++)
        for (int n = 0; n < 3; n++) {
            double acc = 0.0;
            for (int q = 0; q < mm; q++) {
                pib[(size_t)n * mm + q] += pibarb[(size_t)m * mm + q] * pbar[3 * n + m];
                acc += pibarb[(size_t)m * mm + q] * pi[(size_t)n * mm + q];
            }
            pbarb[3 * n + m] += acc;
        }
    /* t2v */
    const double c2 = P2 * (k->f_bar + k->df_cm);
    for (int m = 0; m < 3; m++) vpib[m] += c2 * 32.0 * vpi[m];
    for (int m = 0; m < 3; m++) {
        const double *A = gpt + (size_t)m * mm, *pm = pi + (size_t)m * mm;
        for (int a = 0; a < na; a++)
            for (int c = 0; c < na; c++) tmp[a * na + c] = -4.0 * c2 * 2.0 * A[c * na + a]; /* A_bar */
        m05_matmul(na, tmp, pm, tmp2);
        for (int q = 0; q < mm; q++) ginvb[q] += tmp2[q];
        tmatmul(na, tmp, ginv, tmp2);
        for (int q = 0; q < mm; q++) pib[(size_t)m * mm + q] += tmp2[q];
    }
    for (int m = 0; m < 3; m++)
        for (int q = 0; q < mm; q++) {
            ginvb[q] += vpib[m] * pi[(size_t)m * mm + q];
            pib[(size_t)m * mm + q] += vpib[m] * ginv[q];
        }
    /* lane arrays back to matrices */
    for (int n = 0; n < na; n++)
        for (int m = 0; m < na; m++) {
            long q = (long)n * ls + m;
            gb[m * na + n] += glb[q] + gcb[(long)n * ls + m];
            bb[m * na + n] += blb[q];
            mikb[(m * na + n) * 3 + 0] += mxb[q];
            mikb[(m * na + n) * 3 + 1] += myb[q];
            mikb[(m * na + n) * 3 + 2] += mzb[q];
        }
    /* pbar */
    for (int i = 0; i < na; i++)
        for (int q = 0; q < 9; q++) {
            gptu[i * 9 + q] += 0.5 * pbarb[q] / na;
            ptvb[i * 9 + q] += 0.5 * pbarb[q] / na;
        }
    /* dt_tan sym traces */
    memset(kb, 0, mm * sizeof(double));
    memset(Fub, 0, mm * sizeof(double));
    memset(Fvb, 0, mm * sizeof(double));
    back_symtrace(na, 2.0 * hc2, ginv, Fu, korbt, Fv, ginvb, kb, Fub, Fvb, tmp, tmp2);
    for (int q = 0; q < mm; q++) {
        gFu[4 * mm + q] += al[2] * Fub[q];
        gFu[5 * mm + q] += al[3] * Fub[q];
        gFv[4 * mm + q] += al[2] * Fvb[q];
        gFv[5 * mm + q] += al[3] * Fvb[q];
    }
    back_congruence(na, j->u.c, rawt, j->v.c, kb, rawb, gCu, gCv, tmp, tmp2);
    for (int i = 0; i < na; i++)
        for (int c = 0; c < na; c++) {
            const double r = rawb[i * na + c], bic = b[i * na + c];
            double z[3], Pt[9], tr, quad = 0.0;
            for (int m = 0; m < 3; m++) z[m] = Pu[i * 3 + m] - ptsv[c * 3 + m];
            for (int q = 0; q < 9; q++) Pt[q] = 0.5 * (j->u.ptan[i * 9 + q] + ptv[c * 9 + q]);
            tr = Pt[0] + Pt[4] + Pt[8];
            for (int m = 0; m < 3; m++)
                for (int n = 0; n < 3; n++) quad += z[m] * Pt[3 * m + n] * z[n];
            bb[i * na + c] += r * (0.5 * tr / b2 - quad / (4.0 * b4));
            const double trb = r * bic * 0.5 / b2, quadb = -r * bic / (4.0 * b4);
            for (int m = 0; m < 3; m++) {
                double zb = 0.0;
                for (int n = 0; n < 3; n++) {
                    double ptb = quadb * z[m] * z[n] + (m == n ? trb : 0.0);
                    gptu[i * 9 + 3 * m + n] += 0.5 * ptb;
                    ptvb[c * 9 + 3 * m + n] += 0.5 * ptb;
                    zb += quadb * (Pt[3 * m + n] + Pt[3 * n + m]) * z[n];
                }
                gPu[i * 3 + m] += zb;
                ptsvb[c * 3 + m] -= zb;
            }
        }
    /* pi */
    for (int m = 0; m < 3; m++) {
        back_congruence(na, j->u.c, rawp + (size_t)m * mm, j->v.c, pib + (size_t)m * mm, rawb, gCu, gCv, tmp, tmp2);
        for (int i = 0; i < na; i++)
            for (int c = 0; c < na; c++) {
                const double r = rawb[i * na + c] * (0.5 / b2);
                const double z = Pu[i * 3 + m] - ptsv[c * 3 + m];
                bb[i * na + c] += r * z;
                gPu[i * 3 + m] += r * b[i * na + c];
                ptsvb[c * 3 + m] -= r * b[i * na + c];
            }
    }
    /* t1v */
    for (int q = 0; q < mm; q++) {
        Fu[q] = al[0] * Fus[0][q] + al[1] * Fus[1][q] + al[2] * Fus[2][q] + al[3] * Fus[3][q];
        Fv[q] = al[0] * Fvs[0][q] + al[1] * Fvs[1][q] + al[2] * Fvs[2][q] + al[3] * Fvs[3][q];
    }
    memset(kb, 0, mm * sizeof(double));
    memset(Fub, 0, mm * sizeof(double));
    memset(Fvb, 0, mm * sizeof(double));
    back_symtrace(na, 2.0 * hc2, ginv, Fu, korb1, Fv, ginvb, kb, Fub, Fvb, tmp, tmp2);
    for (int x = 0; x < 4; x++)
        for (int q = 0; q < mm; q++) {
            gFu[x * mm + q] += al[x] * Fub[q];
            gFv[x * mm + q] += al[x] * Fvb[q];
        }
    back_congruence(na, j->u.c, raw1, j->v.c, kb, rawb, gCu, gCv, tmp, tmp2);
    for (int q = 0; q < mm; q++) {
        bb[q] += rawb[q] * (1.5 / b2 - d2m[q] / (4.0 * b4));
        d2b[q] += -rawb[q] * b[q] / (4.0 * b4);
    }
    /* diagonals of the constants */
    for (int i = 0; i < na; i++) {
        const int q = i * na + i;
        for (int x = 0; x < 2; x++) {
            gFu[x * mm + q] += 0.25 * fbar_b / na;
            gFv[x * mm + q] += 0.25 * fbar_b / na;
            gFu[(2 + x) * mm + q] += 0.25 * dfcm_b / na;
            gFv[(2 + x) * mm + q] += 0.25 * dfcm_b / na;
            gFu[(4 + x) * mm + q] += 0.25 * dtcm_b / na;
            gFv[(4 + x) * mm + q] += 0.25 * dtcm_b / na;
        }
    }
    /* mik */
    for (int i = 0; i < na; i++)
        for (int c = 0; c < na; c++)
            for (int m = 0; m < 3; m++) {
                gPu[i * 3 + m] += 0.5 * mikb[(i * na + c) * 3 + m];
                ptsvb[c * 3 + m] += 0.5 * mikb[(i * na + c) * 3 + m];
            }
    /* ptv = R ptan R^T */
    for (int c = 0; c < na; c++)
        for (int p = 0; p < 3; p++)
            for (int q = 0; q < 3; q++) {
                double t = 0.0;
                for (int m = 0; m < 3; m++)
                    for (int n = 0; n < 3; n++) t += rm[m * 3 + p] * ptvb[c * 9 + m * 3 + n] * rm[n * 3 + q];
                gptv[c * 9 + p * 3 + q] += t;
            }
    /* g = (b^-1)^T */
    matmult(na, g, gb, tmp);          /* g gb^T */
    m05_matmul(na, tmp, g, tmp2);
    for (int q = 0; q < mm; q++) bb[q] -= tmp2[q];
    /* ginv = orb^-T */
    matmult(na, ginv, ginvb, tmp);
    m05_matmul(na, tmp, ginv, kb);
    for (int q = 0; q < mm; q++) kb[q] = -kb[q];
    back_congruence(na, j->u.c, b, j->v.c, kb, rawb, gCu, gCv, tmp, tmp2);
    for (int q = 0; q < mm; q++) bb[q] += rawb[q];
    /* b = exp(-d2 / 4 b^2), d2, ptsv */
#define BACK_GEOM(BB, D2B, GPU, PTSVB)                                      \
    for (int i = 0; i < na; i++)                                            \
        for (int c = 0; c < na; c++) {                                      \
            const int q = i * na + c;                                       \
            const double db = (D2B) - (BB)[q] * b[q] / (4.0 * b2);          \
            for (int m = 0; m < 3; m++) {                                   \
                const double z = 2.0 * (Pu[i * 3 + m] - ptsv[c * 3 + m]) * db; \
                (GPU)[i * 3 + m] += z;                                      \
                (PTSVB)[c * 3 + m] -= z;                                    \
            }                                                               \
        }
    BACK_GEOM(bb, d2b[q], gPu, ptsvb)
    for (int i = 0; i < na; i++)
        for (int c = 0; c < 3; c++) {
            double t = 0.0;
            for (int m = 0; m < 3; m++) t += ptsvb[i * 3 + m] * rm[m * 3 + c];
            gPv[i * 3 + c] += t;
        }

    /* L = d ln det4 / d(Pu, Pv, Cu, Cv): orb_bar = 4 ginv */
    {
        double *LPu = L, *LPv = L + 3 * na, *LCu = L + 6 * na, *LCv = LCu + mm;
        for (int q = 0; q < mm; q++) kb[q] = 4.0 * ginv[q];
        back_congruence(na, j->u.c, b, j->v.c, kb, rawb, LCu, LCv, tmp, tmp2);
        memset(ptsvb, 0, 3 * na * sizeof(double));
        BACK_GEOM(rawb, 0.0, LPu, ptsvb)
        for (int i = 0; i < na; i++)
            for (int c = 0; c < 3; c++) {
                double t = 0.0;
                for (int m = 0; m < 3; m++) t += ptsvb[i * 3 + m] * rm[m * 3 + c];
                LPv[i * 3 + c] += t;
            }
    }
#undef BACK_GEOM
}

/* out2 = {n, E_LOCV4, representatives}; grad as laid out above. 0 ok, 1 bad size, 2 memory. */
int fs_grad(m05_job *j, double *grad, double *out2) {
    long na = (long)j->na, nrot = (long)j->nrot, mm = na * na;
    if (na < 2 || na > M05_MAX_NA || nrot < 1) return 1;
    long nth = par_threads((long)j->nthreads);
    m05_consts k __attribute__((aligned(32)));
    m05_constants(j, VW, &k);
    long *rep_e = (long *)malloc((size_t)nrot * sizeof(long));
    double *rep_w = (double *)malloc((size_t)nrot * sizeof(double));
    double *det4 = (double *)malloc((size_t)nrot * sizeof(double));
    double *res = NULL;
    long nrep, n_active = 0;
    int rc = 2;
    if (!rep_e || !rep_w || !det4) goto done;
    nrep = m05_representatives(j, nth, rep_e, rep_w, det4, &n_active);
    if (nrep < 0) goto done;
    fs_ctx ctx = {j, &k, rep_e, det4, 6 * na + 14 * mm + 18 * na, 6 * na + 2 * mm, NULL};
    long width = 2 + ctx.ng + ctx.nl_;
    res = (double *)malloc((size_t)(nrep ? nrep : 1) * width * sizeof(double));
    if (!res) goto done;
    ctx.res = res;
    long ls = k.stride_lanes;
    size_t scratch = sizeof(double) * ((size_t)32 * na * ls + 12 * ls + (size_t)80 * mm + 64 * na + 64);
    if (par_run(nth, nrep, 1, scratch, fs_rep, &ctx)) goto done;
    double nn = 0.0, nh = 0.0;
    for (long r = 0; r < nrep; r++) {
        double wn = rep_w[r] * res[r * width];
        nn += wn;
        nh += wn * res[r * width + 1];
    }
    const double E = nh / nn;
    memset(grad, 0, (size_t)ctx.ng * sizeof(double));
    for (long r = 0; r < nrep; r++) {
        const double *row = res + r * width, *Gr = row + 2, *Lr = Gr + ctx.ng;
        const double wn = rep_w[r] * row[0] / nn, dh = wn * (row[1] - E);
        for (long q = 0; q < ctx.ng; q++) grad[q] += wn * Gr[q];
        for (long q = 0; q < ctx.nl_; q++) grad[q] += dh * Lr[q];
    }
    out2[0] = nn;
    out2[1] = E;
    out2[2] = (double)nrep;
    rc = 0;
done:
    free(rep_e);
    free(rep_w);
    free(det4);
    free(res);
    return rc;
}
